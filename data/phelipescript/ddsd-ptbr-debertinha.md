# phelipescript/ddsd-ptbr-debertinha

## Resumen

`phelipescript/ddsd-ptbr-debertinha` es un clasificador de texto en portugués brasileño para la detección de habla dirigida al dispositivo (device-directed speech detection, DDSD). Dado el transcript de una frase, predice si fue dirigida al ordenador (DD) o no (NDD), lo que permite construir asistentes de voz sin palabra de activación. Lo desarrolla phelipescript como parte de su trabajo de fin de grado en el SENAC Santo Amaro (2026).

El modelo parte de DeBERTinha (`sagui-nlp/debertinha-ptbr-xsmall`), un transformer encoder de tipo DeBERTa-v2 con 40,9 millones de parámetros, y se afina sobre el corpus sintético `phelipescript/ddsd-ptbr-corpus` en su configuración `com_correcao`, que corrige el sesgo de longitud de las frases. La tarea es de clasificación binaria de secuencias con una etiqueta DD (índice 1) y NDD (índice 0).

Su relevancia radica en que sustituye la palabra de activación por una decisión textual sobre la transcripción, con un umbral de decisión calibrado (0,395) en lugar del argmax por defecto. Reporta un 97,70 % de exactitud en test interno sintético y un 5,1-5,9 % de falsas activaciones sobre transcripciones de conversación real, muy por debajo del modelo sin corrección de sesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (base: `sagui-nlp/debertinha-ptbr-xsmall`) |
| Parametros totales | 40.944.002 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/bf16) |
| Idiomas soportados | portugués brasileño (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (DD / NDD) |
| Umbral de decisión | 0,395 (`decision_threshold` en `config.json`) |
| Tamaño del repo | 0,2 GB |
| Descargas | 77 |
| Fecha de creación | 2026-11-07 |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v2 xsmall (40,9 M de parámetros) con una cabeza de clasificación de secuencias de dos etiquetas. Se afina sobre el corpus sintético `phelipescript/ddsd-ptbr-corpus`, configuración `com_correcao`, con 93.150 frases de entrenamiento (50 % DD, 50 % NDD) y 11.672 de validación (también balanceadas). La configuración `com_correcao` corrige el sesgo de longitud de las frases sintéticas, que en la versión sin corrección provocaba falsas activaciones masivas sobre conversación real.

Hiperparámetros de entrenamiento: tasa de aprendizaje 2e-5, lote 32, hasta 5 épocas, truncación a 128 tokens, calentamiento del 10 %, dropout 0,1, weight decay 0,01, scheduler lineal y precisión mixta bf16. Se eligió la semilla 44 (de 42, 43 y 44) por mayor F1 macro en validación. El checkpoint final es el paso 14.555 (época 5), con parada temprana de paciencia 2. El umbral de decisión 0,395 se seleccionó maximizando F1 macro en validación sobre una rejilla de 0,005 a 0,995 con paso 0,005. El entrenamiento se realizó en una Apple M5 con GPU vía MPS y 16 GB de memoria unificada, en 47 minutos.

Un detalle operativo crítico: el modelo espera texto normalizado (sin acentos, en minúsculas, con puntuación y símbolos sustituidos por espacios) y debe decidirse por el umbral `config.decision_threshold`, no por argmax. El `pipeline("text-classification")` de transformers usa argmax, equivalente a un umbral de 0,5, lo que degrada el comportamiento.

## Capacidades

- Clasificación binaria de transcripts: predice DD (dirigida al ordenador) frente a NDD (conversación, comentario, pensar en voz alta).
- Detección de habla dirigida al dispositivo sin palabra de activación, como componente textual de un asistente de voz.
- Funciona sobre la salida de un ASR (en el sistema del TCC, Whisper large-v3-turbo) tras normalización.
- Robustez frente a conversación espontánea real: 5,1-5,9 % de falsas activaciones sobre CORAA y NURC-SP.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un clasificador encoder puro.
- Capacidad multilingüe limitada al portugués brasileño; no se reporta rendimiento en otras lenguas.
- Inferencia muy ligera: 40,9 M de parámetros, adecuada para CPU y dispositivos de borde.

## Casos de uso

- Asistentes de voz sin palabra de activación: el clasificador recibe la transcripción del ASR y decide si la frase iba dirigida al ordenador; con 40,9 M de parámetros puede ejecutarse en cada turno sin latencia apreciable.
- Filtrado previo en pipelines de ASR continuo: descarta segmentos de conversación entre personas antes de enviarlos a un LLM, reduciendo coste y activaciones falsas (5,7 % reportado sobre conversación real).
- Atención al cliente con micrófono abierto: distingue cuándo el usuario habla al sistema y cuándo habla con otra persona en la misma sala.
- Domótica y control por voz local: al ser un modelo de 0,2 GB y licencia MIT, se despliega en dispositivos de borde o Raspberry Pi junto a un ASR pequeño.
- Investigación en DDSD: sirve como línea base reproducible en portugués brasileño, con corpus, hiperparámetros y métricas publicados.
- Moderación de activaciones en asistentes embebidos: el umbral ajustable (0,395) permite priorizar precisión o recall según el coste de una falsa activación.
- Análisis de corpus conversacionales: etiquetar automáticamente frases de corpus como CORAA, NURC-SP o TAGARELA para estudiar la proporción de habla dirigida al dispositivo.

## Benchmarks y rendimiento

Test interno sintético `com_correcao` (11.616 frases, 50 % DD / 50 % NDD), evaluado una única vez con el umbral congelado:

| Métrica | Este modelo (semilla 44) | Media de 3 semillas ± desviación |
|---|---|---|
| Exactitud | 97,70 % | 97,70 % ± 0,00 p.p. |
| F1 macro | 0,9770 | 0,9770 ± 0,0000 |
| ROC-AUC | 0,9973 | 0,9972 ± 0,0001 |
| EER | 2,22 % | 2,26 % ± 0,04 p.p. |

Falsas activaciones sobre transcripciones de conversación real (todas las frases son NDD, por lo que toda activación es falsa):

| Corpus | Frases | Este modelo | DeBERTinha sin corrección |
|---|---|---|---|
| CORAA | 1.000 | 5,1 % | 41,4 % |
| NURC-SP | 1.000 | 5,9 % | 23 % (dato truncado en la model card) |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible; las métricas son específicas de la tarea DDSD.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (40,9 M de parámetros, ~164 MB de pesos) y ~0,5 GB de pico con activaciones y tokenizer; en bf16/fp16, ~82 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 3050, GTX 1650, RTX 4090) e incluso en dispositivos de borde; el autor entrenó en una Apple M5 con MPS.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference (tag del repo), ONNX Runtime y llama.cpp no aplican (no es un modelo generativo); para servicio HTTP se puede envolver en FastAPI o usar TGI si se adapta la cabeza de clasificación.
- Latencia y throughput: no se publican cifras; por el tamaño (40,9 M de parámetros y 128 tokens de entrada) se espera latencia de milisegundos en CPU moderna y throughput de miles de frases por segundo en GPU.
- Requisito operativo: normalizar la entrada y aplicar el umbral 0,395; no usar el pipeline por defecto con argmax.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phelipescript/ddsd-ptbr-debertinha` | 40,9 M | 128 tokens | DDSD binaria en pt-BR | MIT | Hugging Face, 77 descargas |
| `phelipescript/ddsd-ptbr-bertimbau` | no disponible en la información | no disponible | DDSD binaria en pt-BR (clasificador por defecto del sistema del TCC) | no disponible | Hugging Face |
| `sagui-nlp/debertinha-ptbr-xsmall` | 40,9 M | no disponible | Modelo base de lenguaje en pt-BR | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparación directa con DeBERTinha sin corrección de sesgo se recoge en la sección de benchmarks (41,4 % y 23 % de falsas activaciones frente a 5,1 % y 5,9 %).

## Limitaciones y advertencias

- Entrenado sobre corpus sintético: aunque se corrige el sesgo de longitud, el dominio real puede diferir del sintético; las cifras de test interno (97,70 %) no equivalen a rendimiento en producción.
- Sesgo de idioma: solo portugués brasileño; no se reporta comportamiento en portugués europeo ni en otras lenguas.
- Sesgo de normalización: el modelo fue entrenado con texto normalizado (sin acentos, minúsculas, sin puntuación); usarlo con texto crudo degrada el rendimiento de forma no cuantificada.
- Umbral crítico: usar argmax (0,5) en lugar de 0,395 cambia el punto de operación y puede aumentar falsas activaciones; el pipeline por defecto de transformers no aplica el umbral correcto.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificación errónea en frases ambiguas o muy cortas.
- Falsas activaciones residuales del 5,1-5,9 % sobre conversación real: en un asistente sin palabra de activación, esto implica activaciones no deseadas que deben gestionarse con confirmación o contexto.
- Ventana de 128 tokens: frases más largas se truncan, lo que puede perder la parte final de la petición.
- Licencia MIT: permite uso comercial, pero el modelo base `sagui-nlp/debertinha-ptbr-xsmall` tiene su propia licencia que debe verificarse antes de producción.
- Sin mantenimiento declarado ni métricas en otros corpus; 77 descargas y 0 likes indican adopción muy baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-debertinha
- Corpus de entrenamiento: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base: https://huggingface.co/sagui-nlp/debertinha-ptbr-xsmall
- Clasificador por defecto del sistema del TCC: https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau
- Métricas de entrenamiento: https://huggingface.co/phelipescript/ddsd-ptbr-debertinha/blob/main/treinamento.json
