# Ravionhf/Tecnod8-embed-v0.1

## Resumen

Tecnod8-embed-v0.1 es un sistema de recuperacion visual de documentos (visual document retrieval) publicado por Ravionhf en Hugging Face. Su funcion es buscar, dada una consulta de texto, una galeria de imagenes de paginas de documentos y devolver identificadores de documento puntuados. El sistema combina un codificador multimodal (topk-io/topk-embed-v1-small), seis bloques compartidos de Qwen4-35B-A3B sin expertos enrutados y nuevas proyecciones de consulta y documento, con una interaccion tardia (late interaction) de vectores de 256 dimensiones.

El build publica un total de 2.991.364.352 parametros neurales. El repositorio pesa 1,5 GB en formato safetensors, lo que indica que solo distribuye el subconjunto Qwen4 y las proyecciones de alineacion; el wrapper MTEB y el paquete compilado tecnod8-embed 0.1.0 se obtienen aparte y resuelven las revisiones fijadas de los modelos base. Un cargador generico de Transformers no puede ejecutar el sistema combinado.

Su relevancia es limitada pero concreta: es un experimento reciente (creado el 26 de diciembre de 2026) con 0 descargas y 0 likes, orientado a un runtime muy especifico (CPython 3.12 sobre Apple Silicon con macOS 14 o superior) y con licencia del componente propio sin especificar mas alla de Apache 2.0 en los componentes upstream. Las matrices de alineacion se ajustaron unicamente con ejemplos sinteticos de presupuestos municipales en ingles y en las 22 lenguas programadas de India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador multimodal TopK (interaccion tardia) + 6 bloques compartidos Qwen4 sin expertos enrutados + proyecciones de alineacion |
| Parametros totales | 2.991.364.352 |
| Parametros activos | No disponible (se indica que la rama Qwen4 omite los expertos enrutados) |
| Longitud de contexto | 128 tokens de consulta, 768 tokens de transcripcion (incluidos prompts); rama auxiliar hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y las 22 lenguas programadas de India (solo en el ajuste de las matrices de alineacion); el resto, no disponible |
| Licencia | Apache 2.0 para componentes upstream; sin licencia abierta adicional para las proyecciones entrenadas ni para el runtime compilado |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema tiene tres piezas: el codificador multimodal TopK (topk-io/topk-embed-v1-small, revision fijada e54485eba...), seis bloques compartidos de Qwen4-35B-A3B (revision c93e56b88...), de los cuales se omiten los expertos enrutados, y proyecciones nuevas de consulta y documento. La recuperacion solo con imagen ejecuta las rutas visual y de consulta del codificador multimodal; el modo emparejado (por defecto) combina evidencia visual y de transcripcion con solapamiento lexico y alineacion multilingue. Los vectores de interaccion tardia tienen 256 dimensiones y las similitudes y reducciones se calculan en float32. Las paginas de alta resolucion se reescalan a cubos de relacion de aspecto.

El entrenamiento de este build se limita a las dos matrices de alineacion, ajustadas con ejemplos sinteticos originales de presupuestos municipales en ingles y en las 22 lenguas programadas de India. Las plantillas tienen vocabulario limitado y no han sido revisadas por hablantes nativos. No se usaron juicios de ViDoRe v3.1 en este ajuste, aunque los desarrolladores ya estaban familiarizados con las tareas publicas por sistemas experimentales anteriores. El entrenamiento upstream es independiente: la metadata MTEB de TopK lista datasets de recuperacion como MS MARCO, mMARCO, MIRACL y tareas ViDoRe anteriores, pero los corpus completos de preentrenamiento y su posible solapamiento son desconocidos. No se indica uso de RLHF ni DPO.

## Capacidades

- Recuperacion visual de documentos: dada una consulta de texto, busca sobre una galeria de imagenes de paginas y devuelve IDs de documento con puntuacion relativa a la galeria.
- Modo emparejado (por defecto): combina evidencia visual, transcripciones alineadas, solapamiento lexico y alineacion multilingue.
- Modo solo imagen: experimento que descarta las transcripciones suministradas y usa solo las rutas visual y de consulta del codificador multimodal.
- Interaccion tardia con vectores de 256 dimensiones para el calculo de similitud.
- Indexacion por lotes: se indexa toda la coleccion en una llamada y se reutiliza un indice temporal para lenguas adicionales de la misma coleccion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Busqueda sobre archivos escaneados: indexar una coleccion de imagenes de paginas (facturas, actas, expedientes) en una sola llamada y recuperar las paginas relevantes para una consulta textual; el modo solo imagen es adecuado cuando no existen transcripciones.
- Archivos municipales multilingues en India: el ajuste de las matrices de alineacion cubre ingles y las 22 lenguas programadas, por lo que el modo emparejado puede puntuar consultas en esas lenguas sobre transcripciones alineadas de la misma coleccion.
- Recuperacion asistida por transcripcion: cuando se dispone de OCR o transcripciones alineadas, el modo emparejado suma solapamiento lexico y evidencia visual, lo que ayuda con paginas de texto denso donde la imagen sola es debil.
- Prototipado de pipelines de retrieval documental en Apple Silicon: el runtime objetivo es CPython 3.12 en macOS 14 o superior, por lo que encaja en entornos de desarrollo en equipos Apple para validar enfoques de interaccion tardia sin depender de GPU dedicadas.
- Evaluacion comparativa de arquitecturas hibridas: util como referencia para medir el efecto de recortar los expertos enrutados de un modelo MoE grande y sustituirlos por seis bloques compartidos en una tarea de recuperacion visual.
- Seleccion de paginas en flujos de revision humana: devolver un ranking con puntuaciones relativas permite a un revisor priorizar paginas candidatas antes de leerlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que ningun resultado de un modelo anterior aplica a esta revision y que no se utilizaron juicios de ViDoRe v3.1 en el ajuste de las matrices de alineacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 1,5 GB contiene solo el subconjunto Qwen4 y las proyecciones; el codificador multimodal TopK y los tokenizers se descargan aparte en tiempo de ejecucion, por lo que el consumo real no se puede derivar del tamano del repo.
- GPU recomendadas: no disponible. El unico entorno soportado documentado es CPython 3.12 sobre Apple Silicon con macOS 14 o posterior.
- Cabe en GPU consumer: no disponible; no se documenta soporte CUDA ni requisitos de VRAM.
- Opciones de despliegue: wrapper MTEB de Tecnod8 junto con el paquete compilado tecnod8-embed 0.1.0. Un cargador generico de Transformers no puede ejecutar el sistema combinado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tecnod8-embed-v0.1 | 2.991.364.352 | 128 / 768 / 4.096 tokens por rama | Recuperacion visual de documentos (interaccion tardia) | Apache 2.0 en upstream; sin licencia adicional para proyecciones y runtime | Hugging Face (0 descargas, 0 likes) |
| topk-io/topk-embed-v1-small | no disponible | no disponible | Codificador multimodal de recuperacion | no disponible | Hugging Face (revision fijada) |
| Qwen/Qwen4-35B-A3B | 35B totales, A3B activos | no disponible | Modelo de lenguaje MoE | no disponible | Hugging Face (revision fijada) |

No se dispone de datos de rendimiento de ninguno de los tres, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Las puntuaciones son relativas a la galeria: no son comparables entre colecciones distintas.
- El ajuste de las matrices de alineacion se hizo con plantillas sinteticas de vocabulario limitado y sin revision por hablantes nativos; la calidad fuera de ese dominio es incierta.
- Las lenguas cubiertas por el ajuste son ingles y las 22 lenguas programadas de India; el resto de idiomas no esta documentado.
- La model card advierte de dificultades con letra pequena, tablas, escaneos de baja calidad y escrituras poco frecuentes; las paginas de alta resolucion se reescalan a cubos de relacion de aspecto.
- El solapamiento entre los corpus de preentrenamiento upstream y las tareas de evaluacion es desconocido.
- Licencia: no hay licencia abierta adicional para las proyecciones entrenadas de forma independiente ni para el runtime compilado; el codigo y los ejemplos de entrenamiento son privados.
- Dependencia fuerte del entorno: solo hay soporte documentado para CPython 3.12 en Apple Silicon con macOS 14 o superior, y se requieren revisiones fijadas de dos repositorios upstream.
- El repositorio no es autosuficiente: sin el wrapper MTEB y el paquete tecnod8-embed 0.1.0 no se puede ejecutar.
- Riesgo de alucinacion: no aplica como generador de texto, pero si a la interpretacion de puntuaciones no calibradas entre consultas.
- Modelo sin uso ni validacion publica en el momento de la ficha (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Ravionhf/Tecnod8-embed-v0.1
- Modelo base TopK: https://huggingface.co/topk-io/topk-embed-v1-small/tree/e54485ebab921f2c18c4d092b3f4c40dcca26781
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- NOTICE (creditos de componentes): https://huggingface.co/Ravionhf/Tecnod8-embed-v0.1/blob/main/NOTICE
- LICENSE (terminos Apache 2.0 de componentes upstream): https://huggingface.co/Ravionhf/Tecnod8-embed-v0.1/blob/main/LICENSE
