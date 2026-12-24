# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Mistral-7B-Instruct-v0.3-NVFP4 es una version cuantizada en NVFP4 del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. Emplea el formato NVFP4 (punto flotante de 4 bits con escalas por bloque) generado con ModelOpt en configuracion W4A16: los pesos de las capas lineales se almacenan en 4 bits y la activacion se mantiene en 16 bits, mientras que `embed_tokens`, `lm_head` y las normalizaciones de capa se conservan en BF16.

El repositorio ocupa 4,5 GB en un unico shard, frente a los aproximadamente 14,5 GB de los pesos BF16 originales, lo que facilita el despliegue en GPU con poca memoria o en varias instancias por dispositivo. El modelo mantiene la arquitectura y las capacidades del Mistral-7B-Instruct-v0.3 original: transformer decoder con ventana de contexto de 32.768 tokens y soporte de function calling.

Su relevancia actual radica en que permite servir un modelo instructivo de 7B con perdida de precision muy baja medida frente a BF16 (KL media de 0,02513 y acuerdo top-1 del 93,04% sobre ventanas de 512 tokens) usando vLLM 0.35.0 con el backend `modelopt_fp4`. No obstante, el uso de NVFP4 exige hardware NVIDIA compatible con FP4 (por ejemplo, H200 o DGX Spark segun la informacion del autor), lo que restringe su despliegue a infraestructura concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral-7B-Instruct-v0.3 cuantizado, W4A16 NVFP4) |
| Parametros totales | No disponible (recuento sin verificar en la ficha de Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4,5 GB en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral-7B-Instruct-v0.3: un transformer decoder denso con atencion por ventana deslizante y atencion completa, entrenado originalmente por Mistral AI. Esta version no modifica la topologia, solo cuantiza los pesos lineales a NVFP4 mediante ModelOpt (perfil `W4A16_NVFP4`). Las capas mas sensibles a la cuantizacion (`embed_tokens`, `lm_head` y las normalizaciones de capa) se mantienen en BF16 para preservar la calidad.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset utilizado o numero de muestras) ni sobre el entrenamiento original del modelo base en la informacion proporcionada. El autor indica que la revision de origen es `c170c708c41dac9275d15a8fff4eca08d52bab71` y que el 22 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una misma escala.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (los idiomas concretos no estan listados en la ficha).
- Razonamiento y respuesta a instrucciones, heredados de Mistral-7B-Instruct-v0.3.
- Soporte de function calling y tool calling, incluido en la version v0.3 del modelo base.
- Capacidad de mantener conversaciones multi-turno gracias a la ventana de 32.768 tokens.
- Generacion de codigo y tareas de escritura tecnica, propias de un modelo instructivo de 7B.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para mantener historiales largos de soporte. La cuantizacion NVFP4 reduce el consumo de memoria, permitiendo servir varias instancias en una misma GPU.
- Asistentes de codigo integrados en IDE o pipelines de CI/CD: el soporte de function calling permite invocar herramientas y ejecutar tareas de generacion de codigo en produccion con una huella de memoria de unos 4,5 GB de pesos.
- Despliegue en GPU de gama profesional con memoria limitada: al ocupar 4,5 GB en disco, puede cargarse en GPUs con 16-24 GB de VRAM junto con el KV cache, siempre que el hardware soporte NVFP4 via vLLM.
- Prototipado rapido de aplicaciones conversacionales: el modelo se sirve con un solo comando de vLLM (`vllm serve ... --quantization modelopt_fp4`), lo que simplifica la puesta en marcha en entornos de desarrollo.
- Sistemas de resumen y extraccion de informacion sobre documentos extensos: la ventana de 32.768 tokens permite procesar contratos, informes o articulos largos en una sola pasada.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas de KL y perplejidad frente a BF16, lo que lo convierte en un punto de referencia para estudiar el impacto de NVFP4 en modelos instructivos de 7B.
- Backend de agentes con multiples pasos: combinando function calling y contexto largo, puede encadenar llamadas a herramientas en flujos de automatizacion de tareas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens:

| Metrica | Valor NVFP4 | Valor BF16 |
|---|---:|---:|
| Tamano | 4,46 GB | No disponible |
| KL WikiText-2 | 0,02199 | No disponible |
| KL Chat | 0,02519 | No disponible |
| KL Held-out | 0,02820 | No disponible |
| KL media | 0,02513 | No disponible |
| Acuerdo top-1 | 93,04% | No disponible |
| Respuestas correctas | 6/7 | No disponible |
| Perplejidad WikiText-2 (H200) | 9,8 | 9,9 |
| Perplejidad Held-out (H200) | 5,5 | 5,5 |
| Perplejidad WikiText-2 (DGX Spark) | 9,8 | 9,9 |
| Perplejidad Held-out (DGX Spark) | 5,6 | 5,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 4,5 GB para los pesos mas el KV cache. Con contexto de 32.768 tokens, el KV cache anade varios GB adicionales, por lo que se recomienda un minimo de 16 GB de VRAM para uso practico y 24 GB o mas para contextos largos.
- GPU recomendadas: NVIDIA H200 (configuracion validada por el autor con vLLM 0.35.0) y NVIDIA DGX Spark (tambien medida en las tablas). Se requiere hardware con soporte nativo de NVFP4 (arquitectura Blackwell o superior).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU Ampere/Ada, ya que el formato NVFP4 depende de instrucciones especificas de hardware.
- Despliegue: vLLM 0.35.0 con el flag `--quantization modelopt_fp4`. No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Unicamente se confirma que el modelo arranca en vLLM 0.35.0 sobre una NVIDIA H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-NVFP4 (este) | No verificado (base de 7B) | 32.768 | NVFP4 W4A16 | 9,8 | Apache 2.0 | Hugging Face, requiere hardware NVFP4 |
| Mistral-7B-Instruct-v0.3 (BF16) | 7.241 millones | 32.768 | BF16 | 9,9 | Apache 2.0 | Hugging Face, universal |
| Mistral-7B-Instruct-v0.3-GGUF (Q4_K_M) | 7.241 millones | 32.768 | Q4_K_M (4 bits) | No disponible | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| Mistral-7B-Instruct-v0.3-AWQ | 7.241 millones | 32.768 | AWQ 4 bits | No disponible | Apache 2.0 | Hugging Face, vLLM |

El valor principal de la version NVFP4 frente a otras cuantizaciones es la fidelidad medida (perplejidad casi identica a BF16 y KL media de 0,02513), a cambio de una dependencia estricta de hardware NVIDIA con soporte FP4.

## Limitaciones y advertencias

- Hardware restringido: NVFP4 solo funciona en GPUs NVIDIA compatibles (H200, DGX Spark u otras con soporte FP4). En hardware anterior puede no cargarse o degradar el rendimiento.
- Idioma: la ficha de Hugging Face no declara los idiomas soportados, por lo que no se puede garantizar el rendimiento fuera del ingles sin evaluacion previa.
- Sesgos y alucinaciones: heredados del modelo base. La cuantizacion introduce una ligera degradacion (KL media de 0,02513 y acuerdo top-1 del 93,04%), lo que puede incrementar errores en tareas sensibles.
- Sin benchmarks estandar: no hay resultados publicados de MMLU, HumanEval o GSM8K para esta cuantizacion concreta; las metricas disponibles son de fidelidad frente a BF16.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar los archivos LICENSE y NOTICE del repositorio, asi como los terminos del modelo base.
- El recuento de parametros en la ficha de Hugging Face no esta verificado y no debe usarse para estimar VRAM.
- Actualizacion reciente de pesos (22 de diciembre de 2026): los resultados publicados corresponden a esa revision; conviene fijar la revision del repositorio en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
