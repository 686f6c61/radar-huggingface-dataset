# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs. Se trata de un modelo de tipo Mixture of Experts (MoE) con arquitectura `bailing_moe_v3_vl`, orientado a generacion de texto e image-text-to-text, que conserva en BF16 los modulos criticos (encoder de vision, capas densas, atencion, routers, embeddings y `lm_head`) y cuantiza unicamente las proyecciones de los expertos enrutados (capas 4 a 71 y capa MTP 72) a FP4 E2M1 con grupos de 16.

La relevancia de esta ficha radica en que ofrece una via de despliegue de un modelo MoE multimodal de gran tamano (repo de 346,5 GB) en formato NVFP4 compatible con `compressed-tensors`, pensado para hardware NVIDIA con soporte FP4 (H100/H200/Blackwell). La cuantizacion se realizo con OBS/GPTQ y se publican metricas de fidelidad frente al checkpoint FP8 original deconvolucionado a BF16.

El modelo base es inclusionAI/Ling-3.2-flash (revision `e3042e5f03c6`), bajo licencia MIT, y esta disponible tambien en formato GGUF en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, `compressed-tensors` `nvfp4-pack-quantized`), W4A16 y W4A4; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |
| Tamano del repositorio | 346,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | inclusionAI/Ling-3.2-flash (revision e3042e5f03c6) |
| Metodo de cuantizacion | OBS/GPTQ |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_moe_v3_vl`, un transformer con capas de mezcla de expertos (MoE) y capacidad multimodal (image-text-to-text). La cuantizacion afecta exclusivamente a las proyecciones de los expertos enrutados de las capas 4 a 71 y de la capa MTP (multi-token prediction) 72, que se almacenan en NVFP4 con grupos de 16 en formato FP4 E2M1. Los 333 tensores del encoder de vision y del proyector, las capas densas 0 a 3, los modulos de atencion, los expertos compartidos, los routers, las normalizaciones, los embeddings y `lm_head` permanecen en BF16.

La cuantizacion se realizo con OBS/GPTQ y soporta dos modos de ejecucion: W4A16 (pesos en FP4, activaciones en BF16) y W4A4 (pesos y activaciones en FP4). Las mediciones de precision se realizaron en NVIDIA H200 con PyTorch y `transformers`, cargando los shards de expertos en streaming desde RAM del host, con W4A4 emulado por software en SM90. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capa MTP (multi-token prediction) presente en la arquitectura, segun la descripcion de la cuantizacion.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en infraestructura NVIDIA con soporte FP4: la cuantizacion NVFP4 reduce el peso de los expertos enrutados a 4 bits, permitiendo servir el modelo en H100/H200/Blackwell con menor huella de memoria que el checkpoint FP8/BF16 original, manteniendo los modulos sensibles en BF16.
- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o documentos escaneados; la longitud de contexto no esta disponible para dimensionar el historial.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas o imagenes combinadas con texto, usando el pipeline image-text-to-text.
- Integracion en pipelines de inferencia con `transformers` y `compressed-tensors`: al declarar `custom_code` y `compressed-tensors`, el modelo se carga directamente con la libreria transformers en entornos que soporten NVFP4.
- Evaluacion comparativa de cuantizacion: el repositorio publica metricas KL y top-1 frente al checkpoint FP8 deconvolucionado, lo que permite usarlo como referencia para validar otras tecnicas de cuantizacion (RTN vs OBS/GPTQ).
- Servicio de generacion de texto en produccion con W4A16: el modo W4A16 ofrece mayor fidelidad (KL medio 0,034972, top-1 94,22% en WikiText-2) que W4A4, adecuado cuando la precision prima sobre el ahorro de activaciones.
- Despliegue en entornos con memoria limitada mediante la variante GGUF: el autor publica un repositorio GGUF alternativo para escenarios donde no se dispone de soporte NVFP4 nativo.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor, medidas en NVIDIA H200 frente al checkpoint FP8 de inclusionAI/Ling-3.2-flash deconvolucionado a BF16:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22% | 0,022749 | 94,79% | 0,031596 | 93,62% | 0,034972 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97% | 0,038394 | 93,67% | 0,058078 | 91,32% | 0,064940 | 40/40 (33/33 + 7/7) |
| RTN NVFP4 mismo tamano (W4A16) | 346,44 GB | 0,058840 | 93,81% | 0,030728 | 93,99% | 0,037964 | 93,26% | 0,042511 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 346,44 GB | 0,107260 | 91,63% | 0,045659 | 92,23% | 0,060534 | 91,14% | 0,071151 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad de la cuantizacion respecto al checkpoint FP8, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamano del repositorio es de 346,5 GB en NVFP4, lo que da una cota inferior del espacio de pesos en disco/memoria. El recuento de parametros no esta verificado y no debe inferirse del tamano del repo.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), H100 y GPUs con soporte FP4 nativo (Blackwell). W4A4 fue emulado por software en SM90 (H100/H200).
- Cabe en GPU consumer: no disponible; el tamano de pesos (346,5 GB) excede la VRAM de cualquier GPU consumer actual, por lo que se requiere carga en streaming desde RAM del host o infraestructura multi-GPU.
- Opciones de despliegue: `transformers` con `compressed-tensors` y `custom_code`; el autor publica tambien una variante GGUF para llama.cpp/Ollama. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor indica carga de shards de expertos en streaming desde RAM del host durante la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | no disponible | no disponible | NVFP4 (W4A16/W4A4), resto BF16 | MIT | Hugging Face, 159 descargas |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | FP8 (checkpoint original) | MIT (segun repo derivado) | Hugging Face |
| Xylolabs/Ling-3.2-flash-GGUF | no disponible | no disponible | GGUF | MIT | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria (mismo tamano o misma tarea) mas alla de las variantes del propio Ling-3.2-flash.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad medible: el modo W4A4 degrada el top-1 de WikiText-2 de 94,22% (W4A16) a 91,97%, y el KL medio pasa de 0,034972 a 0,064940.
- El modo W4A4 se midio con emulacion por software en SM90; el rendimiento real en hardware con FP4 nativo puede diferir.
- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo ni la VRAM necesaria a partir del tamano del repositorio.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este checkpoint.
- La licencia MIT del repositorio derivado no exime de verificar los terminos del modelo base inclusionAI/Ling-3.2-flash antes de uso comercial.
- El modelo requiere `custom_code` y `compressed-tensors`, lo que implica dependencias especificas de transformers y compatibilidad limitada con otros motores de inferencia.
- El despliegue exige infraestructura de gran memoria (346,5 GB de pesos) o carga en streaming desde RAM del host, con la latencia adicional que ello conlleva.
- La variante GGUF se publica en un repositorio separado; no se detallan en esta ficha sus niveles de cuantizacion ni su fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio)
- CSV de precision: accuracy-by-size.csv (en el repositorio)
- Manifiesto: MANIFEST (en el repositorio)
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
