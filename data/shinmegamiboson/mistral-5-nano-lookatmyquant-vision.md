# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision

## Resumen

Mistral-5-Nano-LookAtMyQuant-vision es un repositorio complementario del proyecto LookAtMyQuant, publicado por el usuario shinmegamiboson, que contiene el codificador de imagen Pixtral de Mistral 5 Nano en cuatro precisiones de cuantizacion distintas. No es un modelo de lenguaje completo, sino el componente de vision que acompana a los repositorios de texto Mistral-5-Nano-LookAtMyQuant-38GB y Mistral-5-Nano-LookAtMyQuant-32GB, ambos derivados del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.

El objetivo del repositorio es reducir el peso del codificador visual manteniendo la calidad de respuesta en tareas de lectura de graficos y documentos. Segun la model card, el encoder de 1,15 GB a 5,5 bits por peso, combinado con el modelo de texto de 32 GB, obtuvo 32 de 50 preguntas correctas en un conjunto de evaluacion de ChartQA y DocVQA, igualando al modelo de texto original con encoder de 16 bits (3,34 GB) con un peso de vision 2,9 veces menor. El repositorio ocupa 5,8 GB en total y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

La relevancia actual radica en que demuestra que es posible comprimir el encoder visual de un modelo multimodal de gran tamano hasta 0,52 GB (2,5 bits por peso) con una perdida moderada de precision, lo que facilita el despliegue en hardware con memoria limitada mediante el runtime lamq, disponible para Apple Silicon (MLX) y NVIDIA (CUDA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen Pixtral (vision encoder) para Mistral 5 Nano; arquitectura del modelo de texto base no disponible |
| Parametros totales | No disponible (modelo base de 95B totales segun el nombre del repositorio base) |
| Parametros activos | No disponible (el nombre del modelo base sugiere 7B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit floating point (3,34 GB), 5,5 bits por peso (1,15 GB), 4,0 bits por peso (0,83 GB), 2,5 bits por peso (0,52 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible (runtime propio lamq; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el codificador de imagen Pixtral de Mistral 5 Nano, empaquetado en cuatro precisiones. No se proporcionan detalles sobre la arquitectura interna del encoder (numero de capas, dimensiones, mecanismo de atencion) ni sobre el proceso de entrenamiento del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el metodo de cuantizacion LookAtMyQuant (lamq), que produce versiones del encoder desde 16 bits hasta 2,5 bits por peso. La model card reporta la similitud coseno de cada version comprimida frente al encoder de referencia de 16 bits sobre una imagen sintetica: 0,960337 para 5,5 bpw, 0,957632 para 4,0 bpw y 0,918480 para 2,5 bpw. El runtime lamq se instala con `pip install lookatmyquant` en Apple Silicon (MLX) o `pip install 'lookatmyquant[cuda]'` en NVIDIA, y ofrece los comandos `lamq run` y `lamq serve`.

## Capacidades

- Lectura de graficos: responde preguntas sobre imagenes de graficos (evaluado en ChartQA).
- Comprension de documentos: responde preguntas sobre documentos escaneados o imagenes de texto (evaluado en DocVQA).
- Procesamiento multimodal: actua como encoder visual acoplado a los modelos de texto Mistral-5-Nano-LookAtMyQuant-38GB y 32GB.
- Seleccion de precision en tiempo de ejecucion: `--vision auto` descarga el encoder de 4,0 bits por defecto; `--vision 5.5bpw` selecciona el de 1,15 GB.
- Servicio HTTP: el comando `lamq serve` expone el modelo con vision en un puerto configurable.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada (dependen del modelo de texto asociado).

## Casos de uso

- Analisis de graficos de negocio: el encoder de 5,5 bpw (1,15 GB) permite responder preguntas como "que ano tuvo mayores ventas" sobre imagenes de graficos con la misma precision (32% en ChartQA) que el encoder de 16 bits, reduciendo el peso de vision 2,9 veces. Adecuado para informes financieros o paneles de metricas.
- Extraccion de informacion de documentos: con el encoder de 5,5 bpw se alcanza un 96% de precision en DocVQA y una similitud ANLS de 0,9600, lo que lo hace util para digitalizar formularios, facturas o contratos escaneados en entornos con memoria limitada.
- Despliegue en portatiles Apple Silicon: el runtime lamq con MLX permite ejecutar el modelo de texto de 32 GB junto con el encoder de 0,83 GB (4,0 bpw) en equipos con memoria unificada, sin necesidad de GPU dedicada.
- Servicio de preguntas y respuestas sobre imagenes: `lamq serve --vision auto --port 8080` expone un endpoint HTTP para integrar la capacidad de vision en aplicaciones web o pipelines internos.
- Prototipado de asistentes documentales: la combinacion del modelo de texto de 32 GB con el encoder de 0,52 GB (2,5 bpw) ofrece un 60% de precision global en 50 preguntas reales, suficiente para pruebas de concepto y entornos de desarrollo con VRAM reducida.
- Evaluacion comparativa de cuantizacion: el repositorio incluye cuatro precisiones con metricas de similitud coseno y precision por tarea, lo que permite a investigadores medir el compromiso entre tamano y calidad del encoder visual en sus propios conjuntos de datos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 25 preguntas de ChartQA y 25 de DocVQA con imagenes reales, combinando cada encoder con el modelo de texto de 32 GB:

| Modelo de texto | Precision Pixtral | Tamano (GB) | Similitud coseno | ChartQA | DocVQA | Precision global | Similitud DocVQA (0-1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original | 16-bit floating point | 3,34 | Referencia | 32% | 96% | 64% | 0,9983 |
| 32 GB | 16-bit floating point | 3,34 | Referencia | 32% | 92% | 62% | 0,9583 |
| 32 GB | 5,5 bits por peso | 1,15 | 0,960337 | 32% | 96% | 64% | 0,9600 |
| 32 GB | 4,0 bits por peso | 0,83 | 0,957632 | 28% | 88% | 58% | 0,9183 |
| 32 GB | 2,5 bits por peso | 0,52 | 0,918480 | 28% | 92% | 60% | 0,9583 |

La similitud coseno se calcula frente al encoder de referencia de 16 bits sobre una imagen sintetica independiente.

## Requisitos de hardware

- VRAM del encoder: entre 0,52 GB (2,5 bpw) y 3,34 GB (16 bits) solo para el codificador de imagen; debe sumarse la memoria del modelo de texto asociado (repositorios de 32 GB y 38 GB).
- GPU recomendadas: NVIDIA con soporte CUDA mediante `pip install 'lookatmyquant[cuda]'` y el flag `--device cuda`; Apple Silicon con MLX mediante `pip install lookatmyquant`. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Encaje en GPU de consumo: no disponible; depende del modelo de texto de 32 GB o 38 GB que se combine con el encoder.
- Opciones de despliegue: runtime lamq con los comandos `lamq run` y `lamq serve`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La unica comparativa interna es entre las cuatro precisiones del propio encoder, resumida en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio contiene solo el encoder visual; no es un modelo autonomo y requiere combinarse con Mistral-5-Nano-LookAtMyQuant-38GB o Mistral-5-Nano-LookAtMyQuant-32GB.
- La precision en ChartQA es baja en todas las configuraciones (28-32%), lo que limita su uso en tareas de lectura precisa de valores numericos en graficos.
- La cuantizacion a 2,5 bits por peso reduce la similitud coseno a 0,918480 y la precision global al 60%, frente al 64% del encoder de 16 bits.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other"; deben revisarse sus terminos en LICENSE.md antes de cualquier uso comercial.
- No se especifican sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- La fecha de creacion (2026) y el nombre del modelo base (NemoChonk-Nano-95B-A7B-Preview) no han podido verificarse contra fuentes independientes en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Modelo de texto asociado (38 GB): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo de texto asociado (32 GB): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio
