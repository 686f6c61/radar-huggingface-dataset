# plutosione/leaf-ant

## Resumen

Leaf Ant es un modelo de decisión estructurada desarrollado por plutosione, orientado a tareas de "System 1" en flujos de trabajo de agentes de código y software. No es un modelo de lenguaje generativo al uso: recibe un estado estructurado en JSON y una pregunta registrada, y devuelve decisiones tipadas (etiquetas de elección, probabilidades de sí/no o distribuciones sobre niveles ordenados). Su checkpoint ocupa 4,76 MB y se ejecuta íntegramente en CPU con NumPy, lo que lo hace desplegable en entornos con recursos mínimos.

El modelo aborda un problema concreto: sustituir llamadas a LLM grandes por un clasificador ligero y determinista en pasos de decisión acotados (categorización de tickets, triaje de alertas, decisión sobre facturas, evaluación de trazas de agente). La arquitectura combina modelos ridge sobre características de texto, extra trees sobre características estructuradas o una mezcla seleccionada en validación, según el flujo de trabajo. Está publicado bajo licencia Apache 2.0.

Su relevancia actual radica en la eficiencia: ofrece decisiones con probabilidades calibradas y umbral de confianza configurable sin coste de GPU, lo que permite integrarlo en pipelines de agentes como paso de enrutamiento o filtrado previo a un modelo mayor. El repositorio de Hugging Face no contiene pesos en formato estándar de transformer, sino un ZIP con pesos NumPy y metadatos de esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos ridge (texto) + extra trees (estructurado) o mezcla, seleccionados en validación por flujo de trabajo |
| Parametros totales | no disponible (checkpoint de 4,76 MB en pesos NumPy) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de 128 valores JSON visitados y 50.000 caracteres de cadena acumulados por estado |
| Tipos de cuantizacion | no aplica (pesos NumPy de precisión nativa) |
| Idiomas soportados | no disponible (las características de texto dependen del entrenamiento; la model card no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ZIP con pesos NumPy y metadatos de esquema |
| Tamano del repo | 0,0 GB (checkpoint de 4,76 MB) |
| Entorno de ejecución | CPU (NumPy, Python 3.10+) |

## Arquitectura y entrenamiento

El pipeline es: estado estructurado y preguntas registradas → coincidencia de flujo de trabajo → modelo ajustado → probabilidades tipadas → verificación opcional de confianza. Cada flujo de trabajo utiliza características de texto con un modelo ridge, características estructuradas con extra trees, o una mezcla de ambos seleccionada sobre datos de validación. Los pesos ajustados y los metadatos de esquema se almacenan en el ZIP descargado. El especialista admite hasta 128 valores JSON visitados y 50.000 caracteres de cadena acumulados por estado.

El entrenamiento se realizó sobre 1.016 estados de flujo de trabajo, con selección de política sobre 96 estados de validación separados. El conjunto de datos de referencia es LocalLLaMA/typed-decisions. La model card menciona un entrenador en CPU (`training/train.py`) que ajusta un checkpoint desde JSONL etiquetado para cualquiera de los flujos registrados y escribe un informe de métricas. No se detalla la composición del dataset ni si hubo técnicas de alineación tipo RLHF o DPO; no disponible.

## Capacidades

- Decisiones tipadas: Choice devuelve una etiqueta, Boolean devuelve la probabilidad de "sí" y Score devuelve una distribución sobre niveles ordenados más una decisión redondeada.
- Umbral de confianza configurable (`min_confidence`): el modelo puede declinar una decisión y devolver `None` cuando no alcanza el umbral.
- Cuatro flujos de trabajo registrados: trazas de agente (resultado, riesgo y necesidad de revisión), atención al cliente (categoría, urgencia y necesidad de humano), procesamiento de facturas (decisión sobre factura y registros de soporte) y triaje de incidentes de seguridad (alerta con principal, historial y contexto).
- Servicio HTTP autoalojable con autenticación por bearer token, endpoint `POST /v1/systemone` y comprobación `GET /health`.
- Entrenamiento sobre datos propios: ajuste de checkpoints desde JSONL etiquetado para los flujos registrados.
- No soporta generación de texto libre, tool calling genérico, razonamiento multi-paso ni capacidades multimodales; no disponible cualquier capacidad de visión o audio.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: dado un estado con el contenido del ticket, el modelo devuelve categoría, urgencia y probabilidad de requerir un humano; su umbral de confianza permite derivar a revisión los casos dudosos en lugar de forzar una etiqueta.
- Triaje de alertas de seguridad: con principal, historial y contexto de la alerta, produce una decisión de triaje y una distribución de riesgo, adecuado como primer filtro antes de escalar a analistas o a un LLM mayor.
- Procesamiento de facturas: decide sobre una factura y sus registros de soporte con probabilidades tipadas, integrable en un pipeline de cuentas a pagar para separar casos claros de los que requieren revisión manual.
- Evaluación de trazas de agente: clasifica el resultado de una traza, su riesgo y si conviene solicitar revisión, útil para monitorización automática de pipelines de agentes en producción.
- Filtrado previo a un LLM grande: al resolver en CPU y en milisegundos decisiones acotadas, reduce el número de llamadas a modelos mayores en flujos con muchos pasos de clasificación.
- Despliegue en entornos con recursos mínimos: el checkpoint de 4,76 MB y la dependencia exclusiva de NumPy permiten ejecutarlo en contenedores pequeños, CI/CD o dispositivos sin GPU.
- Autoalojamiento como microservicio: el paquete `leafant[serve]` levanta un servicio FastAPI en `127.0.0.1:8000` con autenticación, apto para integrarse en arquitecturas internas.

## Benchmarks y rendimiento

Evaluación sobre 2.000 preguntas archivadas en los cuatro flujos de trabajo (la precisión ordinal usa el nivel más probable):

| Modelo | Correctas | Precisión |
|---|---:|---:|
| Leaf Ant CPU specialist | 1.478 / 2.000 | 73,90% |
| Archived Jev 1.13 | 1.476 / 2.000 | 73,80% |
| Archived Laya typed specialist | 1.531 / 2.000 | 76,55% |

El intervalo de confianza pareado del 95% para la diferencia de Leaf Ant frente a Jev abarca de −2,45 a +2,60 puntos porcentuales. En el umbral de 0,75, Leaf Ant respondió 342 de 2.000 preguntas (el resto se declinaron por falta de confianza). No se publican datos de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecución en CPU con NumPy.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer: no aplica, no necesita GPU.
- CPU: cualquier procesador capaz de ejecutar Python 3.10+ con NumPy; existe un bundle autónomo para Python 3.13 con dependencias fijadas (NumPy, FastAPI, Uvicorn).
- Almacenamiento: checkpoint de 4,76 MB más el paquete `leafant`.
- Opciones de despliegue: paquete Python `leafant` (cliente), `leafant[serve]` (servicio FastAPI en `127.0.0.1:8000`) y bundle ZIP autónomo para CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión (2.000 preguntas) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Leaf Ant CPU specialist | Ridge + extra trees en CPU | 73,90% | Apache 2.0 | Hugging Face, PyPI, GitHub |
| Archived Jev 1.13 | Especialista tipado | 73,80% | no disponible | archivado |
| Archived Laya typed specialist | Especialista tipado | 76,55% | no disponible | archivado |

No se dispone de información sobre parámetros, contexto ni licencia de los modelos archivados comparados; no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde a preguntas registradas en `schemas.json` con la forma de estado exacta del flujo de trabajo; cualquier otra petición devuelve error 422.
- Límites duros por estado: 128 valores JSON visitados y 50.000 caracteres de cadena acumulados.
- En el umbral de 0,75 declinó el 81,4% de las preguntas del benchmark (1.658 de 2.000), lo que exige diseñar un camino de revisión para los casos rechazados.
- Precisión del 73,90%: por debajo del especialista archivado Laya (76,55%); la diferencia frente a Jev no es concluyente según el intervalo de confianza.
- Idiomas soportados no especificados; el rendimiento en idiomas distintos del usado en entrenamiento es incierto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de calibración errónea de probabilidades fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- Si `LEAFANT_API_KEY` no se define, el endpoint queda sin autenticación; es un riesgo de seguridad en despliegues expuestos.
- El paquete está en versión alpha (`0.2.0a2`); la API puede cambiar entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/plutosione/leaf-ant
- GitHub: https://github.com/yessthisiskhaleel/leaf-ant-flash
- PyPI: https://pypi.org/project/leafant/
- Demo: https://huggingface.co/spaces/plutosione/leaf-ant-demo
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Diagramas de arquitectura: https://github.com/yessthisiskhaleel/leaf-ant-flash#architecture
