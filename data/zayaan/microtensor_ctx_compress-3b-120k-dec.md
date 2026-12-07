# Zayaan/microtensor_ctx_compress-3b-120k-dec

## Resumen

`Zayaan/microtensor_ctx_compress-3b-120k-dec` es un artefacto publicado en Hugging Face que combina un modelo especializado de 3B parámetros (denominado `ctx_compress-3b-120k-dec`) con un *harness* de software para compactar sesiones de agente sobre Granite 4.0 H Micro. El problema que aborda es la gestión del contexto en sesiones largas de agentes: en lugar de enviar la sesión completa a un modelo grande, el sistema genera un borrador de resumen estructurado en nueve secciones mediante código (`harness/engine.py`) y luego pide al modelo especializado que lo repare.

El paquete no es un modelo base al uso, sino un sistema de compactación determinista: el motor extrae ficheros leídos, creados y editados, tipos de excepción recientes, funciones tocadas, peticiones del usuario y estado actual, usando solo identificadores presentes en la sesión. Después, un verificador (`harness/verifier.py`) acepta la reescritura del modelo solo si se conservan todas las secciones y hechos listados y no falta ningún identificador. No hay escalado a un modelo *frontier*.

La relevancia actual es doble: por un lado, propone un patrón de compactación de contexto con validación determinista que evita el coste y la no determinación de delegar todo el resumen a un LLM grande; por otro, el nombre del modelo sugiere una ventana de contexto de 120k tokens, aunque este dato no se confirma en la información disponible. El modelo tiene 2 descargas y 0 likes en el momento de la consulta, y su licencia es específica (`microtensor-submission`), no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica "3b", sin detalle de arquitectura) |
| Parámetros totales | 3B (según el identificador del modelo; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 120k tokens (inferido del sufijo "120k"; no confirmado en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (licencia "other", enlace a https://www.microtensor.cloud/terms) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo `ctx_compress-3b-120k-dec`. El identificador sugiere un modelo de 3B parámetros con ventana de contexto de 120k tokens y un propósito de compresión de contexto ("ctx_compress"), pero la model card no describe capas, tipo de atención, tokenizador ni si se trata de un transformer denso o de una variante con atención lineal o híbrida. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica documentada no está en el modelo en sí, sino en el *harness* que lo envuelve. El sistema se apoya en la plantilla de minero de Microtensor para Granite 4.0 H Micro y aplica un flujo de tres pasos: (1) un borrador generado por código con nueve secciones fijas, (2) una única pasada de reparación del modelo especializado sobre la salida del borrador, y (3) una verificación que descarta la reescritura si no se preservan todas las secciones y hechos o si falta algún identificador presente en la sesión. El diseño es explícitamente determinista: la misma sesión y la misma respuesta del modelo producen siempre la misma salida.

## Capacidades

- Compactación de sesiones de agente en un resumen estructurado de nueve secciones.
- Extracción determinista de ficheros leídos, creados y editados durante la sesión.
- Registro de tipos de excepción recientes y funciones afectadas.
- Recuperación de las peticiones del usuario y del estado actual de la tarea.
- Reparación controlada de un borrador generado por código (una sola pasada).
- Verificación de integridad: conserva la reescritura solo si todas las secciones y hechos están intactos.
- Restricción a identificadores presentes en la sesión (no introduce nombres nuevos).
- Funcionamiento sin escalado a modelos *frontier*.
- Comportamiento determinista ante la misma entrada y respuesta del modelo.
- Soporte de *tool calling* / *function calling*: no disponible.
- Capacidades multilingües: no disponibles.
- Modo *thinking*, visión o audio: no disponibles.

## Casos de uso

- Compactación de sesiones largas de agentes de código: el *harness* resume en nueve secciones los ficheros tocados, excepciones y peticiones del usuario, permitiendo continuar una sesión sin reenviar todo el histórico al modelo principal. Es adecuado porque el borrador se genera por código y el modelo solo repara, reduciendo coste y variabilidad.
- Integración en pipelines de CI/CD para agentes de reparación de errores: el resumen conserva los tipos de excepción y las funciones afectadas, lo que facilita que un paso posterior del pipeline sepa qué ficheros y funciones revisar sin cargar la sesión completa.
- Memoria de trabajo en asistentes de programación multi-turno: al mantener un estado actual y las peticiones del usuario en un formato fijo, el agente puede retomar tareas tras pausas o cambios de contexto sin perder el hilo.
- Auditoría de sesiones de agente: la verificación determinista y la restricción a identificadores presentes permiten generar resúmenes reproducibles y comprobables para revisión posterior, algo útil en entornos con requisitos de trazabilidad.
- Reducción de coste en despliegues con modelos grandes: al no escalar a un modelo *frontier* y usar un modelo de 3B solo para reparar, el sistema abarata la compactación en comparación con delegar el resumen completo a un LLM mayor.
- Preprocesado para sistemas RAG sobre historiales de agente: el resumen estructurado puede indexarse como documento compacto, preservando ficheros, funciones y estado para búsquedas posteriores.
- Entornos con requisitos de determinismo: dado que la misma sesión y respuesta producen la misma salida, encaja en flujos donde la reproducibilidad es un requisito, como pruebas automatizadas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa para un modelo de 3B parámetros, la inferencia en FP16 requeriría del orden de 6-8 GB de VRAM, y en cuantizaciones de 4 bits podría situarse en torno a 2-3 GB, pero estos valores no están confirmados para este modelo concreto.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño (3B) sería plausible en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.
- Nota: el *harness* descrito es determinista y ejecuta código Python (`engine.py`, `verifier.py`), por lo que requiere un entorno de ejecución Python además del modelo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (compactación de contexto para agentes) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; no hay información al respecto.
- Riesgo de alucinación: el diseño mitiga parcialmente este riesgo al restringir la reescritura a identificadores presentes en la sesión y verificar la integridad, pero el modelo podría introducir reformulaciones incorrectas que el verificador no detecte si los hechos siguen "intactos" formalmente.
- Limitaciones de contexto o idioma: no disponibles; el sufijo "120k" sugiere una ventana de 120k tokens, pero no está confirmado ni se detalla el comportamiento en idiomas distintos del inglés.
- Restricciones de licencia: la licencia `microtensor-submission` es "other" y remite a los términos de Microtensor (https://www.microtensor.cloud/terms); es imprescindible revisarlos antes de cualquier uso comercial, ya que no es una licencia open source estándar.
- El modelo depende de un *harness* específico (plantilla de minero de Microtensor, Granite 4.0 H Micro); su uso fuera de ese entorno no está documentado.
- El sistema no escala a modelos *frontier*, lo que puede limitar la calidad del resumen en sesiones muy complejas.
- El determinismo declarado depende de que la respuesta del modelo sea reproducible; si el backend de inferencia introduce no determinación (por ejemplo, muestreo), la garantía podría no mantenerse.
- Popularidad muy baja (2 descargas, 0 likes) y ausencia de documentación técnica detallada: no hay evidencia de validación externa.
- Formatos de pesos y cuantizaciones no documentados, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Zayaan/microtensor_ctx_compress-3b-120k-dec
- Términos de licencia: https://www.microtensor.cloud/terms
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
