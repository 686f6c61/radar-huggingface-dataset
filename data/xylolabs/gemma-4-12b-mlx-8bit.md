# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

Gemma 4 12B MLX 8-bit es una cuantizacion en 8 bits de los pesos de `google/gemma-4-12B`, el modelo multimodal de tamano medio de la familia Gemma 4 desarrollada por Google DeepMind. La conversión la firma Xylolabs y está pensada para `mlx-lm`, el framework de Apple para ejecutar modelos en silicio unificado (M1/M2/M3/M4/M5). Se han eliminado las torres de visión y audio, de modo que el artefacto resultante es exclusivamente de generación de texto, lo que reduce el peso y simplifica el despliegue en equipos de escritorio Mac.

El modelo base pertenece a una familia que cubre cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. La variante 12B es la intermedia de la gama densa y, en su forma original, procesa texto, imagen, vídeo y audio de forma nativa sin codificadores separados.

Esta cuantizacion concreta es relevante porque permite ejecutar un modelo de casi 12.000 millones de parámetros en un Mac con 16-24 GB de memoria unificada manteniendo una fidelidad alta respecto a BF16: según la model card, el 8-bit conserva un 97,451 % de coincidencia top-1 en WikiText-2, frente al 91,422 % del 4-bit. Es, por tanto, la opción recomendada para quien prioriza calidad sobre ahorro de memoria en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 unified, encoder-free); esta version omite torres de vision y audio |
| Parametros totales | 11.907.350.272 (11,9 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens segun la guia de hardware del autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 8-bit (este repo); existe variante 4-bit en `Xylolabs/gemma-4-12B-MLX-4bit` y GGUF en `Xylolabs/gemma-4-12B-GGUF` |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 12,652 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, disenado con un enfoque multimodal "unificado" y sin codificadores independientes: las entradas de texto, imagen, video y audio se proyectan directamente en el espacio del modelo. La variante 12B incluye audio nativo, a diferencia de otros tamanos de la familia. Incluye modos de razonamiento ("thinking") configurables y ventana de contexto de hasta 256K tokens en el modelo original.

Esta publicacion no entrena el modelo: parte de los pesos de `google/gemma-4-12B` (revision `1a2c77293925`), los convierte a formato MLX y los cuantiza a 8 bits. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al informe tecnico del modelo base (arXiv:2607.02770), no incluido aqui. La innovacion tecnica de este artefacto es la cuantizacion MLX con perdida medida: KL de 0,004048 en WikiText-2 y 0,003660 en held-out, con una comprobacion de respuesta de 6/7.

## Capacidades

- Generacion de texto en modo conversacional y completado de prompts.
- Razonamiento con modos "thinking" configurables (heredado del modelo base; las etiquetas think se gestionan en el prompt).
- Codigo y matematicas: el modelo base esta disenado para tareas de generacion de codigo y razonamiento.
- Multilingue: el modelo base cubre mas de 140 idiomas (no verificado en esta cuantizacion).
- Capacidades multimodales (vision, audio, video): **no disponibles** en esta version, ya que el autor elimino explicitamente las torres de vision y audio.
- Tool calling y function calling: no documentado en la informacion disponible para esta cuantizacion.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente local de escritorio en Mac: con 12,7 GB de pesos cabe en un Mac mini M4 de 24 GB o en un Mac Studio, permitiendo un asistente privado sin conexion a la nube.
- Generacion y revision de codigo en el IDE: el modelo base esta orientado a tareas de codigo; la cuantizacion 8-bit conserva el 97,451 % de coincidencia top-1 con BF16, lo que reduce la degradacion en tareas sensibles a la precision.
- Procesamiento por lotes de documentos largos: con 32K tokens de contexto en esta configuracion se pueden resumir o extraer informacion de contratos, informes o articulos de forma local.
- Prototipado de pipelines de IA generativa: util para validar prompts y flujos en `mlx-lm` antes de escalar a servidores con GPU.
- Traduccion y redaccion multilingue: el modelo base soporta mas de 140 idiomas, adecuado para equipos que trabajan con contenido en varios idiomas.
- Investigacion en cuantizacion: el repositorio incluye curvas de KL y top-1 frente a BF16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion 8-bit en MLX.
- Educacion y demos offline: despliegue en portatiles Apple para talleres o demostraciones sin dependencia de red.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WikiText-2, comparados con los pesos MLX BF16 del modelo base):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 GB | 0,004048 | 97,451 % | 0,003660 | 97,873 % | 6/7 |
| Xylolabs MLX 4-bit | 6,896 GB | 0,054240 | 91,422 % | 0,053412 | 91,608 % | 5/7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,7 GB solo para los pesos en 8-bit; con contexto de 32K y overhead de `mlx-lm` conviene reservar 16-24 GB.
- Hardware recomendado por el autor: Mac mini M4 con 24 GB, Mac Studio M5 Max (36-128 GB), Mac Studio M5 Ultra (96-512 GB).
- Cabe en GPU de consumo (Apple Silicon); no esta pensado para GPU NVIDIA ni CUDA.
- Alternativa 4-bit (6,9 GB) para Mac mini M4 de 16 GB.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` o la API de Python de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-8bit | 11,9 B | 32K (guia del autor) | 8-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-MLX-4bit | 11,9 B | 32K | 4-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-GGUF | 11,9 B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |
| google/gemma-4-12B (base) | 11,9 B | hasta 256K | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos de otros autores para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sin vision ni audio: el autor elimino las torres multimodales; no se puede usar para tareas de imagen, video o audio aunque el modelo base si las soporte.
- Contexto reducido en la practica: la guia de hardware indica 32K tokens, muy por debajo de los 256K del modelo base.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion 8-bit introduce ademas una pequena desviacion (KL ~0,004) que puede afectar a tareas de alta precision.
- Idiomas: aunque el modelo base declara mas de 140 idiomas, no se ha verificado el rendimiento multilingue de esta cuantizacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso `NOTICE` del repositorio y la licencia del modelo base de Google.
- Solo Apple Silicon: no es utilizable en GPU NVIDIA/AMD ni en CPU x86 de forma practica.
- Sin datos de sesgos ni de evaluaciones de seguridad especificas para esta cuantizacion.
- Dependencia de una version concreta de `mlx-lm` (0.32.2); cambios de version pueden alterar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- GitHub: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
