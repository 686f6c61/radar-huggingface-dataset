# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es una cuantizacion en NVFP4 del modelo Mistral 5 Nano Preview (familia NemoChonk), un modelo de mezcla de expertos (MoE) multimodal desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Con 95,2B parametros totales y solo 6,7B activos, esta disenado para ofrecer rendimiento de frontera en un unico acelerador GPU, manteniendo bajo el coste de inferencia en cargas de alta concurrencia.

La version NVFP4, publicada por Xylolabs, comprime los pesos de los expertos MoE a FP4 E2M1 con escalas de bloque FP8 E4M3 de tamano 16, rebajando el repositorio a 65,62 GB distribuidos en 4 shards de safetensors. El modelo soporta entradas de texto e imagen, una ventana de contexto de 1M tokens y un esfuerzo de razonamiento ajustable por peticion (low, high, max). Es relevante ahora porque permite desplegar un modelo de 95B en una sola H200, B200 o DGX Spark de 128 GB, algo impracticable en precision completa y atractivo para equipos que quieren capacidades frontier en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDP y DSA, mas capa MTP (multi-token prediction) y bloques FFN densos |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, `group_size=16`); variantes GGUF, MLX 4/3/2-bit y Strata publicadas por Xylolabs |
| Idiomas soportados | Aproximadamente 50 (segun model card upstream; lista detallada no disponible) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (4 shards, 65,62 GB), metadatos en `params.json` |
| Tokenizer | n4-v6 (~262k de vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Precisión de referencia | MXFP4 (checkpoint upstream) |
| Hardware de referencia | 1x NVIDIA H100 o H200 (FP8); para NVFP4, Blackwell (H200, B200, DGX Spark 128 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 28 capas MoE en el tronco, cada una con 512 expertos enrutados, adicionalmente 4 bloques FFN densos y una capa de prediccion multi-token (MTP). La atencion combina mecanismos denominados GDP y DSA. En la cuantizacion NVFP4 solo los expertos enrutados MoE (y los 4 bloques FFN densos) pasan a FP4 E2M1 con escalas FP8 E4M3 de bloque de 16 y escalas globales calibradas; el resto de componentes (torre de vision, embeddings, cabeza de salida, atencion, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no experto de MTP) permanece en BF16.

El entrenamiento fue realizado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition; no se han publicado datos concretos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La model card destaca un mecanismo de esfuerzo de razonamiento (low, high, max) ajustable por peticion, que permite intercambiar latencia y precision en funcion de la tarea.

## Capacidades

- Generacion de texto en aproximadamente 50 idiomas.
- Razonamiento de multiples pasos con nivel de esfuerzo configurable (low, high, max; por defecto high).
- Comprension de imagenes: entrada multimodal texto+imagen con salida de texto.
- Procesamiento de documentos largos y sesiones agenticas extensas gracias a sus 1M tokens de contexto.
- Generacion de codigo y asistencia en tareas de programacion.
- Capacidades de agente y razonamiento multi-paso (declaradas como flujo agentico en la model card).
- Soporte de tool calling / function calling: no se especifica explicitamente en la informacion disponible, pero la orientacion a flujos agenticos sugiere compatibilidad a traves del prompt/sistema; conviene verificarlo en la documentacion de vLLM y Mistral 5.
- Fine-tuning local: la model card upstream indica que puede ejecutarse y ajustarse en local.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con 1M tokens de contexto, permitiendo incluir historial completo del cliente, politicas internas y documentacion de producto sin truncar; el coste se mantiene acotado por los 6,7B parametros activos.
- Generacion de codigo en produccion: integrable en pipelines de desarrollo asistido o revision automatica de PRs; el contexto de 1M tokens permite cargar repositorios completos o grandes ficheros de codigo.
- Analisis de documentos extensos: informes financieros, contratos o documentacion tecnica de cientos de miles de tokens procesables en una sola pasada.
- Copilotos multimodales: atencion a capturas de pantalla, diagramas o imagenes combinadas con texto, por ejemplo soporte de aplicaciones o analisis de interfaces.
- Traduccion y localizacion: cobertura de ~50 idiomas, util para servicios de traduccion multilingue con necesidad de contexto compartido.
- Flujos agenticos con multiples herramientas: la combinacion de 1M de contexto, niveles de razonamiento y soporte multimodal permite construir agentes que recorren tareas extensas con documentos e imagenes como entrada.
- Investigacion y prototipado: investigadores pueden ejecutar en una H100/H200 un modelo de 95B en MoE con solo 6,7B activos, y ajustarlo en local.
- Resumen y analisis de videojuegos/datos visuales: al aceptar imagen y texto, sirve para resumen de capturas o extraccion de informacion de imagenes en pipelines de datos.

## Benchmarks y rendimiento

La model card de la version NVFP4 compara cuantizaciones frente al checkpoint MXFP4+BF16 upstream en NVIDIA H200, sobre WikiText-2, Mistral v15 chat y texto en ingles y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 65,62 GB | 0,003309 | 0,002268 | 0,003373 | 0,002984 | 97,20% | 97,66% | 7/7 |
| Xylolabs W4A4_NVFP4 | 65,62 GB | 0,026479 | 0,017560 | 0,033938 | 0,025992 | 92,34% | 92,86% | 6/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~65,62 GB solo de pesos en NVFP4, mas overhead de KV cache, activaciones y torre de vision en BF16; ~70-80 GB en la practica.
- GPU recomendadas: NVIDIA H200 o B200 (Blackwell para NVFP4); DGX Spark de 128 GB; upstream indica una sola H100 o H200.
- Cabe en GPU consumer: no; los 65,6 GB de pesos excluyen tarjetas de 24 GB o 48 GB.
- Despliegue: vLLM (fork Mistral5-NemoChonk-Preview) con `--tokenizer-mode mistral`. La metadata de cuantizacion reside en `params.json`, sin necesidad de flag `--quantization`.
- Formatos alternativos: GGUF para llama.cpp, MLX 4-bit/3-bit/2-bit para Apple Silicon y Strata, publicados por Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidad | Licencia | Hardware |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (NVFP4) | 95,2B | 6,7B | 1M | Texto e imagen | Mistral 5 Ecosystem OW | 1x H200/B200; GGUF y MLX disponibles |
| NemoChonk-Nano-95B-A7B-Preview (MXFP4 upstream) | 95,2B | 6,7B | 1M | Texto e imagen | Mistral 5 Ecosystem OW | 1x H100/H200 |
| DeepSeek-V3 (referencia MoE) | 671B | ~37B | no disponible en esta ficha | Texto | MIT/su variante | Multi-GPU |
| Llama 3.1 405B | 405B | denso | 128k | Texto | Llama Community | Multi-GPU |

La comparativa con modelos de la misma categoria en precision NVFP4 no esta disponible; los modelos listados sirven como referencia de escala MoE y no como equivalentes exactos de cuantizacion.

## Limitaciones y advertencias

- Licencia: Mistral 5 Ecosystem Open-Weight License; requiere revision de terminos para uso comercial y de redistribucion.
- No disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente en modelos generativos; los niveles de esfuerzo de razonamiento no eliminan la posibilidad.
- Limitacion de contexto: aunque soporta 1M tokens, la calidad en ventanas largas no esta cuantificada en los datos disponibles.
- Requiere hardware Blackwell para NVFP4; H100 no dispone de aceleracion NVFP4 nativa (funcionaria con conversiones o formatos alternativos).
- La cuantizacion W4A4_NVFP4 degrada mas que W4A16_NVFP4 (Mean KL 0,026 vs 0,003); elegir segun tolerancia a perdida de calidad.
- Modelo en fase Preview: pueden cambiar pesos, tokenizer o interfaces entre versiones.
- Idiomas: la lista exacta de los ~50 idiomas no se detalla en la informacion; el modelo puede tener cobertura desigual fuera de ingles y coreano, que aparecen en la evaluacion.
- La integracion agentica y de tool calling no esta documentada de forma explicita; verificar antes de depender de ella en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Repo de despliegue vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repo Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
