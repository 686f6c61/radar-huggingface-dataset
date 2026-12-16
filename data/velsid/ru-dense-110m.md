# Velsid/ru-dense-110m

## Resumen

`Velsid/ru-dense-110m` es un modelo de lenguaje de 110 millones de parametros entrenado desde cero en ruso por el autor independiente Velsid. Forma parte de un experimento controlado que compara una arquitectura densa (Dense) frente a variantes Mixture-of-Experts (MoE) con el mismo presupuesto de computo por token, el mismo tokenizador, el mismo corpus y la misma profundidad y anchura; la unica diferencia entre variantes es el bloque MLP.

El modelo emplea una arquitectura transformer de 12 capas con dimension oculta 768, 12 cabezas de atencion, RoPE, QK-norm, activacion ReLU² y embeddings atados, con una ventana de contexto de 1024 tokens y un tokenizador BPE propio de 32.000 entradas. Se publica en dos variantes: `base/` (solo preentrenamiento) y `chat/` (tras SFT y DPO).

Su relevancia es metodologica: sirve como linea base reproducible para estudiar el efecto de sustituir capas densas por capas MoE en modelos pequenos entrenados desde cero, con un presupuesto de 3.000 millones de tokens de ruso (Wikipedia + FineWeb-2). No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados |
| Parametros totales | 110.100.480 |
| Parametros activos | 110.100.480 (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 para capas lineales y fp32 para embeddings) |
| Idiomas soportados | Ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (modulo PyTorch propio, no compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 12 capas con dimension de modelo 768 y 12 cabezas de atencion. Incorpora RoPE (rotary position embeddings), QK-norm, activacion ReLU² en el MLP denso (hidden 3072) y embeddings atados entre entrada y cabeza de salida. El tokenizador es un BPE propio de 32.000 entradas con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>`.

El preentrenamiento consume 3.000 millones de tokens de ruso procedentes de Wikipedia y FineWeb-2 (subconjunto `rus_Cyrl`), en su version sin filtrar (`ru110`). La perdida de validacion es 2,8201 en el conjunto original y 2,7972 en el conjunto filtrado. La variante `chat/` se obtiene mediante SFT v3 sobre 110.488 ejemplos (d0rj/alpaca-cleaned-ru y t-tech/T-Wix con respuestas de hasta 700 tokens, mas 20.497 pares de pregunta-respuesta factual destilados de la API de DeepSeek, excluyendo las 500 preguntas de evaluacion) y posterior DPO con 4.423 pares de preferencia (β=0,1, lr=3e-6, 276 pasos). El modelo no usa la arquitectura estandar de `transformers`: es un modulo PyTorch propio (`arch/model_arch.py`).

## Capacidades

- Generacion de texto en ruso con modo chat (etiquetas de rol `<|user|>` y `<|assistant|>`).
- Completado de frases y respuesta a preguntas factuales cortas en ruso (evaluado con 500 preguntas de conocimiento).
- Razonamiento basico y respuesta conversacional de un solo turno o multi-turno corto, limitado por la ventana de 1024 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ruso; el ingles y el codigo quedan fuera de distribucion segun el propio autor.

## Casos de uso

- Linea base de investigacion en eficiencia de arquitecturas: permite comparar de forma controlada el rendimiento de un transformer denso frente a variantes MoE con el mismo computo por token, usando el mismo corpus y tokenizador.
- Estudio de tecnicas de alineacion en modelos pequenos: la variante `chat/` sirve para reproducir experimentos de SFT y DPO con presupuestos reducidos y medir su efecto sobre preguntas factuales.
- Evaluacion de tokenizadores BPE en ruso: el tokenizador de 32.000 entradas es compartido por todas las variantes del estudio y puede analizarse de forma aislada.
- Prototipado de pipelines de generacion de texto en ruso en entornos con recursos muy limitados (CPU o GPU de gama baja), gracias a sus 110 millones de parametros.
- Docencia y experimentacion academica: el modelo cabe en una unica GPU consumer y su codigo de inferencia es autocontenido, lo que facilita su uso en practicas de entrenamiento e inferencia.
- Generacion de texto de relleno o completado de frases en ruso en tareas de demostracion, sin valor de produccion.

## Benchmarks y rendimiento

Evaluacion sobre 500 preguntas factuales en ruso con puntuacion por palabra clave exacta (cloze = completado de frase con el modelo preentrenado; t48/t200 = respuesta de chat con decodificacion greedy hasta 48/200 tokens).

| Modelo | Parametros | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat t48 | Chat t200 |
|---|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 89 | 104 | 113 | 113 |
| MoE-24 | 224M (~110M activos) | 2,7898 | 2,745 | 118 | 127 | 129 | 129 |
| MoE-64 | 507M (~110M activos) | 2,7765 | 2,7308 | 118 | 114 | 121 | no disponible |
| MoE-64, segunda epoca | 507M (~110M activos) | 2,6945 | 2,6487 | 137 | 134 | 157 | 157 |

Notas del autor: una sola semilla por modelo, la puntuacion por palabra clave tiene falsos positivos y negativos, y el ruido de generacion es de aproximadamente ±5 respuestas entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (110M parametros, aproximadamente 220 MB de pesos mas el estado de inferencia y el tokenizador). El repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en muchas integradas con suficiente memoria.
- Opciones de despliegue: al no ser una arquitectura de `transformers`, no es compatible directamente con vLLM, TGI, Ollama ni llama.cpp. El despliegue se realiza mediante el repositorio del autor (`generate.py`), que usa un modulo PyTorch propio; las capas MoE del estudio usan un kernel Triton grouped-GEMM en GPU y una ruta PyTorch pura en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (500 preguntas factuales, chat t48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velsid/ru-dense-110m | 110M | 1024 | 113/500 | Apache-2.0 | Hugging Face |
| Velsid ru MoE-24 | 224M (~110M activos) | 1024 | 129/500 | Apache-2.0 | Hugging Face (mismo estudio) |
| Velsid ru MoE-64 | 507M (~110M activos) | 1024 | 121/500 | Apache-2.0 | Hugging Face (mismo estudio) |
| Modelos rusos de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa publicada por el autor es con las variantes MoE de su propio estudio; no se han encontrado en la informacion disponible comparaciones con otros modelos rusos de tamano similar.

## Limitaciones y advertencias

- El propio autor advierte de que son modelos pequenos de investigacion que alucinan hechos con seguridad y no son aptos para ningun uso en produccion.
- Solo ruso: el ingles y el codigo quedan fuera de distribucion.
- Ventana de contexto muy corta (1024 tokens), lo que limita conversaciones largas y documentos extensos.
- Evaluacion con una sola semilla por modelo y ruido de generacion de ±5 respuestas, por lo que las diferencias pequenas en los benchmarks no son concluyentes.
- La puntuacion por palabra clave tiene falsos positivos y falsos negativos.
- No es compatible con la libreria `transformers` ni con los motores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama); requiere el codigo del autor.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (FineWeb-2 y T-Wix: ODC-By; alpaca-cleaned-ru: CC BY 4.0; Wikipedia: CC BY-SA). Parte de los datos de SFT se generaron con la API de DeepSeek, lo que puede implicar obligaciones adicionales segun el uso.
- El modelo no dispone de mecanismos de seguridad ni de filtrado de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Velsid/ru-dense-110m
- Repositorio del estudio Dense vs MoE: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset Wikipedia ruso: https://huggingface.co/datasets/danasone/wikipedia_ru
