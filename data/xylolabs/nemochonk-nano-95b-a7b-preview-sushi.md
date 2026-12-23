# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi es un empaquetado cuantizado del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs con el objetivo de ejecutarlo en Macs Apple Silicon de 64 GB de memoria unificada. El modelo base es un mixture-of-experts (MoE) de Mistral 5 Nano Preview, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con 95.2B parametros totales y solo 6.7B activos por token, lo que reduce el coste de inferencia a alta concurrencia.

El pack Sushi ocupa 52.61 GB en safetensors (49.00 GiB) y conserva los expertos enrutados nativos en MXFP4, el drafter MTP y la torre de vision Pixtral de 30 capas. El modelo base ofrece una ventana de contexto de 1M tokens, entrada multimodal texto e imagen, esfuerzo de razonamiento configurable (low, high, max) y soporte de aproximadamente 50 idiomas, lo que lo hace relevante para despliegues de agentes de larga duracion y documentos extensos en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con torre de vision Pixtral de 30 capas y drafter MTP |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados); empaquetado Sushi para Apple Silicon; otros formatos del autor: GGUF, NVFP4, MLX 4-bit, MLX 3-bit, MLX 2-bit, Strata, Sushi-STQ-1.75bpw |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (52.61 GB / 49.00 GiB; pack completo 52.66 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95.2B parametros totales y 6.7B activos por token, disenado para servir en una sola GPU H100 o H200 en precision FP8. Incluye un drafter MTP (multi-token prediction) para decodificacion especulativa, expertos enrutados cuantizados en MXFP4 y una torre de vision Pixtral de 30 capas que permite entrada de texto e imagen con salida de texto. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262k tokens.

Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Los detalles concretos del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El pack Sushi de Xylolabs es una recuantizacion del checkpoint upstream MXFP4 + BF16, orientada a Apple Silicon, que mantiene los expertos MXFP4 podados, el drafter MTP y la vision Pixtral.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles: low (respuestas rapidas para tareas simples), high (equilibrio, valor por defecto) y max (razonamiento mas exhaustivo para tareas multi-paso complejas).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generacion de codigo y asistencia de programacion.
- Resumen y traduccion en aproximadamente 50 idiomas.
- Procesamiento de documentos largos y sesiones agenticas extendidas gracias a la ventana de 1M tokens.
- Descomposicion de tareas para flujos agenticos multi-paso (la model card recomienda descomponer explicitamente la tarea).
- Seguimiento de instrucciones estructuradas mediante mensajes de sistema y ejemplos few-shot.
- No se especifica soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Copilotos y chat de alta concurrencia: con solo 6.7B parametros activos por token, el coste de inferencia se mantiene bajo en cargas de produccion con muchos usuarios simultaneos, y el modelo cabe en una unica H100 o H200.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin trocear el contexto.
- Flujos agenticos de larga duracion: el contexto de 1M tokens y el modo de razonamiento max son adecuados para sesiones multi-paso con muchas llamadas a herramientas y estado acumulado.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en asistentes de IDE o revision de codigo; la model card lo cita explicitamente entre sus usos previstos.
- Traduccion y resumen multilingue: con aproximadamente 50 idiomas soportados, sirve para resumir y traducir contenido entre idiomas en entornos empresariales.
- Procesamiento de imagenes con salida textual: la torre Pixtral de 30 capas permite extraer informacion de capturas, diagramas o documentos escaneados y devolver texto estructurado.
- Despliegue local en Mac Apple Silicon: el pack Sushi de 52.61 GB esta pensado para Macs de 64 GB de memoria unificada, lo que permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada.
- Investigacion y ajuste fino local: la model card del base senala que el modelo esta pensado tambien para investigadores que quieran ejecutarlo y ajustarlo localmente.

## Benchmarks y rendimiento

Xylolabs publica metricas de fidelidad de cuantizacion medidas en NVIDIA H200 frente al checkpoint upstream MXFP4 + BF16, sobre WikiText-2, chat de Mistral v15 y texto ingles/coreano reservado (ventanas de 512 tokens, 12 prompts greedy):

| Pack | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Sushi | 52.61 GB | 0.002878 | 97.70% | 0.002308 | 98.24% | 0.004286 | 97.58% | 12/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md y accuracy-by-size.csv para comparativas entre formatos y con packs rivales.

## Requisitos de hardware

- VRAM/memoria estimada: 52.61 GB en safetensors (49.00 GiB) para el pack Sushi; el modelo base en MXFP4 esta pensado para una sola H100 o H200 en FP8.
- GPU recomendadas para el modelo base: 1x H100 o 1x H200.
- Apple Silicon: el pack Sushi esta disenado para Macs de 64 GB de memoria unificada, con macOS 26.2 o posterior y sushi v1.11+.
- Otros formatos del mismo autor (GGUF, NVFP4, MLX 4/3/2-bit, Sushi-STQ-1.75bpw) permiten reducir el footprint para GPUs de consumo o Macs con menos memoria; los requisitos concretos de cada uno no estan disponibles.
- Opciones de despliegue: servidor `sushi` (Apple Silicon) para el pack Sushi; el autor publica variantes GGUF y MLX, lo que sugiere compatibilidad con llama.cpp y MLX, aunque no se detallan comandos de despliegue para esos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi (este) | 95.2B totales / 6.7B activos | 1M | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Pack cuantizado para Mac de 64 GB; base Mistral 5 Nano Preview |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B totales / 6.7B activos | 1M | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Checkpoint upstream MXFP4 + BF16; requiere H100/H200 |
| Otras variantes de Xylolabs del mismo base (GGUF, NVFP4, MLX 4/3/2-bit, Strata, Sushi-STQ-1.75bpw) | 95.2B totales / 6.7B activos | 1M | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Mismo modelo con distintos formatos y tamanos de cuantizacion |

No se dispone de datos sobre modelos comparables de otros autores (parametros, contexto, rendimiento y licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del base indica explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documentan tasas concretas; como cualquier LLM, puede generar contenido incorrecto, especialmente en tareas de razonamiento complejas o con contexto muy largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idioma: se declaran aproximadamente 50 idiomas, pero no se detalla la lista ni la calidad por idioma; la evaluacion de fidelidad del pack Sushi solo cubre ingles y coreano.
- Licencia: Mistral 5 Ecosystem Open-Weight License con atribucion en NOTICE; es necesario revisar los terminos concretos para uso comercial, ya que la licencia no es estandar (etiqueta `other` en Hugging Face).
- El pack Sushi depende de `sushi` v1.11+ y macOS 26.2 o posterior; no es un formato portable a otros entornos sin conversion.
- Las metricas de fidelidad publicadas son de divergencia KL y acuerdo top-1 frente al checkpoint original, no benchmarks de capacidad; no garantizan el rendimiento absoluto del modelo.
- El modelo es una Preview: puede haber cambios de comportamiento o retirada de soporte en versiones futuras.
- El soporte de tool calling y de agentes no se detalla en la informacion disponible, aunque la model card menciona flujos agenticos.

## Enlaces

- Hugging Face (pack Sushi): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Variante Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Repositorio del servidor sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
