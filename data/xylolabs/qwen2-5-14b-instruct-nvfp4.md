# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen/Qwen2.5-14B-Instruct de Alibaba, publicada por Xylolabs. El objetivo es reducir el peso del modelo a 10,55 GB (repartidos en 3 shards safetensors) manteniendo las capas mas sensibles, como `embed_tokens`, `lm_head` y las layer norms, en BF16. La cuantizacion se ha realizado con ModelOpt en el esquema W4A16_NVFP4, es decir, pesos de 4 bits con activaciones en 16 bits.

El modelo resuelve el problema de servir un LLM de aproximadamente 14 mil millones de parametros en hardware limitado con una perdida de precision moderada: segun la model card, la divergencia KL media frente a BF16 es de 0,04863 y la concordancia top-1 del 92,42% sobre ventanas de 512 tokens. Es relevante ahora porque NVFP4 permite desplegar modelos de talla media en GPUs Hopper con vLLM 0.35.0 sin recaer en formatos heredados como INT4 o GPTQ, manteniendo soporte nativo de `transformers` y compatibilidad con endpoints.

La arquitectura subyacente es Qwen2, un transformer decoder-only con 14B parametros, ventana de contexto declarada de 32.768 tokens en el comando de ejemplo de vLLM y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | No disponible de forma verificada; modelo base de 14B (Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponibles en la ficha; heredados del modelo base Qwen2.5-14B-Instruct |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,55 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `Qwen/Qwen2.5-14B-Instruct` (revision `cf98f3b3bb`) mediante ModelOpt con el esquema W4A16_NVFP4. No se ha realizado un reentrenamiento desde cero: se parte de los pesos del modelo base y se aplican escalas de cuantizacion NVFP4, manteniendo en BF16 los tensores mas sensibles a la cuantizacion (`embed_tokens`, `lm_head` y layer norms). El modelo ocupa 10,55 GB en 3 shards.

La model card indica que el 22 de diciembre de 2026 se reemplazaron los tres shards para que las capas que vLLM fusiona compartan una unica escala. No se documentan detalles sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, ya que se trata de una cuantizacion derivada del modelo base. La innovacion tecnica principal es el uso de NVFP4 con escalas compatibles con las fusiones de capas de vLLM, lo que permite ejecutar el modelo con `--quantization modelopt_fp4`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas heredados del modelo base (no se enumeran idiomas en la ficha).
- Razonamiento y respuesta a instrucciones (variante Instruct).
- Generacion de codigo y matematiicas, heredadas del Qwen2.5-14B-Instruct.
- Tool calling y function calling, heredados del modelo base, segun el estandar de Qwen2.5.
- Soporte para agentes y razonamiento multi-paso (capacidad declarada del modelo base, no verificada en esta ficha).
- Compatible con endpoints y text-generation-inference segun las etiquetas del repositorio.
- Sin capacidades de vision ni audio declaradas en la ficha.

## Casos de uso

- Servicio de chat en produccion con vLLM: el modelo se levanta con `vllm serve Xylolabs/Qwen2.5-14B-Instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768` sobre una GPU NVIDIA H200, ocupando 10,55 GB de pesos frente a los ~28 GB en BF16.
- Asistentes de codigo integrados en pipelines de CI/CD: al heredar las capacidades del Qwen2.5-14B-Instruct y soportar tool calling, puede usarse para revision automatica de pull requests o generacion de parches en fases de build.
- Agentes multi-paso con contexto largo: la ventana de 32.768 tokens permite mantener historiales extensos de conversacion o documentos de referencia en tareas de investigacion asistida.
- Despliegue en hardware Hopper con memoria limitada: al requerir 10,55 GB de pesos, puede convivir con otros servicios en una H200 o una H100 con margen amplio para cache KV.
- Evaluacion comparativa de cuantizaciones en investigacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` facilitan la comparacion de KL y concordancia top-1 entre variantes NVFP4.
- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de 32k tokens, adecuado para hilos largos de soporte tecnico.
- Procesamiento de documentos tecnicos: por su capacidad de razonamiento y 32.768 tokens de contexto, sirve para resumir o extraer informacion de especificaciones tecnicas.

## Benchmarks y rendimiento

La model card publica metricas de precision frente al modelo BF16 de referencia sobre 80 ventanas de WikiText-2, 39 de chat y 40 de texto hold-out, todas de 512 tokens.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Hold-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,55 GB | 0,05941 | 0,06635 | 0,02012 | 0,04863 | 92,42% | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad hold-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 6,4 | 8,6 |
| BF16, NVIDIA H200 | - | 5,6 | 8,6 |

La perplejidad del modelo NVFP4 en H200 es un 14% superior a BF16 en WikiText-2 y un 1% superior en texto hold-out. La model card senala que el impacto se concentra en los pasajes donde BF16 predice mejor: en las ocho ventanas con menor perplejidad de BF16 (media 3,8), el archivo NVFP4 obtiene 4,7; en las otras ocho, 8,7 frente a 8,3.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,55 GB de pesos en NVFP4 W4A16; el total con cache KV dependera de la longitud de contexto configurada (hasta 32.768 tokens).
- GPU recomendadas: NVIDIA H200 (la model card indica que el comando de ejemplo arranca en vLLM 0.35.0 sobre una H200); H100 con capacidad NVFP4 compatible.
- GPUs consumer: no disponible; NVFP4 requiere hardware con soporte de FP4 (arquitectura Blackwell o similar) y no se documenta compatibilidad con GPUs consumer tipo RTX 4090.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; compatible con text-generation-inference segun la etiqueta del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---:|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14B (base) | 32.768 | NVFP4 W4A16 | Apache 2.0 | 10,55 GB, 3 shards, modelo base Qwen2.5-14B-Instruct |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | 32.768 | BF16 | Apache 2.0 | Referencia de precision; ~28 GB de pesos |
| Otros modelos de la familia Qwen2.5-14B cuantizados (GPTQ, AWQ) | 14B | 32.768 | INT4 / GPTQ | Apache 2.0 | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible: Mean KL de 0,04863 y 92,42% de concordancia top-1 frente a BF16.
- La perplejidad en WikiText-2 aumenta un 14% respecto a BF16, aunque en texto hold-out la diferencia baja al 1%.
- Los shards se reemplazaron el 22 de diciembre de 2026; descargas anteriores a esa fecha tienen escalas inconsistentes y deben actualizarse.
- La model card no enumera idiomas soportados; la cobertura linguistica depende del modelo base Qwen2.5-14B-Instruct.
- No se documentan sesgos especificos ni tasas de alucinacion para esta cuantizacion.
- Requiere hardware con soporte NVFP4 para aprovechar el formato; en hardware sin FP4 no es probable que sea desplegable de forma nativa (no se documenta fallback).
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el NOTICE y la licencia del modelo base Qwen2.5-14B-Instruct.
- La ficha tiene 593 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-12-13).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
