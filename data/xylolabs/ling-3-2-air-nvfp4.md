# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs. Se trata de un transformer de tipo MoE (Mixture of Experts) con capacidades de visión y lenguaje (pipeline image-text-to-text), que mantiene el esquema de atención KDA y Gated MLA del modelo original. La cuantización afecta exclusivamente a las proyecciones de los expertos enrutados del MoE, dejando en BF16 sin pérdida el codificador visual, el proyector, las capas densas iniciales, la atención y el `lm_head`.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño (127.920.654.544 parámetros totales, 77,89 GB de pesos) con un formato de 4 bits compatible con vLLM y `compressed-tensors`. La innovación principal es el uso de Full-Hessian Block-OBS combinado con GPTQ intra-bloque y escalas globales unificadas por experto, lo que reduce el error de cuantización frente a una cuantización RTN del mismo tamaño.

Es relevante ahora porque permite servir un modelo de ~128 mil millones de parámetros con pesos de 4 bits (grupo 16, FP4 E2M1 con escalas FP8 E4M3) en infraestructura de GPU moderna, manteniendo una fidelidad alta respecto al checkpoint BF16 original según las métricas de KL y top-1 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con atención KDA y Gated MLA |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo 16, FP4 E2M1 con escalas FP8 E4M3); W4A16 y W4A4; resto de tensores en BF16 |
| Idiomas soportados | no disponible (calibración bilingüe según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (17 shards, `compressed-tensors` `nvfp4-pack-quantized`); también GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 512 expertos enrutados por capa en las capas 2 a 41, más una capa MTP (layer 42). La arquitectura combina atención KDA y Gated MLA, un codificador visual con proyector (333 tensores que se mantienen en BF16), capas densas 0 y 1, expertos compartidos, routers, embeddings y `lm_head`. Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: no se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre su composición de dataset o etapas de RLHF/DPO.

La innovación técnica está en el proceso de cuantización: las 62.976 proyecciones de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) se calibran con Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, shrinkage empírico-bayesiano ponderado por hits para expertos poco activados, refit Gauss-Seidel de escalas FP8 E4M3 y descenso por coordenadas E2M1 sobre 128 x 1024 tokens de calibración bilingües. Se usan escalas globales unificadas por experto (`w1_weight_global_scale == w3_weight_global_scale`) para compatibilidad exacta con FusedMoE de vLLM. El autor reporta una reducción del 57,67% en Hessian-MSE frente a RTN.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Capacidades multilingües (idiomas exactos no disponibles; calibración bilingüe).
- Compatibilidad con tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking, visión o audio especiales: solo visión confirmada por el pipeline; otros no disponibles.

## Casos de uso

- Asistente multimodal conversacional: el modelo acepta imagen y texto y genera respuestas, adecuado para interfaces de atención al cliente que reciben capturas o documentos escaneados.
- Análisis de documentos con imágenes: extracción y descripción de contenido visual combinado con texto en flujos de digitalización.
- Despliegue en producción con vLLM: al estar empaquetado en `compressed-tensors` y soportar `--trust-remote-code`, se integra directamente en servidores vLLM existentes sin conversión adicional.
- Servicio de inferencia con memoria reducida: los pesos en 4 bits (77,89 GB) permiten servir un MoE de ~128B en GPUs con menos VRAM que el checkpoint BF16 equivalente.
- Evaluación de fidelidad de cuantización: útil como referencia para comparar técnicas de cuantización NVFP4 (W4A16 frente a W4A4) con métricas KL y top-1 publicadas.
- Prototipado de pipelines imagen-texto: gracias a la licencia MIT y al formato estándar de transformers, sirve para experimentación académica y comercial sin restricciones de licencia.
- Benchmarking de infraestructura: permite medir throughput y latencia de un MoE multimodal cuantizado en hardware con soporte FP4.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente al checkpoint BF16 completo (control self-KL 0.000000), sobre WikiText-2, Chat y Held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 77,89 GB | 0,063899 | 90,82% | 0,023379 | 94,62% | 0,031913 | 92,73% | 0,039730 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 77,89 GB | 0,116903 | 87,78% | 0,045701 | 92,86% | 0,061222 | 90,07% | 0,074609 | 6/7 |
| RTN NVFP4 (W4A16) | 77,89 GB | 0,074006 | 90,07% | 0,036533 | 93,28% | 0,042286 | 92,03% | 0,050942 | no disponible |
| RTN NVFP4 (W4A4) | 77,89 GB | 0,130589 | 86,80% | 0,055889 | 91,84% | 0,071427 | 89,35% | 0,085969 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 77,89 GB; con overhead de activaciones y caché KV se recomienda al menos 96-120 GB de VRAM para W4A16, y algo más para W4A4.
- GPU recomendadas: H100 (80 GB) requiere tensor parallelism de al menos 2 GPUs; A100 80 GB igualmente con TP≥2; GPUs con soporte nativo FP4 (Blackwell, B200) son las más adecuadas.
- Cabe en consumer GPU: no de forma individual; una RTX 4090 (24 GB) no puede alojar los pesos completos. Se necesitaría un clúster multi-GPU o descarga parcial de expertos.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`); también existe build GGUF para llama.cpp/Ollama en repo separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-NVFP4 (este) | 127,9B | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face |
| Ling-3.2-air (base) | 127,9B | no disponible | BF16 / FP8 bloque-128 | MIT | Hugging Face |
| Ling-3.2-air-GGUF | 127,9B | no disponible | GGUF (varias) | MIT | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el Mean KL de 0,039730 (W4A16) y 0,074609 (W4A4) implica divergencia respecto al BF16, con top-1 de 90,82% y 87,78% respectivamente.
- W4A4 presenta mayor pérdida de fidelidad que W4A16; para tareas sensibles se recomienda W4A16.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en la información disponible.
- Idiomas soportados no documentados; la calibración es bilingüe, lo que puede afectar a idiomas no cubiertos.
- Longitud de contexto no documentada; verificar en la model card del modelo base antes de usarlo en producción.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario debe cumplir las condiciones del modelo base.
- Requiere `--trust-remote-code` por el código personalizado (`custom_code`), lo que implica ejecutar código del repositorio.
- El repo tiene 0 descargas y 0 likes; validación comunitaria inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Build GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repo)
- CSV de precisión: accuracy-by-size.csv (en el repo)
