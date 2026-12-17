# plutosione/leaf-ant

## Resumen

Leaf Ant es un modelo de decisión "System 1" desarrollado por el usuario plutosione, orientado a flujos de trabajo de agentes de código y software. A diferencia de los LLM generativos, no produce texto libre: devuelve decisiones tipadas (etiquetas de elección, probabilidades booleanas o distribuciones sobre niveles ordenados) a partir de un estado estructurado en JSON y una pregunta registrada en un esquema. El checkpoint completo ocupa 4,76 MB y se ejecuta en CPU con NumPy, sin necesidad de GPU.

El modelo cubre cuatro flujos registrados: trazas de agentes, atención al cliente, procesamiento de facturas y triaje de incidentes de seguridad. Cada flujo combina características textuales con un modelo ridge, características estructuradas con extra trees, o una mezcla seleccionada sobre datos de validación. Su relevancia radica en ofrecer una alternativa determinista, ligera y auditable a los LLM para decisiones acotadas dentro de pipelines de agentes, con umbral de confianza configurable y rechazo explícito cuando la certeza es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión híbrido: ridge sobre características textuales, extra trees sobre características estructuradas, o mezcla seleccionada en validación |
| Parametros totales | no disponible (checkpoint de 4,76 MB en pesos NumPy; no se expresa en número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; límite de estado: hasta 128 valores JSON visitados y 50.000 caracteres acumulados de cadenas por estado |
| Tipos de cuantizacion | no aplica (pesos NumPy de precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ZIP con pesos NumPy y metadatos de esquema |

## Arquitectura y entrenamiento

El pipeline de inferencia es: estado estructurado y preguntas registradas, emparejamiento de flujo de trabajo, modelo ajustado, probabilidades tipadas y comprobación opcional de confianza. Cada flujo registrado emplea características textuales con un modelo ridge, características estructuradas con extra trees, o una mezcla de ambos seleccionada sobre datos de validación. Los pesos ajustados y los metadatos de esquema se almacenan en el ZIP descargado.

El especialista se ajustó sobre 1.016 estados de flujo de trabajo del dataset Typed Decisions (LocalLLaMA/typed-decisions) y se seleccionó sobre 96 estados de validación separados. El repositorio incluye un entrenador en CPU (`training/train.py`) que ajusta un checkpoint a partir de JSONL etiquetado para cualquiera de los flujos registrados, selecciona una política en validación y escribe un checkpoint junto con un informe de métricas. No se documenta el uso de RLHF, DPO ni datos de entrenamiento adicionales fuera de ese dataset.

## Capacidades

- Decisiones tipadas: Choice devuelve una etiqueta, Boolean devuelve la probabilidad de "sí" y Score devuelve una distribución sobre niveles ordenados junto con una decisión redondeada.
- Umbral de confianza configurable (`min_confidence`): el modelo puede declinar una decisión y devolver `None` cuando la probabilidad no alcanza el umbral.
- Cuatro flujos registrados: trazas de agentes (resultado, riesgo y necesidad de revisión), atención al cliente (categoría, urgencia y derivación a humano), procesamiento de facturas y triaje de incidentes de seguridad.
- Validación estricta de esquema: las preguntas deben coincidir en clave, redacción y criterios con `schemas.json`, y el estado debe respetar el `state_shape` del flujo.
- Servicio HTTP autoalojado (`leafant-serve`) con autenticación por bearer key, endpoint `POST /v1/systemone` y comprobación `GET /health`.
- Entrenamiento sobre datos propios mediante el entrenador incluido.
- No es un modelo generativo: no produce texto libre, no tiene modo de razonamiento y no se documentan capacidades multilingües, de visión ni de audio.

## Casos de uso

- Triaje de alertas de seguridad: el modelo recibe el principal, el historial y el contexto de una alerta y devuelve una decisión de triaje con probabilidades; al ser determinista y ejecutarse en CPU, puede integrarse en el camino caliente de un SIEM sin añadir latencia de GPU.
- Clasificación de tickets de atención al cliente: asigna categoría y urgencia y decide si el caso requiere humano; el umbral de confianza permite derivar a revisión los casos ambiguos en lugar de forzar una etiqueta.
- Procesamiento de facturas: emite una decisión sobre la factura y sus registros de soporte, con distribución sobre niveles ordenados para casos que requieren aprobación escalonada.
- Evaluación de trazas de agentes: puntúa el resultado y el riesgo de una traza y decide si solicitar revisión, lo que permite filtrar ejecuciones de agentes antes de escalarlas a un LLM o a un humano.
- Puerta de decisión en pipelines de CI/CD: el servicio HTTP con bearer key puede actuar como paso de validación que acepta, rechaza o deriva cambios según el estado estructurado recibido.
- Enrutamiento con abstención: en cualquier flujo, el modelo devuelve `None` cuando no alcanza `min_confidence`, lo que facilita construir colas de revisión humana con criterio explícito y auditable.
- Ajuste sobre datos propios: equipos con JSONL etiquetado pueden reentrenar el especialista en CPU para un flujo registrado y desplegar el checkpoint resultante sin infraestructura de GPU.

## Benchmarks y rendimiento

Evaluación sobre 2.000 preguntas archivadas en los cuatro flujos; la precisión ordinal usa el nivel más probable.

| Modelo | Correctas | Precisión |
|---|---:|---:|
| Leaf Ant CPU specialist | 1.478 / 2.000 | 73,90% |
| Archived Jev 1.13 | 1.476 / 2.000 | 73,80% |
| Archived Laya typed specialist | 1.531 / 2.000 | 76,55% |

El intervalo de confianza pareado al 95% para la diferencia de Leaf Ant frente a Jev abarca de −2,45 a +2,60 puntos porcentuales. La model card menciona además un "Pilot threshold" en la sección de benchmarks, pero no se proporcionan datos adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el checkpoint ocupa 4,76 MB y la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier equipo con Python 3.10 o superior; existe un paquete autónomo para Python 3.13 con NumPy, FastAPI y Uvicorn fijados.
- Opciones de despliegue: librería Python (`leafant==0.2.0a2`), servicio HTTP autoalojado (`leafant-serve`) en `127.0.0.1:8000`, o el paquete CPU autónomo con checkpoint y esquemas incluidos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión en el benchmark | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Leaf Ant CPU specialist | Especialista de decisión tipada en CPU | 73,90% (1.478/2.000) | Apache 2.0 | Hugging Face, PyPI, GitHub, demo en Spaces |
| Archived Jev 1.13 | Especialista de decisión archivado | 73,80% (1.476/2.000) | no disponible | archivado |
| Archived Laya typed specialist | Especialista de decisión archivado | 76,55% (1.531/2.000) | no disponible | archivado |

Los tres modelos se evalúan sobre el mismo conjunto de 2.000 preguntas archivadas. Laya obtiene la mayor precisión del grupo; Leaf Ant y Jev están separados por 2 respuestas correctas, con un intervalo de confianza que incluye el cero.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde a preguntas registradas en `schemas.json`; cualquier pregunta fuera de esquema devuelve un error 422.
- El estado está acotado a 128 valores JSON visitados y 50.000 caracteres acumulados de cadenas; estados mayores no son admisibles.
- La precisión global es del 73,90%, insuficiente para decisiones de alto impacto sin revisión humana o umbral de confianza.
- El umbral de confianza puede provocar abstenciones frecuentes: en el ejemplo de la model card, la categoría `billing` obtiene un 37,5% y el modelo devuelve `None` con umbral 0,75.
- El entrenamiento se realizó sobre 1.016 estados de un único dataset; no se documentan sesgos ni evaluación por subgrupos.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Si `LEAFANT_API_KEY` no está definida, el endpoint queda sin autenticación.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni condiciones adicionales del autor.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; el ecosistema y la validación externa son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/plutosione/leaf-ant
- Pesos (ZIP): https://huggingface.co/plutosione/leaf-ant/resolve/main/workflow-specialist.zip?download=true
- GitHub: https://github.com/yessthisiskhaleel/leaf-ant-flash
- PyPI: https://pypi.org/project/leafant/
- Demo: https://huggingface.co/spaces/plutosione/leaf-ant-demo
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Arquitectura y detalles del lector: https://github.com/yessthisiskhaleel/leaf-ant-flash#architecture
