# Xylolabs/gemma-4-E4B-NVFP4

## Resumen

Gemma 4 E4B NVFP4 es una version cuantizada en NVFP4 del modelo multimodal google/gemma-4-E4B, publicada por Xylolabs el 21 de diciembre de 2026. El modelo base es un modelo abierto de Google DeepMind de la familia Gemma 4, disenado para procesar entradas de texto, imagen, video y audio (el audio de forma nativa en las variantes E2B, E4B y 12B) y generar salida de texto. Esta version concreta reduce el peso de las capas feed-forward del modelo de lenguaje a 4 bits, manteniendo atencion, embeddings, vision, audio y activaciones en BF16.

La ficha resulta relevante porque demuestra que un modelo multimodal de ~4B de parametros puede ejecutarse en una GPU de consumo de 24 GB con una degradacion de precision muy contenida: la divergencia KL media frente a BF16 es de 0,02143 y la coincidencia top-1 es del 93,38%, muy por encima de una cuantizacion RTN ingenua (0,35383 y 77,80% respectivamente). El repositorio ocupa 11,3 GB e incluye soporte directo para vLLM mediante el backend `modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, multimodal any-to-any; familia con variantes densas y MoE) |
| Parametros totales | no disponible (el ID sugiere variante E4B; no se publica el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K tokens en el modelo base; el ejemplo de despliegue de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos feed-forward del LM en 4 bits, atencion, embeddings, vision, audio y activaciones en BF16 |
| Idiomas soportados | mas de 140 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 ficheros, repo de 11,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4: procesa texto, imagen con soporte de aspecto y resolucion variable, video y audio (audio nativo en E4B), y genera texto. La model card del modelo base describe una familia con variantes densas y de mezcla de expertos (MoE), con ventanas de contexto de 128K para los modelos pequenos y 256K para los medianos, soporte nativo del rol `system` y modos de razonamiento configurables. Xylolabs no documenta en detalle el entrenamiento original del checkpoint `google/gemma-4-E4B` (tokens, composicion del dataset ni si hubo RLHF o DPO): esos datos no estan disponibles en la informacion proporcionada.

La contribucion tecnica de esta version es la cuantizacion. Los pesos de las capas feed-forward del modelo de lenguaje se almacenan en 4 bits con formato NVFP4 (W4A16), mientras que atencion, embeddings, las torres de vision y audio y todas las activaciones permanecen en BF16. El proceso de cuantizacion se hizo con `modelopt` y se compara explicitamente contra una linea base RTN (round-to-nearest): la version de Xylolabs obtiene una KL media de 0,02143 frente a 0,35383 de RTN, y una coincidencia top-1 del 93,38% frente al 77,80%. En vLLM 0.34.0 sobre una NVIDIA DGX Spark, la perplejidad en WikiText-2 pasa de 10,7 (BF16) a 10,9 (NVFP4) y la perplejidad en held-out de 10,4 a 10,6.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables y codigo.
- Capacidades multimodales any-to-any: entrada de imagen (resolucion y aspecto variables), video y audio (audio nativo en la variante E4B).
- Soporte nativo de function calling y de agentes autonomos, segun la documentacion del modelo base.
- Soporte nativo del rol `system` en las conversaciones.
- Multilingue en mas de 140 idiomas.
- Despliegue optimizado para entornos de borde y GPU de consumo (la familia E2B y E4B esta disenada para ejecucion local).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen (capturas de error, recibos) y una ventana de hasta 128K tokens, suficiente para mantener historial extenso con contexto estructurado mediante el rol `system`.
- Automatizacion con agentes y tool calling: su soporte nativo de function calling permite integrar el modelo en pipelines que consultan APIs, bases de datos o sistemas internos, ejecutando pasos encadenados de razonamiento sin adaptadores externos.
- Asistencia de codigo en local: la variante cuantizada ocupa 11,2 GB de pesos y puede correr en una RTX 4090 u otra GPU de 24 GB, lo que permite asistencia de programacion sin enviar codigo a servicios externos.
- Analisis de documentos con imagenes y audio: al aceptar imagen y audio como entrada, se puede usar para transcribir y resumir reuniones, extraer informacion de fotografias de facturas o digitalizar formularios en un flujo unico.
- Prototipado y evaluacion de investigacion: una ficha reproducible en vLLM (`--quantization modelopt_fp4`) con metricas KL y top-1 frente a BF16 facilita experimentos de cuantizacion y comparativas de precision sin necesidad de GPUs de centro de datos.
- Despliegue en dispositivos de borde: el tamano de 11,2 GB de pesos y la arquitectura orientada a on-device de la familia Gemma 4 encajan en portatiles y estaciones compactas como NVIDIA DGX Spark (con `--gpu-memory-utilization 0.2`).
- Clasificacion y moderacion de contenido visual: la torre de vision en BF16 combinada con la ventana de contexto permite analizar lotes de imagenes con instrucciones de refinamiento en un solo prompt.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL y coincidencia top-1 frente a BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 bloqueados de held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,24 GB | 0,02273 | 0,01749 | 0,02407 | 0,02143 | 93,38% |
| RTN-baseline (W4A16) | 11,24 GB | 0,42627 | 0,38385 | 0,25138 | 0,35383 | 77,80% |

Perplejidad medida en vLLM 0.34.0 sobre NVIDIA DGX Spark:

| Configuracion | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---:|---:|
| Xylolabs NVFP4 | 10,9 | 10,6 |
| BF16 | 10,7 | 10,4 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 11,2 GB y la cache KV para un contexto de 32K unos 0,6 GB. Con los buffers de vLLM, Xylolabs recomienda planificar para una GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 4090, A10, A100/H100 o cualquier GPU de 24 GB con soporte de operadores NVFP4. En NVIDIA DGX Spark se recomienda anadir `--gpu-memory-utilization 0.2`.
- GPU de consumo: si cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090 Ti); en tarjetas de 16 GB no hay margen documentado.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; no se documentan otros backends (llama.cpp, Ollama, TGI) para el formato NVFP4.
- Latencia y throughput: no hay cifras publicadas; solo se indica que con los flags anteriores el despliegue arranca en vLLM 0.34.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-NVFP4 | no disponible (familia E4B) | hasta 128K | NVFP4 W4A16 | Apache 2.0 | Hugging Face, 203 descargas |
| google/gemma-4-E4B (BF16) | no disponible (familia E4B) | hasta 128K | BF16 nativo | Apache 2.0 | Hugging Face |
| Xylolabs NVFP4 RTN-baseline | no disponible | hasta 128K | NVFP4 RTN | Apache 2.0 | Referencia en la model card |
| Otras variantes de la familia Gemma 4 (E2B, 12B, 26B A4B, 31B) | no disponible | 128K en pequenos, 256K en medianos | no disponible | Apache 2.0 | Hugging Face |

No hay comparativas frente a otros modelos cuantizados de terceros en la informacion disponible.

## Limitaciones y advertencias

- La ficha se centra en la variante cuantizada de Xylolabs, no en un entrenamiento nuevo: los sesgos del modelo base (entrenado por Google DeepMind) se heredan.
- La cuantizacion a 4 bits solo afecta a las capas feed-forward del LM; la atencion y el resto de modulos permanecen en BF16, pero la precision frente al modelo completo se degrada ligeramente (perplejidad 10,9 frente a 10,7 en WikiText-2).
- No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que no se puede garantizar que el rendimiento en codigo o razonamiento sea equivalente al BF16.
- El aviso de changelog indica que `model-00003-of-00003.safetensors` fue reemplazado el 29 de diciembre de 2026 por una version mas precisa: hay que volver a descargarlo si el archivo es anterior.
- El contexto maximo usado en el ejemplo de vLLM es de 32768 tokens, inferior a los 128K del modelo base; usar ventanas mayores exige ajustar la configuracion.
- La licencia Apache 2.0 coincide con la del checkpoint original, en principio sin restricciones de uso comercial, pero debe verificarse contra la licencia de Gemma 4 documentada por Google.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- La puntuacion de 203 descargas y 0 likes indica que el modelo es muy reciente y con poco escrutinio de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-e4b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
