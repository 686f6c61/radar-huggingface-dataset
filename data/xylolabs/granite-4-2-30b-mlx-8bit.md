# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen
Granite-4.2-30b-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo ibm-granite/granite-4.2-30b de IBM, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de generación de texto y conversacional orientado a despliegue local en Mac, donde el cuantizado reduce el peso en disco y memoria a 31,11 GB frente a un checkpoint BF16 de referencia.

La cuantización emplea aritmética afín de 8 bits con grupos de tamaño 64 y mantiene las normas, escalas y sesgos en BF16, lo que conserva la precisión respecto al modelo base: 0,00432 de divergencia KL en WikiText-2 y 97,45 % de acuerdo top-1, según la model card del autor. El repositorio proporciona además una variante de 4 bits (21,52 GB) con mayor pérdida de fidelidad (0,05366 KL y 90,90 % top-1).

Su relevancia práctica radica en que permite ejecutar un modelo de 30.000 millones de parámetros en equipos de 48 GB de memoria unificada con una ventana de contexto de 32K, usando la pila MLX de Apple. La licencia Apache-2.0 facilita el uso comercial, aunque los datos de arquitectura, idiomas y entrenamiento del modelo base no figuran en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformador del modelo base granite-4.2-30b; detalles de arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 30.000 millones (segun el nombre del repositorio y del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin (grupos de 64, normas/escalas/sesgos en BF16); existe variante oficial de 4 bits de Xylolabs |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 31,11 GB |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint ibm-granite/granite-4.2-30b (revisión `9e668ce1`), realizada en formato MLX para Apple Silicon. La model card no describe la arquitectura interna del modelo base, los datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; toda esa información queda fuera de los datos disponibles.

La innovación técnica documentada es el esquema de cuantización: 8 bits afines con grupos de tamaño 64 y los parámetros de normalización, escalas y sesgos en BF16. El autor reporta una divergencia KL media de 0,00432 y un acuerdo top-1 del 97,45 % en WikiText-2 frente a la referencia BF16, así como 0,00272 y 97,95 % en un corpus de prosa reservado. Para contraste, la variante 4-bit del mismo autor obtiene 0,05366 y 90,90 % en WikiText-2.

## Capacidades
- Generación de texto conversacional y no conversacional, según el pipeline declarado (text-generation).
- Inferencia local en Apple Silicon mediante mlx-lm, con una línea de comandos y una API de generación estándar de la librería.
- Ejecución con hasta 32K tokens de contexto en equipos de 48 GB o más, según la tabla de hardware del autor.
- Razonamiento multi-step, uso de herramientas, capacidades multilingües específicas o modos de pensamiento: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede atender diálogos multi-turno en un MacBook Pro o Mac mini de 48 GB con contexto de hasta 32K, manteniendo los datos en el dispositivo sin depender de servicios en la nube.
- Prototipado de aplicaciones de texto generativo con mlx-lm: permite construir una aplicación de generación de texto con `mlx_lm.generate` o su API Python, con un cuantizado de 8 bits de fidelidad cercana al modelo BF16 (97,45 % top-1 en WikiText-2).
- Investigación sobre técnicas de cuantización: la comparación publicada frente a la variante 4-bit permite evaluar la relación entre tamaño (31,11 GB frente a 21,52 GB) y pérdida de precisión (0,00432 frente a 0,05366 KL).
- Procesamiento de documentos largos: la ventana de 32K permite resumir, extraer información o reescribir textos extensos en local, siempre que el equipo tenga al menos 48 GB de memoria unificada.
- Flujos de automatización en Mac Studio con 128 o 256 GB: la tabla de hardware indica ejecución con 32K de contexto en configuraciones superiores, útil para tareas por lotes de generación de texto.
- Evaluación de agentes de programación con MLX: la model card incluye un prompt de inicio para que un agente de código ejecute el modelo en mlx-lm, lo que sirve como prueba de integración en un entorno de desarrollo local.

## Benchmarks y rendimiento
| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 31,11 GB | 0,00432 | 97,45 % | 0,00272 | 97,95 % |
| Xylolabs MLX 4-bit (OBS) | 21,52 GB | 0,05366 | 90,90 % | 0,03195 | 93,08 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria unificada: la tabla del autor indica que el modelo cabe en equipos de 48 GB (MacBook Pro, Mac mini) en adelante, con contexto de 32K.
- Equipos observados: MacBook Pro, Mac mini (48 GB), MacBook Pro y Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB).
- VRAM: no aplica VRAM dedicada, se usan equipos Apple Silicon con memoria unificada; el repositorio ocupa 31,1 GB.
- GPU NVIDIA (A100, H100, RTX 4090): el formato MLX está pensado para Apple Silicon; no hay información sobre ejecución en GPU NVIDIA.
- Despliegue: mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-8bit`). No se proporciona información de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Formato y tamano | Contexto | Fidelidad frente a BF16 | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs/granite-4.2-30b-MLX-8bit | 30B | MLX 8-bit, 31,11 GB | 32K | 0,00432 KL / 97,45 % top-1 (WikiText-2) | Apache-2.0 |
| Xylolabs/granite-4.2-30b-MLX-4bit | 30B | MLX 4-bit (OBS), 21,52 GB | No disponible | 0,05366 KL / 90,90 % top-1 (WikiText-2) | Apache-2.0 |
| ibm-granite/granite-4.2-30b | 30B | Safetensors BF16 | No disponible | Referencia | Apache-2.0 |

No se dispone de datos de otros cuantizados de 8 bits ni de modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias
- La cuantización introduce divergencia respecto al modelo BF16, aunque pequeña (0,00432 KL en WikiText-2); los resultados en tareas concretas pueden variar y no se han medido con benchmarks estándar.
- Los idiomas soportados no están documentados; se desconoce el rendimiento fuera del inglés y de los idiomas cubiertos por el modelo base.
- No se documentan arquitectura, datos de entrenamiento ni proceso de alineación (RLHF/DPO), lo que limita evaluar sesgos conocidos y riesgos de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base ibm-granite/granite-4.2-30b.
- El formato MLX se orienta a Apple Silicon; no se garantiza su funcionamiento en otras plataformas sin conversión.
- Requiere un mínimo de 48 GB de memoria unificada para contexto de 32K según el autor; con menos memoria el modelo no cabe.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en imágenes de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo del autor: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
