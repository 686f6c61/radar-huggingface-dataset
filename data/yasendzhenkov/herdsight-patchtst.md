# YasenDzhenkov/herdsight-patchtst

## Resumen

HerdSight-patchtst es un modelo de clasificación de series temporales desarrollado por YasenDzhenkov como proyecto de estudiante (Tech with Impact). Se trata de un fine-tune de `ibm-granite/granite-timeseries-patchtst` que clasifica cada día-vaca a partir de los últimos 14 días de datos de sensores en seis categorías: `normal`, `brd` (enfermedad respiratoria), `lame` (cojera), `estrus` (celo), `calving_24h` (parto en 24 horas) y `stray` (fuera de la geocerca). El modelo resuelve un problema de monitorización ganadera: convertir señales heterogéneas de collar y dron en alertas accionables para que una persona revise al animal.

La arquitectura es PatchTST con 3 capas transformer y `d_model` de 128, con aproximadamente 0,6 millones de parámetros. La ventana de entrada es de 14 días por 16 canales (8 del animal y 8 del rebaño como contexto). El proyecto es relevante como ejemplo de transferencia parcial desde un modelo preentrenado para forecasting hacia una tarea de clasificación, y por su énfasis explícito en la trazabilidad del pipeline y en distinguir el estrés térmico del rebaño de la enfermedad individual.

Es importante subrayar que el modelo se entrenó y evaluó exclusivamente con datos sintéticos. El propio autor advierte que no es un diagnóstico veterinario y que los resultados demuestran que el pipeline funciona de extremo a extremo, no cómo rendiría en una explotación real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTST (3 capas transformer, d_model 128, token CLS) |
| Parametros totales | ~0,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 14 días x 16 canales (patch length 2, stride 1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-timeseries-patchtst`, preentrenado para forecasting sobre ETTh1 con ventanas de 512 valores horarios y patch 12. El fine-tune conserva las 3 capas del encoder transformer y el token CLS, pero reinicializa el patch embedding y la tabla posicional (adaptados a series de 14 valores diarios con patch 2 y stride 1) y añade una nueva cabeza de clasificación de 6 clases. Se trata, por tanto, de una transferencia parcial: el autor advierte explícitamente de no sobreestimar la contribución del preentrenamiento.

Los datos de entrenamiento son sintéticos, generados con `simulate.py`: 10.000 vacas x 1.000 días (10 millones de días-vaca) en 20 granjas con climas y baselines distintos, estacionalidad, clima AR(1), olas de calor (THI), ruido de sensores, un 3 % de días-vaca con huecos del collar y huecos separados del dron. Los eventos (BRD, cojera, celo, parto, extravío) tienen inicios, rampas y duraciones modeladas; los tamaños de efecto siguen estudios de sensores lácteos cuando se citan y se marcan como ASSUMPTION en el resto, con variación por granja y por evento (x0,6–1,4). Se muestrearon 217.674 ventanas balanceadas por clase para entrenamiento; validación con el 15 % de vacas de las mismas granjas y test con 4 granjas nunca vistas. Entrenamiento: 3 épocas, batch 512, AdamW (lr 5e-4, one-cycle), entropía cruzada, en GPU Apple M-series (MPS), unos 7 minutos por época. Las probabilidades se recorrigen por frecuencia real de clase (prior correction) antes de emitir alertas.

## Capacidades

- Clasificación multiclase de días-vaca en 6 categorías: normal, brd, lame, estrus, calving_24h y stray.
- Procesamiento de ventanas multivariantes de 14 días x 16 canales con normalización por mediana individual y por rebaño.
- Uso de canales de contexto del rebaño para desambiguar estados colectivos (estrés térmico) de eventos individuales.
- Manejo de datos faltantes en sensores (huecos del collar y del dron) gracias al diseño del pipeline de simulación y normalización.
- Salida de probabilidades por clase con corrección de prior para que la tasa de alertas sea realista.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador numérico de series temporales.

## Casos de uso

- Monitorización de salud respiratoria (BRD): el modelo puntúa cada día-vaca y genera alertas con precisión alta (0,958 en test sintético) para que el ganadero revise animales con posible rampa subclínica de 2-4 días.
- Detección de celo: identifica ciclos de 21 días tras el parto, incluido el 20 % de celos silenciosos simulados, con recall de 0,814, útil para planificar inseminaciones.
- Predicción de parto inminente: la clase `calving_24h` (etiqueta en el día previo) permite preparar asistencia al parto con antelación, con F1 de 0,899 en el conjunto de test sintético.
- Detección de extravíos: la clase `stray` identifica animales fuera de la geocerca con precisión 1,0 y recall 0,93 en el test sintético, adecuada para alertas de localización.
- Detección de cojera: pese al recall bajo (0,206), la precisión de 0,93 permite usar el modelo como filtro de alta confianza para revisiones dirigidas, combinado con inspección visual.
- Contextualización de estrés térmico: al incorporar canales del rebaño, el modelo reduce falsas alertas en días de THI ≥ 72 (0,07 falsas alertas por 100 vacas y día frente a 0,05 en días normales), lo que permite distinguir un problema colectivo de uno individual.
- Prototipado y validación de pipelines: sirve como referencia reproducible (entrenamiento en portátil Apple Silicon en ~20 minutos) para equipos que quieran montar su propio clasificador de series temporales ganaderas antes de invertir en datos reales.

## Benchmarks y rendimiento

Resultados en granjas no vistas en entrenamiento (granjas 5, 9, 11 y 14), 1.975 vacas, días 750-999, 493.750 días-vaca, datos sintéticos. Precisión / recall / F1 por clase, comparando el fine-tune de PatchTST con un baseline de gradient boosting (HistGradientBoostingClassifier, 300 árboles):

| Clase | Soporte | PatchTST P / R / F1 | GBM P / R / F1 |
|---|---|---|---|
| normal | 475.558 | 0,978 / 0,999 / 0,988 | 0,978 / 0,96 / 0,969 |
| brd | 1.095 | 0,958 / 0,58 / 0,722 | 0,202 / 0,534 / 0,293 |
| lame | 12.247 | 0,93 / 0,206 / 0,338 | 0,196 / 0,222 / 0,208 |
| estrus | 2.985 | 0,917 / 0,814 / 0,863 | 0,432 / 0,819 / 0,566 |
| calving_24h | 1.339 | 0,994 / 0,82 / 0,899 | 0,3 / 0,823 / 0,439 |
| stray | 526 | 1,0 / 0,93 / 0,964 | 0,548 / 0,947 / 0,694 |

Macro-F1 sobre las 5 clases de evento: PatchTST 0,757 frente a 0,44 del gradient boosting.

Vista de cualquier alerta (alerta = cualquier clase distinta de normal):

| Método | Precisión | Recall | Falsas alertas / 100 vacas / día | En días de estrés térmico | Otros días |
|---|---|---|---|---|---|
| PatchTST fine-tune | 0,964 | 0,404 | 0,05 | 0,07 | 0,05 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el tamaño de ~0,6 M de parámetros; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (MPS) y cualquier GPU consumer (RTX 3060 en adelante sobra).
- Cabe en consumer GPU: sí, en cualquier modelo actual e incluso en hardware embebido.
- Opciones de despliegue: `transformers` de forma nativa (sin paquetes adicionales), según indica el autor; despliegue en CPU con PyTorch; integración en pipelines de inferencia batch.
- Latencia y throughput estimados: no disponibles de forma explícita; el autor reporta ~7 minutos por época de entrenamiento en Apple M-series con 217.674 ventanas, lo que sugiere inferencia muy rápida por ventana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HerdSight-patchtst | ~0,6 M | 14 días x 16 canales | Clasificación de 6 clases | Apache-2.0 | Hugging Face |
| granite-timeseries-patchtst (base) | ~0,6 M | 512 valores horarios, patch 12 | Forecasting | Apache-2.0 | Hugging Face |
| TinyTimeMixer | no disponible | mínimo 52 pasos | Forecasting | no disponible | Hugging Face (granite-tsfm) |
| Chronos-Bolt | no disponible | univariante | Forecasting | no disponible | Hugging Face |

El autor justifica la elección de PatchTST frente a TinyTimeMixer (que exige al menos 52 pasos y el paquete `granite-tsfm`) y frente a Chronos-Bolt (que requiere su propio paquete y es un forecaster univariante). No se dispone de comparativas de rendimiento con otros clasificadores de series temporales ganaderas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sintéticos: los resultados no indican cómo rendirá en una explotación real.
- No es un diagnóstico veterinario: es un prototipo que genera alertas para revisión humana.
- Recall bajo en cojera (0,206) y moderado en BRD (0,58): puede dejar pasar casos reales, por lo que no debe usarse como único mecanismo de detección.
- Transferencia parcial desde el modelo base: el patch embedding, la tabla posicional y la cabeza de clasificación se reinicializaron, por lo que la contribución del preentrenamiento es limitada.
- Dependencia de la calidad de los sensores: el dron pierde entre un 10 % y un 30 % de las rondas por vaca y no hay lecturas en días de tormenta o nieve intensa (~4 % de días-vaca sin datos en total).
- Los tamaños de efecto de los eventos simulados son en parte suposiciones (marcadas como ASSUMPTION), lo que puede introducir un sesgo de diseño en las etiquetas.
- El modelo no procesa texto ni lenguaje natural; no soporta instrucciones, tool calling ni agentes.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no debe presentarse como herramienta clínica o veterinaria validada.
- Proyecto de estudiante con 0 descargas y 0 likes en el momento de la consulta: sin comunidad ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YasenDzhenkov/herdsight-patchtst
- Modelo base: https://huggingface.co/ibm-granite/granite-timeseries-patchtst
