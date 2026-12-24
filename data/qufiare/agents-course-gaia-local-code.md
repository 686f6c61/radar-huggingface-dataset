# qufiare/agents-course-gaia-local-code

## Resumen

`qufiare/agents-course-gaia-local-code` no es un modelo de lenguaje: es un repositorio de codigo y ejemplos practicos para el curso de agentes de Hugging Face, publicado por el usuario qufiare. Contiene implementaciones de agentes locales organizadas por unidades del curso: un agente introductorio (`unit1_alfred/`), un agente de Agentic RAG con busqueda sobre notas locales y consulta de clima (`unit3_agentic_rag/`) y un agente local compatible con la interfaz `BasicAgent` para el reto GAIA de la Unidad 4 (`unit4_gaia/`), junto con un script `submit.py` que ejecuta el reto en local y envia la puntuacion al evaluador oficial.

El modelo por defecto que utilizan los scripts es Qwen 2.5 3B en cuantizacion Q4_K_M (aproximadamente 1,9 GB), descargado al cache estandar de Hugging Face. Los agentes no requieren token ni proveedor de inferencia externo, aunque las herramientas de clima y busqueda si necesitan conexion a internet. Su relevancia es acotada: sirve como material de referencia para quien curse el Agents Course y quiera reproducir los ejercicios en local, no como un modelo desplegable en produccion.

Al no alojar pesos propios, la mayor parte de las fichas tecnicas clasicas (arquitectura, parametros, contexto, benchmarks) no son aplicables a este repositorio; los datos que se indican a continuacion corresponden al unico modelo de pesos implicado, Qwen 2.5 3B, o se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de codigo de agentes; modelo por defecto Qwen 2.5 3B (transformer decoder-only) |
| Parametros totales | 3B (modelo por defecto Qwen 2.5 3B); el repositorio en si no aloja pesos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | Q4_K_M para el modelo local por defecto |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | El repositorio contiene codigo; el modelo por defecto se descarga en GGUF cuantizado (Q4_K_M) al cache de Hugging Face |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que analizar: el repositorio contiene scripts Python de agentes que orquestan herramientas y llamadas a un modelo local. La estructura se divide en tres carpetas correspondientes a los ejercicios del curso (`unit1_alfred/`, `unit3_agentic_rag/`, `unit4_gaia/`), cada una con sus dependencias y un README propio, mas una guia general (`GUIA.md`) que describe el flujo, la configuracion y los limites de cada script.

El componente de inferencia es Qwen 2.5 3B en formato GGUF Q4_K_M, de aproximadamente 1,9 GB, descargado una unica vez al cache de Hugging Face. No se detalla en la informacion disponible el backend de ejecucion (por ejemplo, llama.cpp, Ollama o similar), ni datos de entrenamiento del modelo subyacente. No se mencionan tecnicas de RLHF, DPO, decodificacion especulativa ni innovaciones adicionales en la model card.

## Capacidades

- Agentes introductorios con herramientas pequenas en la Unidad 1 (`unit1_alfred/`).
- Agentic RAG sobre notas locales y busqueda en documentos propios (Unidad 3).
- Consulta de clima como herramienta externa (requiere internet).
- Ejecucion local del reto GAIA de la Unidad 4 mediante un agente compatible con la interfaz `BasicAgent`.
- Envio automatico de la puntuacion al evaluador oficial del curso con `unit4_gaia/submit.py`.
- Inferencia local sin token ni proveedor de API externo, usando un modelo GGUF Q4_K_M de ~1,9 GB.
- No se indican capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Reproduccion local de las unidades del Agents Course: los scripts permiten ejecutar los ejercicios de las unidades 1, 3 y 4 en una maquina propia sin depender de servicios externos ni de Spaces Gradio.
- Certificacion del curso: el repositorio documenta que cubre las dos credenciales disponibles (Fundamentals of Agents con el cuestionario de la Unidad 1 y Certificate of Completion con la entrega de caso de uso y el reto GAIA con un minimo del 30%).
- Entregar el reto GAIA sin PRO: Hugging Face exige PRO para alojar un Space Gradio, por lo que el runner se ejecuta en local y envia directamente la puntuacion al evaluador.
- Agentic RAG sobre documentacion propia: la carpeta `unit3_agentic_rag/` sirve como plantilla para construir un agente que recupera informacion de notas locales antes de responder, util para prototipos de busqueda interna.
- Base para prototipar agentes con herramientas: las utilidades de clima y busqueda son ejemplos minimos de definicion y llamada a herramientas en un flujo de agente.
- Formacion y aprendizaje guiado: la presencia de `GUIA.md` y READMEs por carpeta lo hace apto como material de estudio para entender la estructura de un agente con estado y herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no requiere GPU: el modelo por defecto es Qwen 2.5 3B Q4_K_M (~1,9 GB), ejecutable en CPU.
- VRAM estimada para el modelo por defecto en Q4_K_M: en torno a 2-3 GB, suficiente para cualquier GPU consumer actual.
- GPU recomendadas: no se especifican en la model card; por tamano del modelo, cualquier RTX moderna o superior puede ejecutarlo con holgura.
- Opciones de despliegue: los scripts ejecutan el modelo localmente; no se detalla el runtime concreto (no disponible).
- Latencia y throughput: no disponibles.
- Red: las herramientas de clima y busqueda necesitan internet; la descarga inicial del modelo GGUF requiere conexion a Hugging Face.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Modelo implicado | Uso de GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qufiare/agents-course-gaia-local-code | Codigo de agentes para el Agents Course | Qwen 2.5 3B Q4_K_M | No obligatorio | No disponible | Publico en Hugging Face |
| Plantilla GAIA oficial del curso | Space Gradio del reto final | Variable | Requiere Space (PRO) | No disponible | Hugging Face Spaces |
| Otros repositorios de ejercicios del Agents Course | Codigo de agentes | Variable | Opcional | Variable | Hugging Face |

No se dispone de datos suficientes para comparar este repositorio con modelos de la misma categoria (no disponible).

## Limitaciones y advertencias

- El repositorio no aloja pesos: la calidad de las respuestas depende enteramente del modelo local elegido (Qwen 2.5 3B Q4_K_M por defecto).
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales, relevante si se espera razonamiento complejo.
- La puntuacion del reto GAIA depende de las respuestas correctas que evalue el servidor del curso; el autor advierte explicitamente de que no se puede prometer.
- Las unidades 2 y 3 no tienen certificados independientes; el certificado de fundamentos depende del cuestionario de la Unidad 1, no de entregar este codigo.
- Las herramientas de clima y busqueda necesitan conexion a internet, por lo que el flujo no es completamente offline.
- Licencia no disponible: antes de reutilizar el codigo en un proyecto comercial conviene verificar los terminos del repositorio y la licencia de Qwen 2.5 3B.
- Riesgo de alucinacion inherente al modelo subyacente de 3B parametros, especialmente en tareas del reto GAIA que requieren busqueda web o razonamiento multi-paso.
- Idiomas soportados no disponibles; el material del curso y la guia estan redactados en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qufiare/agents-course-gaia-local-code
- Introduccion al curso: https://huggingface.co/learn/agents-course/unit0/introduction
- Unidad 1: https://huggingface.co/learn/agents-course/en/unit1/introduction
- Agentic RAG (Unidad 3): https://huggingface.co/learn/agents-course/en/unit3/agentic-rag/introduction
- Reto final (Unidad 4): https://huggingface.co/learn/agents-course/en/unit4/introduction
- Plantilla GAIA: https://huggingface.co/spaces/agents-course/Final_Assignment_Template
