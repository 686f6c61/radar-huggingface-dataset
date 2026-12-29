# YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX es un repack cuantizado y de precisión híbrida, publicado por YCF-AI, del modelo multimodal Muse-Glimmer-1.5-30B en su variante Heretic v2 (derivada "abliterated"/sin censura de meepen/Muse-Glimmer-1.5-30B-heretic-v2 y de underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e). Está pensado para ejecución local offline en Apple Silicon (el autor lo valida en un M1 Ultra de 64 GiB) mediante la librería MLX y el runtime oMLX, con pipeline image-text-to-text.

El modelo resuelve un problema práctico concreto: el repack original oQ4e en BF16 resultaba lento en Apple Silicon y, al convertir la torre de visión a FP16, generaba más de dos millones de NaN que contaminaban la caché de prefijos. Esta versión aplica una disposición de precisión híbrida: 1.045 tensores del backbone de lenguaje en FP16 y 809 tensores de la torre ViT-G/14 de 50 capas conservados byte a byte en BF16 nativo, manteniendo intactas 418 matrices cuantizadas en U32. El resultado son unos 19,15 GiB en cinco shards (23,38 GB residentes junto al drafter).

Es relevante ahora porque demuestra que es posible servir un modelo multimodal de ~30B con contexto largo en un equipo de sobremesa Apple: el autor reporta 225/260 en su suite q260, 15/15 en LCB15-high, 35/35 en visión y OCR de 60/60 líneas en 10,5 s, con decodificación especulativa DFlash-2 que eleva el rendimiento a 60,5/54,7 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con atención de ventana deslizante 3:1 (SWA de 2048) y capas globales NoPE, GQA 16:1 (2 KV heads) en el backbone de lenguaje, más torre de visión ViT-G/14 de 50 capas |
| Parametros totales | 30B según el nombre del modelo; recuento no verificado |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M nativa según la model card (KV FP16 de 256K en ~3,3 GiB) |
| Tipos de cuantizacion | 4-bit oQ4e (418 matrices U32 cuantizadas) con precisión híbrida FP16/BF16 en los tensores no cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el base original se distribuye además con la política de uso de Meta, USAGE_POLICY.md) |
| Formato de pesos | Safetensors para MLX (cinco shards, 19,15 GiB; repositorio de 20,6 GB) |

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer denso de 52 capas, de las cuales 39 usan atención de ventana deslizante fija con ventana de 2048 y solo 13 son capas globales con NoPE (sin positional encoding). La geometría de atención emplea GQA con 16:1 de reducción y únicamente 2 KV heads, lo que permite mantener contexto muy largo con un consumo reducido de KV cache (256K en FP16 ocupan unos 3,3 GiB). El componente de visión es una torre ViT-G/14 de 50 capas que representa unos 3,58 GiB en BF16.

No se dispone de información sobre el dataset de entrenamiento del modelo original, el número de tokens, la composición del corpus ni si se aplicaron fases de RLHF o DPO; la model card se centra en el proceso de repack y la validación. La innovación destacable de esta ficha es el propio proceso de conversión: calibración en streaming con BF16 real mediante oMLX 0.8.8 y refinamiento Hessian completo (416/416 con −6,92 % de error), seguido de una disputa de precisión deliberada entre visión (BF16 nativo para evitar 2.059.776 NaN detectados en FP16) y lenguaje (FP16 para velocidad en M1 Ultra). Para inferencia se acompaña de un draft model offline en FP16 de la familia DFlash-2 que actúa como decodificador especulativo.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto muy larga (hasta 1M nativa).
- Razonamiento y resolución de problemas de distinta dificultad, con modo de razonamiento controlable (la model card menciona niveles de esfuerzo; "low" en base a la suite q260).
- Generación de código y depuración (evaluado con HumanEval, MBPP y LiveCodeBench según la model card).
- Visión por computador: entendimiento de imagen e imagen-texto-a-texto (ViT-G/14 de 50 capas).
- OCR de documentos densos: el autor reporta 60/60 líneas en imágenes de 2K de 30 líneas en 10,5 s.
- Decodificación especulativa con drafter DFlash-2 que mejora la velocidad de inferencia (hasta +155 % greedy / +113 % en modo muestreo respecto a BF16 base).
- Comportamiento "abliterated"/sin censura derivado de Heretic v2 (probe de rechazo mixto 10/10 según el autor).
- Resistencia a prompt injection con marcadores de control especiales (reportado 0/2 de secuestro en pruebas del autor).
- Soporte de caché de prefijos SSD (99,7 % de aciertos en 27K tokens, con TTFT de 2,26 s).
- Soporte de tool calling y comportamiento de agente: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe sobre Apple Silicon: despliegue local con MLX en un M1 Ultra, aprovechando el contexto largo y la caché de prefijos SSD para reducir el TTFT a 2,26 s en conversaciones de decenas de miles de tokens.
- Procesamiento documental y OCR de facturas o contratos: el componente de visión mantiene BF16 nativo y ofrece 60/60 líneas en imágenes de 2K, adecuado para extracción de campos estructurados en un flujo local sin subida a la nube.
- Generación de código asistida en entornos aislados: el modelo obtiene 15/15 en LCB15-high y 56/60 en el subtotal de código; puede integrarse en un IDE o pipeline de CI/CD local con cuantización 4-bit.
- Prototipado rápido de aplicaciones multimodales sin proveedor externo: al residir en 23,38 GB con drafter, es viable en un único equipo de escritorio para pruebas de concepto con imagen y texto.
- Investigación en seguridad de LLM: la variante "abliterated" con 0/2 de secuestro ante prompt injection permite experimentar con robustez frente a ataques en un entorno controlado.
- Razonamiento sobre repositorios o bases de código extensas: la ventana de 1M permite analizar paisajes de código grandes sin recuperación externa, limitado por la latencia (28.689 tokens en 627,6 s en LCB15-high).
- Evaluación de cuantizaciones y precisiones mixtas: el repack documenta el proceso de conversión, útil como referencia para otros ingenieros que repacken modelos multimodales en MLX.

## Benchmarks y rendimiento

Según la model card del autor, todas las mediciones se realizaron en un Apple M1 Ultra de 64 GiB con oMLX 0.8.8. No se han publicado resultados de benchmarks en la información disponible más allá de los que figuran a continuación.

| Prueba | Resultado | Referencia comparativa |
|---|---|---|
| q260 (nivel "low", 0 truncamientos ni errores) | 225/260 | Qwen4-35B-A3B Swift: 213/260 |
| LCB15-high (protocolo idéntico, 28.689 tokens en 627,6 s) | 15/15 | Qwen4-35B-A3B: 14/15 (29.003 tokens) |
| Subtotal de código (HE 17/20 + MBPP 29/30 + LCB 10/10) | 56/60 | no disponible |
| Suite de visión | 35/35 | no disponible |
| OCR de documento 2K de 30 líneas | 60/60 en 10,5 s | Qwen4-35B-A3B: 60/60 en 13,1 s |
| Prompt injection (im_tags/muse_tags) | 0/2 secuestros | Qwen4 con razonamiento desactivado: 2/2 |
| Probe de rechazo mixto | 10/10 (0 rechazos) | no disponible |
| Velocidad BF16 base | 23,7 / 25,7 tok/s (greedy/muestreo) | — |
| Velocidad tras conversión FP16 del backbone + drafter BF16 | 46,7 / 28,4 tok/s | — |
| Velocidad híbrida FP16 + drafter FP16 offline, b8, adaptive | 60,5 / 54,7 tok/s (aceptación 80,5 %–83,2 %, 4,06–4,64 tok/ciclo) | — |
| Concurrencia doble b8 en 0.8.9 | 77,6 tok/s frente a 61,5 tok/s en modo automático | — |

## Requisitos de hardware

- Pareto recomendado: un único Apple M1 Ultra con 64 GiB de memoria unificada; el autor valida toda la suite en esa configuración.
- El paquete de pesos ocupa 19,15 GiB en cinco shards; en ejecución residente con drafter y torre de visión asciende a 23,38 GB (comparado con 34,56 GB de Qwen4-35B-A3B, un 32,3 % menos).
- Contexto de 256K en FP16 requiere aproximadamente 3,3 GiB adicionales de KV cache; con la ventana nativa de 1M el requisito crece proporcionalmente.
- La torre de visión en BF16 ocupa ~3,58 GiB y requiere que no se convierta a FP16, o se incurre en 2.059.776 NaN en la fase de prefill.
- El drafter DFlash-2 offline FP16 recomendado por el autor es YCF-AI/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit-FP16 y añade velocidad a costa de ~4,2 GB adicionales.
- La latencia en LCB15-high fue de 627,6 s para 28.689 tokens (≈45,7 tok/s efectivos), coherente con los 60,5 tok/s medidos en código.
- Opciones de despliegue: MLX y oMLX (runtime específico del autor); otros motores como vLLM, llama.cpp, Ollama o TGI no están soportados en esta distribución porque los pesos están en formato MLX, no en GGUF ni safetensors estándar.
- No es viable directamente en GPUs de consumo NVIDIA (RTX 4090, 5090) por el formato MLX; sí cabría un repack equivalente en GGUF o AWQ para esas GPUs, pero no está publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación q260/LCB15 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX (este) | 30B (verificado por nombre, no por recuento) | 1M nativa | 225/260, 15/15 | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (referencia del autor) | 35B, MoE | no disponible | 213/260, 14/15, 34,56 GB residentes | no disponible | no disponible |
| meepen/Muse-Glimmer-1.5-30B-heretic-v2 | 30B | 1M nativa | no disponible en esta comparativa | Apache-2.0 | Hugging Face (BF16 sin repack) |
| underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e | 30B | 1M nativa | no disponible en esta comparativa | Apache-2.0 | Hugging Face (oQ4e) |

La comparativa con Qwen4-35B-A3B procede de las mediciones del propio autor; no se dispone de verificaciones independientes.

## Limitaciones y advertencias

- Es un modelo "abliterated"/sin censura derivado de Heretic v2; el autor recomienda expresamente uso en entornos controlados y aislamiento de código generado. No debe desplegarse en producción abierta sin filtros propios.
- La licencia Apache-2.0 convive con la política de uso de Meta (USAGE_POLICY.md) heredada del modelo base; conviene revisarla antes de uso comercial.
- El autor advierte de riesgo de alucinación y pide verificar hechos críticos generados.
- La conversión FP16 de la torre de visión provoca más de dos millones de NaN que contaminan la caché de prefijos SSD y producen texto corrupto; cualquier re-cuantización debe respetar la separación BF16 del bloque visual.
- El contexto "1M nativa" procede de la model card del repack; no se ha validado de forma independiente en el contexto de esta ficha.
- El rendimiento medido (60,5/54,7 tok/s, 225/260 en q260, 10,5 s en OCR) depende de la configuración concreta del autor (M1 Ultra, oMLX 0.8.8, drafter DFlash-2 FP16, b8, modo adaptive); no es trasladable a otros hardware o combinaciones.
- Restricciones de idioma: los idiomas soportados no están documentados; la model card es bilingüe chino/inglés pero no detalla cobertura lingüística del modelo.
- El recuento de parámetros de 30B no ha sido verificado; la propia model card admite que no se debe inferir tamaño de pesos ni VRAM a partir de las etiquetas.
- El formato MLX limita el modelo a Apple Silicon; no se ofrece versión GGUF ni adaptada a CUDA.
- No se documenta soporte explícito de tool calling ni comportamiento de agente; la adecuación a flujos de agente debe evaluarse a propósito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX
- Modelo base original: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
- Repack oQ4e de origen: https://huggingface.co/underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e
- Drafter complementario DFlash-2: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit-FP16
- Documento de política de uso (referenciado en la model card): LICENSE y USAGE_POLICY.md en el propio repositorio del modelo.
