# sambit9238/medgemma-2-E4B-it-NVFP4

## Resumen

MedGemma 2 E4B-it NVFP4 es una versión cuantizada en FP4 (W4A4) del modelo multimodal médico google/medgemma-2-E4B-it, publicada por el usuario sambit9238. La cuantización se ha realizado con NVIDIA Model Optimizer 0.49.0 y está pensada para servir el modelo con vLLM sobre GPUs NVIDIA Blackwell, que son las únicas con soporte nativo para NVFP4. El checkpoint conserva en BF16 los embeddings, el `lm_head`, las normas y las torres de visión y audio, y cuantiza todas las capas lineales del modelo de lenguaje.

El objetivo es reducir el peso del checkpoint y el ancho de banda de memoria durante la decodificación: el repo pasa de 16,0 GB (BF16) a 10,2 GB (−36%), y las capas lineales del modelo de lenguaje bajan de 8,06 GB a 2,24 GB (3,6× menos). El precio es una pérdida medible de precisión en razonamiento médico de opción múltiple: −6,6 puntos en MedQA y −3,9 puntos en MedMCQA, ambas diferencias estadísticamente significativas según la prueba de McNemar.

Es relevante ahora porque permite desplegar un modelo médico multimodal en hardware Blackwell con menos memoria y, combinado con un drafter DFlash del mismo autor, reducir a la mitad el tiempo mediano por token en cargas bajas y moderadas. La licencia es Health AI Developer Foundations de Google, no comercial estándar, y el modelo no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión + audio), familia Gemma 4; atención con dimensiones de cabeza mixtas (256 en capas deslizantes, 512 en capas globales) |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 (FP4 W4A4): pesos E2M1 con bloque de 16, escalas de bloque FP8-E4M3 y escala global FP32; activaciones NVFP4 con `input_scale` estático por tensor; embeddings, `lm_head`, normas y torres de visión/audio en BF16; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (Google), etiquetada como `other` |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-E4B-it, un transformer multimodal de la familia Gemma 4 con torres separadas de visión y audio y un modelo de lenguaje denso. La versión NVFP4 cuantiza todas las capas lineales del modelo de lenguaje: `self_attn.{q,k,v,o}_proj`, `mlp.{gate,up,down}_proj`, `per_layer_input_gate`, `per_layer_projection` y `per_layer_model_projection`. Las proyecciones q/k/v comparten una única escala global, lo que permite a vLLM fusionarlas sin la advertencia de precisión por escalas distintas entre capas paralelas. Se mantienen en BF16 `embed_tokens`, `embed_tokens_per_layer`, `lm_head` (atado), todas las normas, la torre de visión con `embed_vision` y la torre de audio con `embed_audio`.

La calibración se hizo con 512 muestras con plantilla de chat y respuestas, de hasta 1024 tokens, sumando 301.608 tokens: 128 de MedMCQA train con explicaciones, 128 de PubMedQA artificial y 256 de UltraChat 200k. No se usaron ítems de evaluación. El checkpoint solo se reduce un 36% porque más de la mitad del modelo son embeddings en BF16 (los embeddings por capa suman 5,64 GB), que son búsquedas por fila de unos 21 KB por token y no se benefician de la cuantización en tiempo de decodificación; además, la ruta NVFP4 de vLLM solo cubre capas lineales. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento médico, incluyendo preguntas de opción múltiple tipo MedQA, MedMCQA y PubMedQA.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con torre de visión en BF16.
- Torre de audio presente y mantenida en BF16, aunque la información disponible no detalla sus capacidades concretas.
- Conversación multi-turno con plantilla de chat (`conversational`).
- Razonamiento con cadena de pensamiento: la evaluación usa un prompt corto de chain-of-thought que termina en una línea `Answer: X` parseable.
- Decodificación especulativa mediante un drafter DFlash compatible (sambit9238/medgemma-2-E4B-it-DFlash).
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Preguntas clínicas de opción múltiple en investigación: el modelo responde con cadena de pensamiento y una línea `Answer: X` parseable, lo que permite evaluar pipelines de razonamiento médico de forma automática. Es adecuado para prototipos, no para decisiones clínicas.
- Asistente de documentación clínica con imágenes: al aceptar imagen y texto, puede procesar radiografías o fotografías clínicas junto a una pregunta en texto para generar borradores de informes que un profesional revisa después.
- Servicio de inferencia en Blackwell con vLLM: el checkpoint está pensado para `vllm serve` con `--max-model-len 8192` y `--max-num-seqs 64`, usando `CutlassNvFp4LinearKernel` y el backend `TRITON_ATTN`; encaja en despliegues con B200, GB200, RTX PRO 6000, RTX 50xx o GB10.
- Generación acelerada con decodificación especulativa: con el drafter DFlash y 6 tokens de borrador, el tiempo mediano por token baja de 8,4 a 3,9 ms a 1 req/s y de 10,0 a 5,1 ms a 8 req/s, útil en asistentes interactivos con carga baja o moderada.
- Evaluación comparativa de cuantización: sirve para medir en tareas propias la pérdida de precisión frente al BF16 original antes de decidir un despliegue, dado que la caída en MedQA y MedMCQA es significativa.
- Investigación en IA médica con presupuesto de memoria reducido: el checkpoint de 10,2 GB permite cargar el modelo en GPUs Blackwell con menos memoria que el BF16 de 16,0 GB, manteniendo las torres de visión y audio sin cuantizar.
- Clasificación y respuesta a preguntas biomédicas sobre literatura: PubMedQA se mantiene dentro del ruido (−1,1 puntos, no significativo), por lo que es el caso de uso con menor degradación observada.

## Benchmarks y rendimiento

Evaluación del autor con vLLM 0.35.0 en la misma máquina, decodificación greedy (temperatura 0), máximo 1536 tokens nuevos, prompt corto de chain-of-thought y conjuntos de ítems idénticos y fijos: split de test completo de MedQA-USMLE de 4 opciones (1273 ítems), muestra sembrada de 2000 ítems de validación de MedMCQA y PubMedQA `pqa_labeled` (1000 ítems).

| Tarea | BF16 | NVFP4 | Δ | Solo BF16 correcto | Solo NVFP4 correcto | z de McNemar |
|---|---|---|---|---|---|---|
| MedQA | 76,5% | 69,9% | −6,6 | 156 | 72 | 5,50 |
| MedMCQA | 62,6% | 58,7% | −3,9 | 220 | 141 | 4,11 |
| PubMedQA | 76,2% | 75,1% | −1,1 | 52 | 41 | 1,04 |

Aproximadamente la mitad de la caída en opción múltiple se debe a que el modelo NVFP4 razona más tiempo y alcanza el límite de 1536 tokens antes de responder (MedQA: 147 sin parsear frente a 93). En los ítems donde ambos modelos dieron respuesta, la brecha se reduce pero persiste: MedQA 84,0% frente a 80,5%; MedMCQA 65,5% frente a 62,9%.

Rendimiento de decodificación (tiempo mediano por token de salida, llegadas de Poisson, temperatura 1):

| Configuración | 1 req/s | 4 req/s | 8 req/s |
|---|---|---|---|
| Solo este modelo | 8,4 ms | 9,0 ms | 10,0 ms |
| Con drafter DFlash (6 tokens de borrador) | 3,9 ms | 4,1 ms | 5,1 ms |

A 32 req/s el drafter empeora la generación (25,4 ms frente a 20,9 ms), por lo que conviene limitar la especulación con carga alta. No se ha comparado la velocidad de BF16 y NVFP4 bajo el mismo tráfico.

## Requisitos de hardware

- GPU con soporte NVFP4 obligatorio: Blackwell (B200, GB200, RTX PRO 6000, RTX 50xx, GB10). No funciona en GPUs anteriores.
- Tamaño del checkpoint: 10,2 GB en disco; pesos leídos por paso de decodificación (capas + `lm_head`): 3,6 GB, frente a 9,4 GB en BF16.
- Memoria adicional para embeddings en BF16 (más de la mitad del modelo; los embeddings por capa suman 5,64 GB), KV cache en BF16 y activaciones, no cuantificada en la información disponible.
- Entorno probado: vLLM 0.35.0 con CUDA 13 sobre RTX PRO 6000 Blackwell Server Edition; kernel `CutlassNvFp4LinearKernel` y backend de atención `TRITON_ATTN`.
- Despliegue: vLLM (`vllm serve sambit9238/medgemma-2-E4B-it-NVFP4 --max-model-len 8192 --max-num-seqs 64`); no se mencionan llama.cpp, Ollama ni TGI, y el formato NVFP4 no es compatible con ellos.
- Aceleración opcional: drafter sambit9238/medgemma-2-E4B-it-DFlash con `--speculative-config` y 6 tokens especulativos.
- Throughput y latencia: 8,4–10,0 ms por token sin drafter entre 1 y 8 req/s; 3,9–5,1 ms con drafter. El throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedQA | MedMCQA | PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| google/medgemma-2-E4B-it (BF16) | no disponible | no disponible | 76,5% | 62,6% | 76,2% | Health AI Developer Foundations | Hugging Face |
| sambit9238/medgemma-2-E4B-it-NVFP4 | no disponible | no disponible | 69,9% | 58,7% | 75,1% | Health AI Developer Foundations | Hugging Face |
| sambit9238/medgemma-2-26B-A4B-it-NVFP4 | no disponible (MoE) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo 26B-A4B es una variante MoE del mismo autor donde solo se cuantizan los expertos; la model card de esta ficha indica que, al ser denso, E4B no tiene expertos que cuantizar por separado y por eso pierde precisión en razonamiento médico de opción múltiple. No se dispone de resultados de benchmarks de esa variante en la información proporcionada. Otras alternativas de la misma categoría (modelos médicos multimodales de tamaño comparable): no disponible.

## Limitaciones y advertencias

- Pérdida de precisión significativa en razonamiento médico de opción múltiple: −6,6 puntos en MedQA y −3,9 en MedMCQA, con z de McNemar de 5,50 y 4,11. Verificar en la tarea propia antes de usar el modelo donde la exactitud importe.
- Parte de la caída se debe a respuestas truncadas por el límite de 1536 tokens nuevos; con límites mayores el comportamiento puede variar.
- El modelo NVFP4 razona más tiempo que el BF16, lo que aumenta el consumo de tokens y la latencia en tareas de razonamiento.
- No es un dispositivo médico: los resultados no deben usarse para decisiones clínicas sin validación independiente.
- Licencia Health AI Developer Foundations: restringe el uso; revisar los términos antes de cualquier despliegue comercial.
- Requiere hardware Blackwell; no hay ruta de despliegue en GPUs anteriores ni en runtimes distintos de vLLM.
- La decodificación especulativa con el drafter DFlash empeora la latencia a partir de unas 32 req/s.
- Sesgos conocidos, idiomas soportados y riesgo de alucinación específicos: no disponibles en la información proporcionada; hereda las limitaciones del modelo base google/medgemma-2-E4B-it.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Drafter DFlash: https://huggingface.co/sambit9238/medgemma-2-E4B-it-DFlash
- Variante MoE 26B-A4B NVFP4: https://huggingface.co/sambit9238/medgemma-2-26B-A4B-it-NVFP4
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
