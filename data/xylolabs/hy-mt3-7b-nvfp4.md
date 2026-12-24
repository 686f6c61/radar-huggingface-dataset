# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una cuantizacion NVFP4 (formato de 4 bits de punto flotante nativo de NVIDIA) del modelo Tencent Hy-MT3-7B, un transformer denso de 7.000 millones de parametros orientado a generacion de texto en modo conversacional. La publica Xylolabs, que aplica cuantizacion con ModelOpt mediante GPTQ con observadores (OBS) en grupos de 16 pesos sobre la revision `769b1a2c00af` del modelo base.

El objetivo es reducir el peso en disco hasta 4,98 GB (el repositorio completo ocupa 5,0 GB) manteniendo una divergencia KL muy baja frente a BF16: 0,058 de media con pesos cuantizados y activaciones en 16 bits, con un 91,93 % de coincidencia top-1. Es relevante ahora porque permite servir un modelo de 7B con ventana de 32.768 tokens en una sola GPU NVIDIA H200 con vLLM 0.35.0, y tambien en plataformas como DGX Spark, donde la perplexidad medida llega a ser ligeramente mejor que la de la version BF16 (63,1 frente a 67,6 en WikiText-2).

La licencia heredada del modelo base es Apache 2.0, lo que facilita el uso comercial, aunque las capacidades y el soporte de idiomas no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (clase `hunyuan_v1_dense`), segun los tags del repositorio |
| Parametros totales | 7B nominales por el nombre del modelo base; recuento sin verificar |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) en grupos de 16 pesos, OBS/GPTQ con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada del modelo base) |
| Formato de pesos | safetensors (biblioteca transformers, pipeline text-generation) |

## Arquitectura y entrenamiento

El modelo cuantizado conserva la arquitectura del base: un transformer denso identificado por el tag `hunyuan_v1_dense`, con una clase de arquitectura Hugging Face especifica. La cuantizacion se realizo con ModelOpt sobre la revision `769b1a2c00af`, aplicando GPTQ con observadores en bloques de 16 pesos y dos modalidades de activacion: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). Los pesos ocupan 4,98 GB.

El autor proporciona una evaluacion de la fidelidad de la cuantizacion, no del entrenamiento. Sobre 80 ventanas de WikiText-2, 39 de chat y 40 reservadas de 512 tokens, la variante W4A16 obtiene una divergencia KL media de 0,05815 y un 91,93 % de coincidencia top-1 con BF16; la W4A4 empeora a 0,15270 y 87,14 %. En exactitud de respuestas, ambas variantes logran 6/7 frente a 6/7 de BF16.

En perplexidad servida con vLLM, la variante NVFP4 con pesos cuantizados y activaciones en BF16 alcanza 65,6 en WikiText-2 y 15,4 en el conjunto reservado sobre NVIDIA H200, frente a 67,8 y 15,5 de BF16. En DGX Spark, con pesos y activaciones cuantizados, obtiene 63,1 y 15,2, frente a 67,6 y 15,5 de BF16. Los datos de entrenamiento originales (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en formato conversacional: el tag de pipeline es `text-generation` y el repositorio esta marcado como `conversational`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de infraestructura de inferencia estandar.
- Ventana de contexto larga: 32.768 tokens configurables en vLLM.
- Ejecucion con cuantizacion de 4 bits en GPUs NVIDIA que soportan NVFP4, con ahorros de memoria frente a BF16.
- No se dispone de informacion sobre soporte de tool calling, funcion calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto se pueden mantener conversaciones multiturno extensas sin truncar el historial; la cuantizacion NVFP4 reduce el coste de servir el modelo en una H200.
- Asistente conversacional en produccion: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo detras de una API de chat con vLLM como backend.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o articulos que, en BF16, no cabrian en GPUs de menor memoria.
- Despliegue en hardware de escritorio o en DGX Spark: con 4,98 GB de pesos y las mediciones del autor en DGX Spark, cabe en entornos de inferencia local con una sola GPU.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y coincidencia top-1 por tamano permiten a un equipo de investigacion medir el impacto de NVFP4 frente a BF16 sin repetir el coste de validar el modelo base.
- Generacion de texto en pipelines offline: en tareas de batch como clasificacion, redaccion de resumenes o datos sinteticos, la variante W4A16 mantiene cerca de un 92 % de acuerdo top-1 con BF16, suficiente como opcion economica.
- Base para fine-tuning ligero o LoRA: el formato safetensors y la licencia Apache 2.0 facilitan integrarlo en flujos de transformers con adaptadores, aunque el autor no documenta el esquema de cuantizacion para entrenamiento.

## Benchmarks y rendimiento

| Metrica | NVFP4 W4A16 | NVFP4 W4A4 | BF16 |
|---|---:|---:|---:|
| Tamano | 4,98 GB | 4,98 GB | no disponible |
| WikiText-2 KL | 0,05374 | 0,15977 | referencia |
| Chat KL | 0,03330 | 0,09288 | referencia |
| Held-out KL | 0,08740 | 0,20544 | referencia |
| Mean KL | 0,05815 | 0,15270 | referencia |
| Top-1 agreement | 91,93 % | 87,14 % | referencia |
| Answers (6/7) | 6/7 | 6/7 | 6/7 |

| Configuracion en vLLM | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| NVFP4, NVIDIA H200 | pesos | 65,6 | 15,4 |
| BF16, NVIDIA H200 | - | 67,8 | 15,5 |
| NVFP4, NVIDIA DGX Spark | pesos y activaciones | 63,1 | 15,2 |
| BF16, NVIDIA DGX Spark | - | 67,6 | 15,5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 4,98 GB en NVFP4; el repositorio ocupa 5,0 GB.
- VRAM de inferencia: el autor no publica cifras directas, pero con 4,98 GB de pesos mas KV cache para 32.768 tokens, el despliegue de referencia se ejecuta en una NVIDIA H200 con vLLM 0.35.0.
- Plataformas verificadas: NVIDIA H200 y NVIDIA DGX Spark, segun las tablas de la model card.
- GPUs consumer: no se dispone de datos; los chips Blackwell de consumo soportan NVFP4 a nivel de hardware, pero la informacion proporcionada no confirma resultados en RTX 4090 ni en otras consumer.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768`; la model card enlaza el run guide del Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-NVFP4 (Xylolabs) | 7B (nominal) | 32.768 | Apache 2.0 | 4,98 GB (NVFP4) | ModelOpt, grupos de 16 pesos, W4A16 y W4A4 |
| tencent/Hy-MT3-7B | 7B (nominal) | no disponible en esta ficha | Apache 2.0 | BF16 | Modelo base de referencia |
| Otras cuantizaciones del modelo base | 7B (nominal) | no disponible | heredada | no disponible | La model card menciona otros quants en BENCHMARKS.md |

No se han documentado modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada cubre solo ventanas de 512 tokens; no hay datos sobre la degradacion a 32.768 tokens.
- W4A4 multiplica por casi tres la divergencia KL media frente a W4A16 (0,15270 frente a 0,05815), por lo que conviene usar W4A16 salvo que se necesite el ahorro de activaciones.
- No se han publicado resultados en tareas de razonamiento, codigo o matematicas, solo fideliad frente a BF16.
- El usuario debe verificar la revision fijada `769b1a2c00af`: la licencia y las notas adjuntas dependen de esa revision.
- La cuantizacion NVFP4 requiere hardware y software con soporte especifico (por ejemplo, vLLM 0.35.0 con `modelopt_fp4`); en otras plataformas no se ha validado.
- Los idiomas soportados no estan documentados.
- La ficha del modelo no detalla sesgos ni riesgos de alucinacion del modelo base; hay que consultar la model card de `tencent/Hy-MT3-7B`.
- Los parametros totales son nominales por el nombre y el recuento no esta verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revision fijada del modelo base: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hy-mt3-7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/accuracy-by-size.csv
