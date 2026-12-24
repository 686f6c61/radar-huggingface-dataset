# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de peso, activaciones en 16 bits, esquema W4A16) del modelo Qwen/Qwen2.5-Coder-14B-Instruct, publicado por Xylolabs mediante ModelOpt. Se trata de una variante cuantizada orientada a despliegue eficiente en GPU NVIDIA, no de un modelo entrenado desde cero: conserva la arquitectura y el conocimiento del modelo base y reduce el espacio de pesos hasta 10,548 GB repartidos en tres shards, manteniendo en BF16 las capas de embedding (`embed_tokens`), la cabeza de salida (`lm_head`) y las normalizaciones.

El modelo base Qwen2.5-Coder-14B-Instruct es un transformer denso de tipo decoder-only de aproximadamente 14 mil millones de parametros, especializado en generacion de codigo y conversacion tecnica multi-turno, con una ventana de contexto declarada por la familia Qwen2.5 de hasta 128K tokens en versiones compatibles (la configuracion de servicio indicada en la model card limita a 32.768 tokens). Su relevancia ahora reside en que permite servir un modelo de codigo de 14B en una unica GPU NVIDIA H200 en vLLM 0.35.0 con una perdida minima de calidad frente a BF16: un KL medio de 0,01239 y una concordancia top-1 del 94,84% sobre ventanas de 512 tokens.

La ficha describe especificamente los artefactos cuantizados de Xylolabs; para detalles de entrenamiento, datos y evaluaciones del modelo original debe consultarse la model card de Qwen/Qwen2.5-Coder-14B-Instruct, enlazada en la seccion de enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), pesos cuantizados NVFP4 con esquema W4A16 de ModelOpt |
| Parametros totales | 14B en el modelo base (tamano de repositorio cuantizado: 10,548 GB en 3 shards) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32768 tokens segun el ejemplo de servicio con `--max-model-len 32768`; la familia Qwen2.5 declara soporte de hasta 128K en el modelo base (no disponible en la model card de esta cuantizacion) |
| Tipos de cuantizacion | NVFP4/W4A16 (pesos en 4 bits, activaciones y escalas en 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base Qwen2.5-Coder es multilingue, principalmente ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards), libreria `transformers`, compatible con `text-generation-inference` y endpoints |

## Arquitectura y entrenamiento

La cuantizacion parte de la revision `aedcc2d42b622764e023cf882b6652e646b95671` de Qwen/Qwen2.5-Coder-14B-Instruct y emplea ModelOpt en modo `W4A16_NVFP4`: los pesos lineales se almacenan en FP4 con escalas compartidas por bloque, mientras que las activaciones se mantienen en 16 bits y ciertas capas sensibles (`embed_tokens`, `lm_head`, normalizaciones) permanecen en BF16 para preservar la precision numerica. El proceso no incluye reentrenamiento adicional publicado; es una conversion post-entrenamiento con verificacion de divergencia KL respecto al modelo en BF16. La actualizacion del 23 de diciembre de 2026 sustituye los pesos para que las capas que vLLM fusiona compartan una misma escala, lo que afecta a la fidelidad numerica al servirse.

No hay informacion en la model card sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas como RLHF, DPO o decodificacion especulativa. Esos datos deben consultarse en la documentacion de Qwen2.5-Coder, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder-14B-Instruct.
- Comprension y generacion de texto tecnico y conversacional en modo instruct (formato chat multi-turno).
- Razonamiento sobre fragmentos de codigo: explicacion, depuracion y refactorizacion, segun las capacidades del modelo base.
- Conversacion con contexto largo: ejemplo de servicio con ventana de 32768 tokens en vLLM.
- Compatible con `text-generation-inference` y con endpoints estandar de la libreria `transformers`.
- No se documentan en la model card capacidades de vision, audio, tool calling ni modo de razonamiento extendido con etiquetas think; deben verificarse en la model card del modelo base.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE: el modelo puede servir peticiones cortas de generacion con el formato chat de Qwen2.5, y la cuantizacion NVFP4 reduce el peso de pesos a 10,548 GB, lo que permite alojarlo en GPUs de menor memoria o compartir GPU con otros servicios.
- Revision de codigo en pipelines de CI: con 32768 tokens de contexto en el ejemplo de despliegue, el modelo puede recibir un diff extenso y varias clases o ficheros relacionados para revisar correcciones y proponer cambios.
- Chat de soporte tecnico para desarrolladores: la variante instruct mantiene el comportamiento conversacional del modelo base y puede gestionar conversaciones multi-turno con historial largo dentro de la ventana configurada.
- Generacion de documentacion a partir de codigo fuente: el modelo puede resumir modulos y funciones de hasta decenas de miles de tokens, aprovechando la ventana de 32768 tokens.
- Traduccion y refactorizacion entre lenguajes: el conocimiento de Qwen2.5-Coder permite convertir fragmentos de codigo entre lenguajes, con la advertencia de que la cuantizacion introduce un KL medio de 0,01239 frente a BF16.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para equipos que quieran medir el coste de precision de distintas cuantizaciones en una tarea propia antes de pasar a produccion.
- Despliegue en entornos con vLLM: el comando documentado `vllm serve ... --quantization modelopt_fp4` habilita una puesta en marcha reproducible en una NVIDIA H200 con vLLM 0.35.0.

## Benchmarks y rendimiento

Los datos disponibles comparan la cuantizacion NVFP4 con el modelo BF16 en divergencia KL y concordancia top-1 sobre ventanas de 512 tokens (80 ventanas de WikiText-2, 39 de chat y 40 de texto reservado), usando las escalas que aplica vLLM:

| Metrica | NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano | 10,55 GB | No disponible |
| WikiText-2 KL | 0,01310 | 0 (referencia) |
| Chat KL | 0,01214 | 0 (referencia) |
| Texto reservado KL | 0,01192 | 0 (referencia) |
| KL medio | 0,01239 | 0 (referencia) |
| Concordancia top-1 | 94,84% | 100% (referencia) |
| Respuestas correctas | 6/7 | 7/7 |
| Perplejidad WikiText-2 | 11,8 | 11,6 |
| Perplejidad texto reservado | 13,9 | 13,9 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de codigo como HumanEval, MBPP, GSM8K o MMLU para esta cuantizacion ni para el modelo base.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 10,548 GB en tres shards safetensors; el ejemplo de la model card indica que el modelo arranca en vLLM 0.35.0 sobre una unica NVIDIA H200 (141 GB de HBM3e), aunque el peso es de aproximadamente 10,55 GB mas la memoria de activaciones y cache KV para 32768 tokens.
- GPU recomendadas: NVIDIA H200, segun el comando documentado; GPUs NVIDIA Hopper o Blackwell compatibles con NVFP4 y las kernels de ModelOpt en vLLM.
- En GPU de consumo: no disponible en la informacion proporcionada; la compatibilidad de NVFP4 con GPUs consumer NVIDIA no esta documentada en esta model card.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado con `--max-model-len 32768`); tambien se listan los tags `text-generation-inference`, `endpoints_compatible` y `transformers`, aunque no hay confirmacion de que el backend de TGI soporte NVFP4 en esta configuracion.
- Latencia y throughput: no disponibles; la model card no publica numeros de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B (base) | 32768 tokens en el ejemplo de servicio | NVFP4/W4A16, 10,55 GB | Apache 2.0 | KL medio 0,01239 frente a BF16; servido en vLLM 0.35.0 sobre H200 |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14B | Hasta 128K en la familia Qwen2.5 (segun documentacion del modelo base) | BF16 original | Apache 2.0 | Referencia de precision; mayor huella de memoria |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en la informacion proporcionada | BF16 y cuantizaciones de la comunidad no documentadas aqui | Apache 2.0 | Menor tamano y menor capacidad que el 14B; datos no disponibles en este contexto |
| Otras cuantizaciones del mismo base (p. ej. GGUF o GPTQ de la comunidad) | 14B | Depende de la configuracion | GGUF/GPTQ | Apache 2.0 | No disponibles en la informacion proporcionada |

No se dispone de resultados de benchmarks estandar ni de comparativas cuantitativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de codigo de 14B, puede inventar APIs, funciones o dependencias; la cuantizacion no elimina este riesgo, y la concordancia top-1 del 94,84% implica que alrededor del 5% de tokens difieren del modelo BF16 en la evaluacion realizada.
- Perdida de precision por cuantizacion: el KL medio de 0,01239 y la reduccion de 7/7 a 6/7 respuestas correctas indican un deterioro medible, pequeno pero no nulo, que puede afectar a tareas sensibles.
- Dependencia de vLLM: el autor documenta el despliegue con la bandera `--quantization modelopt_fp4` y vLLM 0.35.0; otros backends (`transformers`, `text-generation-inference`) aparecen en los tags, pero no hay instrucciones ni verificacion publicada en la model card.
- Actualizacion de pesos reciente: el 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan escala; resultados obtenidos con versiones anteriores pueden no coincidir.
- Idiomas: la model card no declara idiomas soportados; el comportamiento fuera de ingles y chino no esta verificado y depende del modelo base.
- Licencia: Apache 2.0, permite uso comercial bajo los terminos de la licencia; debe conservarse el aviso de licencia (`LICENSE` y `NOTICE`) del repositorio.
- Sesgos: no hay informacion en la model card sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- Reproducibilidad: el README enlaza a `BENCHMARKS.md` y `accuracy-by-size.csv` para numeros brutos; conviene reproducir la evaluacion en el hardware y version de vLLM propios antes de adoptar el modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-14b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Documentacion de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas de cuantizacion de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
