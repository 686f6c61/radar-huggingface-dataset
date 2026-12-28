# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Qwen3.5-27B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen3.5-27B de Alibaba Qwen, publicada por Xylolabs y preparada especificamente para su ejecucion con mlx-lm sobre Apple Silicon. El modelo base es multimodal de tipo image-text-to-text, por lo que ingiere imagenes y texto y produce respuestas conversacionales, y aqui se redistribuye en pesos cuantizados de 15,995 GB.

El problema que resuelve es de despliegue: el checkpoint original en precision completa no cabe en equipos de consumo, mientras que esta version reduce el peso aproximadamente un 45 % respecto al archivo de 8 bits del mismo publicador y permite ejecutar el modelo en un Mac con 24 GB de memoria unificada usando 8K de contexto, o con 36 GB usando 32K.

Es relevante ahora porque la cuantizacion de 4 bits se presenta con metricas de fidelidad frente a BF16 (KL media de 0,0171 y acuerdo Top-1 del 94,4 %), de modo que quien evalua el modelo puede decidir la calidad concreta que sacrifica a cambio de memoria. La licencia Apache 2.0 del modelo base se mantiene en la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada; el modelo base es Qwen3.5-27B y la variante es multimodal image-text-to-text |
| Parametros totales | 27B nominales segun el nombre del modelo base; el recuento de parametros no esta verificado y no se infiere del tamano de los pesos |
| Parametros activos | No disponible; no se indica que el modelo sea MoE |
| Longitud de contexto | No disponible como valor nominal; la model card indica que los pesos de 15,995 GB caben con 8K de contexto en 24 GB de memoria unificada y con 32K en 36 GB |
| Tipos de cuantizacion | 4-bit, por debajo de 4,5 bits por peso; en serio se ofrecen variantes de 3, 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para la libreria mlx (repo de 16,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base Qwen3.5-27B ni su proceso de entrenamiento: no se indican tipo de bloque, composicion del dataset, numero de tokens, ni si hubo RLHF o DPO. Lo unico que se especifica es que el checkpoint es multimodal con pipeline image-text-to-text, que la variante publicada es una cuantizacion de 4 bits y que se distribuye con la libreria mlx para Apple Silicon.

La innovacion tecnica documentada por el publicador esta en el metodo de cuantizacion y en su evaluacion, no en el entrenamiento. Xylolabs publica graficas y una tabla de fidelidad frente a BF16 sobre WikiText-2, chat y prosa retenida, midiendo la divergencia KL media de las probabilidades de token y el acuerdo Top-1 en la siguiente prediccion. Ademas, la model card menciona soporte de MTP (multi-token prediction, decodificacion especulativa) en oMLX 0.8.6rc1 o posterior, activable con `mtp_enabled = true` en los ajustes del modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato orientado a asistente.
- Comprension de imagenes combinadas con texto (pipeline image-text-to-text): entrada de imagen y pregunta textual para obtener una respuesta.
- Prompt de arranque rapido en `mlx_lm` y descarga con `hf download` para servir mediante `omlx serve`.
- Decodificacion especulativa via MTP cuando el runtime la soporta (oMLX 0.8.6rc1 o superior).
- Razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac Apple Silicon: el modelo se ejecuta con `mlx_lm.generate` o `omlx serve` y aporta un asistente de chat y vision sin salida a red, con 8K de contexto en equipos de 24 GB de memoria unificada.
- Analisis de documentos con imagenes en portatiles: capturas de pantalla, diagramas o graficos acompanados de preguntas textuales, aprovechando que el pipeline es image-text-to-text y que el peso de 15,995 GB es compatible con un Macbook de 24 GB.
- Prototipado de agentes conversacionales antes de pasar a servidor: la model card incluye un prompt pensado para que un agente de programacion ejecute el modelo en mlx-lm, lo que facilita la puesta en marcha desde herramientas agenticas.
- Aplicaciones de escritorio con contexto medio: con 36 GB de memoria unificada se puede operar con 32K de contexto, adecuado para asistentes que mantienen conversaciones largas o pegan fragmentos extensos de documentacion.
- Evaluacion comparativa de cuantizaciones: el publicador ofrece los archivos de 3, 4, 6 y 8 bits con metricas de fidelidad, por lo que se puede elegir el compromiso entre memoria y calidad (4 bits: KL 0,0171 y Top-1 94,4 %; 8 bits: KL 0,0013 y Top-1 98,6 %).
- Servidor local multiusuario ligero con `omlx serve --model-dir ./models`: el runtime carga el directorio de modelos y expone el 4-bit reduciendo la huella de memoria frente al 8-bit.
- Descarga y distribucion offline en entornos con memoria y ancho de banda limitados: el repo ocupa 16,0 GB y es un 45 % menor que el archivo de 8 bits del mismo publicador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Lo que si publica la model card son metricas de fidelidad de la cuantizacion frente a BF16 en WikiText-2, chat y prosa retenida:

| Archivo | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 11,990 | 0,0741 | 89,0 % |
| Xylolabs 4-bit | 15,995 | 0,0171 | 94,4 % |
| Xylolabs 6-bit | 22,998 | 0,0021 | 98,2 % |
| Xylolabs 8-bit | 29,080 | 0,0013 | 98,6 % |

Una KL menor indica que las probabilidades de token son mas cercanas a BF16; Top-1 indica la frecuencia con la que ambos eligen el mismo siguiente token. El publicador senala que los archivos de 3 y 4 bits estan por debajo de 4,5 bits por peso.

## Requisitos de hardware

- Memoria unificada: los pesos de 15,995 GB caben con 8K de contexto en 24 GB de memoria unificada; con 32K de contexto se requiere 36 GB.
- Plataforma: Apple Silicon, ya que el formato es mlx; no se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en equipos de consumo Apple: configuraciones de 24 GB y 36 GB de memoria unificada segun el contexto deseado.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-4bit --prompt "Hello"`, descarga con `hf download ... --local-dir ./models/Qwen3.5-27B-MLX-4bit` y servicio con `omlx serve --model-dir ./models`. No se documentan opciones como vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles. Se menciona MTP (decodificacion especulativa) en oMLX 0.8.6rc1 o superior, pero sin cifras de rendimiento.
- Tamanos alternativos del mismo publicador para presupuestos de memoria distintos: 3-bit (11,990 GB), 6-bit (22,998 GB) y 8-bit (29,080 GB).

## Comparativa con modelos similares

No hay datos de benchmarks de tareas para comparar este modelo con alternativas de la misma categoria. La unica comparativa documentada es con otras cuantizaciones del mismo modelo base:

| Modelo | Tamano | Contexto | Metrica de fidelidad | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-27B-MLX-4bit | 15,995 GB | 8K en 24 GB / 32K en 36 GB | KL 0,0171; Top-1 94,4 % | Apache 2.0 | Hugging Face (mlx) |
| Qwen3.5-27B-MLX-3bit | 11,990 GB | No disponible | KL 0,0741; Top-1 89,0 % | Apache 2.0 | Hugging Face (mlx) |
| Qwen3.5-27B-MLX-6bit | 22,998 GB | No disponible | KL 0,0021; Top-1 98,2 % | Apache 2.0 | Hugging Face (mlx) |
| Qwen3.5-27B-MLX-8bit | 29,080 GB | No disponible | KL 0,0013; Top-1 98,6 % | Apache 2.0 | Hugging Face (mlx) |

La model card remite a su archivo BENCHMARKS.md para conocer los archivos de otros publicadores, sus textos y su metodo, pero esos datos no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Solo esta verificada la ejecucion en Apple Silicon con mlx-lm; no se documentan formatos GGUF ni runtimes alternativos, lo que limita el uso a ecosistema Apple.
- La cuantizacion a 4 bits degrada la fidelidad respecto a BF16: KL media de 0,0171 y Top-1 del 94,4 %, frente a 0,0013 y 98,6 % en 8 bits. En tareas sensibles a la precision de token conviene usar 6 u 8 bits.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo; los 16,0 GB corresponden al repo, no a un numero de parametros.
- No se informan los idiomas soportados; no hay garantia documentada de calidad en castellano.
- No hay informacion sobre sesgos, riesgo de alucinacion ni resultados de benchmarks de tareas para el modelo base ni para la cuantizacion.
- La ventana de contexto no se declara nominalmente: 8K y 32K son cifras practicas ligadas a presupuestos de memoria de 24 GB y 36 GB, no especificaciones del modelo.
- Licencia Apache 2.0, permisiva para uso comercial, pero no se detallan condiciones adicionales ni avisos sobre datos de entrenamiento del modelo base en la informacion disponible.
- El soporte de decodificacion especulativa (MTP) exige oMLX 0.8.6rc1 o posterior y activarlo explicitamente; no esta disponible en runtimes antiguos.
- Repo con 330 descargas y 0 likes en el momento del registro: no hay senales de adopcion amplia que avalen el metodo de cuantizacion frente a terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-4bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Metodologia comparativa: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit/blob/main/BENCHMARKS.md
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de Top-1: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit/resolve/main/accuracy-top1-dark.png
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del publicador (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
