# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw es una cuantizacion extrema del modelo Mistral 5 Nano Preview (familia NemoChonk), desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original es un transformer de mezcla de expertos (MoE) con 95,2B de parametros totales y 6,7B activos, disenado para ofrecer capacidades frontier con un coste de inferencia bajo y una ventana de contexto de 1M de tokens.

Esta version concreta, publicada por Xylolabs, aplica una cuantizacion STQ (Sushi Trellis Quantization) a 1,75 bits por peso, comprimiendo los pesos a 26,74 GB en formato safetensors para ejecutarse en Macs con Apple Silicon de 32 a 36 GB de memoria unificada. Incluye el drafter MTP (multi-token prediction) y el encoder de vision Pixtral de 30 capas, lo que permite mantener la modalidad image-text-to-text incluso en un formato tan agresivamente comprimido.

Su relevancia radica en que demuestra que un modelo MoE de casi 100B de parametros con vision y 1M de contexto puede desplegarse en hardware de consumo Apple Silicon, algo impensable en su precision original (MXFP4 en H100/H200), a costa de una degradacion medible pero acotada en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision encoder Pixtral 30L y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ a 1,75 bpw (Sushi Trellis Quantization); otros formatos disponibles: GGUF, NVFP4, MLX 2/3/4-bit, Strata, Sushi |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base); lista completa no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (26,74 GB / 24,91 GiB); pack completo 26,78 GB |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Libreria | trellis |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B de parametros totales y 6,7B activos por token, lo que reduce el coste computacional de inferencia a pesar del tamano total. Incorpora un encoder de vision Pixtral de 30 capas para procesar imagenes junto con texto, y un drafter MTP (multi-token prediction) que permite decodificacion especulativa para acelerar la generacion.

Fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo original se distribuye en precision MXFP4 y requiere 1x H100 o 1x H200 en FP8. Esta version de Xylolabs aplica una cuantizacion STQ (Sushi Trellis Quantization) a 1,75 bits por peso, una tecnica de cuantizacion post-entrenamiento orientada a memoria limitada, con pesos almacenados en formato trellis y decodificados mediante el runtime `sushi`.

## Capacidades

- Generacion de texto en aproximadamente 50 idiomas.
- Razonamiento con esfuerzo configurable por peticion: Low (rapido), High (equilibrado, por defecto) y Max (razonamiento exhaustivo multi-paso).
- Comprension de imagenes: entrada multimodal texto + imagen, salida en texto (encoder Pixtral 30L).
- Generacion de codigo y tareas de programacion dentro de un modelo frontier.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agenticas extensas.
- Soporte de tool calling / function calling para flujos agenticos.
- Razonamiento multi-paso y descomposicion de tareas en workflows agenticos.
- Decodificacion especulativa mediante drafter MTP incluido en el pack.
- Capacidad de fine-tuning local (segun la model card del modelo base).

## Casos de uso

- **Asistentes de codigo en local en Mac**: desarrolladores con Macs de 32-36 GB pueden ejecutar un modelo de ~95B con 6,7B activos para autocompletado, generacion de codigo y explicacion de fragmentos, manteniendo el modelo en memoria unificada sin GPU dedicada.
- **Analisis de documentos largos**: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada, util para resumen, extraccion de entidades y preguntas sobre el documento.
- **Flujos agenticos multi-paso**: con tool calling y esfuerzo de razonamiento configurable, el modelo puede orquestar agentes que llaman a APIs, ejecutan pasos intermedios y deciden siguiente accion, ajustando latencia frente a precision por peticion.
- **Procesamiento de imagenes en local**: el encoder Pixtral permite clasificar, describir o extraer informacion de capturas, facturas o diagramas sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- **Prototipado de investigacion en Apple Silicon**: investigadores pueden probar y hacer fine-tuning de un modelo frontier sin acceso a H100/H200, usando la cuantizacion 1,75 bpw como aproximacion de bajo coste.
- **Traduccion y atencion multilingue**: con ~50 idiomas soportados, adecuado para traduccion de soporte, localizacion de contenido y chatbots multilingues en produccion de bajo volumen.
- **Copilotos de chat de alto volumen en hardware de consumo**: la combinacion de 6,7B activos y cuantizacion extrema reduce el coste por token, permitiendo servir conversaciones multi-turno en un Mac de gama alta.

## Benchmarks y rendimiento

Medido en NVIDIA H200 frente al checkpoint upstream MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto held-out en ingles y coreano (ventanas de 512 tokens; 12 prompts greedy):

| Pack | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 26,74 GB | 0,146733 | 83,78% | 0,111171 | 87,12% | 0,207559 | 83,60% | 12/12 |

La model card indica que este pack esta por debajo de 4,5 bits por peso y esta destinado a entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **Memoria**: 26,74 GB (24,91 GiB) de pesos en safetensors; pack completo 26,78 GB. Disenado para Macs Apple Silicon de 32 a 36 GB de memoria unificada.
- **GPU recomendadas**: Apple Silicon con macOS 26.2 o posterior. El modelo base original requiere 1x H100 o 1x H200 en FP8.
- **Consumer GPU**: no cabe en GPUs consumer con 24 GB o menos en este formato; esta pensado para memoria unificada de Apple Silicon de 32-36 GB.
- **Despliegue**: runtime `sushi` con soporte para `mistral5_stq_v1` en Apple Silicon. Otros formatos del mismo modelo estan disponibles en GGUF, NVFP4, MLX 2/3/4-bit, Strata y Sushi.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El pack incluye drafter MTP para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | STQ 1,75 bpw, Apple Silicon |
| NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | NVFP4, GPU NVIDIA |
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 4-bit, Apple Silicon |
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF, llama.cpp |

Las alternativas directas son otras cuantizaciones del mismo modelo base, con distinto equilibrio entre tamano, calidad y runtime. No se dispone de datos de rendimiento comparativo entre formatos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw introduce perdida de calidad medible (KL de 0,11 a 0,21 segun conjunto de evaluacion); no es equivalente al modelo original en MXFP4.
- La model card del modelo base desaconseja su uso para diagnostico medico, asesoria legal u otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas especificas.
- La lista completa de idiomas soportados no esta disponible en la informacion proporcionada; se indica aproximadamente 50 idiomas.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de atribucion y uso; es necesario revisar `LICENSE.md` y `NOTICE` antes de uso comercial.
- Requiere macOS 26.2 o posterior y un runtime `sushi` especifico con soporte `mistral5_stq_v1`; no es portable a otros runtimes sin reconversion.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- No se han publicado datos de latencia ni throughput para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Version NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Version MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Version MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Version MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Version Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Version Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
