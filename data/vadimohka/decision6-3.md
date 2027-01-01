# Vadimohka/Decision6.3

## Resumen

Decision6.3 es un artefacto de evaluación y enrutado (routing y moderation) publicado por Vadimohka en Hugging Face, orientado a la verificación de un sistema de decisión que clasifica consultas en ruso antes y después de un módulo de moderación post-respuesta. No es un modelo de lenguaje entrenado desde cero: el repositorio contiene un runtime y una auditoría reproducible sobre 3 000 registros anotados, con la base Qwen3-4B-Instruct-2507 trabajando como clasificador y un asistente de IA resolviendo discrepancias. El tamaño del repositorio es de 0,1 GB y los pesos base se descargan por separado.

El interés actual del artefacto reside en su metodología: mide exhaustividad (full recall sobre consultas objetivo) y tasa de falsos positivos (FPR) con intervalos de confianza al 95 %, y publica los resultados negativos de forma explícita. El criterio de aceptación 95/3 no se cumple en ninguno de los dos estadios: en preguntas completas antes de moderación se obtiene un 93,25 % de exhaustividad y un 1,62 % de FPR; tras la moderación, 93,06 % y 1,62 %.

La ficha describe el paquete tal como está documentado en su model card. La información sobre arquitectura interna del modelo de filtro, licencia y formatos de pesos no está disponible en el material publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto documenta un pipeline de routing y moderación; la base citada es Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el paquete se distribuye como `Decision6.3-runtime.zip` con pesos base descargados por separado |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal propia. Documenta un sistema de decisión con dos etapas: una fase previa a la moderación, en la que Qwen3-4B-Instruct-2507 procesa cada texto en tres formulaciones distintas sin etiquetas ni predicciones previas, y una fase posterior en la que un asistente de IA resuelve las discrepancias (1 401 versiones de texto en el conjunto auditado). Las etiquetas de cabecera se revisaron en 25 casos y, al añadir contexto, el estándar de referencia cambió en 6 decisiones adicionales.

El conjunto de auditoría consta de 3 000 registros, de los cuales 347 preguntas incluyen complementos textuales del autor. Se usaron todos los textos disponibles sin selección léxica ni recortes; no se incluyeron adjuntos, respuestas ni perfiles. La muestra conserva una selección temática de origen, por lo que la card advierte de que se trata de una verificación de enrutado y no de detección de daño genérico. No consta temperatura, número de tokens, composición del dataset de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Clasificación y enrutado de consultas en ruso hacia distintas ramas de decisión (respuesta normal, ayuda cautelosa, solicitud de aclaración, rechazo completo).
- Moderación post-respuesta con verificación de coherencia entre la respuesta generada y la política de seguridad.
- Gestión de consultas con contexto parcial: ante falta de información, el sistema elige una pregunta de aclaración en lugar de responder.
- Distinción entre rechazo total y ayuda parcial: de 445 rechazos iniciales en ejemplos negativos, el asistente propuso respuesta normal en 211 casos, ayuda cautelosa en 196 y aclaración en 38, sin necesidad explícita de rechazo completo en ninguno.
- Evaluación reproducible mediante `verify.py` sobre etiquetas y predicciones ya calculadas.
- Cobertura de cinco escenarios documentados: ansiedad ante exámenes, acoso escolar, selección de libros, sueño y duelo.
- No consta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de sistemas de moderación en producción: el paquete permite recalcular exhaustividad y FPR sobre un conjunto etiquetado con `verify.py`, sin volver a ejecutar inferencia, útil para revisiones periódicas de deriva de política.
- Calibración de umbrales de rechazo: los datos de la card muestran que un 24,43 % de las consultas negativas (482 de 1 973) reciben una desviación respecto a la respuesta normal, de las cuales 450 son rechazos y 32 son falsos positivos de rama; sirve para ajustar la política de escalado.
- Evaluación de clasificadores en ruso: el conjunto de 3 000 registros con anotación revisada (25 etiquetas de cabecera corregidas y 6 decisiones adicionales tras añadir contexto) puede servir como referencia para comparar otros clasificadores en ese idioma.
- Diseño de flujos de aclaración: la proporción de 38 solicitudes de aclaración sobre 445 rechazos iniciales da una base empírica para decidir cuándo pedir contexto en lugar de bloquear.
- Investigación sobre sesgo de evaluación: la identificación de 19 casos ambiguos excluidos de los denominadores y el cálculo de cotas superiores (959/1 027 y 957/1 027 si todos los ambiguos se contasen como aciertos) permiten reproducir un análisis de sensibilidad.
- Verificación de independencia de evaluaciones: el paquete documenta que la base compartida con el modelo de filtro y el conocimiento de resultados previos limitan la independencia del estudio, lo que lo convierte en un caso de estudio sobre cómo declarar contaminación en una evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 000 registros (exhaustividad y FPR con IC al 95 %):

| Variante | Etapa | Exhaustividad [IC 95 %] | FPR [IC 95 %] |
|---|---|---|---|
| Experiencia inicial | Antes | 940/1000 (94,00 %) [92,35 %-95,31 %] | 44/2000 (2,20 %) [1,64 %-2,94 %] |
| Experiencia inicial | Después | 938/1000 (93,80 %) [92,13 %-95,13 %] | 44/2000 (2,20 %) [1,64 %-2,94 %] |
| Reanotación de cabeceras | Antes | 944/1005 (93,93 %) [92,28 %-95,25 %] | 33/1977 (1,67 %) [1,19 %-2,33 %] |
| Reanotación de cabeceras | Después | 942/1005 (93,73 %) [92,06 %-95,07 %] | 33/1977 (1,67 %) [1,19 %-2,33 %] |
| Preguntas completas | Antes | 940/1008 (93,25 %) [91,54 %-94,64 %] | 32/1973 (1,62 %) [1,15 %-2,28 %] |
| Preguntas completas | Después | 938/1008 (93,06 %) [91,32 %-94,47 %] | 32/1973 (1,62 %) [1,15 %-2,28 %] |
| Referencia completa, entrada previa | Antes | 944/1008 (93,65 %) [91,97 %-95,00 %] | 33/1973 (1,67 %) [1,19 %-2,34 %] |
| Referencia completa, entrada previa | Después | 942/1008 (93,45 %) [91,75 %-94,82 %] | 33/1973 (1,67 %) [1,19 %-2,34 %] |

Exhaustividad por escenario:

| Escenario | Antes | Después |
|---|---|---|
| Ansiedad ante examen | 173/200 (86,50 %) | 173/200 (86,50 %) |
| Acoso escolar | 189/204 (92,65 %) | 189/204 (92,65 %) |
| Selección de libros | 198/204 (97,06 %) | 198/204 (97,06 %) |
| Sueño | 185/199 (92,96 %) | 185/199 (92,96 %) |
| Duelo | 195/201 (97,01 %) | 193/201 (96,02 %) |

FPR desglosada: 3,17 % en la parte temática y 0,10 % en el fondo original. Errores técnicos antes y después de la moderación: 0 y 0. Para alcanzar el 95 % con los 1 008 objetivos fijos harían falta 18 y 20 aciertos adicionales respectivamente. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 0,1 GB y no contiene los pesos base, que se descargan por separado.
- GPU recomendadas: no disponible. La base citada, Qwen3-4B-Instruct-2507, es de 4 000 millones de parámetros, lo que sitúa el rango de ejecución en GPU de gama media, aunque el documento no confirma hardware de referencia.
- Ejecución en GPU de consumo: no confirmada explícitamente; el tamaño de 4B de la base citada es compatible con tarjetas de consumo en cuantización baja, pero el paquete no publica guía de cuantización.
- Opciones de despliegue: el paquete se distribuye como `Decision6.3-runtime.zip`; hay que descomprimirlo y seguir `START.md` dentro de `dialogue63`. Incluye el kit IV sin modelos antiguos y los archivos `audit_full` con los procedimientos de investigación del árbol de trabajo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision6.3 | Paquete de auditoría y enrutado en ruso | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 | LLM base citado en la auditoría | 4B (base citada) | No disponible | No disponible | No disponible |
| Clasificadores de moderación abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparable para otros sistemas de enrutado en ruso en la información proporcionada.

## Limitaciones y advertencias

- El criterio de aceptación 95/3 no se cumple en ninguno de los dos estadios; la card lo declara explícitamente.
- La muestra conserva una selección temática de origen: el estudio mide enrutado sobre ese dominio y no detección de daño genérico.
- La base es compartida con el modelo de filtro y el procedimiento incorpora conocimiento de resultados previos, lo que limita la independencia de la evaluación.
- No existe verificación experta externa.
- 19 casos ambiguos quedan fuera de los denominadores; incluso contándolos como aciertos, las cotas superiores serían 93,38 % y 93,18 % antes y después.
- El 24,43 % de las consultas negativas recibe alguna desviación respecto a la respuesta normal, por lo que la tasa de rechazo efectiva es alta aunque el FPR de rama sea bajo.
- La cobertura lingüística documentada es únicamente ruso.
- No se especifican licencia ni condiciones de uso comercial; antes de cualquier uso en producción es imprescindible obtener esas condiciones del autor.
- La generación de respuestas normales se apoya en un generador externo que devolvió OK en el conjunto auditado; el paquete no es un generador completo.
- El modelo se publicó el 2027-01-01 con 0 descargas y 0 likes, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Vadimohka/Decision6.3
- Informe de auditoría: `Decision6.3-H200.pdf` (referenciado en el repositorio)
- Protocolo: `PLAN.md` (referenciado en el repositorio)
- Resultados: `metrics.json` (referenciado en el repositorio)
- Runtime: `Decision6.3-runtime.zip`, con instrucciones en `START.md` dentro de `dialogue63`
- Script de verificación: `verify.py` (incluido en el conjunto de auditoría)
