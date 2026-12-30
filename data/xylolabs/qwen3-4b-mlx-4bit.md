# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen
Xylolabs/Qwen3-4B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs con el formato y la libreria MLX, el framework de Apple para ejecutar modelos de lenguaje en silicio de la compania (M1 en adelante). Su proposito es permitir la inferencia local de un modelo de 4 mil millones de parametros en equipos Apple con memoria unificada, reduciendo el peso de los archivos a 2,32 GB frente a los aproximadamente 8 GB del modelo base en BF16.

El paquete mantiene el pipeline de generacion de texto y el modo conversacional y se distribuye bajo licencia Apache 2.0, la misma del modelo base. Incluye una comparativa interna de precision entre cuantizaciones de 3, 6 y 8 bits publicada por el propio autor, medida como divergencia KL y acuerdo top-1 frente a una referencia BF16. Es relevante para desarrolladores que quieren integrar Qwen3 en aplicaciones macOS o iOS sin salir del ecosistema MLX y sin depender de GPUs NVIDIA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B); cuantizacion MLX de 4 bits. La model card de este repo no detalla la arquitectura interna |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3-4B; el recuento no esta verificado en el repo cuantizado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card; el contexto nominal del modelo base no se detalla en la informacion disponible) |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible (el campo de idiomas del repo no especifica valores) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 2,3 GB |
| Libreria de inferencia | mlx-lm |
| Tamano de pesos | 2,32 GB (build 4-bit) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del checkpoint denso Qwen/Qwen3-4B de Alibaba Qwen. El autor no documenta en la model card el metodo exacto de cuantizacion (grupos, escala, calibracion) ni el dataset empleado para calibrar; el repositorio de la organizacion se denomina tensix-bfp-gptq, lo que sugiere una variante de GPTQ con formato de precision de bloque (BFP), aunque este dato no se confirma en el README del modelo. Los pesos se exportan en safetensors con el formato nativo de MLX para ser cargados por mlx-lm.

El modelo base Qwen3-4B es un transformer denso entrenado por Qwen con soporte de modo de razonamiento (thinking) activado por defecto; la model card indica que se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` a mlx_lm.generate. Los datos de entrenamiento del modelo original (tokens, composicion del dataset, fases de RLHF/DPO) no se detallan en la informacion proporcionada. El unico registro de cambios indica que el 2026-12-01 se sustituyeron los pesos de 4 bits por un build de 2,32 GB.

## Capacidades
- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Modo de razonamiento activado por defecto (etiquetas think del modelo base Qwen3), desactivable mediante configuracion de plantilla de chat.
- Capacidades heredadas del modelo base Qwen3-4B en codigo, matematicas y razonamiento general; la model card de esta cuantizacion no enumera capacidades explicitamente.
- Soporte de tool calling y function calling: no documentado en la model card de este repo; depende de la plantilla de chat del modelo base.
- Capacidades multilingues: no disponible en la informacion del repo (campo de idiomas vacio).
- Capacidades de vision y audio: no disponibles; el pipeline es unicamente de texto.
- Ejecucion local en Apple silicon mediante MLX y mlx-lm.

## Casos de uso
- Asistentes conversacionales locales en macOS: con 2,32 GB de pesos en 4 bits, el modelo se puede cargar en Macs con memoria unificada y ofrecer un chatbot privado sin salida a la nube.
- Prototipado rapido en portatiles Apple: el flujo `mlx_lm.chat --model Xylolabs/Qwen3-4B-MLX-4bit` permite iterar sobre prompts y plantillas de chat sin preparar infraestructura de GPU.
- Generacion de codigo asistida en el editor: el modelo base Qwen3-4B esta orientado a tareas de programacion; la version 4-bit mantiene el formato de chat y puede integrarse en plugins locales de IDE en equipos Apple.
- Procesamiento por lotes de documentos con contextos de hasta 32K: resumenes, extraccion de entidades y clasificacion de textos largos ejecutados en local en un Mac con memoria suficiente.
- Educacion e investigacion sobre cuantizacion: la model card incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, utiles para estudiar el compromiso precision/memoria en cuantizaciones de 3 a 8 bits.
- Aplicaciones embebidas en dispositivos Apple: el runtime MLX permite empaquetar la inferencia en apps de macOS o iOS que requieran modelos modestos y sin dependencias de servidores externos.

## Benchmarks y rendimiento
La model card publica una comparativa de precision de las cuantizaciones propias frente a una referencia BF16, medida como divergencia KL (menor es mejor) y acuerdo top-1:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,32 GB | 0,06043 | 89,18% | 0,04768 | 92,04% | 0,06786 | 88,93% |
| Xylolabs MLX 6-bit | 3,37 GB | 0,00404 | 97,16% | - | - | 0,00349 | 97,42% |
| Xylolabs MLX 8-bit | 4,27 GB | 0,00194 | 97,88% | 0,00121 | 98,56% | 0,00174 | 97,89% |
| Xylolabs MLX 3-bit | 2,04 GB | 0,15709 | 84,89% | - | - | 0,13825 | 85,34% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory: 2,32 GB solo para los pesos; el consumo real de memoria incluye la cache KV, que crece con la longitud de contexto (la model card indica 32K como contexto para el 4-bit).
- Plataformas recomendadas: Apple silicon con memoria unificada de 128, 256 o 512 GB segun la tabla de la model card; en la practica, cualquier Mac con silicio Apple y memoria suficiente para pesos y cache KV.
- GPU NVIDIA: no es compatible directamente con este formato; requiere re-convertir a GGUF o safetensors estandar para usarse en CUDA.
- Consumer GPU: no aplica; el compiler MLX esta orientado a GPU metal de Apple.
- Despliegue: mlx-lm (inferencia y chat); otras opciones como vLLM, llama.cpp o TGI no son compatibles con el formato MLX sin conversion adicional.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4B (base) | 32K | MLX safetensors, 2,32 GB | apache-2.0 | Recien publicado, 354 descargas, 0 likes |
| Xylolabs/Qwen3-4B-MLX-8bit | 4B (base) | no disponible | MLX safetensors, 4,27 GB | apache-2.0 | Acuerdo top-1 del 97,88% frente al BF16 |
| Xylolabs/Qwen3-4B-MLX-6bit | 4B (base) | no disponible | MLX safetensors, 3,37 GB | apache-2.0 | Acuerdo top-1 del 97,16% |
| Xylolabs/Qwen3-4B-MLX-3bit | 4B (base) | no disponible | MLX safetensors, 2,04 GB | apache-2.0 | Acuerdo top-1 del 84,89%, mayor perdida |
| Qwen/Qwen3-4B (base) | 4B | no disponible | safetensors BF16 | apache-2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias
- La cuantizacion 4-bit introduce degradacion apreciable: acuerdo top-1 de 89,18% en WikiText-2 y 88,93% en held-out, frente al 97,88% y 97,89% del 8-bit.
- Riesgo de alucinacion inherente a los modelos de 4B; el modo thinking por defecto puede aumentar la longitud de salida y la latencia.
- Dependencia exclusiva del entorno MLX/Apple silicon: no es un formato portable a CUDA sin conversion.
- El campo de idiomas del repo esta vacio; conviene validar el soporte de espanol antes de desplegar en produccion.
- La model card no documenta metodo de cuantizacion ni calibracion, por lo que la reproducibilidad del build es limitada.
- Licencia Apache 2.0 permite uso comercial heredado del modelo base; conviene revisar el NOTICE del repo para comprender los cambios introducidos.
- El recuento de parametros no esta verificado en el repo cuantizado; el tamano de 4B procede del modelo base.

## Enlaces
- https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- https://huggingface.co/Qwen/Qwen3-4B
- https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-4bit/
- https://github.com/ml-explore/mlx
- https://github.com/ml-explore/mlx-lm
- https://github.com/XylolabsInc/tensix-bfp-gptq
