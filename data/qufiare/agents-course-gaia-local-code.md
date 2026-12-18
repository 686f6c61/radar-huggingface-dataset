# qufiare/agents-course-gaia-local-code

## Resumen

`qufiare/agents-course-gaia-local-code` no es un modelo de lenguajes entrenado, sino un repositorio de código de ejemplo publicado en Hugging Face que reúne las entregas prácticas del curso "Agents Course" de Hugging Face. El autor, `qufiare`, lo estructura en tres carpetas (`unit1_alfred`, `unit3_agentic_rag` y `unit4_gaia`) más una guía de uso, y lo vincula a las credenciales del curso: "Fundamentals of Agents" (cuestionario de la Unidad 1) y "Certificate of Completion" (Unidad 1, una entrega de caso de uso y el reto GAIA de la Unidad 4 con un mínimo del 30 %).

El interés del repositorio es práctico: muestra cómo montar agentes locales que no dependen de un proveedor de inferencia externo. El modelo por defecto que emplean los scripts es Qwen 2.5 1.5B en cuantización Q4_K_M (aproximadamente 1 GB), descargado una sola vez al caché estándar de Hugging Face, sin necesidad de token. Las herramientas de clima y búsqueda sí requieren conexión a internet.

Al tratarse de un repositorio de código y no de pesos, la mayoría de los campos habituales de una ficha de modelo (arquitectura, parámetros, contexto, licencia, benchmarks) no son aplicables o no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene código de agente, no pesos de modelo) |
| Parametros totales | no disponible (el modelo por defecto referenciado es Qwen 2.5 1.5B, 1,5 mil millones de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo local por defecto (Qwen 2.5 1.5B, aprox. 1 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no incluye pesos; descarga Qwen 2.5 1.5B en formato GGUF cuantizado Q4_K_M al caché de Hugging Face) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Es un conjunto de scripts y notebooks organizados en tres entregas del curso de agentes de Hugging Face:

- `unit1_alfred/`: agente introductorio con herramientas pequeñas.
- `unit3_agentic_rag/`: búsqueda sobre notas locales y consulta de clima para Alfred.
- `unit4_gaia/`: agente local compatible con la interfaz `BasicAgent` y el runner del reto GAIA, más `submit.py` para ejecutar el reto localmente y enviar la puntuación al evaluador oficial.

El modelo de inferencia por defecto es Qwen 2.5 1.5B en Q4_K_M, descargado al caché estándar de Hugging Face sin token. No hay datos sobre entrenamiento propio, dataset, RLHF ni innovaciones técnicas del autor.

## Capacidades

- Ejecución de agentes locales con herramientas pequeñas (Unidad 1).
- Agentic RAG sobre notas locales y consulta de clima (Unidad 3).
- Agente compatible con la interfaz `BasicAgent` y el runner del reto GAIA (Unidad 4).
- Envío de puntuaciones al evaluador oficial del reto mediante `submit.py`.
- Inferencia local sin proveedor externo ni token de acceso, usando Qwen 2.5 1.5B Q4_K_M.
- Herramientas de clima y búsqueda con acceso a internet.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento más allá de lo que implementen los propios scripts.

## Casos de uso

- Aprendizaje guiado del curso de agentes de Hugging Face: el repositorio sirve como referencia para completar las entregas de las Unidades 1, 3 y 4 y optar a las credenciales del curso.
- Ejecución local del reto GAIA: `unit4_gaia/submit.py` permite correr el reto en local y enviar la puntuación al evaluador oficial, útil para iterar sin depender de infraestructura externa.
- Prototipado de agentes con herramientas pequeñas: `unit1_alfred/` ofrece un punto de partida mínimo para entender el bucle de agente y las llamadas a herramientas.
- Implementación de Agentic RAG sobre notas locales: `unit3_agentic_rag/` muestra cómo combinar búsqueda sobre documentos propios con consultas de clima dentro de un mismo agente.
- Inferencia local sin token: el uso de Qwen 2.5 1.5B Q4_K_M permite probar agentes en máquinas modestas sin configurar credenciales de proveedores.
- Base para adaptar agentes a otros dominios: los scripts y la guía `GUIA.md` documentan el flujo, la configuración y los límites de cada pieza, lo que facilita sustituir herramientas o el modelo local.
- Reproducibilidad de entregas: cada carpeta incluye sus dependencias y un `README.md` propio, lo que facilita reproducir el entorno de cada unidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el modelo por defecto (Qwen 2.5 1.5B en Q4_K_M), según indica la model card.
- GPU recomendadas: no disponible; el tamaño del modelo permite ejecutarlo en GPU de consumo, pero la información no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo cuantizado (aprox. 1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: no se especifican runners concretos (vLLM, llama.cpp, Ollama, TGI); la model card solo indica que el modelo se descarga al caché estándar de Hugging Face y que no requiere token ni proveedor de inferencia.
- Latencia y throughput: no disponible.
- Conectividad: las herramientas de clima y búsqueda requieren internet; la inferencia del modelo local no.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguajes, por lo que no hay una categoría comparable directa en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como tal ni usarse como checkpoint de pesos.
- La puntuación en el reto GAIA no está garantizada; depende de las respuestas correctas que evalúe el servidor del curso, y la model card exige un mínimo del 30 % para la credencial de completado.
- Las unidades 2 y 3 no tienen certificados independientes; el certificado de fundamentos depende del cuestionario de la Unidad 1, no de subir el código.
- Licencia no disponible: conviene verificar los términos antes de reutilizar el código en proyectos comerciales.
- El modelo por defecto (Qwen 2.5 1.5B Q4_K_M) tiene una capacidad limitada en comparación con modelos de mayor tamaño; los resultados del agente dependerán en parte de esa elección.
- Las herramientas de clima y búsqueda dependen de servicios externos con acceso a internet, lo que introduce latencia y posibles fallos de red.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma específicas del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qufiare/agents-course-gaia-local-code
- Introducción al curso: https://huggingface.co/learn/agents-course/unit0/introduction
- Unidad 1: https://huggingface.co/learn/agents-course/en/unit1/introduction
- Agentic RAG (Unidad 3): https://huggingface.co/learn/agents-course/en/unit3/agentic-rag/introduction
- Reto final (Unidad 4): https://huggingface.co/learn/agents-course/en/unit4/introduction
- Plantilla GAIA: https://huggingface.co/spaces/agents-course/Final_Assignment_Template
