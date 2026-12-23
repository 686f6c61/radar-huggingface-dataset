# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_v1_o0-lr5e-6-letter-full_SFT

## Resumen
Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, desarrollado por el usuario rsoohyun213. Se trata de un modelo multimodal de 3.000 millones de parámetros que procesa entradas de imagen y texto para generar respuestas textuales, entrenado con la librería TRL sobre el modelo base de Alibaba Qwen. El nombre del checkpoint sugiere experimentos de razonamiento espacial ("spatial_reasoning" aparece en la URL de Weights & Biases) y ajustes sobre bloques concretos del modelo.

El interés de esta ficha radica en documentar un fine-tune comunitario de propósito experimental: no hay model card detallada, ni licencia declarada, ni resultados de benchmarks publicados. El repositorio ocupa 75,1 GB, lo que indica que contiene múltiples checkpoints o pesos en precisión completa, muy por encima de los ~6-7 GB que ocuparía un único checkpoint en bf16 de un modelo de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (vision-language) |
| Parametros totales | 3.000 millones (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card muestra el literal "licence: license", sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que combina un codificador visual con un decodificador de lenguaje para tareas image-text-to-text. El ajuste se ha realizado mediante Supervised Fine-Tuning (SFT) con TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128 y Datasets 4.8.5.

El nombre del checkpoint ("v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F2s_v1_o0_cfalse_g1_lr5e-6_letter@full_SFT") y la URL del proyecto en Weights & Biases ("spatial_reasoning@SFT-full") indican experimentos de razonamiento espacial con una tasa de aprendizaje de 5e-6 y ajuste selectivo de bloques ("only_blocks"). No se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del propio SFT.

## Capacidades
- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento multimodal y descripcion de imagenes, heredado del modelo base Qwen2.5-VL-3B-Instruct.
- Conversacion multi-turno en formato de chat (etiquetas de rol user/assistant).
- Capacidades de tool calling y function calling: no documentadas en la informacion disponible para este fine-tune (el modelo base Qwen2.5-VL las soporta, pero no se confirma que se conserven tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso
- Analisis de documentos escaneados: el modelo puede recibir la imagen de una factura o formulario y devolver texto estructurado; su tamano de 3B permite desplegarlo en una unica GPU consumer para procesar lotes de documentos.
- Descripcion automatica de imagenes en catalogos: generacion de pies de foto y metadatos a partir de fotografias de producto, aprovechando la entrada image-text-to-text del pipeline.
- Asistencia visual en aplicaciones de accesibilidad: conversion de capturas o fotos en descripciones textuales para usuarios con discapacidad visual, con coste de inferencia bajo al ser un modelo de 3B.
- Extraccion de informacion de graficos y tablas en imagenes: respuesta a preguntas concretas sobre figuras cientificas o capturas de paneles, util en flujos de analisis de datos.
- Prototipado de agentes visuales: integracion en pipelines de investigacion sobre razonamiento espacial (el proyecto de entrenamiento se llama "spatial_reasoning") para evaluar mejoras frente al modelo base.
- Clasificacion y moderacion de imagenes con justificacion textual: el modelo puede etiquetar contenido y explicar el motivo, util como filtro previo en plataformas de contenido generado por usuarios.
- Educacion y tutoria visual: resolucion de problemas de geometria o diagramas explicados paso a paso, con la ventaja de un modelo pequeno desplegable en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas ni metricas de evaluacion del fine-tune frente al modelo base Qwen2.5-VL-3B-Instruct.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6-7 GB en bf16/fp16 para un checkpoint de 3B; unos 3-4 GB en cuantizacion de 4 bits (estimacion basada en el tamano del modelo base, no verificada en este repo).
- GPU recomendadas: RTX 4090, RTX 3090, A100 40GB, H100 para despliegue en produccion; una RTX 3060 de 12 GB o similar es suficiente en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 75,1 GB, por lo que conviene descargar solo el checkpoint necesario si contiene varios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este fine-tune (rsoohyun213) | 3B | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible en esta ficha | Apache-2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | Apache-2.0 (segun el modelo base) | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | 11B | No disponible en esta ficha | Licencia comunitaria Llama | Hugging Face |

La comparativa se limita a datos de familia y tamano; no hay metricas de rendimiento publicadas para este fine-tune que permitan comparar calidad frente al modelo base.

## Limitaciones y advertencias
- Licencia no declarada de forma explicita ("licence: license"): no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Modelo experimental de investigacion con 0 descargas y 0 likes; no hay evidencia de validacion en produccion.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en tareas de razonamiento visual complejo.
- El ajuste SFT puede haber degradado capacidades del modelo base (tool calling, multilingue, contexto largo) si el dataset de entrenamiento era estrecho; no hay evaluacion que lo confirme.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El nombre del checkpoint sugiere entrenamiento selectivo de bloques ("only_blocks"), lo que puede implicar comportamientos no documentados.
- Tamano del repositorio (75,1 GB) desproporcionado para un modelo de 3B: probablemente contiene multiples checkpoints intermedios; verificar antes de descargar.
- Idiomas soportados no disponibles: no asumir castellano sin probar.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_v1_o0-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Proyecto de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/0hooueh1
