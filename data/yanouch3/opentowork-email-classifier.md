# yanouch3/opentowork-email-classifier

## Resumen

OpenToWork email classifier es un modelo de clasificación de texto derivado de CamemBERT v2, desarrollado por el usuario yanouch3 y publicado en Hugging Face. Su función es clasificar los correos que recibe una persona en búsqueda de empleo en siete categorías relacionadas con el proceso de selección: acuse de recibo, rechazo, invitación a entrevista, oferta, solicitud de información, aproximación de un reclutador y otros.

El modelo parte de la arquitectura RoBERTa de 112 millones de parámetros de almanach/camembertv2-base y se ha ajustado completamente con una cabeza de clasificación de secuencias. Se distribuye en formato GGUF cuantizado a Q8_0 (unos 122 MB) para ejecutarse con llama.cpp en CPU, con una latencia aproximada de 25 ms por correo en 4 núcleos y unos 300 MB de memoria total del proceso `llama-server`.

Es relevante porque demuestra un caso práctico de clasificación local y privada de correos sensibles (candidaturas de empleo) sin depender de APIs externas, con una licencia MIT permisiva y un flujo de uso completamente reproducible en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (CamemBERT v2) con cabeza de clasificación de secuencias (`RobertaForSequenceClassification`) |
| Parametros totales | 111.604.999 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado: primeros 511 y el último) |
| Tipos de cuantizacion | Q8_0 (archivo publicado `opentowork-email-classifier-q8_0.gguf`) |
| Idiomas soportados | fr, en |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); base en safetensors en el modelo original |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTa (`CamemBERT v2`, vocabulario WordPiece con distinción de mayúsculas) de 112 millones de parámetros, ajustado por completo con una cabeza de clasificación de secuencias. El archivo GGUF incluye los tensores de la cabeza (`cls.*`) y las etiquetas (`bert.classifier.output_labels`).

El entrenamiento se realizó exclusivamente con correos sintéticos: aproximadamente 3.400 correos en francés e inglés generados por un modelo de lenguaje local a partir de especificaciones variadas (etiqueta, remitente, tono, longitud, formato, incluidos volcados HTML a texto con enlaces de seguimiento). Solo se conservaron los ejemplos en los que un segundo modelo local de mayor tamaño coincidía con la etiqueta prevista. No se utilizó ningún correo real para el entrenamiento.

Una particularidad técnica destacable es que el modelo espera exactamente el mismo preprocesado que en entrenamiento: texto con formato `From: <name> <<address>>\nSubject: <subject>\n\n<body>`, enlaces sustituidos por `[lien: <domain>]`, y tokenización con el tokenizador propio de llama.cpp (`/tokenize` con `add_special: true`), que difiere del tokenizador de Hugging Face. La conversión de esta arquitectura a GGUF requirió un parche local del conversor de llama.cpp, aunque el archivo resultante carga en builds oficiales.

## Capacidades

- Clasificación de correos en 7 clases: `accuse_reception`, `refus`, `entretien`, `proposition`, `demande_info`, `approche` y `autre`.
- Extracción de características mediante el vector de embedding de la capa `cls` (`--pooling cls`).
- Aplicación de la cabeza de clasificación con `softmax(W2 · tanh(W1 · h + b1) + b2)` sobre el vector devuelto por `/embedding`.
- Soporte bilingüe francés e inglés.
- Inferencia local en CPU con llama.cpp, sin dependencias de red.
- Script auxiliar `classify_email.py` en el repositorio que automatiza preprocesado, tokenización, llamada a `llama-server` y cálculo de probabilidades por etiqueta.
- No dispone de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Clasificación automática de la bandeja de entrada de un candidato: el modelo etiqueta cada correo recibido sobre una candidatura y sugiere un cambio de estado en el seguimiento de la aplicación, con 25 ms por correo en CPU.
- Aplicación de escritorio local de seguimiento de candidaturas (como OpenToWork): el modelo se ejecuta en el propio equipo del usuario sin enviar correos personales a servicios externos, gracias a los ~300 MB de memoria del proceso.
- Filtrado de correos de reclutadores no solicitados (`approche`): permite separar aproximaciones comerciales de comunicaciones reales del proceso de selección.
- Detección de solicitudes de documentación (`demande_info`): ayuda a priorizar correos que requieren acción del candidato (envío de títulos, referencias o formularios).
- Extracción de eventos de entrevista (`entretien`): alimenta un calendario o recordatorio a partir de invitaciones y propuestas de horario.
- Automatización de bandejas compartidas en equipos de RR. HH. o de orientación laboral: clasificación masiva de correos de candidatos en lotes, con la limitación de que el modelo está entrenado para el lado del candidato.
- Integración en pipelines de datos para investigación: uso del vector `cls` como embedding de correos para agrupamiento o análisis exploratorio, gracias al modo `--embeddings` de llama.cpp.

## Benchmarks y rendimiento

| Conjunto | Precision (accuracy) |
|---|---|
| 343 correos sintéticos reservados | 98,5 % |
| 46 correos reales de la bandeja de un candidato (privados, solo evaluación) | 95,7 % |

Medido a través de `llama-server` con el archivo Q8_0, tal como lo usa la aplicación. El modelo publicado es una de tres ejecuciones de entrenamiento (semillas 7, 11 y 23), con resultados de 95,7 %, 91,3 % y 95,7 % en los correos reales.

El autor advierte de que la cifra sobre correos reales es optimista, ya que el generador de datos sintéticos se mejoró tras revisar los errores en esos mismos correos. Casos débiles conocidos: rechazos que empiezan con «we have received your application», recordatorios de reuniones con reclutadores y recordatorios de sistemas de seguimiento de candidaturas para completar una solicitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q8_0 ocupa unos 122 MB y el proceso `llama-server` completo unos 300 MB de memoria RAM.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Puede ejecutarse en GPU con llama.cpp, pero no hay datos de rendimiento publicados.
- Cabe en cualquier equipo de consumo: funciona en CPU con 4 núcleos (unos 25 ms por correo) y en hardware de gama baja.
- Opciones de despliegue: `llama-server` con `--embeddings --pooling cls` (puerto configurable), `llama-embedding --pooling rank --embd-normalize -1` para obtener la puntuación bruta por etiqueta, y el script `classify_email.py` incluido en el repositorio (requiere `pip install gguf numpy`).
- Latencia y throughput estimados: aproximadamente 25 ms por correo en 4 núcleos de CPU; no se publican cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenToWork email classifier | 111,6 M | 512 tokens | Clasificación de correos de candidaturas (7 clases) | MIT | GGUF en Hugging Face |
| almanach/camembertv2-base | ~110 M | 512 tokens | Modelo base de lenguaje (francés) | MIT | Hugging Face (safetensors) |
| Modelos de clasificación de correos genéricos | no disponible | no disponible | Clasificación de correo (spam, categorías) | variable | no disponible |

No se dispone de datos comparativos publicados frente a modelos específicos de clasificación de correos de candidaturas; el modelo base CamemBERT v2 no es directamente comparable porque no incluye la cabeza de clasificación ni el ajuste a esta tarea.

## Limitaciones y advertencias

- Entrenado para correos de candidaturas en francés (inglés posible). Otros correos caen en `autre` como mucho.
- El modelo puede equivocarse; en la aplicación OpenToWork solo sugiere un cambio de estado que el usuario aplica o ignora.
- La evaluación sobre correos reales es optimista: el generador sintético se ajustó tras observar errores en esos mismos correos, por lo que la cifra del 95,7 % no es una estimación imparcial.
- Errores conocidos en rechazos que comienzan con «we have received your application», recordatorios de reuniones con reclutadores y avisos de sistemas de seguimiento de candidaturas.
- Dependencia estricta del preprocesado de entrenamiento: formato `From:/Subject:/body`, sustitución de enlaces por `[lien: <domain>]` y tokenización con el tokenizador de llama.cpp. Usar el tokenizador de Hugging Face o un texto sin ese formato degrada los resultados.
- Truncado a 512 tokens (primeros 511 y el último), lo que puede perder información en correos largos.
- La conversión a GGUF requirió un parche local del conversor de llama.cpp; aunque el archivo carga en builds oficiales, conviene verificar la compatibilidad con la versión de llama.cpp utilizada.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con solo 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Riesgo de alucinación bajo (es un clasificador, no un generador), pero puede asignar etiquetas con alta confianza a correos fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanouch3/opentowork-email-classifier
- Modelo base CamemBERT v2: https://huggingface.co/almanach/camembertv2-base
- Script de clasificación: `classify_email.py` incluido en el repositorio del modelo en Hugging Face
