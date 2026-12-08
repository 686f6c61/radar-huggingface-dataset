# vaultai/LingSante-3.1-air-VL-GGUF

## Resumen

LingSante-3.1-air-VL es un modelo multimodal de tipo image-text-to-text desarrollado por Ant Group (inclusionAI) y publicado bajo licencia MIT. El repositorio que nos ocupa, vaultai/LingSante-3.1-air-VL-GGUF, no es un modelo original sino una reempaquetado: fusiona en un unico fichero las dos partes del build Q4_K_M que publico bartowski, anadiendo el proyector de vision en F16, para que herramientas que no saben cargar GGUF divididos puedan ejecutarlo. El modelo base cuenta con 124.414.211.552 parametros (unos 124,4 mil millones), lo que lo situa en la gama de modelos densos grandes con capacidad de vision.

La relevancia de esta ficha es practica: un desarrollador que quiera probar el modelo en local con llama.cpp u Ollama se encuentra con un artefacto de 78,66 GB en cuantizacion Q4_K_M mas un proyector de 0,87 GB. El tag "medical" de la model card indica un enfoque hacia tareas clinicas y de informes de imagen, aunque sus propios autores advierten explicitamente de que no es un dispositivo medico. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parametros totales | 124.414.211.552 (124,4 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y proyector de vision F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card del repositorio GGUF unicamente confirma que se trata de un modelo multimodal image-text-to-text con un proyector de vision separado (mmproj), lo que implica una torre de vision conectada a un modelo de lenguaje mediante un adaptador. El pipeline declarado es image-text-to-text y el tag "conversational" sugiere un ajuste para dialogos multiturno.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El tag "imatrix" en los metadatos indica que la cuantizacion de bartowski se genero con matrices de importancia, una practica habitual para preservar calidad en cuantizaciones agresivas. El reempaquetado de vaultai no modifica los pesos: solo une las dos partes del Q4_K_M y anade el mmproj F16 sin cambios.

## Capacidades

- Generacion de texto y respuesta conversacional multiturno (tag "conversational").
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), incluyendo potencialmente informes de imagen y descripcion de hallazgos radiologicos segun el tag "medical".
- Razonamiento sobre contenido visual y textual en el mismo contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia a la redaccion de informes de imagen: el modelo puede recibir una imagen medica y generar un borrador de descripcion estructurada que un profesional revise, gracias a su naturaleza image-text-to-text y al tag "medical". Requiere supervision humana obligatoria.
- Triaje de imagenes en entornos de investigacion: clasificacion y anotacion preliminar de estudios en pipelines academicos, usando el GGUF con llama.cpp en un servidor con suficiente VRAM.
- Prototipado local sin infraestructura de servidor dividido: al estar en un unico fichero, herramientas que no soportan GGUF multiparte pueden cargarlo directamente, lo que simplifica demos y pruebas de concepto.
- Educacion y formacion medica: generacion de explicaciones sobre hallazgos en imagenes de ejemplo para material docente, siempre con validacion por especialistas.
- Analisis de documentos con figuras: extraccion de informacion de articulos cientificos o informes que combinan texto e imagenes, aprovechando el contexto multimodal.
- Evaluacion comparativa de cuantizaciones: el fichero Q4_K_M de 78,66 GB permite medir la perdida de calidad frente al modelo base en tareas de vision, util para equipos que calibran el coste de desplegar en local.
- Integracion en aplicaciones de escritorio con Ollama o llama.cpp: el par GGUF + mmproj facilita empaquetar una app de analisis de imagenes con un modelo de 124 B cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original menciona que los resultados de benchmarks no establecen eficacia clinica, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 78,66 GB y el proyector F16 0,87 GB; se necesita al menos ~80 GB de memoria combinada (VRAM o VRAM + RAM) para cargar ambos, mas overhead de contexto.
- GPU recomendadas: configuraciones con 80 GB o mas por GPU, como A100 80 GB, H100 80 GB o varias RTX 4090 (24 GB) en paralelo; una sola RTX 4090 no es suficiente para el Q4_K_M completo.
- Cabe en consumer GPU: no en una unica GPU de consumo; posible con offloading parcial a RAM del sistema, a costa de latencia muy alta.
- Opciones de despliegue: llama.cpp, Ollama y otras herramientas compatibles con GGUF y mmproj; vLLM y TGI no consumen GGUF directamente y requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un dispositivo medico: los autores advierten de que los resultados de benchmarks no establecen eficacia clinica y que los informes de imagen y respuestas de salud requieren revision por un profesional cualificado.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion, pero al ser un modelo generativo de 124 B aplicado a dominio clinico el riesgo es relevante y exige validacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se indican; no debe asumirse cobertura multilingue.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el reempaquetado conserva la licencia del modelo base.
- Caveat de produccion: el repositorio es un reempaquetado de terceros (vaultai sobre la cuantizacion de bartowski), no una publicacion oficial de Ant Group; conviene verificar el sha256 y considerar el repositorio original para trazabilidad.
- El tamano de 78,66 GB en Q4_K_M limita el despliegue a infraestructura de gama alta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vaultai/LingSante-3.1-air-VL-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/LingSante-3.1-air-VL-GGUF
