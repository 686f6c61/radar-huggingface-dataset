# positron-ai/Ministral-3-8B-Instruct-2512

## Resumen

Ministral-3-8B-Instruct-2512 es un modelo de lenguaje de tipo transformer denso desarrollado por Mistral AI, distribuido bajo licencia Apache-2.0. Esta ficha documenta la réplica (mirror) publicada por Positron AI en el repositorio `positron-ai/Ministral-3-8B-Instruct-2512`, que reproduce byte a byte el repositorio original `mistralai/Ministral-3-8B-Instruct-2512` en la revisión `5b26027e7b19eeb4b7352e1fed3926375dd2cb4d`. El modelo cuenta con 8.918.026.240 parámetros reales según los tensores safetensors y está orientado a tareas de instrucción y generación de texto.

La réplica existe para aislar flujos de integración continua (CI) de los cambios, el gating y los límites de tasa del repositorio original. Las únicas modificaciones respecto al upstream son el `README.md` propio y un fichero `LICENSE` con el texto Apache-2.0; el resto de ficheros mantiene su identificador de objeto verificado. El repositorio incluye pesos en safetensors (formato consolidado y dividido en tres shards), tokenizador Tekken y plantilla de chat.

Es relevante para desarrolladores que necesiten descargar los pesos de forma anónima y reproducible sin depender de la disponibilidad del repositorio canónico. No obstante, la propia model card advierte de que este repositorio es exclusivamente una fuente de descarga para CI y no un canal de referencia para evaluación ni para procesamiento de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, tag `mistral3`) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos safetensors; el tag `fp8` aparece en los metadatos de Hugging Face) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (consolidado y dividido en 3 shards), tokenizador Tekken (`tekken.json`), plantilla de chat Jinja |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un transformer denso de la familia Mistral 3 (tag `mistral3`) con 8.918.026.240 parametros. El repositorio incluye un fichero `params.json` y un `config.json` que definen la configuracion, pero su contenido no se detalla en la informacion proporcionada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas (RLHF, DPO u otras).

El repositorio incorpora artefactos propios del pipeline de Mistral: tokenizador Tekken (`tekken.json`, 16,7 MB), plantilla de chat Jinja (`chat_template.jinja`, 11,9 KB), un `SYSTEM_PROMPT.txt` de 2,3 KB y `generation_config.json`. La model card de esta replica no aporta informacion tecnica adicional sobre la arquitectura interna ni sobre innovaciones como atencion lineal o decodificacion especulativa; esos detalles, si existen, corresponderian al repositorio upstream.

## Capacidades

- Generacion de texto e instruccion: el sufijo `Instruct` y la presencia de plantilla de chat indican ajuste para seguir instrucciones en formato conversacional.
- Razonamiento y codigo: no confirmado en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no confirmadas en la informacion proporcionada.

## Casos de uso

- Integracion continua y pruebas de regresion: usar esta replica como fuente de descarga fija y anonima en pipelines de CI evita fallos por gating o cambios en el repositorio upstream, gracias a la verificacion de identificadores de objeto.
- Despliegue de asistentes conversacionales: el modelo incluye plantilla de chat Jinja y prompt de sistema, lo que permite montar un servicio de chat multi-turno sobre el checkpoint sin adaptaciones adicionales.
- Generacion de texto asistida en herramientas internas: con 8,9 mil millones de parametros, puede ejecutarse en infraestructura de una sola GPU para tareas de redaccion, resumen o extraccion, siempre que se valide su calidad en el dominio concreto.
- Replicacion de experimentos academicos: al ser byte-identico al upstream, sirve para reproducir resultados citando la revision exacta sin depender de la disponibilidad del repositorio original.
- Base para fine-tuning supervisado: la licencia Apache-2.0 y el formato safetensors facilitan el ajuste sobre datos propios y la redistribucion de los pesos derivados.
- Evaluacion comparativa interna: permite medir el rendimiento del modelo frente a alternativas en un banco de pruebas propio, aunque la model card advierte de que no deben atribuirse resultados de evaluacion a este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la replica indica explicitamente que no reporta resultados de evaluacion y que ninguno debe atribuirse a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de calculo, 8,9 mil millones de parametros en bf16 requieren aproximadamente 17,8 GB solo para pesos, mas memoria para cache KV y activaciones; en fp8, unos 8,9 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de centro de datos (A100, H100) y con GPU de consumo de gama alta con memoria suficiente.
- Cabe en GPU de consumo: probable en tarjetas con 24 GB o mas en cuantizacion de 8 bits o inferior, aunque no hay confirmacion oficial.
- Opciones de despliegue: no especificadas. El formato safetensors y la plantilla Jinja son compatibles con frameworks habituales (vLLM, TGI, transformers), pero la informacion no lo confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio es una replica de CI: la model card advierte de que no es un canal de adquisicion para procesamiento de pesos ni una fuente `bf16_source`; el sujeto canonico es el repositorio upstream de Mistral AI.
- No deben atribuirse a este repositorio resultados de evaluacion; no se reportan metricas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; aplicable el riesgo habitual de los modelos generativos de este tamano.
- Limitaciones de contexto e idioma: no disponibles; no se declara ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribucion con atribucion y conservacion del aviso de licencia; conviene revisar los terminos del upstream por si existieran condiciones adicionales no reflejadas en la replica.
- Caveat de produccion: al ser una replica fijada a una revision concreta, no recibira actualizaciones del upstream; para mantenimiento a largo plazo debe verificarse periodicamente la revision de referencia.

## Enlaces

- Repositorio de la replica: https://huggingface.co/positron-ai/Ministral-3-8B-Instruct-2512
- Repositorio upstream: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Revision upstream referenciada: `5b26027e7b19eeb4b7352e1fed3926375dd2cb4d`
