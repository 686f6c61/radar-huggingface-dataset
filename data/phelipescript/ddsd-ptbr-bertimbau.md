# phelipescript/ddsd-ptbr-bertimbau

## Resumen

El modelo `phelipescript/ddsd-ptbr-bertimbau` es un clasificador de texto en portugués brasileño diseñado para la tarea de detección de habla dirigida al dispositivo (device-directed speech detection, DDSD). Dado el transcript de una locución, predice si esta se dirigió al ordenador (DD) o no (NDD), lo que permite construir asistentes de voz sin palabra de activación. El modelo es un ajuste fino de BERTimbau (`neuralmind/bert-base-portuguese-cased`) sobre un corpus sintético con corrección del sesgo de longitud.

Lo desarrolla phelipescript como parte de un trabajo de fin de grado en Ciencias de la Computación (SENAC Santo Amaro, 2026). Con 108,9 millones de parámetros, una ventana de 128 tokens y una licencia MIT, es un modelo pequeño y desplegable en hardware modesto. Su relevancia radica en que aborda un problema práctico de los asistentes de voz (la activación por palabra clave) mediante una aproximación puramente textual sobre transcripciones, con métricas de falsas activaciones medidas sobre conversaciones reales.

El modelo se integra en un sistema en tiempo real (micrófono, detector de voz, Whisper large-v3-turbo, clasificador y decisión) y constituye el clasificador por defecto de ese pipeline. La decisión no se toma por argmax sino por un umbral calibrado en validación (`decision_threshold` = 0,685), un detalle crítico para su uso correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), clasificación de secuencias |
| Parametros totales | 108.924.674 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (máximo de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués brasileño (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT base (transformer encoder bidireccional) con una cabeza de clasificación binaria, inicializado desde `neuralmind/bert-base-portuguese-cased`. El ajuste fino se realizó sobre la configuración `com_correcao` del corpus sintético `phelipescript/ddsd-ptbr-corpus`, que corrige el sesgo de longitud de las frases: 93.150 frases de entrenamiento (mitad DD, mitad NDD) y 11.672 de validación (mitad DD, mitad NDD). Los hiperparámetros fueron tasa de aprendizaje 2e-5, lote de 32, hasta 4 épocas, hasta 128 tokens, calentamiento del 10%, dropout 0,1, weight decay 0,01, scheduler lineal y precisión mixta bf16.

El checkpoint seleccionado corresponde al paso 8.733 (época 3 de 4), el de mayor F1 macro en validación, con parada temprana y paciencia 2. Se eligió la semilla 44 de entre las semillas 42, 43 y 44 por su mayor F1 macro en validación. El umbral de decisión de 0,685 se obtuvo maximizando el F1 macro en validación sobre una rejilla de 0,005 a 0,995 con paso 0,005. El entrenamiento se ejecutó en un Apple M5 con GPU vía MPS y 16 GB de memoria unificada, con una duración de 55 minutos. La innovación destacable no está en la arquitectura sino en el tratamiento del sesgo de longitud del corpus sintético y en la calibración explícita del umbral de decisión.

## Capacidades

- Clasificación binaria de texto: distingue entre habla dirigida al ordenador (DD) y habla no dirigida (NDD).
- Detección de peticiones al asistente sin palabra de activación, a partir del transcript.
- Funcionamiento sobre transcripciones de ASR (integrado con Whisper large-v3-turbo en el sistema del autor).
- Normalización de entrada específica: sin acentos, minúsculas y puntuación y símbolos reemplazados por espacios.
- Decisión mediante umbral calibrado (`decision_threshold` = 0,685) en lugar de argmax.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al portugués brasileño.

## Casos de uso

- Asistentes de voz sin palabra de activación: el clasificador recibe el transcript de cada locución y decide si se dirigió al sistema, eliminando la necesidad de una wake word. Es adecuado por su baja tasa de falsas activaciones (6,3% sobre conversaciones reales) y su latencia reducida al ser un BERT base.
- Filtrado previo en pipelines de ASR: colocado tras el reconocedor de voz, descarta las locuciones que no van dirigidas al sistema antes de invocar el modelo de lenguaje o el motor de acciones, reduciendo coste computacional.
- Domótica y control por voz en portugués: permite activar comandos como abrir el navegador o poner un recordatorio sin frase de activación, usando el umbral calibrado para equilibrar sensibilidad y falsos positivos.
- Investigación en detección de habla dirigida al dispositivo: sirve como línea base reproducible (licencia MIT, corpus y métricas publicadas) para comparar aproximaciones textuales frente a aproximaciones acústicas.
- Atención al cliente telefónica automatizada: clasificar si el usuario se dirige al sistema o habla con otra persona en la misma sala, evitando activaciones espurias durante conversaciones multi-participante.
- Evaluación de transcripciones en corpus orales: el modelo puede usarse para etiquetar automáticamente fragmentos de corpus (CORAA, NURC-SP, TAGARELA) y estudiar la proporción de habla dirigida al dispositivo en grabaciones reales.
- Prototipado en hardware de consumo: al ser un BERT base de 108,9 M de parámetros, cabe en GPU de consumo y permite iterar rápidamente en sistemas embebidos o estaciones de trabajo modestas.

## Benchmarks y rendimiento

Test interno sobre 11.616 frases sintéticas del conjunto de test `com_correcao` (mitad DD, mitad NDD), evaluadas una única vez con el umbral congelado:

| Metrica | Este modelo (semilla 44) | Media de 3 semillas ± desviacion |
|---|---|---|
| Exactitud | 98,32% | 98,22% ± 0,10 p.p. |
| F1 macro | 0,9832 | 0,9822 ± 0,0010 |
| ROC-AUC | 0,9979 | 0,9977 ± 0,0002 |
| EER | 1,72% | 1,78% ± 0,06 p.p. |

Falsas activaciones sobre transcripciones de conversaciones reales (todas NDD, por lo que toda activación es falsa):

| Corpus | Frases | Este modelo | BERTimbau sin correccion |
|---|---|---|---|
| CORAA | 1.000 | 4,7% | 34,9% |
| NURC-SP | 1.000 | 6,6% | 20,5% |
| TAGARELA | 912 | 7,8% | 26,1% |
| Total | 2.912 | 6,3% | 27,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (108,9 M de parámetros), inferior a 0,2 GB en fp16 o bf16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (librería nativa), Text Embeddings Inference (etiqueta `text-embeddings-inference`), exportación a ONNX para inferencia en CPU y despliegue en servicios serverless.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor reporta 55 minutos de entrenamiento en un Apple M5, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phelipescript/ddsd-ptbr-bertimbau | 108,9 M | 128 tokens | DDSD binaria en pt-BR | MIT | Hugging Face |
| neuralmind/bert-base-portuguese-cased | 108,9 M | 512 tokens | Modelo base de lenguaje pt-BR | MIT | Hugging Face |
| BERTimbau sin corrección (variante del autor) | 108,9 M | 128 tokens | DDSD binaria en pt-BR | MIT | Hugging Face |
| Modelos acústicos de DDSD | no disponible | no disponible | DDSD sobre audio | no disponible | no disponible |

La comparación directa con modelos acústicos de DDSD no está disponible en la información proporcionada. Frente al BERTimbau sin corrección, este modelo reduce las falsas activaciones del 27,2% al 6,3% sobre conversaciones reales, a costa de mantener la misma arquitectura y tamaño.

## Limitaciones y advertencias

- El modelo fue entrenado y evaluado con una normalización específica (sin acentos, minúsculas, puntuación y símbolos reemplazados por espacios); usarlo sin esa normalización degrada el rendimiento.
- La decisión debe tomarse con el umbral `decision_threshold` = 0,685; el `pipeline("text-classification")` de transformers usa argmax (equivalente a umbral 0,5) y produce resultados distintos.
- Ventana máxima de 128 tokens: las locuciones más largas se truncan, lo que puede perder información relevante.
- Solo soporta portugués brasileño; no se ha evaluado en otros idiomas ni en portugués europeo.
- El corpus de entrenamiento es sintético; aunque se corrigió el sesgo de longitud, puede no cubrir toda la variabilidad del habla real.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de falsos positivos y falsos negativos: 6,3% de falsas activaciones sobre conversaciones reales en la semilla reportada.
- Sesgos conocidos: no se documentan sesgos demográficos, dialectales ni de género en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se distribuye como parte de un trabajo académico sin garantías de producción.
- El modelo se entrenó con 93.150 frases sintéticas; el rendimiento en dominios muy alejados del corpus (jerga técnica, ruido de transcripción severo) no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau
- Corpus de entrenamiento: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Métricas de entrenamiento: https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau/blob/main/treinamento.json
