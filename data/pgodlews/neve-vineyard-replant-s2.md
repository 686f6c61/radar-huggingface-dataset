# pgodlews/neve-vineyard-replant-s2

## Resumen

Névé Vineyard Replanting vs Drought Detector es un modelo de clasificación tabular muy compacto (3.279 parámetros, 12,8 KB por miembro del ensamblado) desarrollado por el usuario pgodlews, diseñado para distinguir entre el replantado de una parcela de viñedo y una situación de sequía severa a partir de imágenes de los satélites Sentinel-2. El problema que resuelve es concreto: una parcela recién replantada aparece marrón y seca desde el espacio, de forma casi indistinguible de una viñedo maduro afectado por sequía, y además la variabilidad interanual de la vegetación (NDVI) provoca cientos de falsas alarmas en detectores ingenuos basados en caídas de verdor.

La innovación principal no reside en la red neuronal en sí, sino en la ingeniería de características: el modelo compara el cambio interanual de verdor de cada parcela con el de sus 8 viñedos vecinos más cercanos, que han experimentado exactamente las mismas condiciones meteorológicas. Sobre un conjunto de test de 4.642 parcelas-año en comunas no vistas (2021-2022), el modelo logra una reducción del error de probabilidad (Brier) del 37,5 % frente a la línea base lineal centrada por región, detectando 31 de 41 replantados reales con solo 1 falsa alarma (97 % de precisión sobre etiquetas verificables). Es relevante porque demuestra que modelos de parámetros mínimos con buenas características locales pueden superar a enfoques más complejos en teledetección agrícola.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular compacta (ensamblado, 3.279 parámetros por miembro) |
| Parámetros totales | 3.279 por miembro (12,8 KB por miembro) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, 13 características de entrada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | CC-BY-4.0 (el código independiente de ejemplo se indica como MIT) |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red neuronal tabular de 3.279 parámetros que opera sobre 13 características derivadas de imágenes Sentinel-2 y metadatos de parcela: NDVI previo, NDVI actual, diferencia bruta, diferencia relativa regional, diferencia relativa local, valores relativos locales actual y previo, z-score local de la diferencia, desviación estándar de diferencias entre vecinos, edad en años, logaritmo del área, porcentaje de pendiente y log1p del número de píxeles. El modelo se distribuye como ensamblado (`ReplantS2Ensemble`) y se carga mediante `from_pretrained` de Hugging Face Hub.

El entrenamiento se realizó sobre todas las comunas de 2018-2020 (7.055 parcelas-año), manteniendo estrictamente 2021-2022 como años futuros para evaluación. No se dispone de información sobre el algoritmo de optimización, número de épocas, función de pérdida ni si hubo aumentos de datos. La principal contribución técnica es la ingeniería de características de vecindad: comparar cada parcela con sus 8 vecinos más cercanos permite separar el efecto meteorológico común (sequía) del cambio localizado (replantado). El autor reconoce explícitamente que una regresión logística simple sobre las mismas 13 características de vecindad captura la mayor parte de la mejora, y que la red aporta ganancias incrementales en Brier (0,00273 a 0,00239), falsas alarmas (3 a 1) y PR-AUC en fechas alternativas (0,671 a 0,722).

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de que una parcela de viñedo haya sido replantada frente a una situación de sequía.
- Detección de cambios interanuales en series de NDVI derivadas de Sentinel-2.
- Comparación contextual con vecindad espacial (8 vecinos más cercanos) para corregir el efecto meteorológico común.
- Manejo de metadatos de parcela: edad, área, pendiente y número de píxeles interiores.
- Evaluación con buffer espacial de 1.000 m para evitar fuga de información entre comunas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización de replantados a escala regional: el modelo permite a organismos reguladores o bodegas identificar parcelas replantadas sin declarar comparando su caída de NDVI con la de sus vecinos, usando imágenes Sentinel-2 gratuitas y un modelo de 12,8 KB desplegable en cualquier máquina.
- Verificación de declaraciones de cosecha: las denominaciones de origen pueden cruzar las declaraciones de los viticultores con las detecciones del modelo para detectar discrepancias entre superficie declarada y superficie realmente replantada.
- Seguimiento de sequías frente a cambios de cultivo: al separar ambos fenómenos, los gestores agrícolas pueden distinguir pérdidas por sequía (que justifican ayudas) de decisiones voluntarias de replantado.
- Planificación de inspecciones de campo: con 97 % de precisión sobre etiquetas verificables, el modelo sirve para priorizar qué parcelas inspeccionar presencialmente, reduciendo el coste de verificación.
- Investigación en teledetección agrícola: como línea base reproducible para estudiar la variabilidad interanual del NDVI y el efecto de la vecindad espacial en la detección de cambios.
- Integración en pipelines de análisis satelital: el modelo se carga con `huggingface_hub` y `PyTorch`, por lo que puede incrustarse en flujos que descarguen imágenes Sentinel-2, calculen NDVI y apliquen la clasificación de forma automatizada por campaña.

## Benchmarks y rendimiento

Resultados verificados fuera de muestra (entrenamiento 2018-2020, test 2021-2022 en comunas no vistas):

| Conjunto de test (n / eventos) | Buffer | Modelo | Brier | PR-AUC | ROC-AUC | Encontrados @p≥0,5 (falsos) | Encontrados @p≥0,1 (falsos) |
|---|---|---|---:|---:|---:|---:|---:|
| Fechas primarias (4.642 / 41) | 0 m | F133_Raw_NDVI (línea base fallida) | 0,02256 | 0,376 | 0,750 | 19 (113) | 21 (538) |
| | 0 m | F133_RegCentred_LogReg | 0,00382 | 0,722 | 0,901 | 24 (4) | 31 (30) |
| | 0 m | LocalNeighbour_LogReg | 0,00273 | 0,795 | 0,894 | 30 (3) | 32 (27) |
| | 0 m | GBDT_LocalNeighbour | 0,00332 | 0,768 | 0,915 | 29 (7) | 32 (24) |
| | 0 m | M4B_ReplantS2Net | 0,00239 | 0,799 | 0,892 | 31 (1) | 32 (9) |
| | 1.000 m | LocalNeighbour_LogReg | 0,00276 | 0,786 | 0,893 | 30 (2) | 32 (22) |
| | 1.000 m | M4B_ReplantS2Net | 0,00245 | 0,813 | 0,898 | 29 (0) | 32 (10) |
| Fechas alternativas (4.544 / 40) | 0 m | F133_RegCentred_LogReg | 0,00521 | 0,576 | 0,886 | 15 (3) | 24 (17) |
| | 0 m | LocalNeighbour_LogReg | 0,00445 | 0,671 | 0,897 | 18 (2) | 26 (11) |
| | 0 m | M4B_ReplantS2Net | 0,00436 | 0,722 | 0,891 | 17 (2) | 25 (6) |
| | 1.000 m | LocalNeighbour_LogReg | 0,00441 | 0,672 | 0,896 | 19 (1) | 25 (11) |
| | 1.000 m | M4B_ReplantS2Net | 0,00441 | 0,710 | 0,904 | 17 (1) | 24 (5) |

## Requisitos de hardware

- VRAM estimada: despreciable (12,8 KB por miembro del ensamblado); el modelo cabe en CPU sin problema.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta la inferencia en microsegundos.
- Cabe en cualquier GPU de consumo (y en Raspberry Pi o incluso microcontroladores con suficiente memoria para el entorno Python).
- Opciones de despliegue: PyTorch con `huggingface_hub` y `safetensors`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular de este tamaño).
- Latencia y throughput: no disponibles de forma explícita, pero por el tamaño (3.279 parámetros) la inferencia es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Brier, 0 m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4B_ReplantS2Net (este modelo) | 3.279 por miembro | No aplica (tabular) | 0,00239 | CC-BY-4.0 | Hugging Face |
| LocalNeighbour_LogReg (línea base incluida en el estudio) | No disponible | No aplica (tabular) | 0,00273 | No disponible | Código del estudio |
| F133_RegCentred_LogReg (línea base) | No disponible | No aplica (tabular) | 0,00382 | No disponible | Código del estudio |
| GBDT_LocalNeighbour (línea base) | No disponible | No aplica (tabular) | 0,00332 | No disponible | Código del estudio |

No se han identificado en la información disponible modelos comparables de terceros para esta tarea específica (detección de replantado de viñedos con Sentinel-2).

## Limitaciones y advertencias

- Las parcelas con claves de registro ambiguas (divididas, fusionadas o con identificadores ausentes) se excluyen de la precisión reportada: de 106 parcelas-año adicionales en test con registro ambiguo, el modelo marca 12 a p≥0,5, con una mezcla desconocida de replantados no registrados y falsas alarmas no verificables sin inspección de campo.
- Las características de vecindad aportan la mayor parte de la mejora: una regresión logística simple sobre las mismas 13 características ya captura casi todo el beneficio, y la red neuronal solo añade ganancias incrementales.
- El modelo realiza reconocimiento retrospectivo tras la plantación y requiere imágenes Sentinel-2 claras del verano anterior y del actual, con al menos 3 píxeles interiores de 10 m situados a 7,1 m o más del borde de la parcela; las parcelas muy estrechas o pequeñas quedan fuera de cobertura (17 de 58 eventos en F133 carecían de suficientes píxeles interiores claros).
- Las fechas de adquisición alternativas reducen el recall: las detecciones a p≥0,5 caen de 31 a 17 cuando las fechas sin nubes cambian.
- No puede probar la causa sin verificación de campo.
- El modelo no tiene capacidades lingüísticas ni de razonamiento general; su uso fuera de la clasificación tabular de parcelas de viñedo con Sentinel-2 no está respaldado.
- La licencia CC-BY-4.0 permite uso comercial con atribución; el código independiente de ejemplo se indica como MIT, pero conviene verificar los términos exactos del repositorio antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-vineyard-replant-s2
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la búsqueda web proporcionada.
