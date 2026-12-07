# Calculadoras Hidráulicas para Bombas Centrífugas (Español)

[![Herramientas Web](https://img.shields.io/badge/Calculadoras_Online-ysmbombas.com-0b4f8a)](https://ysmbombas.com/herramientas/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24943363.svg)](https://doi.org/10.5281/zenodo.24943363)
[![Hugging Face Space](https://img.shields.io/badge/Hugging_Face-Calculadoras_ES-ffd21e)](https://huggingface.co/spaces/ysmpumps/calculadoras-bombas-industriales-es)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

Biblioteca ligera en **Python** (cero dependencias externas) con las ecuaciones estándar de ingeniería hidráulica para selección, diagnóstico de cavitación y cálculo de potencia de **bombas centrífugas de proceso industrial (ANSI/ASME B73.1, ISO 5199 y API 610)** en Latinoamérica y España.

## Qué incluye esta librería

1. **Cálculo de NPSH Disponible (`npsha_por_altitud`)** con corrección barométrica ISA de `0` a `4.500 msnm` (especialmente útil para minería andina en Chile, Perú, Bolivia y altiplano de México/Colombia).
2. **Carga Dinámica Total (`tdh_hmt`)** cubriendo terminología regional: **TDH**, **CDT** (México), **ADT** (Sudamérica) y **HMT** (España).
3. **Potencia Hidráulica y Potencia al Freno (`potencia_bomba`)** en `kW` y `HP` con corrección por gravedad específica ($SG$) y margen de motor recomendado.
4. **Leyes de Afinidad (`leyes_afinidad`)** para variación de velocidad con variador de frecuencia (VFD) o recorte de impulsor/rodete.

## Versiones Interactivas Online (Sin Instalación)

- [Calculadora NPSHa con Corrección por Altitud](https://ysmbombas.com/herramientas/calculadora-npsh-disponible-altitud/)
- [Calculadora TDH / HMT y Potencia kW/HP](https://ysmbombas.com/herramientas/calculadora-tdh-potencia-bomba/)
- [Tabla Interactiva de Compatibilidad Química de Aleaciones](https://ysmbombas.com/herramientas/tabla-compatibilidad-quimica-aleaciones-bombas/)
- [Diagrama Interactivo de Partes de Bomba Centrífuga (Pos. 100–228)](https://ysmbombas.com/herramientas/diagrama-partes-bomba-centrifuga/)
- [Buscador de 223 Códigos OEM ANSI (3196 / Mark 3)](https://ysmbombas.com/herramientas/buscador-codigos-oem-ansi/)

## Ejemplo Rápido

```python
from pump_hydraulics import npsha_por_altitud, potencia_bomba, leyes_afinidad

# 1. Bombeo de salmuera de litio (SG=1.22) a 4.100 msnm (Salar de Atacama)
res_npsh = npsha_por_altitud(altitud_m=4100, temp_c=25, sg=1.22, z_m=2.5, hf_succion_m=0.8)
print(res_npsh)

# 2. Ácido sulfúrico 98% (SG=1.84), Q=80 m3/h, TDH=42 m, eficiencia 72%
res_pwr = potencia_bomba(caudal_m3h=80, tdh_m=42, sg=1.84, eficiencia_pct=72)
print(res_pwr)

# 3. Reducción de velocidad con VFD de 1750 RPM a 1450 RPM
print(leyes_afinidad(q1=100, h1=50, p1_kw=22, n1_rpm=1750, n2_rpm=1450))
```

## Datasets Abiertos y Ecosistema Técnico (CC BY 4.0)

- **Zenodo (CERN, DOI Permanente):** [Matriz Abierta de Compatibilidad Química y Selección de Aleaciones (`10.5281/zenodo.24943363`)](https://zenodo.org/records/24943363) · Concept DOI: [`10.5281/zenodo.24943362`](https://doi.org/10.5281/zenodo.24943362)
- **Hugging Face Space (App Interactiva Gratuita):** [ysmpumps/calculadoras-bombas-industriales-es](https://huggingface.co/spaces/ysmpumps/calculadoras-bombas-industriales-es)
- **Hugging Face Dataset (CSV):** [ysmpumps/matriz-compatibilidad-quimica-bombas-es](https://huggingface.co/datasets/ysmpumps/matriz-compatibilidad-quimica-bombas-es)
- **Kaggle Dataset:** [Compatibilidad Química y Aleaciones Bombas (ES)](https://www.kaggle.com/datasets/leimingke/compatibilidad-qumica-y-aleaciones-bombas-es)

## Mantenimiento y Referencias Técnicas

Mantenido por el equipo de ingeniería de **[YSM Pumps (ysmbombas.com)](https://ysmbombas.com/)**. Consulte también nuestras guías abiertas sobre [cavitación en bombas centrífugas](https://ysmbombas.com/guia-tecnica/cavitacion-en-bombas-centrifugas-causas-soluciones/) y [sellos y cierres mecánicos](https://ysmbombas.com/guia-tecnica/sellos-y-cierres-mecanicos-tipos-fallas-reemplazo/).
