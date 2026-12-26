# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantización weight-only en formato NVFP4 (`W4A16_NVFP4`) del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer MoE de 30.000 millones de parámetros totales y unos 3.000 millones activos por token, afinado para instrucciones y conversación, con licencia Apache 2.0. La cuantización reduce el repo de 61,067 GB en BF16 a 18,094 GB repartidos en cuatro shards, manteniendo en BF16/FP32 la atención, los routers, los embeddings, las normalizaciones y `lm_head`, y aplicando FP4 con grupos de 16 a los expertos enrutados del MoE.

La relevancia de esta ficha es práctica: permite ejecutar un MoE de clase 30B en GPUs con poca VRAM o en plataformas con memoria compartida CPU/GPU (el autor lo valida en una NVIDIA DGX Spark con 128 GB unificados) mediante el backend `modelopt` de vLLM, con una pérdida de calidad medida frente a BF16 de 0,02747 de KL media y un 93,87 % de acuerdo top-1 sobre ventanas de 512 tokens. Es una opción intermedia entre BF16 (61 GB) y cuantizaciones más agresivas de 4 bits no NVFP4, pensada para despliegue en producción con tool calling y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_moe`) con cuantización weight-only NVFP4 |
| Parametros totales | ~30B (según el nombre del modelo base; recuento del repo sin verificar) |
| Parametros activos | ~3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 32.768 tokens documentado en el ejemplo de `vllm serve`; no se indica el máximo nativo |
| Tipos de cuantizacion | NVFP4 W4A16 con escalas de grupo de 16 en expertos MoE; atención, routers, embeddings, norms y `lm_head` en BF16/FP32; etiquetado también como 8-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato NVIDIA ModelOpt, 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3-30B-A3B-Instruct-2507` (revisión `0d7cf23991f4`) y conserva su arquitectura MoE del tipo `qwen3_moe`: bloques transformer con capas de atención y capas feed-forward sustituidas por mezcla de expertos con router, donde solo una fracción pequeña de los 30B parámetros se activa por token (~3B). Xylolabs no ha reentrenado el modelo: aplica cuantización post-entrenamiento con NVIDIA ModelOpt, manteniendo las capas sensibles (atención, routers, embeddings, normalizaciones y cabeza de salida) en BF16/FP32 y cuantizando únicamente los expertos enrutados a FP4 con escalas por grupo de 16.

La versión de pesos actual es la del 22 de diciembre de 2026, que sustituyó a la anterior para que las capas que vLLM fusiona compartan una única escala. No hay información en la model card sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineación (RLHF/DPO) del modelo base; tampoco se describe ninguna innovación técnica adicional más allá de la propia cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a instrucciones (`Instruct-2507`).
- Razonamiento y matemáticas en el dominio del modelo base (no se publican evaluaciones concretas en esta ficha).
- Generación y edición de código, incluido soporte de programación con agentes (el README muestra un `prompt` listo para lanzar el modelo en vLLM desde un agente de código).
- Tool calling y function calling heredados del modelo Qwen3 instructivo.
- Ejecución de flujos multi-paso y razonamiento encadenado con contexto largo (hasta 32.768 tokens en la configuración recomendada).
- Capacidades multilingües: no disponibles en esta ficha (los idiomas no están listados).
- Capacidades de visión o audio: no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas gracias a la ventana de 32.768 tokens y a su formato instructivo, con coste de memoria reducido a 18 GB al servirse en vLLM con `--quantization modelopt`.
- Agentes de código en producción: el soporte de tool calling y el tamaño reducido permiten alojarlo en una GPU dedicada o compartida, integrándolo en pipelines de CI/CD para revisión de código, generación de parches o explicación de diffs.
- Razonamiento asistido en documentación técnica: ingestas de hasta 32k tokens permiten resumir manuales, informes o documentación de API manteniendo coherencia de contexto.
- Despliegue edge o en estaciones de trabajo con memoria unificada: el autor valida el ejemplo en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, un caso típico de equipos con memoria CPU/GPU compartida.
- Enrutamiento y clasificación con salida estructurada: el modelo puede servir como backend de una API compatible con endpooints (tags `endpoints_compatible`), generando respuestas JSON a través de tool calling.
- Prototipado de asistentes sobre conocimiento corporativo: al bajar de 61 GB a 18 GB, se pueden levantar instancias paralelas en un mismo nodo para A/B testing o evaluación offline.
- Evaluación comparativa de cuantizaciones: útil para equipos que quieren medir el impacto de NVFP4 frente a BF16 antes de mover su carga de producción, usando las métricas de KL y top-1 publicadas.

## Benchmarks y rendimiento

Cuantización frente a BF16 medida por el autor (80 ventanas WikiText-2, 39 de chat y 40 hold-out, ventanas de 512 tokens, con las escalas que aplica vLLM):

| Metrica | Valor |
|---|---|
| Tamano | 18,09 GB |
| WikiText-2 KL | 0,02448 |
| Chat KL | 0,03352 |
| Held-out KL | 0,02440 |
| Mean KL | 0,02747 |
| Top-1 agreement con BF16 | 93,87 % |
| Respuestas correctas | 6/7 (BF16: 6/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Variante | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---|
| Xylolabs NVFP4 | 10,0 | 9,4 |
| BF16 | 9,8 | 9,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB de pesos en NVFP4 más overhead de activaciones, KV cache y buffers de vLLM; el autor recomienda `--gpu-memory-utilization 0.8` en una DGX Spark, lo que sugiere margen para entornos con memoria unificada de 128 GB.
- GPU recomendadas: el ejemplo validado es NVIDIA DGX Spark; por la naturaleza NVFP4, se esperan GPUs Blackwell (serie B100/B200/RTX 50) para aceleración nativa. No se han confirmado otras GPU en la información disponible.
- ¿Cabe en consumer GPU?: no disponible de forma explícita; con 18 GB de pesos no cabría en GPUs consumer con 16 GB o menos sin offload, y encajaría en modelos con 24 GB o más si el backend soporta NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt` (validado en `vllm 0.35.0rc1.dev1031`), según la guía del Model Zoo de Xylolabs. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | ~30B totales / ~3B activos | hasta 32.768 tokens en el ejemplo | NVFP4 ModelOpt, 18,09 GB | Apache 2.0 | Mean KL 0,02747 vs BF16; top-1 93,87 % |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | ~30B totales / ~3B activos | no disponible en esta ficha | BF16 safetensors, 61,067 GB | Apache 2.0 | Referencia (baseline) |
| NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4 | ~30B totales / ~3B activos | no disponible | NVFP4 con escalas separadas en 5.720 grupos fusionadas por vLLM | Apache 2.0 (asumida igual al base) | Citado por Xylolabs como comparación; valores concretos no disponibles |

No se han proporcionado otros modelos comparables (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en esta ficha; al derivar de Qwen3-30B-A3B-Instruct-2507, hereda los del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas para esta cuantización.
- Dependencia del backend: el formato NVFP4 de ModelOpt requiere un runtime que soporte esa cuantización (vLLM con `--quantization modelopt`); no es portable a llama.cpp u otros motores sin reconversión.
- Pérdida de calidad: frente a BF16, la cuantización introduce una KL media de 0,02747 y un 6,13 % de desacuerdo top-1; en tareas sensibles a la precisión numérica conviene validar antes de sustituir BF16 en producción.
- Contexto: la longitud documentada (32.768 tokens) es la que usa el ejemplo de `vllm serve`, no necesariamente el máximo nativo del modelo base.
- Repositorio en evolución: el 22 de diciembre de 2026 se sustituyeron los pesos para que las capas fusionadas por vLLM compartieran una única escala; conviene fijar una revisión concreta del repo.
- Idiomas soportados no documentados en esta ficha; la calidad en castellano no se puede garantizar a partir de la información disponible.
- Licencia Apache 2.0 con obligaciones de atribución: revisar `LICENSE`, `NOTICE` y `MANIFEST` del repo antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-instruct-2507-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Ficheros de benchmarks: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el repositorio de Hugging Face)
- Cuantización NVFP4 alternativa citada: NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4 (en Hugging Face)
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
