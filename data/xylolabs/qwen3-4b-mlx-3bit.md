# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX afino de Qwen/Qwen3-4B, el modelo denso causal de 4.0B parametros (3.6B sin embeddings) de la familia Qwen3. La cuantizacion, firmada por Xylolabs, pesa 2.039 GB con 4.05 bits por peso (bpw) y se distribuye como safetensors para ejecucion en Apple Silicon mediante la libreria mlx-lm. El commit de referencia del modelo base es 1cfa9a720891 y la licencia heredada es Apache 2.0.

El objetivo es permitir la ejecucion local de un modelo instruido con 32.768 tokens de contexto nativo en equipos con memoria unificada limitada, aplicando una precision mixta: capas de atencion y capas sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, y RMSNorms en BF16. La cuantizacion se realiza con OBS/GPTQ, una tecnica de cuantizacion post-entrenamiento que compensa el error de redondeo ponderando capas, a diferencia de la cuantizacion por redondeo directo (RTN).

Su relevancia actual radica en que Qwen3-4B incorpora cambio entre modo pensamiento y modo no-pensamiento, soporte de tool calling y mas de 100 idiomas, y esta cuantizacion de 3 bits reduce a 2.039 GB el peso del modelo base, lo que permite ejecutarlo en Macs con 8-16 GB de memoria unificada. El coste es una perdida apreciable de fidelidad frente al BF16: 0.157093 de KL y 84.89 % de acuerdo top-1 en WikiText-2, frente a los 0.001937 y 97.88 % del formato 8 bits de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, atencion con GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | 3 bits afino MLX (grupo 64) con precision mixta: 4/3 bits en atencion y capas sensibles, 3 bits en MLP, 6 bits en embeddings y LM head, BF16 en RMSNorms; cuantizada con OBS/GPTQ |
| Idiomas soportados | 100+ idiomas y dialectos segun el modelo base; no se especifican detalles de idiomas en esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2.039 GB, 4.05 bpw); tamano del repo 2.1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de query y 8 de key/value), entrenado en dos fases: preentrenamiento y post-entrenamiento. Qwen3-4B se presenta como un modelo de la ultima generacion de la serie Qwen, con soporte de cambio entre modo pensamiento y modo no-pensamiento en un mismo modelo, y mejoras en razonamiento, instrucciones, agentes y multilingueismo. No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles explicitos de RLHF/DPO del modelo base.

La cuantizacion de Xylolabs es post-entrenamiento y utiliza OBS/GPTQ (obsoleto de segundo orden / GPTQ) sobre pesos MLX afinos con grupo de 64. La precision se asigna por grupos de capas: atencion y capas iniciales/finales sensibles en 4/3 bits, proyecciones MLP (gate, up, down) en 3 bits, embeddings de token y LM head en 6 bits, y RMSNorms en BF16. La model card declara que el formato de 3 bits esta pensado para uso con memoria limitada, por debajo de 4.5 bits por peso, y recomienda los formatos de 4, 6 y 8 bits de la misma familia para mayor fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo no-pensamiento.
- Razonamiento complejo, matematicas y programacion en modo pensamiento, con cambio entre ambos modos en un mismo modelo (etiquetas think).
- Instrucciones y seguimiento de formatos, con alineacion orientada a preferencias humanas, escritura creativa y role-playing.
- Soporte de tool calling y function calling, con integracion de herramientas externas en modo pensamiento y no-pensamiento.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: mas de 100 idiomas y dialectos, con capacidad de traduccion y seguimiento de instrucciones multilingue.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con YaRN.
- Generacion de codigo y explicacion tecnica, segun el modelo base.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo con un contexto de hasta 32.768 tokens, adecuado para repositorios pequenos y archivos completos, ejecutandose sin GPU dedicada en Apple Silicon.
- Atencion al cliente automatizada: conversaciones multi-turno con historial de hasta 32.768 tokens y soporte multilingue en mas de 100 idiomas, desplegable en local para entornos con restricciones de privacidad.
- Agente con herramientas: uso de tool calling y razonamiento multi-paso para consultar APIs, bases de datos o servicios externos en un flujo de agente, aprovechando el cambio entre modo pensamiento y no-pensamiento.
- Resumen y analisis de documentos largos: la ventana nativa de 32.768 tokens, ampliable a 131.072 con YaRN, permite procesar informes, contratos o articulos completos sin fragmentacion.
- Prototipado de chatbots en Apple Silicon: con 2.039 GB de pesos en 3 bits, cabe en Macs con 8-16 GB de memoria unificada, util para demos, pruebas y desarrollo local con mlx-lm.
- Generacion de codigo en tareas de CI: integracion via mlx-lm para revisiones automaticas, generacion de documentacion o transformacion de codigo dentro de pipelines locales, sin depender de la nube.
- Educacion y tutoria tecnica: explicaciones paso a paso en modo pensamiento para matematicas y programacion, con la opcion de desactivar el modo pensamiento para respuestas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta exclusivamente metricas de fidelidad de la cuantizacion frente a Qwen/Qwen3-4B BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.274 | 0.001937 | 97.88 | 0.001736 | 97.89 |
| Xylolabs MLX 6-bit | 3.366 | 0.004043 | 97.16 | 0.003486 | 97.42 |
| Xylolabs MLX 4-bit | 2.318 | 0.060429 | 89.18 | 0.067858 | 88.93 |
| Xylolabs MLX 3-bit | 2.039 | 0.157093 | 84.89 | 0.138248 | 85.34 |

## Requisitos de hardware

- VRAM/memoria: 2.039 GB de pesos en 3 bits; el total de memoria unificada debe incluir la cache KV y el overhead de mlx-lm. Con contexto corto es viable en 8 GB de memoria unificada; para contextos largos se recomienda 16 GB o mas.
- GPU/SoC recomendados: Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) compatibles con MLX. No es un formato para CUDA.
- Cabe en consumer GPU: no en GPU NVIDIA o AMD, porque el formato es MLX y esta pensado para Apple Silicon. En equipos con GPU dedicada se requeriria un formato compatible (GGUF, safetensors estandar) del modelo base.
- Despliegue: mlx-lm (pip install -U mlx-lm), con el comando mlx_lm.generate; tambien compatible con el ecosistema MLX y, en principio, con servidores de inferencia basados en MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de la model card: el formato de 3 bits esta indicado para memoria limitada; para mayor calidad se recomiendan los formatos de 4, 6 u 8 bits de la misma familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-3bit | 4.0B | 32.768 nativo; 131.072 con YaRN | MLX 3 bits, 2.039 GB | Apache 2.0 | Hugging Face, 1038 descargas |
| Xylolabs/Qwen3-4B-MLX-4bit | 4.0B | 32.768 nativo; 131.072 con YaRN | MLX 4 bits, 2.318 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-6bit | 4.0B | 32.768 nativo; 131.072 con YaRN | MLX 6 bits, 3.366 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-8bit | 4.0B | 32.768 nativo; 131.072 con YaRN | MLX 8 bits, 4.274 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base BF16) | 4.0B | 32.768 nativo; 131.072 con YaRN | safetensors BF16 | Apache 2.0 | Hugging Face |

Rendimiento comparado: en WikiText-2, el formato 3 bits obtiene KL 0.157093 y 84.89 % de acuerdo top-1, frente a 0.060429 y 89.18 % del 4 bits, 0.004043 y 97.16 % del 6 bits, y 0.001937 y 97.88 % del 8 bits. No se dispone de otros modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Perdida de fidelidad de la cuantizacion: con 3 bits, el acuerdo top-1 con BF16 baja a 84.89 % en WikiText-2 y 85.34 % en held-out; la model card recomienda el formato de 3 bits solo para memoria limitada.
- Formato especifico de Apple Silicon: MLX no se ejecuta en GPUs NVIDIA/AMD; el despliegue queda restringido a equipos Apple.
- Riesgo de alucinacion: como todo modelo de 4.0B, puede generar contenido incorrecto, especialmente en modo no-pensamiento y en tareas de razonamiento complejo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero el modelo base y el dataset de entrenamiento pueden introducir sesgos de idioma, cultura y dominio.
- Repeticion: la model card del modelo base advierte de repeticiones infinitas si no se ajustan los parametros de muestreo; recomienda fijar presence_penalty en 1.5.
- Contexto e idioma: la ventana nativa es de 32.768 tokens y requiere YaRN para 131.072; el rendimiento fuera de los idiomas mayoritarios no esta cuantificado en esta cuantizacion.
- Licencia: Apache 2.0 permite uso comercial y modificacion; debe conservarse el aviso de licencia y la atribucion al modelo base y a la cuantizacion.
- Produccion: la cuantizacion de 3 bits no esta verificada para tareas sensibles de precision; para produccion se recomienda validar con un conjunto propio y considerar los formatos de 4, 6 u 8 bits.
- Recuento de parametros: el recuento de parametros del modelo en Hugging Face no esta verificado; no inferir tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Formatos MLX de la misma familia:
  - https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
  - https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Papers referenciados en los tags: arxiv:2309.00071, arxiv:2505.09388
