import json
from django.shortcuts import render
from .models import Provinsi, Kabkota


def _serialize_wilayah(item, include_province=False):
    # format data wilayah ke dict
    data = {
        'id': item.id,
        'name': item.name,
        'alt_name': item.alt_name,
        'latitude': item.latitude,
        'longitude': item.longitude,
    }
    if include_province:
        data['province_id'] = item.province_id
        data['province_name'] = item.province.name
    return data


def petasatu(request):
    # render peta indonesia
    return render(request, 'petaindonesia/petasatu.html')


def petadua(request):
    # render peta jabodetabek geojson
    return render(request, 'petaindonesia/petadua.html')


def petakampus(request):
    return render(request, 'petaindonesia/petakampus.html')


def peta_provinsi(request):
    return render(request, "petaindonesia/peta_provinsi.html")


def petani_jawa(request):
    return render(request, "petaindonesia/petani_jawa.html")


def provinsi(request):
    # fetch data provinsi dari postgresql
    provinsi_list = []
    error_msg = ""

    try:
        rows = Provinsi.objects.all().order_by('id')
        provinsi_list = [_serialize_wilayah(item) for item in rows]
    except Exception as exc:
        error_msg = str(exc)

    context = {
        'provinsi_list': provinsi_list,
        'provinsi_json': json.dumps(provinsi_list),
        'total_provinsi': len(provinsi_list),
        'error_msg': error_msg,
    }
    return render(request, 'petaindonesia/provinsi.html', context)


def kabkota(request):
    # fetch data kabkota dan filter provinsi dari postgresql
    kabkota_list = []
    provinsi_options = []
    error_msg = ""

    try:
        rows = Kabkota.objects.select_related('province').all().order_by('id')
        kabkota_list = [_serialize_wilayah(item, include_province=True) for item in rows]
        provinsi_options = list(Provinsi.objects.order_by('id').values('id', 'name'))
    except Exception as exc:
        error_msg = str(exc)

    context = {
        'kabkota_list': kabkota_list,
        'kabkota_json': json.dumps(kabkota_list),
        'provinsi_options': provinsi_options,
        'total_kabkota': len(kabkota_list),
        'error_msg': error_msg,
    }
    return render(request, 'petaindonesia/kabkota.html', context)