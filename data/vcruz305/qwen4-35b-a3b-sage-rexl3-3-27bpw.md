# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-3.27bpw es una cuantización de precisión mixta en formato EXL3 (REXL3) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario vcruz305 en Hugging Face. El objetivo es reducir el peso en memoria de un modelo MoE de 35.000 millones de parámetros totales (con 3.000 millones activos aproximados, según la denominación A3B) hasta 3,27 bits por peso, de modo que quepa en una única GPU de 24 GB manteniendo la ventana completa de 262 144 tokens en contextos Q4/Q8.

La cuantización se aplica solo a los tensores lineales residentes en GPU (16,16 GiB repartidos en tres shards del tronco más un parche de mezcla MTP); la tabla de n-gramas `ngram_embedding.safetensors` permanece en BF16 sin cuantizar (38,15 GiB) y se sirve desde NVMe o desde RAM del host. La ficha reporta una calidad de 91,06 % de acuerdo top-1 y KLD media de 0,0581 frente al checkpoint original en BF16, y velocidades en una RTX 4090 24 GB que alcanzan 662,8 tok/s en modo DFlash2 en 65K de contexto.

Es relevante ahora porque permite desplegar un modelo multimodal MoE de rango alto con contexto de 256K en hardware de consumo (RTX 4090/3090) o en un DGX Spark GB10, sin sacrificar el contexto nativo, a costa de un sidecar de disco mucho mayor que los pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE híbrido de 40 capas con Gated DeltaNet + QSA (atención dispersa completa), 256 expertos enrutados top-8 + 1 experto compartido, codificador de visión ViT, cabeza MTP y tabla n-gram PLE |
| Parametros totales | ~35B (denominación del modelo base Qwen4-35B-A3B); recuento exacto no disponible |
| Parametros activos | ~3B (denominación A3B del modelo base); recuento exacto no disponible |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | EXL3/REXL3 con método SAGE de precisión mixta (3,27 bits por peso); tabla n-gram en BF16 sin cuantizar; KV cache en Q4, Q8 o FP16 |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards del tronco + parche MTP + `ngram_embedding.safetensors`) |

Otras dimensiones: huella residente en dispositivo de 17 356 915 740 bytes (16,16 GiB) y 17 373 854 428 bytes en disco para los shards; tabla n-gram de 40 960 917 784 bytes (38,15 GiB); total en disco 58 334 793 524 bytes (58,4 GB). El repositorio usa la librería `exllamav3` y declara `quant_method: "exl3"`.

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 40 capas que combina capas Gated DeltaNet (estado lineal recurrente) con 10 capas QSA de atención completa dispersa, más una capa MTP (multi-token prediction). Cada capa MoE enruta cada token a 8 de 256 expertos y suma un experto compartido. El tronco se completa con un codificador de visión tipo ViT para tareas imagen-texto, una cabeza MTP usada para decodificación especulativa y una tabla de n-gramas hasheada (PLE) que en el original se mantiene en BF16.

La cuantización SAGE usa valores de `K` de EXL3 distintos por tensor, autodescriptivos en la propia trellis y leídos en tiempo de carga por los kernels; el autor no ha publicado el método SAGE. La tabla de n-gramas no se cuantiza. No hay datos en la ficha sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO del modelo base; esa información corresponde al modelo upstream y no se reproduce aquí.

## Capacidades

- Generación de texto conversacional multirrogo con contexto de hasta 262 144 tokens.
- Comprensión de imagen y texto (`image-text-to-text`, pipeline multimodal con codificador ViT).
- Razonamiento de varios pasos y generación de código en modo de decodificación especulativa (la ficha reporta mejoras con cabeza MTP y con DFlash2).
- Capacidad matemática notable en los benchmarks internos de velocidad (el modo MTP reporta 430,4 tok/s en matemáticas con RTX 4090 a 16K).
- Capacidades multilingües (etiqueta `multilingual`, sin lista cerrada de idiomas).
- Decodificación especulativa nativa con cabeza MTP integrada y compatibilidad con el borrador externo DFlash2.
- Soporte de tool calling y modo agente: no disponible en la información proporcionada.
- Modo pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales de contexto largo en escritorio: con los 262 144 tokens nativos y el KV cache en Q4 ocupando unos 19,4 GiB en total, el modelo cabe en una RTX 4090 24 GB y permite mantener conversaciones o análisis de documentos extensos sin truncar.
- Procesamiento de documentos largos con imágenes: al combinar el codificador ViT con la ventana completa, se pueden pasar páginas escaneadas o capturas extensas en una sola petición en un equipo con 24 GB de VRAM.
- Generación de código en local para desarrollo: los 662,8 tok/s máximos en modo DFlash2 y los 569,7 tok/s en `t=1` sobre RTX 4090 permiten completado interactivo en IDE, aunque el sidecar n-gram de 38 GiB debe residir en NVMe o en 64 GB+ de RAM.
- Servicio de razonamiento matemático y de varios pasos en DGX Spark: la ficha reporta 245,7 tok/s máximos en código y 118,5 tok/s en prosa con 262K de contexto en un GB10, lo que habilita un servidor de un solo nodo con bajo consumo (28 W medidos).
- Despliegue de agentes con contexto largo en máquinas de 32 GB (RTX 5090): el KV cache FP16 completo cabe con 23,4 GiB totales, permitiendo sesiones agénticas largas con memoria de trabajo extendida.
- Evaluación comparativa de cuantizaciones EXL3 en investigación: la ficha expone métricas de fidelidad frente a BF16 (91,06 % de acuerdo top-1, KLD 0,0581) y un recetario reproducible, útil para medir el impacto de la cuantización en un MoE multimodal.
- Prototipado de modelos multimodales en entornos con poca VRAM: la parte GPU de 16,16 GiB deja margen en una RTX 3090 para otros procesos, a cambio de aceptar la latencia de streaming del sidecar.

## Benchmarks y rendimiento

No hay benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible. La ficha solo publica métricas de fidelidad frente al BF16 de origen y de velocidad:

| Metric | Valor |
|---|---:|
| Top-1 Agreement (greedy, vocab completo) | 91,06 % |
| Mean KLD (forward, float64) | 0,0581 |

Velocidad medida (KV BF16, n-gram BF16 sin cuantizar):

| Hardware y contexto | Modo | Code (t=0 / t=1) | Prose (t=0 / t=1) | Sostenido / App | Sin draft |
|---|---|---:|---:|---|---:|
| 1× RTX 4090 24 GB (65K, 21,1 GiB, 249 W) | DFlash2 | 662,8 máx (659,7 med) / 569,7 | 310,3 / 280,5 | 520,6 (450 tok), 509,4 (16,4K), 472,7–474,8 (21,6K) | 190,9 tok/s |
| 1× RTX 4090 24 GB (16K, 19,9 GiB) | MTP-1207 integrado | 361,8 / — (math 430,4) | 280,9 (prosa técnica) | 346,9 tok/s agregado (2,06 acc/step) | 187,6 tok/s |
| 1× DGX Spark GB10 (262K, 28 W) | DFlash2 | 245,7 máx (245,4 med) / 224,3 | 118,5 / 97,7 | 213,1 (450 tok), 175,6 (18,6K) | 71,1 tok/s |
| 1× DGX Spark GB10 (262K, 28 W) | MTP integrado | 126,6 máx / 123,0 | 104,5 | — | 71,1 tok/s |

## Requisitos de hardware

- VRAM residente en dispositivo: 16,16 GiB de pesos cuantizados, más ~0,25 GiB de estado GDN/conv y ~1,5 GiB de scratch de runtime.
- KV cache completo (10 capas QSA + 1 MTP): 6 195 B/token en Q4, 11 827 B/token en Q8, 22 528 B/token en FP16.
- VRAM total estimada a 262K: ~19,4 GiB con KV Q4, ~20,8 GiB con KV Q8, ~23,4 GiB con KV FP16.
- GPU recomendadas según la ficha: RTX 4090 24 GB o RTX 3090 24 GB (contexto completo con Q4/Q8), RTX 5090 32 GB (admite FP16), y 48 GB+ o DGX Spark GB10.
- Consumer GPU: sí, cabe en GPUs de 24 GB siempre que se acepte KV Q4/Q8; el sidecar n-gram de 38,15 GiB no consume VRAM y se sirve por NVMe (`EXL3_NGRAM_STREAM=0` lo retiene en RAM del host en equipos con 64 GB o más).
- Opciones de despliegue: exllamav3 es la librería declarada; el recetario de servicio en GitHub cubre DGX Spark y RTX 4090. Compatibilidad con vLLM, llama.cpp o Ollama: no disponible para esta cuantización concreta.
- Latencia y throughput: ver tabla de benchmarks; cifras sostenidas de 520,6 tok/s (450 tokens), 509,4 tok/s (16,4K tokens) y 472,7–474,8 tok/s (21,6K tokens) en RTX 4090 con DFlash2, y 190,9 tok/s sin draft; en GB10, 213,1 tok/s (450 tokens), 175,6 tok/s (18,6K tokens) y 71,1 tok/s sin draft.

## Comparativa con modelos similares

Los benchmarks de calidad frente a otros modelos no están disponibles en la información proporcionada, por lo que la comparativa se limita a alternativas del propio linaje y a nivel de tamaño y contexto.

| Modelo | Parámetros | Contexto | Formato y licencia | Disponibilidad |
|---|---|---|---|---|
| vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw | ~35B totales / ~3B activos (MoE) | 262 144 | EXL3 3,27 bpw safetensors, Apache 2.0 | 157 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (BF16 de origen) | ~35B totales / ~3B activos (MoE) | 262 144 | BF16 Transformers, Apache 2.0 | Repositorio upstream público |
| Cuantizaciones GGUF habituales del mismo base | ~35B totales | Limitado por RAM según configuración | GGUF, Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado: no es posible reproducir la receta de cuantización ni auditar cómo se asignan las precisiones por tensor.
- El acuerdo top-1 del 91,06 % y una KLD media de 0,0581 implican una divergencia medible frente al BF16; en tareas sensibles a tokens exactos (código, matemáticas, extracción estructurada) conviene validar contra el modelo original.
- El sidecar `ngram_embedding.safetensors` de 38,15 GiB en BF16 es mayor que los propios pesos en GPU; en equipos sin NVMe rápido o sin 64 GB de RAM la latencia puede degradarse, y el repo completo ocupa 58,4 GB.
- La ficha no declara soporte explícito de tool calling, modo agente ni modo de pensamiento; no deben asumirse en producción sin verificación previa.
- Idiomas: se declara inglés y multilingüe, pero no hay lista cerrada de idiomas ni evaluación de calidad por idioma; el castellano no está confirmado explícitamente.
- La cuantización solo toca tensores lineales residentes en GPU; el resto de la arquitectura (ViT, tabla n-gram, estado recurrente GDN) proviene del upstream y hereda sus sesgos y riesgos de alucinación.
- Requiere la librería `exllamav3` y un kernel que lea las etiquetas `K` de cada tensor de trellis; ecosistemas de despliegue estándar (vLLM, TGI, Ollama) no están confirmados para este paquete.
- Los parámetros totales y activos no están verificados en el recuento del repositorio; las cifras de VRAM de la ficha están medidas con la configuración reportada y pueden variar según el servidor.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recetario de servicio (DGX Spark y RTX 4090): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
- Revisión del modelo base (commit de referencia): `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Revisión de la cabeza MTP (MTP update 1207): `e45bb9529f2e`
