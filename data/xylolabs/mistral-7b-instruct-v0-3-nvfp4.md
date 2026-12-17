# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Mistral-7B-Instruct-v0.3-NVFP4 es una version cuantizada en formato NVFP4 (4 bits, esquema W4A16) del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. El objetivo es reducir el peso del checkpoint a 4,463 GB (un unico shard) manteniendo los pesos en BF16 para `embed_tokens`, `lm_head` y las normalizaciones de capa, de modo que la inferencia pueda ejecutarse en GPUs con soporte nativo de NVFP4 (arquitectura Blackwell) o mediante kernels compatibles.

La cuantizacion se ha realizado con ModelOpt en el esquema `W4A16_NVFP4`: pesos en FP4 y activaciones en 16 bits. El modelo conserva la licencia Apache 2.0 del modelo base y la revision de origen `c170c708c4`. Es relevante porque permite desplegar un modelo instructivo de 7 mil millones de parametros con un footprint de memoria muy reducido, a costa de una perdida de fidelidad medible pero acotada (KL media de 0,0143 en WikiText-2 y 94,74 % de coincidencia top-1 frente a BF16).

Al tratarse de una cuantizacion derivada, sus capacidades funcionales son las del modelo base: generacion de texto conversacional, razonamiento, codigo, matematicas y soporte multilingue, con una ventana de contexto de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base tiene 7,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (segun el modelo base) |
| Tipos de cuantizacion | NVFP4, esquema W4A16 (pesos FP4, activaciones 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base soporta principalmente ingles, frances, aleman, espanol e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4,463 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Mistral-7B-Instruct-v0.3 (`c170c708c41dac9275d15a8fff4eca08d52bab71`). La arquitectura subyacente es un transformer decoder-only de 7,24 mil millones de parametros con Grouped-Query Attention, ventana deslizante y RoPE, entrenado por Mistral AI con datos de instrucciones y ajuste conversacional. No se ha realizado ningun entrenamiento adicional en esta version: se trata exclusivamente de un proceso de cuantizacion post-entrenamiento.

La cuantizacion se ejecuto con ModelOpt en el esquema `W4A16_NVFP4`, que almacena los pesos en FP4 con escalas por bloque y mantiene las activaciones en 16 bits. Las capas `embed_tokens`, `lm_head` y las normalizaciones de capa se conservan en BF16 para preservar la precision en las partes mas sensibles del modelo. El resultado es un unico shard safetensors de 4,463 GB, aproximadamente un 40 % del tamano del checkpoint BF16 original.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat instructivo.
- Razonamiento y resolucion de problemas de logica y matematicas de complejidad media.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, C++, etc.).
- Soporte multilingue limitado, heredado del modelo base (ingles, frances, aleman, espanol, italiano).
- Capacidad de seguir instrucciones y mantener el contexto en conversaciones largas gracias a la ventana de 32 768 tokens.
- No dispone de tool calling nativo, modo de razonamiento explicito, vision ni audio en esta version.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del repo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32 768 tokens de contexto, adecuado para historiales de soporte largos, con un consumo de VRAM reducido gracias a la cuantizacion NVFP4.
- Generacion de codigo asistida en entornos con GPU limitada: al ocupar 4,463 GB en disco y requerir menos memoria en inferencia que el checkpoint BF16, es viable en estaciones de trabajo con una sola GPU consumer de gama alta.
- Resumen y analisis de documentos extensos: la ventana de 32 768 tokens permite procesar articulos, informes o contratos completos en una sola pasada.
- Prototipado rapido de aplicaciones de chat: el formato instructivo y la compatibilidad con `transformers` y TGI facilitan la integracion en pipelines de desarrollo.
- Traduccion y reescritura de textos en los idiomas soportados por el modelo base, como tarea auxiliar en flujos editoriales.
- Generacion de respuestas en asistentes internos o entornos con requisitos de privacidad, desplegando el modelo en infraestructura propia con Apache 2.0.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de chat y generacion.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la version NVFP4 con el modelo BF16 en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Valor NVFP4 |
|---|---|
| Tamano del checkpoint | 4,463 GB |
| WikiText-2 KL | 0,014268 |
| WikiText-2 top-1 | 94,74 % |
| Chat KL | 0,017040 |
| Chat top-1 | 94,67 % |
| Held-out KL | 0,012507 |
| Held-out top-1 | 94,46 % |
| Answer check | 25/33 (BF16: 24/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en NVFP4 mas la cache KV; con contexto de 32 768 tokens la cache KV anade varios GB adicionales segun el batch.
- GPU recomendadas: NVIDIA H200 (donde se midieron los benchmarks) y GPUs Blackwell con soporte nativo de NVFP4. En GPUs sin soporte NVFP4 nativo sera necesario convertir o usar kernels compatibles, con posible penalizacion de rendimiento.
- Cabe en GPU consumer de gama alta (RTX 4090, 24 GB) siempre que el runtime soporte el formato NVFP4 o se reconvierta a otro formato.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` en el repo). No se confirma soporte directo en llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 | 7,24 mil millones (base) | 32 768 | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,24 mil millones | 32 768 | BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24 mil millones | 32 768 | BF16 | Apache 2.0 | Hugging Face |

La ventaja principal frente al checkpoint BF16 es el menor footprint (4,463 GB frente a aproximadamente 14,5 GB) con una perdida de fidelidad acotada; la desventaja es la dependencia de hardware o kernels compatibles con NVFP4.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: KL de 0,0143 en WikiText-2 y 94,74 % de coincidencia top-1 frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La lista de idiomas no esta declarada en la ficha; el soporte multilingue es limitado y heredado del modelo base.
- El uso de NVFP4 requiere GPUs con soporte nativo (Blackwell) o kernels compatibles; en otro hardware el rendimiento puede degradarse o requerir reconversion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del repositorio.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- El modelo tiene un numero reducido de descargas (83) y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
