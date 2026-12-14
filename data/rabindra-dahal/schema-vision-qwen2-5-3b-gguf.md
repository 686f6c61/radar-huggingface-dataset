# rabindra-dahal/schema-vision-qwen2.5-3b-gguf

## Resumen

Schema-Vision-Qwen2.5-3B (GGUF) es un modelo de vision-lenguaje ajustado por el usuario rabindra-dahal a partir de Qwen/Qwen2.5-VL-3B-Instruct y distribuido en formato GGUF cuantizado. Resuelve una tarea muy concreta de ingenieria de datos: la conversion bidireccional entre codigo ORM de SQLAlchemy 2.0 y diagramas entidad-relacion (ER) o UML renderizados con Graphviz.

El modelo acepta dos flujos: por un lado transforma modelos Python de SQLAlchemy 2.0 en sintaxis DOT de Graphviz para generar diagramas `.png`; por otro, lee imagenes `.png` de esquemas de base de datos y reconstruye modelos SQLAlchemy 2.0 validos con claves primarias, claves foraneas y relaciones `Mapped`. Al estar cuantizado a 4 bits (Q4_K_M) y acompanado de un proyector multimodal en F16, esta pensado para ejecutarse en equipos con recursos limitados mediante motores compatibles con GGUF.

Su relevancia es practica: automatiza una tarea repetitiva del ciclo de vida de bases de datos (documentar y reconstruir esquemas) con un modelo de 3B parametros, lo que reduce el coste de inferencia frente a alternativas de mayor tamano. No obstante, el repositorio no incluye documentacion sobre datos de entrenamiento, benchmarks ni evaluaciones, por lo que su rendimiento real no esta verificado publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformer multimodal con proyector de vision) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`schema-vision-qwen2.5-3b-Q4_K_M.gguf` y `schema-vision-qwen2.5-3b-mmproj-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de Qwen basado en arquitectura transformer con un codificador de vision y un proyector multimodal que traduce representaciones visuales al espacio de tokens del modelo de lenguaje. Sobre esa base, el autor ha realizado un ajuste fino orientado a dos tareas de ingenieria de esquemas: generacion de codigo DOT de Graphviz a partir de modelos SQLAlchemy 2.0, y reconstruccion de modelos SQLAlchemy 2.0 a partir de imagenes de diagramas ER.

La distribucion se hace en GGUF cuantizado a 4 bits (Q4_K_M) junto con un archivo `mmproj` en F16 que contiene el proyector de vision, necesario para la inferencia imagen-a-codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las heredadas del modelo base. El tamano del repositorio es de 3,3 GB.

## Capacidades

- Generacion de codigo: produce sintaxis DOT de Graphviz a partir de modelos SQLAlchemy 2.0.
- Comprension de imagenes: lee diagramas ER/UML en `.png` y extrae la estructura del esquema.
- Reconstruccion de codigo ORM: genera modelos SQLAlchemy 2.0 con `Mapped`, claves primarias, claves foraneas y relaciones.
- Conversacion multimodal: pipeline `image-text-to-text` con soporte conversacional.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades generales del modelo base Qwen2.5-VL-3B-Instruct (razonamiento visual, OCR, comprension de documentos) potencialmente preservadas, aunque no verificadas tras el ajuste fino.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Documentacion automatica de bases de datos: a partir de los modelos SQLAlchemy de un proyecto, el modelo genera el codigo DOT y, renderizado con Graphviz, produce diagramas ER actualizados que se integran en la documentacion tecnica o en el README del repositorio.
- Reconstruccion de esquemas legados: si solo se conserva una imagen del diagrama ER de un sistema antiguo, el modelo puede leerla y generar modelos SQLAlchemy 2.0 con relaciones y claves, acelerando la migracion a un ORM moderno.
- Revision de cambios de esquema en pull requests: el modelo convierte el diff de modelos ORM en un diagrama visual para que los revisores detecten relaciones o claves foraneas anadidas o eliminadas sin leer el codigo Python.
- Generacion de diagramas en pipelines de CI: al ser un GGUF de 3B y 4 bits, puede ejecutarse en runners con GPU modesta o incluso CPU para regenerar diagramas en cada commit y publicarlos como artefacto.
- Apoyo a equipos de analisis funcional: permite a perfiles no tecnicos obtener una representacion visual del modelo de datos a partir del codigo, o viceversa, sin dominar SQLAlchemy.
- Prototipado rapido de esquemas: a partir de un boceto de diagrama ER en papel o en una herramienta de dibujo, el modelo propone el codigo SQLAlchemy inicial que luego el equipo refina.
- Formacion y onboarding: generar diagramas actualizados del esquema para explicar la estructura de datos a nuevos desarrolladores que se incorporan al proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos Q4_K_M de un modelo de 3,09B ocupa del orden de 2 GB; el proyector multimodal F16 anade entre 0,5 y 1 GB adicionales. En la practica, con overhead de contexto y cache KV, se recomienda disponer de 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien funciona en A100/H100 aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en tarjetas de gama media con 6-8 GB de VRAM; en CPU la inferencia es posible pero mas lenta.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF y soporte multimodal (por ejemplo, llama.cpp server con `mmproj`); el etiquetado `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schema-Vision-Qwen2.5-3B (GGUF) | 3,09B | no disponible | Conversion ORM <-> diagrama ER | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3,09B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face (safetensors) |
| Qwen2.5-VL-7B-Instruct | 7B (aproximado) | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros modelos especializados en diagramas ER | no disponible | no disponible | Conversion esquema <-> diagrama | no disponible | no disponible |

El modelo se diferencia del base Qwen2.5-VL-3B-Instruct por el ajuste fino especifico en tareas de SQLAlchemy y Graphviz, a costa de un posible estrechamiento de sus capacidades generales. Frente a una version de 7B del mismo linaje, ofrece menor consumo de memoria y mayor facilidad de despliegue local, aunque no hay datos comparativos de calidad en la tarea objetivo.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: se desconoce la precision real en la generacion de DOT o de modelos SQLAlchemy, por lo que conviene validar las salidas antes de usarlas en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar tablas, columnas o relaciones que no aparecen en la imagen o en el codigo de entrada.
- Ambito muy restringido: el ajuste fino esta orientado a SQLAlchemy 2.0 y Graphviz; su comportamiento en otros ORM (Django, SQLModel, Prisma) o en diagramas con notacion no estandar no esta documentado.
- Idiomas: no se especifican idiomas soportados; el modelo base es multilingue, pero el ajuste fino podria haber degradado el rendimiento fuera del ingles.
- Contexto: no se indica la longitud de contexto efectiva tras la cuantizacion; imagenes grandes o esquemas con muchas tablas pueden exceder la ventana.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion y revisar las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.
- Requiere el archivo `mmproj` en F16 para la inferencia imagen-a-codigo; sin el, el modelo no procesa imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/rabindra-dahal/schema-vision-qwen2.5-3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
