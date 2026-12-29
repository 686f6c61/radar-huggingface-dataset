# Xylolabs/gemma-4-31B-it-NVFP4

## Resumen

Xylolabs/gemma-4-31B-it-NVFP4 es una cuantizacion NVFP4 de gemma-4-31B-it, el modelo multimodal de Google de la familia Gemma 4. El repositorio lo publica Xylolabs y esta empaquetado en formato compressed-tensors para su uso directo con vLLM, con pesos safetensors y soporte de entrada de texto, imagenes y video (pipeline image-text-to-text).

El modelo resuelve el problema de desplegar un modelo multimodal de aproximadamente 21.500 millones de parametros en hardware con memoria limitada: los pesos completos en formato cuantizado ocupan 24,8 GB y la cache KV para un contexto de 32.768 tokens suma unos 6,5 GB, lo que permite planificar un despliegue en GPU de 48 GB. La cuantizacion NVFP4 con atencion en FP8 reduce el tamano del repositorio manteniendo una degradacion medida de KL de 0,024 respecto al modelo BF16 original.

Es relevante ahora porque combina un modelo de razonamiento multimodal reciente (Gemma 4) con una cuantizacion de 4 bits optimizada para infraestructura de inferencia moderna, con comandos listos para vLLM 0.35.0 y una calibracion documentada frente a BF16 en ingles y coreano. La licencia Apache 2.0 del repositorio facilita su uso comercial, aunque el modelo base de Google pueda tener condiciones propias que deben verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), pesos cuantizados NVFP4 con attention FP8 |
| Parametros totales | 21.562.226.540 (segun metadatos del Hub; el nombre del repo indica 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en la configuracion documentada |
| Tipos de cuantizacion | NVFP4 (pesos), FP8 (atencion y 4 capas de MLP), formato compressed-tensors |
| Idiomas soportados | no disponible en la ficha; la evaluacion del autor cubre ingles y coreano |
| Licencia | apache-2.0 (segun el repositorio; verificar la del modelo base) |
| Formato de pesos | safetensors (8 shards), compressed-tensors, pensado para vLLM |

Otros datos: tamano del repositorio 24,8 GB, libreria transformers, pipeline image-text-to-text, 381 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de gemma-4-31B-it, un modelo multimodal de Google que procesa texto, imagenes y video. La arquitectura concreta del modelo base (si es un transformer denso o una variante hibrida o MoE) no se detalla en la informacion proporcionada; los metadatos del Hub registran 21.562.226.540 parametros. El proceso de cuantizacion emplea NVFP4 para los pesos, FP8 para la atencion y FP8 adicional en cuatro capas del MLP, con calibracion del MLP sobre texto nuevo. La version actual del 26 de diciembre de 2026 reemplazo los ocho shards, reduciendo 7,9 GB gracias al FP8 de la atencion, con un KL sobre respuestas propias de 0,0236 a 0,0240 y en held-out de 0,0415 a 0,0406.

No se dispone de informacion sobre datos de entrenamiento del modelo base en este repositorio: numero de tokens, composicion del dataset y si hubo RLHF, DPO u otros ajustes no se documentan. La evaluacion de calidad de la cuantizacion se mide como divergencia KL y Top-1 frente a las respuestas del modelo original en ingles, coreano, WikiText-2 y texto held-out, sin publicar resultados sobre el entrenamiento del modelo original.

## Capacidades

- Generacion de texto multimodal: entradas de texto, imagenes y video (pipeline image-text-to-text).
- Capacidad conversacional (el sufijo -it del modelo base indica ajuste para instrucciones).
- Razonamiento y respuestas multi-turno en contexto de hasta 32.768 tokens.
- Procesamiento de imagenes con limite configurable de imagenes por prompt (por defecto las guias limitan a 1 imagen por peticion en 32 GB).
- Soporte de tool calling y funcionamiento como agente: no se documenta explicitamente en la informacion disponible; depende de las capacidades del modelo base google/gemma-4-31B-it.
- Capacidades multilingues: el autor evalua ingles y coreano; no se detalla la lista completa de idiomas.
- Modo de razonamiento extendido con etiquetas think: no disponible en esta informacion.
- Compatible con vLLM 0.35.0 mediante `--quantization compressed-tensors`.

## Casos de uso

- Asistente multimodal de producto: recibir consultas con imagenes (por ejemplo, fotos de un articulo o captura de pantalla) y responder en texto. El modelo procesa imagen y texto en la misma peticion y cabe en un despliegue de 48 GB con hasta 32.768 tokens de contexto.
- Atencion al cliente con contexto largo: gestionar conversaciones multi-turno sobre historial de tickets o manuales extensos, aprovechando la ventana de 32.768 tokens y el formato conversacional del modelo base.
- Analisis de video de corta duracion: el modelo admite entradas de video; con una unica imagen y video desactivado se obtiene la configuracion segura para GPU de 32 GB, o se puede activar video en hardware de mayor memoria.
- Generacion de descripciones y alt-text accesibles: procesar imagenes de una base de contenidos y producir descripciones en ingles o coreano, idiomas para los que hay evaluacion publicada.
- Extraccion de informacion visual: pasar facturas, formularios o capturas y obtener datos estructurados en texto; el modelo de 21,5B parametros mantiene calidad cercana a BF16 (Top-1 del 94,9 % en held-out) a coste de memoria reducido.
- Puestos de trabajo con GPU de 32 GB: servir un solo usuario con hasta 32.768 tokens, una imagen y sin video mediante los parametros documentados (`--max-num-seqs 1`, `--limit-mm-per-prompt '{"video":0,"image":1}'`), util para prototipos y equipos locales.
- Evaluacion de cuantizaciones: reproducir las metricas KL y Top-1 del autor frente a BF16 para validar el impacto de la cuantizacion en un dominio propio antes de pasar a produccion.
- Inferencia en sistemas con memoria compartida: ejecuciones en DGX Spark con `--gpu-memory-utilization 0.8`, segun las instrucciones del repositorio.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 original (KL menor es mejor, junto con Top-1):

| Metrica | KL / Top-1 |
|---|---|
| Respuestas propias del modelo | 0,0240 / 97,2 % |
| Ingles | 0,0253 / 97,1 % |
| Coreano | 0,0229 / 97,3 % |
| WikiText-2 | 0,0347 / 94,7 % |
| Texto held-out | 0,0406 / 94,9 % |

Tamano de la cuantizacion: 24,77 GB. No se publican resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos: 24,8 GB en disco y en memoria; replicar en descarga porque todos los shards se reemplazaron el 26 de diciembre de 2026.
- Cache KV: unos 6,5 GB para un contexto de 32.768 tokens.
- Recomendacion del autor: planificar una GPU de 48 GB contando con los buffers de vLLM.
- Observado en H200: 31.252 MiB con una imagen y 20.000 tokens de prompt.
- GPU de 32 GB: usar la configuracion reducida con `--max-num-seqs 1`, `--limit-mm-per-prompt '{"video":0,"image":1}'` y `--kv-cache-memory-bytes 5315022028`.
- Sistemas con memoria compartida (DGX Spark): `--gpu-memory-utilization 0.8`.
- Despliegue: vLLM 0.35.0 con `--quantization compressed-tensors`; el formato NVFP4 de este repositorio no esta indicado para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NVFP4 | 21,56B (metadatos) | 32.768 tokens en la configuracion documentada | NVFP4 + FP8, compressed-tensors | apache-2.0 | Pensado para vLLM; evaluacion KL/Top-1 frente a BF16 |
| google/gemma-4-31B-it | no disponible en esta ficha | no disponible en esta ficha | BF16 original | verificar en el repositorio base | Modelo base multimodal de Google |
| Otras cuantizaciones de gemma-4-31B-it | no disponible | no disponible | no disponible | no disponible | El autor remite a BENCHMARKS.md para comparar con ficheros de otros publicadores |

No se dispone de datos de modelos alternativos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion frente a BF16: KL de 0,0240 en respuestas propias y 0,0406 en held-out, con Top-1 del 97,2 % y 94,9 % respectivamente; en tareas sensibles conviene validar en el dominio propio.
- La informacion disponible no detalla sesgos del modelo base; al ser un modelo de Google, deben revisarse las directrices de uso del repositorio google/gemma-4-31B-it.
- Riesgo de alucinacion propio de los modelos generativos; no se documentan mitigaciones especificas en la informacion disponible.
- La lista completa de idiomas no esta disponible; la evaluacion publicada solo cubre ingles y coreano.
- Contexto limitado a 32.768 tokens en la configuracion documentada; no se indica si el modelo base admite ventanas mayores.
- En GPU de 32 GB hay que limitar a una peticion y una imagen, con video desactivado; el uso de video requiere mas memoria.
- El formato NVFP4/compressed-tensors esta orientado a vLLM y no es directamente compatible con runtimes de GGUF como llama.cpp u Ollama.
- El repositorio cambio todos los shards el 26-12-2026; descargas antiguas pueden estar desactualizadas.
- La licencia del repositorio es Apache 2.0, pero la del modelo base debe verificarse antes de uso comercial.
- Los metadatos del Hub declaran 21.562.226.540 parametros mientras que el nombre del repositorio indica 31B; conviene comprobar la configuracion real antes de dimensionar hardware.
- Uso muy reducido: 381 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-nvfp4/
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Informe de benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/LICENSE
