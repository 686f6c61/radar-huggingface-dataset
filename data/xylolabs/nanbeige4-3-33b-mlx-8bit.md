# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantizacion en 8 bits del modelo Nanbeige4.3-33B, publicada por Xylolabs para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base, de 33.000 millones de parametros y arquitectura tipo Llama, se distribuye aqui en formato MLX con cuantizacion afin de 8 bits (grupo de 64) y escalas, sesgos y normalizaciones en BF16, lo que permite desplegar un modelo de 33B en equipos con memoria unificada de 64 GB o superior.

El problema que resuelve es doble: por un lado, ofrecer una version de alta fidelidad numerica del modelo base (con una divergencia KL media de 0,0085 frente a la referencia BF16 en WikiText-2), y por otro, hacerlo dentro del ecosistema mlx-lm, orientado a Mac. El repositorio ocupa 35,2 GB, practicamente identico al peso de los tensores cuantizados, y se publica bajo licencia Apache 2.0.

Es relevante ahora porque los modelos de 33B en el rango de alta precision 8-bit empiezan a ser viables en portatiles y estaciones de trabajo con arquitectura ARM de Apple, y Xylolabs publica de forma paralela una variante 4-bit (19,13 GB) para equipos mas limitados, ambas verificadas contra la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tags del repositorio) |
| Parametros totales | 33B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX, afin, g=64); existe variante 4-bit OBS publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo Nanbeige4.3-33B original; la model card solo indica que se trata de una cuantizacion del modelo base y que la arquitectura corresponde a la familia Llama. No se confirma si el modelo base emplea MoE, SSM o atencion hibrida, por lo que debe asumirse transformer denso.

La contribucion tecnica destacable de esta ficha reside en el proceso de cuantizacion: se aplica cuantizacion afin de 8 bits con grupos de 64 elementos, manteniendo normalizaciones, escalas y sesgos en BF16 para conservar precision numerica. Segun las mediciones del autor frente a la referencia BF16, la variante 8-bit obtiene una divergencia KL media de 0,008497 y un 96,64 % de acuerdo top-1 en WikiText-2, y 0,005817 de KL y 97,31 % top-1 en prosa retenida. La variante 4-bit cae a 0,081926 de KL y 88,49 % top-1 en WikiText-2. No se indica si el modelo base original uso RLHF, DPO u otra forma de alineacion.

## Capacidades

- Generacion de texto condicionada por prompt, con pipeline text-generation y soporte para chat/conversacion segun los tags.
- Razonamiento de dominio general segun el comportamiento esperado de modelos de 33B tipo Llama; no hay evaluaciones especificas publicadas.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multistep: no disponible.
- Capacidades multilingues: no documentadas; el repositorio no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX (mlx-lm).

## Casos de uso

- Asistente de desarrollo en local sobre Mac: ejecutable con `mlx_lm.generate` en un MacBook Pro o Mac Studio de 64 GB de memoria unificada, con 32K de contexto, lo que permite trabajar con ficheros completos o varios modulos en una sola sesion sin depender de la nube.
- Generacion de codigo y refactorizacion asistida en flujos de edicion: al ejecutarse en local, el modelo puede recibir el contexto completo de un repositorio pequeno o mediano y responder sin latencia de red, util para tareas de autocompletado y revision.
- Procesamiento de documentos largos: la ventana de 32K permite resumir informes, extraer entidades o responder preguntas sobre contratos y manuales de decenas de miles de tokens en entornos con requisitos de privacidad.
- Atencion al cliente o chatbots internos desplegados en infraestructura propia: la licencia Apache 2.0 y la ejecucion local en Mac permiten construir asistentes conversacionales sin enviar datos a terceros.
- Investigacion en cuantizacion e inferencia en Apple Silicon: el paquete incluye comparativas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite evaluar el impacto real del 8-bit con metodos reproducibles en WikiText-2 y prosa propia.
- Prototipado rapido de aplicaciones con mlx-lm: la integracion con la biblioteca MLX permite cargar el modelo con un solo comando y probar ideas de agentes o pipelines conversacionales antes de pasar a despliegues en GPU.
- Evaluacion de alternativas en el Model Zoo de Xylolabs: al coexistir 4-bit y 8-bit con sus metricas, un equipo puede elegir el compromiso entre memoria (~19 GB frente a ~35 GB) y fidelidad numerica segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64 % | 0,005817 | 97,31 % |
| Xylolabs MLX 4-bit (OBS) | 19,13 GB | 0,081926 | 88,49 % | 0,060831 | 90,56 % |

## Requisitos de hardware

- VRAM / memoria unificada: la model card indica 64 GB, 128 GB y 256 GB de memoria unificada para el 8-bit, con contexto de 32K en todos los casos.
- GPUs recomendadas: el formato MLX esta disenado para Apple Silicon (M-series). No se publican requisitos para GPUs NVIDIA; para esas plataformas habria que usar la variante original del modelo base en otro formato.
- Equipos consumer: si cabe en MacBook Pro y Mac Studio con 64 GB de memoria unificada y contexto de 32K; con menos memoria seria necesario usar la variante 4-bit (19,13 GB).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Nanbeige4.3-33B-MLX-8bit --prompt "Hello"`) y el Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama o TGI no soportan directamente pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Nanbeige4.3-33B-MLX-8bit | 33B | 32K | Apache 2.0 | MLX safetensors | Fidelidad 8-bit (KL 0,0085) |
| Xylolabs Nanbeige4.3-33B-MLX-4bit | 33B | 32K | Apache 2.0 | MLX safetensors | 19,13 GB, KL 0,082, mas portable |
| Nanbeige/Nanbeige4.3-33B | 33B | no disponible | no disponible | safetensors | Modelo base en BF16; referencia de las metricas |
| Otros modelos 30B+ de licencia Apache 2.0 | no disponible | no disponible | Apache 2.0 | no disponible | No se dispone de comparativas publicadas |

Solo se comparan el modelo base y las dos cuantizaciones del mismo autor; no hay datos verificables de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No hay documentacion de sesgos del modelo base; al ser una cuantizacion no se corrige ningun sesgo presente en Nanbeige4.3-33B.
- Riesgo de alucinacion tipico de modelos de generacion de texto de este tamano; no hay evaluaciones de veracidad publicadas.
- Idiomas soportados no documentados; no se garantiza calidad en castellano u otros idiomas distintos del que haya usado el modelo base.
- Licencia Apache 2.0 permite uso comercial siempre que se mantengan los avisos de atribucion y la nota de licencia; no hay restricciones adicionales conocidas en la ficha.
- Compatibilidad: los pesos MLX solo se cargan en entornos Apple Silicon con MLX; no son directamente utilizables en ecosistemas CUDA.
- La cuantizacion 8-bit introduce una degradacion media de ~3,4 % en acuerdo top-1 frente a BF16 en WikiText-2; aceptable para generacion general pero a considerar en tareas de precision.
- El recuento de parametros del nombre del modelo (33B) no esta verificado en el repositorio; no debe inferirse VRAM a partir de el sin comprobar el reparto real de pesos.
- No se publican evaluaciones de tool calling, agentes, matematicas, codigo ni contexto largo real (32K) verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Model base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
