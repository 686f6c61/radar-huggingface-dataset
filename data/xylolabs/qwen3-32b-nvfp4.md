# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Xylolabs/Qwen3-32B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen/Qwen3-32B, publicada por Xylolabs. Se trata de un checkpoint de 20,67 GB en cinco shards que reduce el peso del modelo base manteniendo `embed_tokens`, `lm_head` y las normalizaciones de capa en BF16, de modo que el modelo resultante pueda servirse en una unica GPU NVIDIA H200 con vLLM.

El checkpoint se ha generado con ModelOpt y emplea el esquema `W4A16_NVFP4`, orientado a aceleradores NVIDIA con soporte nativo de FP4. La ficha del autor reporta una divergencia KL media de 0,03990 frente a BF16 y un 92,10 % de acuerdo top-1 sobre ventanas de 512 tokens, lo que permite evaluar el coste de precision de la cuantizacion antes de desplegar.

Su relevancia practica reside en que permite ejecutar un modelo de 32.000 millones de parametros -Qwen3-32B, con modo de razonamiento y capacidades multilingues- en un unico H200 con una huella de memoria notablemente menor que la del BF16, manteniendo una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (cuantizado a NVFP4); no disponible el detalle de capas y dimensiones en la informacion |
| Parametros totales | 32B (heredados del modelo base Qwen/Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de arranque en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones 16 bits); `embed_tokens`, `lm_head` y normalizaciones en BF16 |
| Idiomas soportados | No disponible (la ficha no enumera idiomas; el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, ModelOpt `W4A16_NVFP4`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`) y no incorpora entrenamiento adicional: es una cuantizacion post-entrenamiento realizada con ModelOpt. Los pesos lineales se almacenan en NVFP4 con esquema W4A16, manteniendo en BF16 la capa de embeddings, la cabeza de salida `lm_head` y las normalizaciones de capa para limitar la perdida de precision en las partes mas sensibles. La revision del 23 de diciembre de 2026 sustituyo los pesos para que las capas que vLLM fusiona compartan una misma escala de cuantizacion.

No se dispone en la informacion proporcionada de los millones de tokens, la composicion del dataset ni las etapas de RLHF/DPO del modelo base Qwen3-32B; la ficha de la cuantizacion remite a la model card original de Qwen/Qwen3-32B para esos detalles. La innovacion tecnica destacable es el propio formato NVFP4 para consumo en vLLM 0.35.0 via el backend `modelopt_fp4`, con escalas aplicadas por vLLM y una evaluacion publicada de divulagacion KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional, heredada del pipeline `text-generation` y de su caracter `conversational`.
- Razonamiento y matemáticas: capacidades propias de Qwen3-32B, no detalladas en la ficha de la cuantizacion.
- Generacion de codigo: disponible a traves del modelo base (pipeline de texto generativo; no se publican benchmarks de codigo en la ficha).
- Multilingue: no se enumeran idiomas en la informacion; atribuible a las capacidades del modelo base, no verificadas aqui.
- Integracion con motores de inferencia: preparado para vLLM con el argumento `--quantization modelopt_fp4`.
- Ejecucion en un unico H200 con `--max-model-len 32768`, segun el comando documentado.
- Capacidades especiales de Qwen3 (p. ej. modo de razonamiento con etiquetas think): disponibles por herencia del modelo base; no se documentan de forma explicita en esta ficha.

## Casos de uso

- Servicio de chat dentro de una organizacion: el modelo puede atender conversaciones multi-turno con hasta 32.768 tokens de contexto, y su cuantizacion NVFP4 reduce la VRAM a unos 21 GB de pesos, permitiendo desplegarlo en un solo H200 dentro de un cluster ya existente.
- Razonamiento en produccion con presupuesto de memoria acotado: para tareas de analisis de documentos o resumen estructurado donde se requiere un modelo de 32B pero la GPU disponible no admite la variante BF16 (~64 GB de pesos en FP16/BF16), la variante NVFP4 ofrece una alternativa con perdida de calidad medida (KL media 0,03990 frente a BF16).
- Migracion de infraestructuras NVIDIA Blackwell/Hopper: al usar el backend `modelopt_fp4` en vLLM 0.35.0, encaja en despliegues que ya usan vLLM y aceleracion hardware para FP4.
- Evaluacion comparativa de calidad de cuantizaciones: el autor publica KL y acuerdo top-1 por tamano de archivo (`BENCHMARKS.md`, `accuracy-by-size.csv`), lo que resulta util para decidir entre cuantizaciones alternativas antes de pasar a produccion.
- Generacion de codigo y asistencia a desarrolladores: al heredar las capacidades de Qwen3-32B, puede integrarse en un IDE mediante un endpoint compatible (la ficha indica `endpoints_compatible` y `text-generation-inference`) para autocompletado y explicacion de codigo.
- Tareas agenticas con tool calling: el modelo base Qwen3-32B soporta razonamiento de varios pasos; la cuantizacion no altera la interfaz de chat, por lo que puede exponerse como endpoint OpenAI-compatible en vLLM para agentes internos.
- Inferencia de bajo presupuesto en investigación: para investigadores que necesitan reproducir pruebas con un 32B sin disponer de A100/H100 multiples, un solo H200 con NVFP4 es una opcion mas economica en memoria que BF16.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM 0.35.0 en una NVIDIA H200 usando las escalas de peso que aplica vLLM:

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano del checkpoint | 20,67 GB | No disponible en la ficha |
| KL WikiText-2 | 0,05496 | 0 (referencia) |
| KL Chat | 0,03505 | 0 (referencia) |
| KL Held-out | 0,02967 | 0 (referencia) |
| KL media | 0,03990 | 0 (referencia) |
| Acuerdo top-1 | 92,10 % | 100 % (referencia) |
| Perplejidad WikiText-2 | 11,4 | 11,2 |
| Perplejidad held-out | 9,3 | 9,3 |
| Respuestas correctas | 7/7 (igual que BF16 7/7) | 7/7 |

Las medidas se tomaron sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out, todas de 512 tokens. No se publican en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: 20,67 GB de pesos en NVFP4; los KV cache y activaciones anaden memoria adicional segun longitud de contexto. Con `--max-model-len 32768` el autor indica que arranca en una unica H200.
- GPU recomendadas: NVIDIA H200 (configuracion documentada). El backend `modelopt_fp4` de vLLM implica hardware con soporte para FP4 y el driver/versiones correspondientes; no se especifican otras GPU compatibles en la ficha.
- Cabe en consumer GPU: no disponible en la informacion; no hay datos de ejecucion en RTX 4090 ni en GPU de gama consumer.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` es la ruta documentada. No se mencionan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica el arranque en un H200 y las metricas de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32B (dense) | 32768 (según comando documentado) | NVFP4 W4A16 (20,67 GB) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (BF16) | 32B (dense) | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B | 32B | No disponible | Mencionadas en BENCHMARKS.md sin detalle | Apache 2.0 en el caso del modelo base | No disponible fuera de los enlaces del autor |

No se dispone de datos comparativos con otros modelos de la misma categoria (p. ej. otros 32B cuantizados de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de precision medible: KL media de 0,03990 y acuerdo top-1 del 92,10 % frente a BF16; en aplicaciones sensibles hay que validar el impacto.
- El backend `modelopt_fp4` depende de vLLM 0.35.0 o superior y de hardware con soporte FP4; no se documenta su ejecucion en GPU consumer ni en otros motores.
- La ficha no enumera idiomas soportados ni publica benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no se pueden confirmar capacidades multilingues o de razonamiento especificas de esta cuantizacion.
- Licencia Apache 2.0, igual que la del modelo base; no se documentan restricciones adicionales de uso comercial en la informacion disponible.
- El modelo base Qwen3 puede generar contenido incorrecto o alucinaciones; no se publican evaluaciones de seguridad ni de sesgos en la ficha de la cuantizacion.
- El recuento de parametros del repositorio no esta verificado por el autor y no debe usarse para inferir el tamaño de los pesos.
- La revision de pesos del 23 de diciembre de 2026 implica que, si se usa una copia cacheada antigua, hay que resincronizar con el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Guia de despliegue en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-32b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Datos de calidad adicionales: BENCHMARKS.md y accuracy-by-size.csv (referenciados en el repositorio del modelo)
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
