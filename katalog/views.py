from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.db.models import Q, Avg
from .models import Kitob, Muallif, Janr, KitobBahosi
from .forms import KitobForm, BahoForm, MuallifForm, JanrForm


# Asosiy sahifa - barcha kitoblar
class KitobListView(ListView):
    model = Kitob
    template_name = 'katalog/kitob_list.html'
    context_object_name = 'kitoblar'
    paginate_by = 12

    def get_queryset(self):
        queryset = Kitob.objects.all()
        muallif_id = self.request.GET.get('muallif')
        janr_id = self.request.GET.get('janr')
        qidiruv = self.request.GET.get('q')

        if muallif_id:
            queryset = queryset.filter(muallif_id=muallif_id)
        if janr_id:
            queryset = queryset.filter(janr_id=janr_id)
        if qidiruv:
            queryset = queryset.filter(
                Q(nomi__icontains=qidiruv) |
                Q(muallif__ism__icontains=qidiruv) |
                Q(muallif__familiya__icontains=qidiruv)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['mualliflar'] = Muallif.objects.all()
        context['janrlar'] = Janr.objects.all()
        context['tanlangan_muallif'] = self.request.GET.get('muallif', '')
        context['tanlangan_janr'] = self.request.GET.get('janr', '')
        context['qidiruv_sozi'] = self.request.GET.get('q', '')
        return context


# Kitob detallari
class KitobDetailView(DetailView):
    model = Kitob
    template_name = 'katalog/kitob_detail.html'
    context_object_name = 'kitob'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['baho_form'] = BahoForm()
        context['baholar'] = self.object.baholar.all()[:10]
        context['reyting_foiz'] = self.object.reyting_foizi()
        return context


# Kitob qo'shish
class KitobCreateView( CreateView):
    model = Kitob
    form_class = KitobForm
    template_name = 'katalog/kitob_form.html'
    success_url = reverse_lazy('katalog:kitob_list')
    def form_valid(self, form):
        return super().form_valid(form)



class KitobUpdateView(UpdateView):
    model = Kitob
    form_class = KitobForm
    template_name = 'katalog/kitob_form.html'

    def get_success_url(self):
        # Kitob tahrirlangandan keyin asosiy sahifaga qaytadi
        return '/'
        # Yoki kitob detallariga o'tish uchun:
        # return reverse_lazy('katalog:kitob_detail', kwargs={'pk': self.object.pk})


# Kitob o'chirish
class KitobDeleteView(DeleteView):
    model = Kitob
    template_name = 'katalog/kitob_confirm_delete.html'

    def get_success_url(self):
        # Kitob o'chirilgandan keyin asosiy sahifaga qaytadi
        return '/'


# Baho qo'shish
@login_required
def baho_qoshish(request, pk):
    kitob = get_object_or_404(Kitob, pk=pk)
    if request.method == 'POST':
        form = BahoForm(request.POST)
        if form.is_valid():
            baho = form.save(commit=False)
            baho.kitob = kitob
            baho.save()
            return redirect('kitob_detail', pk=kitob.pk)
    return redirect('kitob_detail', pk=kitob.pk)



class MuallifListView(ListView):
    model = Muallif
    template_name = 'katalog/muallif_list.html'
    context_object_name = 'mualliflar'

    def get_queryset(self):
        queryset = Muallif.objects.all()
        qidiruv = self.request.GET.get('q')
        if qidiruv:
            queryset = queryset.filter(
                Q(ism__icontains=qidiruv) |
                Q(familiya__icontains=qidiruv)
            )
        return queryset


class MuallifCreateView(CreateView):
    model = Muallif
    form_class = MuallifForm
    template_name = 'katalog/muallif_form.html'
    success_url = reverse_lazy('katalog:muallif_list')  # 'katalog:muallif_list' to'g'ri ekanligiga ishonch hosil qiling


class JanrCreateView(CreateView):
    model = Janr
    form_class = JanrForm
    template_name = 'katalog/janr_form.html'
    success_url = reverse_lazy('katalog:kitob_list')  # kitob_list sahifasiga qaytadi


class TopKitoblarView(ListView):
    model = Kitob
    template_name = 'katalog/top_kitoblar.html'
    context_object_name = 'kitoblar'
    paginate_by = 12

    def get_queryset(self):
        return Kitob.objects.filter(reyting_soni__gt=0).order_by('-reyting')[:50]
