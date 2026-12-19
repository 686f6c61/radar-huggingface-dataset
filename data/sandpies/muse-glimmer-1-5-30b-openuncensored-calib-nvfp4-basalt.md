# sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt es una cuantizacion NVFP4 del modelo Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario sandpies en Hugging Face. Se trata de un pack de pesos en formato Basalt v0.10.0 que combina el stack de texto calibrado a partir de la version BF16 del modelo OpenUncensored con los pesos de embedding y vision de la version NVFP4 de Meta y el asistente correspondiente.

El modelo resuelve el problema de desplegar un modelo de 30B de parametros con vision en entornos con memoria limitada, reduciendo el peso a aproximadamente 38,6 GB en el repositorio. Incluye tres variantes independientes de cuantizacion (Max, MSE y GPTQ) dentro del mismo pack, de las que el usuario debe escoger una.

Es relevante porque demuestra el ecosistema de cuantizacion NVFP4 aplicado a modelos derivados de pesos de Meta, aunque la model card indica que la comparativa de benchmarks esta en progreso y no se han publicado resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B con vision y asistente, segun la model card) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (tres packs: Max, MSE y GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v0.10.0 (repo de 38,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card indica que el stack de texto se calibra a partir de la version BF16 de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored mediante tres metodos: Max, MSE y GPTQ. Todos los packs utilizan los pesos de embedding y vision de Meta NVFP4 (meta-models/Muse-Glimmer-1.5-30B-NVFP4) y el asistente de Meta NVFP4.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion NVFP4 es una tecnica de punto flotante de 4 bits que reduce el peso del modelo manteniendo precision superior a la cuantizacion entera de 4 bits, lo que permite desplegar modelos de 30B en GPUs con memoria reducida.

## Capacidades

- Generacion de texto y razonamiento: el modelo base de 30B esta orientado a tareas generales de lenguaje.
- Vision: el pack incluye pesos de vision de Meta NVFP4, por lo que el modelo soporta entrada multimodal de imagenes.
- Asistente: incluye el asistente de Meta NVFP4, lo que sugiere soporte de conversacion multi-turno.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Variante "Uncensored": el modelo base esta etiquetado como uncensored, lo que implica ausencia de filtros de contenido en el fine-tuning.

## Casos de uso

- Despliegue en GPUs con memoria limitada: el pack NVFP4 reduce el peso a 38,6 GB, permitiendo ejecutar un modelo de 30B con vision en GPUs de 48 GB o inferiores mediante cuantizacion a 4 bits.
- Inferencia multimodal en produccion: los pesos de vision incluidos permiten procesar imagenes junto con texto en aplicaciones de analisis de documentos o descripcion de imagenes.
- Asistentes conversacionales sin filtros: la variante uncensored es adecuada para investigacion en seguridad de modelos, evaluacion de sesgos o aplicaciones donde se requiere menor censura en las respuestas.
- Comparativa de metodos de calibracion: los tres packs (Max, MSE, GPTQ) permiten evaluar el impacto de cada metodo de calibracion en la calidad de la cuantizacion NVFP4.
- Investigacion en cuantizacion: el modelo sirve como caso de estudio para el formato Basalt v0.10.0 y la cuantizacion NVFP4 aplicada a modelos derivados de Meta.
- Prototipado rapido: el formato Basalt y la disponibilidad de tres variantes permiten seleccionar la mejor relacion calidad/tamano sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "the benchmark comparison is in progress".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,6 GB para el pack completo en NVFP4 (tamano del repositorio); cada pack individual puede ocupar menos, pero no se especifica el tamano por pack.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano, se requiere una GPU con al menos 40-48 GB de VRAM (A100 40GB, A6000 48GB, H100 80GB) o multiples GPUs.
- Cabe en consumer GPU: no de forma directa en una RTX 4090 (24 GB) sin offloading o cuantizacion adicional; no se proporcionan datos de despliegue en consumer.
- Opciones de despliegue: formato Basalt v0.10.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt | 30B | no disponible | NVFP4 (Max, MSE, GPTQ) | Apache 2.0 | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una variante uncensored, puede producir contenido no filtrado que requiera supervision en produccion.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos de Meta referenciados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Caveat para produccion: la model card advierte que la comparativa de benchmarks esta en progreso, por lo que no hay evidencia publicada de la calidad de la cuantizacion NVFP4 frente al modelo BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El formato Basalt v0.10.0 es especifico y puede requerir herramientas de despliegue concretas no documentadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Muse-Glimmer-1.5-30B-OpenUncensored-Calib-NVFP4-Basalt
- Modelo base BF16: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Pesos NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Checksums: ./SHA256SUMS (relativo al repositorio)
- Revisiones de origen: ./manifest.json (relativo al repositorio)
- Licencia: ./LICENSE (relativo al repositorio)
- Politica de uso: ./USAGE_POLICY.md (relativo al repositorio)
