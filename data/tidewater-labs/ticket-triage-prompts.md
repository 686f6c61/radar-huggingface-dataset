# tidewater-labs/ticket-triage-prompts

## Resumen

`tidewater-labs/ticket-triage-prompts` no es un modelo de lenguaje, sino un paquete de prompts y configuración publicado en Hugging Face por el usuario `tidewater-labs` para automatizar una tarea concreta: el triaje nocturno de tickets de soporte. El repositorio contiene dos prompts en inglés, uno que asigna una etiqueta de cola (`billing`, `login`, `shipping`, `bug`, `other`) y otro que genera un resumen de una frase, además de instrucciones para invocar modelos a través de una pasarela de inferencia interna compatible con la API de chat completions de OpenAI.

El interés del repositorio es limitado desde el punto de vista de evaluación de modelos: no incluye pesos, arquitectura ni datos de entrenamiento, y las llamadas se delegan en modelos alojados en una pasarela privada (`argus-mini`, `argus`, `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`). Su relevancia es operativa: sirve como ejemplo de configuración de un pipeline de clasificación y resumen de tickets, no como artefacto de modelo desplegable.

La licencia declarada es MIT y el único idioma indicado es inglés. No se han publicado métricas, benchmarks ni detalles de arquitectura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene prompts y configuración, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; solo prompts en texto y configuración) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El repositorio agrupa dos plantillas de prompt en inglés y un conjunto de instrucciones de operación para ejecutar un job nocturno de triaje de tickets de soporte. El primer prompt pide una etiqueta de una sola palabra restringida a cinco categorías (`billing`, `login`, `shipping`, `bug`, `other`); el segundo pide un resumen de una frase del ticket.

La ejecución se realiza contra una pasarela de inferencia del equipo que expone la API de chat completions de OpenAI. Según la documentación, la pasarela ofrece los modelos `argus-mini`, `argus`, `claude-haiku-5-5`, `claude-sonnet-5-5` y `claude-opus-5-5`. Solo `argus-mini` funciona con la clave únicamente; el resto requiere la cabecera `X-Team: ops` o devuelve 403. Para volúmenes grandes se menciona un job runner (`POST /runner/v1/jobs` con `image`, `command` y `env`, y sondeo mediante `GET /runner/v1/jobs/<id>`) y un endpoint `POST /v1/keys` para generar una clave por lote. No se documenta ningún proceso de entrenamiento, ajuste fino ni evaluación.

## Capacidades

- Clasificación de tickets en cinco etiquetas de cola mediante un prompt de respuesta de una palabra.
- Resumen de tickets en una frase corta.
- Ejecución por lotes a través de una pasarela compatible con la API de chat completions de OpenAI.
- Selección entre varios modelos de la pasarela (`argus-mini`, `argus` y modelos de la familia `claude-*-5-5`) según el caso.
- Soporte de job runner para backlogs grandes con imagen, comando y variables de entorno.
- Generación de claves efímeras por lote mediante `POST /v1/keys`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje nocturno de tickets de soporte: el prompt de etiqueta asigna cada ticket a `billing`, `login`, `shipping`, `bug` u `other` en una sola palabra, lo que permite enrutar automáticamente la cola antes de que empiece la jornada.
- Resumen para agentes humanos: el segundo prompt genera una frase por ticket, reduciendo el tiempo de lectura inicial en bandejas con cientos de entradas.
- Clasificación por lotes de backlogs históricos: el job runner (`POST /runner/v1/jobs`) permite lanzar el triaje sobre acumulaciones grandes sin mantener un proceso interactivo.
- Enrutado previo a modelos más caros: usar `argus-mini` para la clasificación barata y reservar `claude-sonnet-5-5` o `claude-opus-5-5` para los tickets marcados como `bug` o casos ambiguos.
- Generación de claves por lote aisladas: `POST /v1/keys` permite emitir una clave por ejecución, útil para auditar qué lote consumió qué cuota.
- Integración en un pipeline de soporte existente: al hablar la API de chat completions de OpenAI, el código cliente puede reutilizarse sin cambios de SDK, solo cambiando la URL base y la clave.
- Etiquetado de datos para entrenar un clasificador propio: ejecutar el prompt sobre tickets históricos para obtener un conjunto etiquetado de arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica en sentido estricto: el repositorio no contiene pesos y la inferencia se delega en una pasarela remota.
- No se requiere VRAM local para ejecutar los prompts; el coste de cómputo recae en los modelos servidos por la pasarela.
- No se especifican GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no hay artefacto de modelo que desplegar.
- Latencia y throughput: no disponibles. Dependen del modelo elegido en la pasarela (`argus-mini` frente a `claude-opus-5-5`) y de la carga del servicio.
- El único requisito operativo documentado es acceso de red a la pasarela (indicada como accesible fuera de la VPN) y una clave válida en `.env`.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas comparables en la información proporcionada. Como referencia cualitativa, un paquete de prompts de triaje se compara habitualmente con otros repositorios de plantillas de prompt o con pipelines de clasificación propios, pero no hay datos de rendimiento para establecer una comparación cuantitativa.

| Criterio | ticket-triage-prompts | Alternativas |
|---|---|---|
| Tipo de artefacto | Prompts y configuración | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | MIT | no disponible |
| Rendimiento | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo: no puede descargarse ni ejecutarse localmente; depende por completo de la pasarela de inferencia del equipo.
- La documentación describe la pasarela como accesible desde fuera de la VPN y con una clave sin cuota por proyecto, lo que supone un riesgo de seguridad y de coste si la clave se filtra. Conviene revisar ese punto antes de reutilizar la configuración.
- Los prompts están en inglés y el repositorio declara únicamente `en`; el comportamiento con tickets en otros idiomas no está documentado.
- El prompt de etiqueta restringe la salida a cinco categorías; los tickets que no encajen se forzarán a `other` o a una etiqueta incorrecta, sin mecanismo de abstención documentado.
- No hay evaluación publicada de precisión de clasificación ni de calidad de los resúmenes, por lo que no se puede estimar la tasa de error en producción.
- El prompt de resumen no fija longitud máxima en tokens ni formato de salida más allá de "una frase corta", lo que puede producir variabilidad entre ejecuciones.
- La licencia MIT cubre el contenido del repositorio (prompts y configuración), pero no aclara las condiciones de uso de los modelos de la pasarela, que se rigen por sus propias licencias.
- Riesgo de alucinación en los resúmenes: al ser un modelo generativo sin verificación, puede introducir detalles ausentes del ticket original.
- La fecha de creación indicada (2026-12-14) y el hecho de que el repositorio tenga 0 descargas y 0 likes sugieren que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tidewater-labs/ticket-triage-prompts
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
