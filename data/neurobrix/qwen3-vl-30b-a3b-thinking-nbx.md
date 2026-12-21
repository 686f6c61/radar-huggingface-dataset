# Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx

## Resumen

Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx es una redistribucion del modelo multimodal Qwen3-VL-30B-A3B-Thinking, desarrollado originalmente por Alibaba Qwen, publicada por el usuario Neurobrix bajo un formato y libreria propios ("neurobrix", "nbx") orientados a inferencia local con Triton. El modelo base es un transformer multimodal de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para tareas de imagen-texto-a-texto con modo de razonamiento explicito (thinking).

La relevancia de esta ficha radica en que el repositorio no es un modelo nuevo, sino un empaquetado alternativo del checkpoint oficial de Qwen con una libreria de ejecucion especifica (neurobrix) que emplea kernels Triton para acelerar la inferencia local. El repo ocupa 186,5 GB y esta sujeto a acceso restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

Al tratarse de una redistribucion, las capacidades, arquitectura y rendimiento del modelo son las del Qwen3-VL-30B-A3B-Thinking original; la informacion disponible en la model card es limitada y muchos detalles tecnicos (idiomas, cuantizaciones, benchmarks) no estan documentados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts (MoE), segun el modelo base Qwen3-VL-30B-A3B-Thinking |
| Parametros totales | 30B (30.000 millones, segun nombre del modelo) |
| Parametros activos | 3B (3.000 millones, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 186,5 GB; libreria neurobrix) |
| Pipeline | image-text-to-text |
| Libreria | neurobrix |
| Modelo base | Qwen/Qwen3-VL-30B-A3B-Thinking |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 186,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-30B-A3B-Thinking: un transformer multimodal con capa de vision integrada y arquitectura Mixture-of-Experts, donde solo una fraccion de los parametros (aproximadamente 3B de 30B) se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El sufijo "Thinking" indica que el modelo base esta entrenado para emitir razonamiento explicito mediante etiquetas think antes de la respuesta final.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La aportacion especifica de Neurobrix consiste en un empaquetado con la libreria neurobrix y kernels Triton para inferencia local; no se documentan cambios en los pesos ni en el entrenamiento respecto al modelo original.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento multimodal con modo thinking (etiquetas think) para tareas que requieren pasos intermedios.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de imagenes, segun el pipeline declarado.
- Capacidades de codigo y matematicas inherentes al modelo base Qwen3-VL, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Inferencia local acelerada con Triton mediante la libreria neurobrix.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de un documento y extraer texto, tablas o campos clave, aprovechando su naturaleza image-text-to-text y el modo thinking para tareas de extraccion estructurada.
- Asistencia visual para accesibilidad: descripcion automatica de imagenes y generacion de texto alternativo en aplicaciones que necesitan comprender contenido visual, con la ventaja de poder ejecutarse en local mediante la libreria neurobrix.
- Revision de capturas de interfaz en QA de software: el modelo puede analizar capturas de pantalla y responder preguntas sobre elementos visibles, util en pipelines de pruebas automatizadas.
- Razonamiento visual en investigacion: analisis de figuras cientificas, graficos o diagramas con explicacion paso a paso gracias al modo thinking del modelo base.
- Clasificacion y enrutado de imagenes en backend: integracion en servicios que reciben imagenes y necesitan una respuesta textual categorizada, con la ventaja de que el acceso gated y la licencia Apache 2.0 permiten despliegue controlado.
- Prototipado de asistentes multimodales en local: al estar empaquetado con kernels Triton y la libreria neurobrix, es adecuado para entornos donde se quiere evitar dependencias de APIs externas y ejecutar el modelo en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa del modelo base de 30B en MoE con 3B activos, la inferencia en precision completa requeriria del orden de 60 GB o mas, mientras que cuantizaciones de 4 bits podrian reducirse a aproximadamente 15-20 GB, pero estos valores no estan confirmados para este empaquetado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el repo de 186,5 GB sugiere pesos en precision alta y no se documenta una version cuantizada.
- Opciones de despliegue: libreria neurobrix (con kernels Triton), segun los tags del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Thinking (modelo base) | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Publico en Hugging Face |
| Otros modelos multimodales MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el propio modelo base Qwen/Qwen3-VL-30B-A3B-Thinking, del que este repositorio es una redistribucion. No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Al ser una redistribucion no oficial del modelo Qwen, no hay garantia de que los pesos o el empaquetado coincidan exactamente con el checkpoint original; conviene verificar la integridad antes de usarlo en produccion.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de descargas.
- La libreria neurobrix es poco conocida y no se documenta su madurez, soporte ni compatibilidad con ecosistemas estandar (vLLM, llama.cpp, TGI), lo que puede limitar la portabilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje multimodales, especialmente en tareas de extraccion de informacion visual; no hay datos de evaluacion especificos para este empaquetado.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un repo gated conviene revisar los terminos adicionales de acceso.
- El tamano del repositorio (186,5 GB) implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking
