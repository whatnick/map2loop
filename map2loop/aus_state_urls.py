import os
import pathlib

module_path = os.path.dirname(__file__)


def load_clut(state):
    stream = (
        pathlib.Path(module_path)
        / pathlib.Path('_datasets')
        / pathlib.Path('clut_files')
        / pathlib.Path(f'{state}_clut.csv')
    )
    return stream


def load_config(state):
    stream = (
        pathlib.Path(module_path)
        / pathlib.Path('_datasets')
        / pathlib.Path('config_files')
        / pathlib.Path(f'{state}.json')
    )
    return stream


class AustraliaStateUrls:
    # Layer names as served by the Loop3D GeoServer (checked 2026-12). The server's
    # layers were moved to per-survey workspaces (NSW -> GSNSW, VIC -> GSV, TAS -> MRT,
    # SA -> GSSA, QLD layers under loop) and three WA layers were renamed, so the
    # generic /geoserver/wfs endpoint with workspace-qualified typeNames is used.
    # Left unchanged because no served layer replaces them, so they still fail:
    # QLD geology (QLD:qld_geol_asud; no served layer has the QLD config's columns)
    # and the VIC/TAS mineral deposits (VIC:mindeps_2018_28350; the only served
    # mindeps_2018 layer, loop:mindeps_2018_28350, covers WA only).
    aus_geology_urls = {
        "WA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=loop:geol_500k&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "QLD": "http://13.211.217.129:8080/geoserver/QLD/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=QLD:qld_geol_asud&bbox={BBOX_STR}&srsName=EPSG:28355&outputFormat=shape-zip",
        "SA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=GSSA:2m_surface_geology_28354_relage&bbox={BBOX_STR}&srs=EPSG:28354&outputFormat=shape-zip",
        "VIC": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSV:geolunit_250k_py_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NSW": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSNSW:ge_rockunit_lao2&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "ACT": "",
        "TAS": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=MRT:geol_poly_250_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NT": "",
    }
    aus_structure_urls = {
        "WA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:waroxi_wa_28350_bed&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "QLD": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:outcrops_28355&bbox={BBOX_STR}&srsName=EPSG:28355&outputFormat=shape-zip",
        "SA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=GSSA:sth_flinders_28354&bbox={BBOX_STR}&srs=EPSG:28354&outputFormat=shape-zip",
        "VIC": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSV:struc_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NSW": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSNSW:lao_struct_pt&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "ACT": "",
        "TAS": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=MRT:geol_struc_250_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NT": "",
    }
    aus_fault_urls = {
        "WA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:linear_500k&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "QLD": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:qld_faults_folds_28355&bbox={BBOX_STR}&srsName=EPSG:28355&outputFormat=shape-zip",
        "SA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=GSSA:2m_linear_structures_28354&bbox={BBOX_STR}&srs=EPSG:28354&outputFormat=shape-zip",
        "VIC": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSV:geolstructure_250k_ln_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NSW": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSNSW:faults_joined_left_contains_drop_dups&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "ACT": "",
        "TAS": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=MRT:geol_line_250_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NT": "",
    }
    aus_fold_urls = {
        "WA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:linear_500k&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "QLD": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:qld_faults_folds_28355&bbox={BBOX_STR}&srsName=EPSG:28355&outputFormat=shape-zip",
        "SA": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=GSSA:2m_linear_structures_28354&bbox={BBOX_STR}&srs=EPSG:28354&outputFormat=shape-zip",
        "VIC": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSV:geolstructure_250k_ln_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NSW": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSNSW:folds_lao&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "ACT": "",
        "TAS": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=MRT:geol_line_250_28355&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "NT": "",
    }
    aus_mindep_loopdata = {
        "WA": "http://13.211.217.129:8080/geoserver/loop/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=loop:mindeps_2018_28350&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "QLD": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=loop:qld_mindeps_28355&bbox={BBOX_STR}&srsName=EPSG:28355&outputFormat=shape-zip",
        "SA": "",
        "VIC": "http://13.211.217.129:8080/geoserver/VIC/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=VIC:mindeps_2018_28350&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "NSW": "http://13.211.217.129:8080/geoserver/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=GSNSW:nsw_mindeps&bbox={BBOX_STR}&srs=EPSG:28355&outputFormat=shape-zip",
        "ACT": "",
        "TAS": "http://13.211.217.129:8080/geoserver/VIC/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=VIC:mindeps_2018_28350&bbox={BBOX_STR}&srs=EPSG:28350&outputFormat=shape-zip",
        "NT": "",
    }
    aus_config_urls = {
        "WA": load_config('WA'),
        "QLD": load_config('QLD'),
        "SA": load_config('SA'),
        "VIC": load_config('VIC'),
        "NSW": load_config('NSW'),
        "ACT": "",
        "TAS": load_config('TAS'),
        "NT": "",
    }
    aus_clut_urls = {
        "WA": load_clut('WA'),
        "QLD": load_clut('QLD'),
        "SA": load_clut('SA'),
        "VIC": "",
        "NSW": "",
        "ACT": "",
        "TAS": "",
        "NT": "",
    }
