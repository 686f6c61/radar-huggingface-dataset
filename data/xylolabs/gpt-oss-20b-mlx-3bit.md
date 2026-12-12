# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

gpt-oss-20b-MLX-3bit es una cuantizacion a 3 bits del modelo openai/gpt-oss-20b, desarrollada por Xylolabs para su uso con la libreria MLX de Apple. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 20.914.755.648 parametros totales, disenado originalmente por OpenAI para razonamiento, tareas agenticas y generacion de codigo. Esta version comprime los pesos para reducir el tamano del repositorio a 10,0 GB, facilitando su ejecucion en hardware Apple Silicon con memoria unificada limitada.

La relevancia de esta ficha radica en que la cuantizacion permite ejecutar un modelo de 21B parametros en equipos de consumo, manteniendo una calidad razonable segun las metricas de divergencia KL publicadas por el autor. El modelo base emplea una arquitectura MoE con pesos MXFP4 en los expertos, y esta version aplica tecnicas de cuantizacion post-entrenamiento (Full-Hessian Block-OBS + Intra-Block GPTQ) para reducir la precision de forma selectiva por capas.

El modelo hereda las capacidades del gpt-oss-20b original: razonamiento configurable, soporte de tool calling, ejecucion de codigo Python y formato de respuesta harmony. La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 20.914.755.648 |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base declara 3,6B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (gs=64) en expertos, 6-bit en atencion y lm_head, 8-bit en embeddings y router, BF16 en RMSNorms y biases |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con arquitectura Mixture of Experts. OpenAI lo entreno con cuantizacion MXFP4 en los pesos de los expertos, lo que permite que el modelo de 21B parametros se ejecute en 16 GB de memoria. El modelo fue entrenado con el formato de respuesta harmony, que es obligatorio para su correcto funcionamiento. Incluye capacidades de razonamiento configurable (low, medium, high) y acceso completo a la cadena de pensamiento.

Esta version de Xylolabs no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento. Segun la model card, se emplea Full-Hessian Block-OBS con reconstruccion de bloques y GPTQ intra-bloque para los expertos MoE. La asignacion de precision es selectiva: los expertos MLP se cuantizan a 3 bits, las proyecciones de atencion y lm_head a 6 bits, los embeddings y el router a 8 bits, y las RMSNorms, attention sinks y biases se mantienen en BF16 sin perdida. Esta estrategia busca preservar la calidad en las capas mas sensibles mientras reduce el peso de las capas con mayor numero de parametros.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible mediante etiquetas think.
- Generacion de codigo y ejecucion de codigo Python (segun el modelo base).
- Soporte de tool calling y function calling nativo.
- Capacidades agenticas: navegacion web y tareas multi-paso.
- Salidas estructuradas (Structured Outputs).
- Fine-tuning posible (el modelo base es ajustable).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Razonamiento local en Apple Silicon: el modelo puede ejecutarse en Macs con memoria unificada mediante MLX, permitiendo inferencia de un MoE de 21B parametros sin GPU dedicada. Es adecuado para desarrolladores que trabajan en entornos macOS y necesitan un modelo de razonamiento sin conexion.
- Asistente de codigo en el IDE: gracias a las capacidades de generacion de codigo y tool calling del modelo base, puede integrarse en flujos de autocompletado o generacion de funciones, con la ventaja de ejecutarse localmente y evitar el envio de codigo a servicios externos.
- Prototipado de agentes: el soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten scripts, usando la cuantizacion de 3 bits para reducir requisitos de memoria en fases de desarrollo.
- Analisis de documentos con contexto largo: aunque la longitud de contexto no se especifica en la informacion disponible, el modelo base esta disenado para tareas de razonamiento sobre entradas extensas; esta version permite procesarlas en equipos con 10 GB de almacenamiento para pesos.
- Educacion e investigacion: el acceso a la cadena de pensamiento completa facilita el estudio del razonamiento de modelos MoE y la depuracion de respuestas, con la ventaja de una licencia Apache 2.0 sin restricciones.
- Despliegue en entornos con memoria limitada: la cuantizacion a 3 bits reduce el peso a 9,981 GB, lo que permite ejecutar el modelo en equipos donde la version de 8 bits (12,076 GB) no cabria, a costa de una mayor divergencia KL.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL y acuerdo top-1 frente a la referencia completa en GPU, evaluadas en mlx-lm sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512), ademas de una comprobacion de 7 preguntas greedy.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58% | 0,173936 | 74,75% | 0,102711 | 80,40% | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03% | 0,070100 | 85,93% | 0,051645 | 88,58% | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55% | 0,086693 | 84,29% | 0,065725 | 86,83% | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58% | 0,140215 | 77,64% | 0,098732 | 82,03% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 10 GB para los pesos en 3 bits; se recomienda al menos 12-16 GB de memoria unificada para margen de activaciones y contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente). No esta pensado para GPUs NVIDIA/AMD, ya que usa MLX.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx_lm (libreria MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 20,9B | no disponible | apache-2.0 | MLX safetensors | 9,981 GB |
| Xylolabs/gpt-oss-20b-MLX-4bit | 20,9B | no disponible | apache-2.0 | MLX safetensors | 11,468 GB |
| Xylolabs/gpt-oss-20b-MLX-8bit | 20,9B | no disponible | apache-2.0 | MLX safetensors | 12,076 GB |
| openai/gpt-oss-20b (base) | 21B (3,6B activos) | no disponible | apache-2.0 | safetensors MXFP4 | ~16 GB en memoria |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una divergencia KL notablemente mayor que las versiones de 4, 6 y 8 bits, especialmente en el split de chat (KL 0,173936 frente a 0,070100 en 8 bits), lo que puede degradar la calidad en conversaciones.
- El acuerdo top-1 en chat es del 74,75%, inferior al 85,93% de la version de 8 bits; esto implica mayor probabilidad de respuestas divergentes respecto al modelo original.
- El modelo base requiere el formato harmony para funcionar correctamente; usarlo con otro formato puede producir resultados incorrectos.
- La cadena de pensamiento completa no esta pensada para mostrarse a usuarios finales.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; no se detallan restricciones adicionales.
- Al ser una cuantizacion MLX, no es portable a otros runtimes sin conversion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit/blob/main/BENCHMARKS.md
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
