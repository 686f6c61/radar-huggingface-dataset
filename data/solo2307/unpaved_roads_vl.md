# solo2307/unpaved_roads_vl

## Resumen

`unpaved_roads_vl` es un modelo vision-lenguaje de dominio especifico, publicado por el usuario `solo2307`, obtenido mediante ajuste fino de `OpenGVLab/InternVL3-2B-hf` para clasificar la superficie de carreteras en seis clases (paved, gravel, earth, laterite, sand y other). El entrenamiento combino QLoRA sobre el backbone del modelo de lenguaje con ajuste fino completo del proyector multimodal, y los adaptadores se fusionaron en pesos `bfloat16` independientes para inferencia nativa con `transformers`.

El modelo resuelve una tarea concreta de teledeteccion y analisis de infraestructura viaria: dada una imagen de una carretera, devolver una unica palabra en minusculas correspondiente a la categoria de firme. Su relevancia radica en que adapta un VLM generalista de 2B a un dominio estrecho con un coste de entrenamiento bajo (QLoRA), manteniendo licencia Apache 2.0 y compatibilidad con el pipeline `image-text-to-text` de Hugging Face.

Los metadatos del Hub indican 4.732.489.216 parametros totales en el checkpoint y un tamano de repositorio de 9,5 GB. No se han publicado datos sobre el numero de imagenes de entrenamiento, la composicion del dataset ni la longitud de contexto efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL3 (backbone de lenguaje + proyector multimodal) |
| Parametros totales | 4.732.489.216 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; QLoRA solo durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | OpenGVLab/InternVL3-2B-hf |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de InternVL3-2B: un codificador visual acoplado a un modelo de lenguaje mediante un proyector multimodal, con el que se construyen las representaciones de imagen que el LLM procesa como tokens. El ajuste fino se realizo con QLoRA sobre el backbone de lenguaje y ajuste fino completo del proyector multimodal dentro de un pipeline denominado `road_forge` en la model card. Posteriormente, los adaptadores QLoRA se fusionaron en pesos `bfloat16` autonomos, de modo que el checkpoint resultante se carga directamente con `AutoModelForImageTextToText` sin necesidad de aplicar adaptadores en tiempo de inferencia.

La tarea de entrenamiento es de clasificacion visual de superficie viaria en seis clases, con prompts que incluyen las definiciones textuales de cada clase y la instruccion de responder con una sola palabra. No se especifican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de superficie de carretera en seis categorias: `paved`, `gravel`, `earth`, `laterite`, `sand` y `other`.
- Generacion de texto condicionada a imagen mediante el pipeline `image-text-to-text` de `transformers`.
- Salida restringida a una unica palabra en minusculas cuando se usa el prompt de entrenamiento, lo que facilita el parseo aguas abajo.
- Conversacion multimodal basica mediante `apply_chat_template` con mensajes que combinan imagen y texto.
- Soporte de inferencia determinista con `do_sample=False` y `max_new_tokens=8` segun el ejemplo de la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni vision generalista fuera del dominio de carreteras.

## Casos de uso

- Inventario y auditoria de red viaria rural: procesar ortofotos o imagenes de dron y clasificar cada tramo en paved, gravel, earth, laterite, sand u other para construir mapas de firme y priorizar mantenimiento.
- Monitorizacion de carreteras no pavimentadas en paises en desarrollo: el modelo distingue earth, laterite y sand, categorias relevantes en vias de tierra donde el tipo de suelo condiciona la estacionalidad de la transitabilidad.
- Analisis de imagenes de satelite o Street View a escala: la salida de una sola palabra permite ejecutar inferencia por lotes sobre miles de recortes y agregar resultados por region sin postprocesado complejo.
- Integracion en pipelines GIS: el resultado de la clasificacion se puede volcar a una capa vectorial o a una base de datos geoespacial para cruzar con datos de trafico y precipitacion.
- Asistencia a sistemas de planificacion de rutas: clasificar el tipo de firme de un corredor antes de asignar vehiculos o estimar costes de desplazamiento en flotas off-road.
- Clasificacion previa en sistemas de conduccion autonoma off-road: como modulo auxiliar que etiqueta el terreno de la via y alimenta a un planificador de navegacion o a un sistema de control de traccion.
- Control de calidad de datasets: usar el modelo como etiquetador automatico para revisar o preanotar imagenes de carreteras antes de entrenar otros modelos de segmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 9,5 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda una GPU con 16 GB o mas para trabajar con comodidad.
- En cuantizacion de 8 bits los pesos bajan a unos 5 GB; en 4 bits, a unos 2,5-3 GB, aunque el autor no publica variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia local sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y, con cuantizacion, potencialmente en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `AutoModelForImageTextToText` (ruta oficial documentada); vLLM y TGI para servir en produccion si aceptan el checkpoint InternVL3; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unpaved_roads_vl | 4,73 B (metadatos) | no disponible | Clasificacion de firme viaria (6 clases) | Apache 2.0 | Hugging Face, 40 descargas |
| OpenGVLab/InternVL3-2B-hf | ~2 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-VL-3B-Instruct | ~3 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| LLaVA-OneVision-0.5B | ~0,5 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |

Frente a los VLM generalistas, `unpaved_roads_vl` sacrifica amplitud de tareas a cambio de una salida muy controlada y alineada con seis etiquetas de firme viaria. No hay benchmarks publicados que permitan comparar su precision con la de los modelos base o alternativas.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: fuera de la clasificacion de superficies de carretera su comportamiento no esta caracterizado y probablemente degrade respecto al InternVL3-2B original.
- La alineacion con las etiquetas depende de reproducir literalmente el bloque de definiciones del prompt de entrenamiento; cambios en la redaccion pueden alterar la salida.
- Riesgo de alucinacion en imagenes ambiguas (carreteras mixtas, superficies parcialmente cubiertas, iluminacion deficiente) sin una clase de confianza ni probabilidades expuestas por defecto.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones por subgrupo geografico; la clasificacion puede sesgarse hacia los tipos de firme predominantes en el dataset de entrenamiento, no publicado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base InternVL3-2B y de los datasets empleados en el ajuste fino, no detallados.
- Checkpoint con solo 40 descargas y 0 likes: no hay evidencia comunitaria de validacion independiente.
- El repositorio ocupa 9,5 GB para un modelo de ~4,7 B de parametros, lo que sugiere pesos en `bfloat16` sin cuantizar; no se ofrecen variantes GGUF ni cuantizadas listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/solo2307/unpaved_roads_vl
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B-hf
