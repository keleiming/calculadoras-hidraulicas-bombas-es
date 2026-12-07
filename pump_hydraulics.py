"""
Biblioteca abierta de cálculos hidráulicos para bombas centrífugas industriales.
Normas de referencia: ANSI/ASME B73.1, ISO 5199, API 610, Hydraulic Institute (HI).
Herramientas web interactivas: https://ysmbombas.com/herramientas/
Licencia: MIT
"""

from __future__ import annotations
import math
from typing import Dict

G = 9.80665  # m/s^2


def presion_atmosferica_kpa(altitud_m: float) -> float:
    """Calcula la presión barométrica estándar (kPa) según altitud sobre el nivel del mar (m)."""
    return 101.325 * math.pow(1.0 - 2.25577e-5 * altitud_m, 5.25588)


def presion_vapor_agua_kpa(temp_c: float) -> float:
    """Calcula la presión de vapor aproximada del agua (kPa) entre 0 °C y 120 °C."""
    return 0.61078 * math.exp((17.27 * temp_c) / (temp_c + 237.3))


def npsha_por_altitud(
    altitud_m: float = 0.0,
    temp_c: float = 20.0,
    sg: float = 1.0,
    z_m: float = 1.5,
    hf_succion_m: float = 0.5,
    p_sup_bar: float = 0.0,
    p_vap_kpa_override: float | None = None,
) -> Dict[str, float]:
    """
    Calcula el NPSH Disponible (NPSHa) en metros de columna de líquido.
    z_m > 0: aspiración positiva (tanque arriba de la bomba).
    z_m < 0: aspiración negativa (bomba arriba del pozo).
    """
    patm_kpa = presion_atmosferica_kpa(altitud_m)
    pvap_kpa = p_vap_kpa_override if p_vap_kpa_override is not None else presion_vapor_agua_kpa(temp_c)
    p_total_kpa = patm_kpa + (p_sup_bar * 100.0)

    h_atm = (p_total_kpa * 1000.0) / (sg * 1000.0 * G)
    h_vap = (pvap_kpa * 1000.0) / (sg * 1000.0 * G)
    npsha_m = h_atm + z_m - hf_succion_m - h_vap

    return {
        "presion_barometrica_kpa": round(patm_kpa, 2),
        "carga_atmosferica_m": round(h_atm, 2),
        "carga_vapor_m": round(h_vap, 2),
        "npsha_m": round(npsha_m, 2),
        "npsha_ft": round(npsha_m * 3.28084, 2),
    }


def tdh_hmt(
    altura_estatica_m: float,
    perdidas_friccion_total_m: float,
    delta_presion_bar: float = 0.0,
    sg: float = 1.0,
) -> Dict[str, float]:
    """Calcula la Carga Dinámica Total (TDH / CDT / ADT / HMT) en metros y pies."""
    h_presion = (delta_presion_bar * 10.19716) / sg
    tdh_m = altura_estatica_m + perdidas_friccion_total_m + h_presion
    return {
        "tdh_m": round(tdh_m, 2),
        "tdh_ft": round(tdh_m * 3.28084, 2),
    }


def potencia_bomba(
    caudal_m3h: float,
    tdh_m: float,
    sg: float = 1.0,
    eficiencia_pct: float = 70.0,
    margen_motor: float = 1.15,
) -> Dict[str, float]:
    """Calcula potencia hidráulica (Ph), potencia al freno (BHP) y motor recomendado en kW y HP."""
    eta = max(eficiencia_pct / 100.0, 0.05)
    ph_kw = (caudal_m3h * tdh_m * sg) / 367.0
    bhp_kw = ph_kw / eta
    motor_kw = bhp_kw * margen_motor
    return {
        "potencia_hidraulica_kw": round(ph_kw, 2),
        "bhp_kw": round(bhp_kw, 2),
        "bhp_hp": round(bhp_kw * 1.34102, 2),
        "motor_recomendado_kw": round(motor_kw, 2),
        "motor_recomendado_hp": round(motor_kw * 1.34102, 2),
    }


def leyes_afinidad(
    q1: float,
    h1: float,
    p1_kw: float,
    n1_rpm: float,
    n2_rpm: float,
) -> Dict[str, float]:
    """Proyecta caudal, altura y potencia al cambiar la velocidad de giro (VFD / 50Hz vs 60Hz)."""
    r = n2_rpm / n1_rpm
    return {
        "q2": round(q1 * r, 2),
        "h2": round(h1 * (r ** 2), 2),
        "p2_kw": round(p1_kw * (r ** 3), 2),
    }


if __name__ == "__main__":
    print("Ejemplo NPSHa 4100 msnm (Atacama):", npsha_por_altitud(4100, 25, 1.22, 2.5, 0.8))
    print("Ejemplo Potencia H2SO4 98%:", potencia_bomba(80, 42, 1.84, 72))
    print("Ejemplo Afinidad 60Hz -> 50Hz:", leyes_afinidad(100, 50, 22, 1750, 1450))
