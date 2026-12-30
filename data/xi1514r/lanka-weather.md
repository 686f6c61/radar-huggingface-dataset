# xi1514r/lanka-weather

## Resumen

Lanka Weather es un modelo de clasificación tabular basado en árboles de gradiente impulsado (LightGBM) desarrollado por el usuario de Hugging Face xi1514r. Su tarea principal es predecir la probabilidad de lluvia al día siguiente (≥ 1.0 mm) en Sri Lanka, junto con un modelo complementario de lluvia intensa (≥ 50.0 mm) de carácter únicamente investigador. El modelo se entrenó sobre datos de reanálisis ERA5 de Open-Meteo que cubren desde el 1 de enero de 1980 hasta el 27 de noviembre de 2026.

Aunque no es un modelo de lenguaje ni una red neuronal profunda, su relevancia radica en su enfoque de validación riguroso: división temporal honesta por fechas, comparación frente a modelos numéricos de predicción meteorológica (ECMWF IFS, GFS, ICON, AIFS, GEM) y frente a líneas base estadísticas. El pronóstico publicado en su web combina la probabilidad de LightGBM con las salidas de cinco modelos profesionales mediante una corrección logística (`hybrid.json`), que supera a ECMWF en solitario frente a datos satelitales NASA GPM IMERG.

El modelo se distribuye bajo licencia MIT, con 43 descargas y sin likes en el momento de la consulta. No dispone de idiomas declarados ni de parámetros de lenguaje natural: su ámbito es exclusivamente la clasificación tabular meteorológica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LightGBM (árboles de gradiente impulsado) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (archivos de modelo LightGBM: `rain.txt`, `heavy.txt`, `amount_10.txt`, `amount_25.txt`) |

## Arquitectura y entrenamiento

El modelo emplea LightGBM, un algoritmo de boosting de gradiente sobre árboles de decisión, aplicado a características tabulares extraídas de reanálisis ERA5. El entrenamiento se realizó con una división temporal estricta: entrenamiento del 2 de enero de 1980 al 31 de diciembre de 2018, validación (solo para early stopping) del 1 de enero de 2019 al 31 de diciembre de 2021, y test del 1 de enero de 2022 al 27 de noviembre de 2026. La versión es `0.1.0+20261203`, entrenada el 3 de diciembre de 2026 a las 12:54:09 UTC.

Los datos provienen de Open-Meteo ERA5, con 25 puntos de entrenamiento correspondientes a las capitales de distrito (en Gampaha, el punto está a unos 14 km de la ciudad). El modelo se evalúa también en 166 localidades y 466 cuadrículas de unos 11 km como test en curso, con puntuación prevista para el 10 de abril de 2027. En 66 localidades sin punto de entrenamiento en su celda ERA5, la habilidad frente a climatología fue del 27,3% (30,3% en los puntos de distrito). No se emplearon técnicas de RLHF ni DPO, por tratarse de un modelo supervisado tabular.

## Capacidades

- Clasificación binaria de probabilidad de lluvia al día siguiente (≥ 1,0 mm) en Sri Lanka.
- Predicción de lluvia intensa (≥ 50,0 mm) con fines de investigación.
- Predicción de umbrales de cantidad de lluvia (≥ 10 mm y ≥ 25 mm) mediante modelos específicos (`amount_10.txt`, `amount_25.txt`).
- Estimación de probabilidad de umbrales de alerta de deslizamientos según NBRO (≥ 75, 100 y 150 mm), aunque ninguno ha superado aún su test.
- Integración en un sistema híbrido que combina la probabilidad del modelo con salidas de modelos numéricos (ECMWF IFS, GFS, ICON, AIFS, GEM) mediante corrección logística.
- Salida calibrada como probabilidad, apta para comparación con climatología y para umbralización yes/no.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Alertas agrícolas locales: el modelo estima la probabilidad de lluvia al día siguiente en cada distrito, lo que permite a cooperativas y agricultores decidir sobre riego o cosecha con una habilidad del 29,7% frente a climatología en ERA5.
- Planificación de eventos al aire libre: la probabilidad calibrada (Brier 0,127 en ERA5, AUC 0,897) sirve para decidir si se reprograma un evento en función del umbral de riesgo aceptado.
- Investigación meteorológica comparativa: el repositorio incluye métricas frente a ECMWF IFS, GFS, ICON, AIFS y GEM, lo que lo convierte en una línea base reproducible para estudiar modelos estadísticos frente a NWP en regiones tropicales.
- Integración en paneles web de pronóstico: la web lankaweatherlab.org publica el modelo híbrido para 166 localidades y 466 cuadrículas de unos 11 km, demostrando un caso real de despliegue con actualización diaria.
- Evaluación de riesgo de lluvias extremas: los modelos `amount_10` y `amount_25` alcanzan AUC de 0,90 y 0,91 frente a NASA IMERG, útiles para estudios de infraestructura y drenaje.
- Monitorización de deslizamientos (fase de investigación): los umbrales NBRO de 75, 100 y 150 mm se reevalúan mensualmente, por lo que el modelo puede emplearse en prototipos de vigilancia mientras se acumulan datos suficientes.
- Validación de reanálisis: al comparar contra satélite IMERG y pluviómetros, el modelo sirve para cuantificar cuánto sobreestima ERA5 la habilidad en zonas tropicales.

## Benchmarks y rendimiento

Frente a ERA5 (lluvia al día siguiente, solo LightGBM):

| Pronóstico | Brier ↓ | Habilidad vs climatología | AUC |
|---|---|---|---|
| Modelo | 0,127 | 29,7% | 0,897 |
| Climatología | 0,180 | 0,0% | 0,797 |
| Markov | 0,147 | 18,6% | 0,86 |
| Persistencia | 0,206 | -14,1% | 0,785 |

Frente a NWP de día siguiente (18-02-2025 → 27-11-2026, mismas filas):

| Pronóstico | Brier | Habilidad vs clim | CSI |
|---|---|---|---|
| Weather Lab (LightGBM) | 0,129 | 26,8% | 0,733 |
| Weather Lab, sí/no al 50% | 0,181 | -3,3% | 0,733 |
| ECMWF IFS 0,25° | 0,188 | -7,3% | 0,738 |
| NCEP GFS | 0,213 | -21,5% | 0,675 |
| DWD ICON | 0,235 | -34,0% | 0,624 |
| ECMWF AIFS (modelo IA) | 0,162 | 7,5% | 0,774 |
| Canada GEM | 0,272 | -55,1% | 0,603 |
| Markov | 0,146 | 16,7% | 0,702 |
| Climatología | 0,176 | 0,0% | 0,633 |
| Persistencia | 0,209 | -19,2% | 0,693 |

Frente a satélite NASA GPM IMERG (≥ 1 mm, 4.050 días-distrito, 19-06-2026 → 27-11-2026, recalibrado a la frecuencia de lluvia del satélite):

| Pronóstico | Mejor que las probabilidades del calendario (rango 95%) |
|---|---|
| Pronóstico publicado (híbrido) | 42% (36 a 47) |
| ECMWF solo, calibrado | 31% (24 a 37) |
| Solo LightGBM | 20% (12 a 26) |
| Cadena de Markov (lluvia hoy × estación) | 11% (5 a 16) |

Umbrales de cantidad de lluvia:

| Umbral | Habilidad vs climatología (rango 95%) | AUC IMERG | En web |
|---|---|---|---|
| ≥ 10 mm | 0,51 (0,45 a 0,56) | 0,90 | sí |
| ≥ 25 mm | 0,26 (0,16 a 0,36) | 0,91 | sí |

## Requisitos de hardware

- VRAM estimada: no aplica; LightGBM sobre datos tabulares no requiere GPU para inferencia.
- GPU recomendadas: no disponible; el modelo puede ejecutarse íntegramente en CPU.
- Cabe en cualquier equipo consumer: sí, sin requisitos específicos de GPU.
- Opciones de despliegue: biblioteca LightGBM (Python, C++, R), con archivos de texto (`rain.txt`, `heavy.txt`) y metadatos en `metadata.json`; también es posible exportar a ONNX o integrarlo en servicios web ligeros.
- Latencia y throughput estimados: no disponible en la información proporcionada; por la naturaleza de LightGBM, la inferencia por muestra es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / alcance | Habilidad vs climatología (ERA5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lanka Weather (LightGBM) | Árboles de gradiente | 25 puntos de distrito; 166 localidades y 466 cuadrículas en web | 29,7% (Brier 0,127) | MIT | Hugging Face |
| ECMWF IFS 0,25° | NWP numérico | Global 0,25° | -7,3% (Brier 0,188) | Propietaria / acceso restringido | Servicio ECMWF |
| NCEP GFS | NWP numérico | Global | -21,5% (Brier 0,213) | Abierta (datos públicos NOAA) | NOAA |
| DWD ICON | NWP numérico | Global / regional | -34,0% (Brier 0,235) | Abierta (datos públicos DWD) | DWD |
| ECMWF AIFS | Modelo IA | Global 0,25° | 7,5% (Brier 0,162) | Propietaria / acceso restringido | ECMWF |
| Canada GEM | NWP numérico | Global | -55,1% (Brier 0,272) | Abierta (datos públicos ECCC) | ECCC |

Nota: las métricas de los NWP provienen de la evaluación del propio autor sobre las mismas filas y periodo (18-02-2025 → 27-11-2026); no son cifras oficiales de cada organismo.

## Limitaciones y advertencias

- La verdad de entrenamiento es el reanálisis ERA5 (rejilla de unos 25 km), que suaviza chubascos y subestima extremos; la habilidad frente a satélite y pluviómetros es menor que frente a ERA5.
- El modelo por sí solo queda por detrás de ECMWF frente a satélite (20% vs 31% de mejora sobre las probabilidades del calendario); solo la combinación híbrida supera a ECMWF.
- El modelo de lluvia intensa (≥ 50 mm) es exclusivamente de investigación y no debe usarse para alertas operativas.
- Los umbrales de alerta de deslizamientos NBRO (≥ 75, 100 y 150 mm) no han superado sus tests fijados de antemano por escasez de días; la web muestra en su lugar las cantidades de los modelos profesionales.
- No es un pronóstico oficial: para avisos deben consultarse el Departamento de Meteorología de Sri Lanka y el Centro de Gestión de Desastres.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de sobreconfianza en probabilidades calibradas sobre una distribución distinta a la de entrenamiento.
- Sesgos conocidos: cobertura limitada a 25 puntos de entrenamiento en Sri Lanka; el rendimiento en localidades sin punto de entrenamiento en su celda ERA5 es inferior (27,3% vs 30,3%).
- Restricciones de licencia: MIT permite uso comercial, pero el autor declara el modelo de lluvia intensa como solo de investigación.
- Caveat para producción: si falta un modelo NWP (AIFS, GEM) en un distrito, se recurre a la versión de 3 modelos (`rain3`/`heavy3`); sin ECMWF, se usa solo la probabilidad de LightGBM.

## Enlaces

- Hugging Face: https://huggingface.co/xi1514r/lanka-weather
- Web del proyecto: https://www.lankaweatherlab.org
- Código y registro nocturno: https://github.com/X-355/lanka-weather
