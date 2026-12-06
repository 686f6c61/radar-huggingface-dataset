# zook4/threshold-rule-scope

## Resumen

Threshold Rule Scope es un clasificador de texto muy ligero desarrollado por el usuario zook4, orientado a una tarea muy concreta dentro del ecosistema de Cursor: sugerir el modo de activacion adecuado para una regla de proyecto escrita en ingles. Dado el texto de una regla, el modelo devuelve una de cinco etiquetas que se corresponden con los modos de aplicacion de Cursor (Always Apply, Apply to Specific Files, Apply Intelligently, Apply Manually) o una etiqueta de revision (`needs_review`) cuando la evidencia no es suficiente.

No se trata de un modelo neuronal de gran escala, sino de un clasificador basado en conteos de unigramas y bigramas con suavizado, entrenado sobre 40 ejemplos sinteticos escritos a mano. El propio autor lo describe como un modelo de alcance estrecho, disenado para ejecutarse en el navegador y en Node.js sin dependencias de GPU, lo que lo hace relevante para herramientas de desarrollador que necesitan una recomendacion instantanea y determinista sobre como configurar reglas de proyecto.

Por su naturaleza, es un artefacto experimental de nicho: cero descargas y cero likes en el momento de la consulta, licencia no declarada y evaluacion limitada a un conjunto sintetico de sanity check. Resulta util como referencia de patron de clasificacion por reglas estadisticas, pero no como componente de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador estadistico de unigramas y bigramas con conteos suavizados (no neuronal) |
| Parametros totales | no disponible (los pesos se almacenan como conteos en `model.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `model.json` (JSON) y codigo de inferencia `classifier.mjs` |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni redes neuronales. Aprende pesos de unigramas y bigramas a partir de 40 ejemplos sinteticos en ingles escritos a mano, usando conteos de tokens con suavizado. La inferencia consiste en puntuar cada etiqueta candidata a partir de esos conteos y abstenerse (devolviendo `needs_review`) cuando las dos etiquetas mejor puntuadas estan demasiado cerca o cuando la evidencia discriminante es escasa.

El paquete publicado incluye los pesos aprendidos (`model.json`), el entrenador, los ejemplos de entrenamiento, las entradas de evaluacion y los resultados individuales. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un clasificador de este tipo. La innovacion principal es la logica de absteccion, que evita forzar una etiqueta cuando la entrada no encaja claramente en ninguna categoria.

## Capacidades

- Clasificacion de texto en ingles en cinco etiquetas: `always_apply`, `specific_files`, `intelligent_apply`, `manual` y `needs_review`.
- Absteccion calibrada: devuelve `needs_review` cuando las puntuaciones estan empatadas o falta evidencia.
- Inferencia en navegador y en Node.js 20 o superior, sin GPU.
- Ejecucion local descargando `classifier.mjs` y `model.json`.
- Soporte de entradas tipo regla de proyecto de Cursor, incluidas referencias a globs o flujos de trabajo.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- No genera globs fiables a partir de prosa; solo sugiere el modo de activacion.

## Casos de uso

- Configuracion asistida de reglas en Cursor: al crear una regla de proyecto, el desarrollador escribe su intencion y el modelo sugiere si debe aplicarse siempre, a archivos concretos, de forma inteligente o manualmente, reduciendo la friccion de configuracion.
- Validacion previa al commit en repositorios con muchas reglas: un script en Node.js puede recorrer las reglas del proyecto y marcar con `needs_review` aquellas cuyo alcance no esta claro, para que el equipo las reescriba.
- Herramienta de documentacion interna: generar una tabla que asocie cada regla con su modo recomendado, facilitando la revision por parte de otros miembros del equipo.
- Integracion en el editor o en una extension de navegador: al ser un clasificador pequeno en JSON con inferencia en JavaScript, puede ejecutarse del lado del cliente sin llamadas a servidor.
- Filtro de calidad en pipelines de contribucion: rechazar o marcar reglas ambiguas antes de fusionarlas en la rama principal, usando la etiqueta `needs_review` como senal.
- Prototipado de clasificadores de intencion: sirve como plantilla reproducible para construir clasificadores de alcance estrecho con conjuntos de datos sinteticos y logica de absteccion, sin infraestructura de GPU.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Resultado |
|---|---|
| Sanity set sintetico, reglas con alcance definido | 12 de 12 correctas |
| Sanity set sintetico, casos de revision | 3 de 3 devueltos como `needs_review` |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos proceden de un conjunto sintetico del mismo dominio que el entrenamiento, por lo que no son extrapolables a repositorios reales ni a entradas en otros idiomas.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos son un JSON pequeno y la inferencia es aritmetica de conteos en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU de consumo: si, pero no es necesario usarla.
- Despliegue: Node.js 20 o superior con `classifier.mjs` y `model.json`; tambien en navegador mediante el Space de demostracion.
- Latencia y throughput: no disponibles de forma numerica; por la naturaleza del modelo (busqueda de conteos sobre un JSON pequeno), la latencia esperada es de orden de milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Threshold Rule Scope | no disponible (conteos JSON) | no aplica | Clasificador de n-gramas | no disponible | Hugging Face, 0 descargas |
| Clasificadores de intencion basados en scikit-learn | variable | no aplica | TF-IDF + regresion | depende del proyecto | Ampliamente disponibles |
| Modelos de clasificacion transformer pequenos (p. ej. DistilBERT) | decenas de millones | 512 tokens tipicamente | Transformer encoder | habitualmente Apache 2.0 o similar | Hugging Face, amplia adopcion |

La comparacion directa no es posible porque no se han encontrado modelos publicos con la misma tarea especifica (sugerencia de modo de activacion de reglas de Cursor). Los clasificadores transformer pequenos ofrecen mayor generalizacion y soporte multilingue, pero requieren mas infraestructura y no incluyen la logica de absteccion especifica de este modelo.

## Limitaciones y advertencias

- Entrenado con solo 40 ejemplos sinteticos, por lo que la cobertura de casos reales es muy limitada.
- Evaluado unicamente en un conjunto sintetico del mismo dominio que el entrenamiento; no hay validacion en repositorios reales de Cursor.
- No evaluado en idiomas distintos del ingles; el autor declara solo `en`.
- No genera globs fiables a partir de prosa; para reglas con multiples disparadores, la recomendacion debe revisarse manualmente.
- Riesgo de alucinacion bajo en el sentido generativo, pero riesgo de clasificacion erronea cuando la regla es ambigua; la etiqueta `needs_review` mitiga parcialmente este problema.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Sesgos conocidos: no documentados; al derivarse de ejemplos escritos a mano, puede reflejar las convenciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zook4/threshold-rule-scope
- Demo en navegador: https://huggingface.co/spaces/zook4/atlas-dev-models
- Pack de reglas de Threshold: https://usethreshold.co/
