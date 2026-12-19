# sambit9238/medgemma-2-E4B-it-NVFP4

## Resumen

MedGemma 2 E4B-it NVFP4 es una versión cuantizada en formato NVFP4 (FP4 W4A4) del modelo médico multimodal google/medgemma-2-E4B-it, publicada por el usuario sambit9238. El checkpoint está pensado específicamente para servirse con vLLM sobre GPU NVIDIA Blackwell (B200, GB200, RTX PRO 6000, RTX 50xx, GB10), ya que NVFP4 requiere hardware con soporte nativo para ese formato numérico. El objetivo es reducir el peso del checkpoint de 16,0 GB a 10,2 GB (−36 %) y, sobre todo, reducir a 3,6 GB los pesos leídos por paso de decodificación (frente a 9,4 GB en BF16), lo que se traduce en un ahorro de ancho de banda de memoria en inferencia.

La cuantización se aplica a todas las capas lineales del modelo de lenguaje (atención y MLP), mientras que embeddings, embeddings por capa, `lm_head`, normas, torre de visión y torre de audio permanecen en BF16. El precio de esa agresividad es una pérdida medible de precisión en razonamiento médico de opción múltiple: −6,6 puntos en MedQA-USMLE y −3,9 puntos en MedMCQA respecto al modelo original en BF16, ambas diferencias estadísticamente significativas. PubMedQA, en cambio, se mantiene dentro del ruido (−1,1 puntos).

Es relevante ahora porque demuestra el compromiso real de NVFP4 en modelos multimodales densos con embeddings de gran tamaño: más de la mitad del modelo E4B son embeddings que se quedan en BF16, por lo que el ahorro total de tamaño es moderado (36 %) aunque el ahorro en pesos lineales sea de 3,6×.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 E4B, con torres de visión y audio); atención con dimensiones de cabeza mixtas (256 en capas sliding, 512 en capas globales) |
| Parámetros totales | No disponible (el autor advierte que el recuento de parámetros de la ficha de Hugging Face no está verificado) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantización | NVFP4 (FP4 W4A4): pesos E2M1 con bloque de 16, escalas de bloque FP8-E4M3 y escala global FP32; activaciones NVFP4 con `input_scale` estática por tensor; KV cache en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`health-ai-developer-foundations`, categoría `other`) |
| Formato de pesos | safetensors (exportado con `export_hf_checkpoint` de NVIDIA Model Optimizer 0.49.0) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B en su variante instruct y médica (MedGemma 2 E4B-it), un transformer denso multimodal que procesa texto, imagen y audio. La cuantización se realizó con NVIDIA Model Optimizer 0.49.0 usando `mtq.NVFP4_DEFAULT_CFG` en modo de calibración máxima. Se cuantizaron todas las capas lineales del modelo de lenguaje: `self_attn.{q,k,v,o}_proj`, `mlp.{gate,up,down}_proj`, `per_layer_input_gate`, `per_layer_projection` y `per_layer_model_projection`. Las proyecciones q/k/v comparten una única escala global, lo que permite a vLLM fusionarlas sin la advertencia de precisión por escalas globales distintas entre capas paralelas.

Se mantuvieron en BF16 los embeddings (`embed_tokens` y `embed_tokens_per_layer`), el `lm_head` (atado), todas las normas, la torre de visión con `embed_vision` y la torre de audio con `embed_audio`. Los embeddings por capa suman por sí solos 5,64 GB; al ser búsquedas por fila (unos 21 KB leídos por token), cuantizarlos ahorraría memoria pero no tiempo de decodificación, y además la ruta NVFP4 de vLLM solo cubre capas lineales.

La calibración se hizo con 512 muestras con plantilla de chat y respuesta, de hasta 1024 tokens, sumando 301.608 tokens: 128 de MedMCQA train con explicaciones, 128 de PubMedQA artificial y 256 de UltraChat 200k. No se usaron ítems de evaluación en la calibración.

## Capacidades

- Generación de texto conversacional con plantilla de chat instruct.
- Razonamiento médico y respuesta a preguntas clínicas de opción múltiple (MedQA, MedMCQA, PubMedQA).
- Comprensión de imagen: la pipeline declarada es `image-text-to-text` y la torre de visión se conserva en BF16.
- Procesamiento de audio: la torre de audio y `embed_audio` se mantienen en BF16.
- Razonamiento de cadena de pensamiento (los benchmarks se evaluaron con un prompt corto de chain-of-thought que termina en una línea `Answer: X`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de precisión en tareas médicas de opción múltiple: el repositorio incluye un protocolo reproducible (decodificación greedy, temperatura 0, máximo 1.536 tokens nuevos, prompt de chain-of-thought con respuesta parseada) que permite medir el impacto de NVFP4 sobre MedQA, MedMCQA y PubMedQA antes de adoptarlo en producción.
- Servicio de inferencia médica multimodal de bajo ancho de banda en Blackwell: con 3,6 GB de pesos leídos por paso de decodificación frente a 9,4 GB en BF16, el modelo es adecuado para despliegues con muchas secuencias concurrentes (`--max-num-seqs 64`) en GPU Blackwell donde el cuello de botella es la lectura de pesos.
- Asistente clínico de apoyo a la documentación: la ventana configurable de 8192 tokens y la entrada image-text permiten resumir informes con imágenes asociadas, siempre con validación independiente por no ser un dispositivo médico.
- Prototipado de aplicaciones de salud con presupuesto de VRAM reducido: el checkpoint de 10,2 GB cabe en GPUs Blackwell de gama profesional y de consumo (RTX 50xx), lo que facilita pruebas locales frente a los 16,0 GB del BF16.
- Investigación sobre cuantización FP4 en modelos multimodales: el repositorio documenta el desglose exacto de qué se cuantiza y qué no, y compara McNemar por ítem, lo que sirve como referencia metodológica para estudiar el efecto de NVFP4 en modelos densos con embeddings grandes.
- Integración en pipelines vLLM existentes: el modelo se sirve con `vllm serve` y el backend `TRITON_ATTN` (necesario por las dimensiones de cabeza mixtas de Gemma 4 E4B) y el kernel `CutlassNvFp4LinearKernel` para las lineales cuantizadas, por lo que encaja en infraestructuras vLLM 0.35.0 con CUDA 13.

## Benchmarks y rendimiento

Los resultados se obtuvieron en la misma máquina con vLLM 0.35.0, decodificación greedy (temperatura 0), máximo 1.536 tokens nuevos y un prompt corto de chain-of-thought terminado en una línea `Answer: X` parseada. Los conjuntos de ítems fueron idénticos y fijos: el test completo de MedQA-USMLE de 4 opciones (1.273 ítems), una muestra sembrada de 2.000 ítems de MedMCQA validation y PubMedQA `pqa_labeled` (1.000 ítems).

| Tarea | BF16 | NVFP4 | Δ | Solo BF16 acierta | Solo NVFP4 acierta | McNemar z |
|---|---|---|---|---|---|---|
| MedQA | 76,5 % | 69,9 % | −6,6 | 156 | 72 | 5,50 |
| MedMCQA | 62,6 % | 58,7 % | −3,9 | 220 | 141 | 4,11 |
| PubMedQA | 76,2 % | 75,1 % | −1,1 | 52 | 41 | 1,04 |

Aproximadamente la mitad de la caída en opción múltiple se debe a que el modelo NVFP4 razona durante más tiempo y alcanza el límite de 1.536 tokens antes de dar respuesta (MedQA: 147 frente a 93 respuestas sin parsear). En los ítems donde ambos modelos dieron respuesta, la brecha se reduce pero persiste: MedQA 84,0 % frente a 80,5 %; MedMCQA 65,5 % frente a 62,9 %.

| Métrica de tamaño | BF16 original | NVFP4 |
|---|---|---|
| Tamaño del checkpoint | 16,0 GB | 10,2 GB (−36 %) |
| Capas lineales del modelo de lenguaje | 8,06 GB | 2,24 GB (3,6× menor) |
| Pesos leídos por paso de decodificación (capas + `lm_head`) | 9,4 GB | 3,6 GB |

El rendimiento (throughput) no se ha medido todavía según el autor.

## Requisitos de hardware

- GPU obligatoria con soporte NVFP4: NVIDIA Blackwell (B200, GB200, RTX PRO 6000, RTX 50xx, GB10). No es ejecutable en GPUs anteriores (Hopper, Ada, Ampere) por falta de soporte nativo de FP4.
- Tamaño del checkpoint: 10,2 GB en disco; el autor probó el despliegue en una RTX PRO 6000 Blackwell Server Edition con vLLM 0.35.0 y CUDA 13.
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el checkpoint ocupa 10,2 GB y la KV cache se mantiene en BF16, por lo que el margen sobre los 10,2 GB depende de la longitud de contexto y del número de secuencias concurrentes.
- Opciones de despliegue: vLLM 0.35.0 con `--max-model-len 8192 --max-num-seqs 64`, usando `CutlassNvFp4LinearKernel` para las lineales cuantizadas y el backend `TRITON_ATTN` por las dimensiones de cabeza mixtas (256 en capas sliding, 512 en capas globales).
- Latencia y throughput: no disponibles; el autor indica que el throughput aún no se ha medido.
- Otras rutas de despliegue (llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño del checkpoint | MedQA | MedMCQA | PubMedQA | Licencia |
|---|---|---|---|---|---|---|
| google/medgemma-2-E4B-it (BF16) | BF16 | 16,0 GB | 76,5 % | 62,6 % | 76,2 % | Health AI Developer Foundations |
| sambit9238/medgemma-2-E4B-it-NVFP4 | NVFP4 (W4A4) | 10,2 GB | 69,9 % | 58,7 % | 75,1 % | Health AI Developer Foundations |
| sambit9238/medgemma-2-26B-A4B-it-NVFP4 | NVFP4 (solo expertos) | No disponible | No disponible | No disponible | No disponible | Health AI Developer Foundations |

El modelo 26B-A4B del mismo autor es un MoE en el que solo se cuantizan los expertos, por lo que conserva atención y MLP en mayor precisión; el autor lo cita expresamente como contraste para explicar por qué el E4B denso pierde más precisión en razonamiento médico de opción múltiple. No se dispone de datos de benchmarks de ese 26B-A4B en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa en razonamiento médico de opción múltiple: −6,6 puntos en MedQA y −3,9 en MedMCQA frente al BF16, con McNemar z de 5,50 y 4,11 respectivamente. El autor recomienda comprobarlo en la tarea propia antes de usarlo donde la precisión importe.
- Parte de la caída se debe al agotamiento del límite de 1.536 tokens nuevos durante el razonamiento (147 respuestas sin parsear en MedQA frente a 93 en BF16); en producción conviene ampliar el límite de tokens de salida o ajustar el prompt de chain-of-thought.
- Dependencia estricta de hardware Blackwell: no puede ejecutarse en GPUs sin soporte NVFP4 nativo, lo que restringe su portabilidad.
- La KV cache no está cuantizada (BF16), por lo que el ahorro de memoria en contextos largos y con muchas secuencias concurrentes es menor que el del peso del modelo.
- El checkpoint solo reduce su tamaño un 36 % porque más de la mitad del modelo son embeddings mantenidos en BF16 (5,64 GB solo en embeddings por capa).
- No es un dispositivo médico: los resultados no deben usarse para decisiones clínicas sin validación independiente.
- Uso gobernado por los Health AI Developer Foundations Terms of Use, que imponen restricciones específicas para aplicaciones de salud; conviene revisar los términos antes de un uso comercial.
- Sesgos conocidos, riesgos de alucinación específicos y cobertura de idiomas: no disponibles en la información proporcionada; el autor remite a la model card original de google/medgemma-2-E4B-it, que hereda todas sus declaraciones de uso previsto, limitaciones y guías de seguridad.
- El recuento de parámetros de la ficha de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sambit9238/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Model card original: https://huggingface.co/google/medgemma-2-E4B-it
- Variante MoE del mismo autor: https://huggingface.co/sambit9238/medgemma-2-26B-A4B-it-NVFP4
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
