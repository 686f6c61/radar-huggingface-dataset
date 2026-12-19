# walbcglgh/TDN-SourceInv-TW

## Resumen

TDN-SourceInv-TW es un modelo de inversión de fuente sísmica a partir únicamente de valores de aceleración pico del suelo (PGA, por sus siglas en inglés) registrados en una red de estaciones. Lo publica el usuario walbcglgh en Hugging Face, con licencia Apache 2.0, y está orientado a sismos en Taiwán. A diferencia de un modelo de movimiento del suelo clásico (fuente → PGA), este artefacto hace el camino inverso: recibe un campo de PGA y devuelve epicentro, magnitud y una distribución de probabilidad sobre seis rangos de profundidad focal.

Técnicamente es un conjunto (ensemble) de 14 codificadores Transformer pequeños, de unos 0,5 millones de parámetros cada uno (~29 MB en total), con calibración post-hoc. Se distribuye como un único fichero PyTorch (`TDN-SourceInv-TW-14ens.pt`) que se ejecuta en CPU en pocos segundos por evento. No requiere formas de onda, tiempos de llegada ni distancias estación-fuente: toda la geometría y las características de decaimiento se derivan dentro de la red a partir del propio conjunto de estaciones.

Su relevancia radica en que ofrece una alternativa ligera y de bajo coste computacional para la caracterización rápida de terremotos a partir de estaciones acelerográficas, con incertidumbres calibradas por salida, algo poco habitual en modelos de regresión tabular de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm con token CLS (d_model 128, 3 capas, 4 cabezas, FFN 2x, GELU, dropout 0.1), tres cabezas de salida |
| Parametros totales | ~0,5 M por miembro; ensemble de 14 miembros (~7 M en total, ~29 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada en forma de conjunto de hasta 256 tokens de estación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), fichero único `TDN-SourceInv-TW-14ens.pt` |

## Arquitectura y entrenamiento

La arquitectura es un Transformer encoder pequeño que procesa un conjunto no ordenado de tokens de estación. Cada token combina coordenadas proyectadas en un plano tangente local centrado en 23,7°N / 121,0°E, tres vistas normalizadas de `log10(PGA)` y un embedding aprendido de 8 dimensiones por código de estación (947 estaciones más un slot neutro para códigos desconocidos). El modelo aplica un límite de 256 estaciones por evento: si hay más, se submuestrean de forma determinista las 128 más fuertes más 128 aleatorias del resto.

Las tres cabezas son: epicentro (centroide de estaciones ponderado por atención más un desplazamiento aprendido desde el CLS, con una segunda etapa de refinamiento en la versión v7, entrenada con NLL gaussiana radial 2D); magnitud (CLS, epicentro predicho y 28 características de cobertura y decaimiento, incluidas intersecciones de mínimos cuadrados ponderados de log PGA frente a log distancia, entrenada con NLL gaussiana); y rangos de profundidad (softmax de 6 clases sobre 0-10, 10-20, 20-30, 30-50, 50-80 y 80+ km, con pérdida de entropía cruzada con label smoothing 0,05 más 0,3 de BCE acumulativa ordinal más 0,3 de smooth-L1 sobre `log10(depth)`). La rama de profundidad está desconectada (detached) de las cabezas de epicentro y magnitud para evitar que su ruido las desvíe.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del conjunto de datos más allá de que los eventos de evaluación abarcan 2012-2026 con magnitudes M 3,4-6,7. Tampoco se indica si hubo RLHF o DPO (no aplica en un modelo de regresión). La innovación destacable es la calibración post-hoc de las incertidumbres y la derivación interna de características geométricas y de decaimiento para evitar fuga de etiquetas.

## Capacidades

- Estimación del epicentro `(lat, lon)` con incertidumbre 1-sigma en kilómetros.
- Estimación de la magnitud `M` con incertidumbre 1-sigma.
- Distribución de probabilidad sobre seis rangos de profundidad focal (0-10, 10-20, 20-30, 30-50, 50-80 y 80+ km), con rango más probable, confianza, top-2 y profundidad esperada.
- Regresión tabular sobre conjuntos de estaciones, sin orden ni número fijo de entradas (hasta 256).
- Inferencia en CPU en pocos segundos por evento.
- Soporte de ejecución por línea de comandos desde un CSV de estaciones (`event, staCode, sta_lat, sta_lon, pga`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio) al no ser un modelo de lenguaje generativo.

## Casos de uso

- Caracterización rápida de terremotos en Taiwán: a partir de los PGA de una red acelerográfica, el modelo devuelve epicentro, magnitud y rango de profundidad en segundos, lo que permite una primera estimación operativa antes de disponer de soluciones de inversión completas con formas de onda.
- Sistemas de alerta temprana con estaciones de bajo coste: al no necesitar formas de onda ni tiempos de llegada, puede integrarse en cadenas que solo dispongan de valores de PGA transmitidos por estaciones locales.
- Control de calidad y validación cruzada de catálogos sísmicos: comparar la estimación del modelo con la solución publicada de un catálogo permite detectar eventos mal localizados o magnitudes inconsistentes.
- Investigación sobre modelos de movimiento del suelo: al ser la inversa de un GMPE, sirve para estudiar la consistencia entre campos de PGA observados y parámetros de fuente inferidos.
- Docencia y prototipado en sismología computacional: el tamaño reducido (~29 MB) y la ejecución en CPU facilitan su uso en entornos sin GPU para experimentar con inversión de fuente.
- Análisis retrospectivo de series históricas: procesar catálogos de eventos 2012-2026 en lote desde CSV para obtener distribuciones de profundidad y comparar con soluciones de referencia.
- Evaluación de incertidumbre en aplicaciones de riesgo sísmico: las salidas incluyen sigmas calibrados y distribuciones de profundidad, útiles para propagar incertidumbre en estudios de peligrosidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 294 eventos retenidos (2012-2026, M 3,4-6,7):

| Metrica | Valor |
|---|---|
| Error mediano de epicentro | 6,6 km |
| MAE de magnitud | 0,145 |
| Acierto top-1 en rango de profundidad | 59 % |
| Acierto top-2 en rango de profundidad | 87 % |
| Cobertura de intervalos creíbles de profundidad al 80 % | 92 % |
| MAE de magnitud si se alimentan todas las estaciones (sin límite de 256) | 0,204 |
| Error de epicentro si se alimentan todas las estaciones | 7,0 km |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa ~29 MB en disco y el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con PyTorch sería suficiente por el tamaño reducido, pero no hay datos publicados.
- Cabe en cualquier GPU de consumo e incluso en CPU; la model card indica ejecución en CPU en pocos segundos por evento.
- Opciones de despliegue: PyTorch directamente (`source_inversion.py` con `SourceEnsemble.predict_event(...)` o desde CSV con `--stations`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: pocos segundos por evento en CPU (sin cifra exacta publicada).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de inversión de fuente sísmica a partir de PGA ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado y orientado a sismos de Taiwán; su aplicación fuera de esa región o red de estaciones no está validada.
- Depende del límite de 256 estaciones: si se alimentan todas las estaciones de un evento grande, el rendimiento degrada (MAE de magnitud 0,204 y error de epicentro 7,0 km frente a 0,145 y 6,6 km).
- El acierto top-1 en rango de profundidad es del 59 %, por lo que la clasificación de profundidad es la salida menos fiable; conviene usar la distribución completa o el top-2.
- No se han publicado análisis de sesgos ni de robustez ante estaciones desconocidas o datos anómalos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de estimaciones erróneas cuando la cobertura de estaciones es pobre o el campo de PGA es atípico.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o la información está incompleta; conviene verificar la disponibilidad real de los ficheros antes de usarlo en producción.
- No se dispone de información sobre cuantización ni sobre formatos alternativos a PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/walbcglgh/TDN-SourceInv-TW
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
