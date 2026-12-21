# Xylolabs/Qwen3-14B-NVFP4

## Resumen

Xylolabs/Qwen3-14B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3-14B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 14.000 millones de parametros (segun el modelo base) convertido a un formato de pesos de 4 bits (FP4 E2M1) con cuantizacion por grupos de 16 elementos y esquema W4A16 (pesos en 4 bits, activaciones en 16 bits), generado con ModelOpt y una metodologia OBS/GPTQ aplicada a las 40 capas del decodificador.

La relevancia de esta ficha radica en que reduce el peso del checkpoint a 10,544 GB (frente al tamano en BF16 del modelo original), manteniendo las embeddings, las capas de normalizacion y el `lm_head` en BF16. El modelo conserva la licencia Apache 2.0 del modelo base y esta orientado a despliegue en GPUs NVIDIA con soporte para FP4 (Blackwell y posteriores), integrandose con vLLM y con el pipeline de transformers.

El modelo base Qwen3-14B es un transformer denso de la familia Qwen3, orientado a generacion de texto, razonamiento, codigo y conversacion multi-turno, con soporte de etiquetas think para modos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a NVFP4 |
| Parametros totales | 14.000 millones (segun el modelo base Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,544 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La cuantizacion se ha realizado con ModelOpt usando NVFP4 con grupos de 16 elementos en formato FP4 E2M1 y esquema W4A16, mediante OBS/GPTQ aplicado a las 40 capas del decodificador. Las embeddings, las capas de normalizacion y la cabeza de salida (`lm_head`) se mantienen en BF16 para preservar la precision en las partes mas sensibles del modelo.

No se dispone de informacion sobre el entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card remite a la model card original de Qwen/Qwen3-14B para esos detalles. La innovacion tecnica destacable de esta version es la cuantizacion NVFP4 con calibracion OBS/GPTQ, que reduce el tamano del checkpoint a 10,544 GB manteniendo una divergencia KL baja respecto al modelo BF16 en los conjuntos evaluados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y modo de pensamiento mediante etiquetas think, heredado del modelo base Qwen3.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen3-14B.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidad de ejecutarse con pesos en 4 bits (NVFP4) para reducir huella de memoria.

## Casos de uso

- Despliegue de bajo coste en GPUs NVIDIA con soporte FP4: el checkpoint de 10,544 GB permite servir Qwen3-14B con una huella de memoria sensiblemente menor que la version BF16, lo que facilita ejecutar el modelo en GPUs de gama media-alta con VRAM limitada.
- Atencion al cliente automatizada: el modelo base Qwen3-14B esta orientado a conversacion multi-turno; la version cuantizada mantiene la calidad de chat con una divergencia KL de 0,030929 en el conjunto de chat evaluado.
- Generacion de codigo en produccion: al conservar las capacidades del modelo base y el soporte de tool calling, puede integrarse en pipelines de asistencia a la programacion, siempre que el entorno de inferencia soporte NVFP4.
- Razonamiento asistido con modo think: para tareas que requieren cadenas de razonamiento, el modelo puede activar el modo de pensamiento heredado de Qwen3.
- Evaluacion e investigacion de cuantizacion: el repo incluye datos de precision (KL, top-1, answer check) que permiten comparar el impacto de NVFP4 frente a BF16 en WikiText-2, chat y texto reservado.
- Servicio de inferencia con vLLM: la model card enlaza una guia de despliegue con vLLM, lo que facilita integrar el modelo en infraestructura de serving existente.
- Prototipado de aplicaciones de texto en entornos con restricciones de memoria: al reducir el peso a 10,544 GB, es viable cargar el modelo en configuraciones donde BF16 no cabria.

## Benchmarks y rendimiento

La model card reporta metricas de precision de la cuantizacion medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16) frente a BF16:

| Metrica | WikiText-2 | Chat | Texto reservado |
|---|---:|---:|---:|
| KL | 0,025985 | 0,030929 | 0,019684 |
| Top-1 | 93,68% | 94,29% | 94,90% |
| Answer check | 39/40 | 39/40 | 39/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,544 GB en disco; en inferencia W4A16 se requiere al menos ese espacio mas la cache KV y overhead del runtime. No se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: NVIDIA H200 (utilizada para las mediciones de precision); se requiere soporte de FP4, disponible en GPUs NVIDIA Blackwell y posteriores. No se confirma compatibilidad con GPUs anteriores en la informacion proporcionada.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; depende del soporte de NVFP4 en la GPU concreta.
- Opciones de despliegue: vLLM (enlazado en la model card), transformers, text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-NVFP4 | 14.000 M | No disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14.000 M | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-14B (GGUF, AWQ, GPTQ) | 14.000 M | No disponible | Diversas | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia respecto al modelo BF16 (KL de 0,019684 a 0,030929 segun el conjunto), por lo que puede degradar tareas sensibles a la precision numerica.
- Requiere GPUs con soporte de FP4 (NVIDIA Blackwell y posteriores); no se garantiza su ejecucion en hardware anterior.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico en la informacion proporcionada; estos aspectos dependen del modelo base Qwen3-14B.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio para obligaciones adicionales.
- El recuento de parametros y el tamano de pesos no se han verificado de forma independiente; la informacion proviene de la model card del autor.
- El modelo esta orientado a generacion de texto; no se confirman capacidades de vision o audio en la informacion disponible.

## Enlaces

- https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- https://huggingface.co/Qwen/Qwen3-14B
- https://modelzoo.xylolabs.com/m/qwen3-14b-nvfp4/
- https://github.com/vllm-project/vllm
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
