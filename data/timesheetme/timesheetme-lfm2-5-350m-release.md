# TimesheetMe/timesheetme-lfm2.5-350m-release

## Resumen

TimesheetMe LFM2.5-350M es un ajuste fino del modelo LiquidAI/LFM2.5-350M desarrollado por TimesheetMe, una empresa de software que comercializa una aplicación de escritorio para Mac y Windows destinada a generar partes de horas (timesheets) de forma automatica mediante IA local. El modelo recibe el texto OCR de una captura de pantalla junto con la lista de proyectos del usuario y devuelve, en una sola llamada, una entrada de timesheet de una frase y el proyecto correspondiente (o null). Tambien se entrena para otras tareas internas de la app como sintesis de sesiones, fusion de entradas, reescritura de alto nivel, extraccion de palabras clave de proyectos y verificacion de nombres de personas.

El modelo cuenta con 354.483.968 parametros y se distribuye unicamente en formato GGUF Q4_K_M para llama.cpp, con un tamano de repositorio de 0,2 GB. Esta construido sobre la arquitectura del modelo base de Liquid AI y ha sido ajustado con datos sinteticos de capturas de pantalla (personas y proyectos generados, incluidos proyectos de vida personal) combinados con pantallas reales pseudonimizadas.

Es relevante ahora por dos motivos: por un lado, ejemplifica el patron de modelos pequenos especializados que se ejecutan localmente en aplicaciones de escritorio para tareas concretas con requisitos de privacidad estrictos (las capturas nunca salen del ordenador del usuario); por otro, su licencia es un caso extremo de restriccion: solo permite ejecutar el modelo dentro de la aplicacion TimesheetMe, prohibiendo explicitamente su uso en llama.cpp, Ollama, LM Studio, Docker, APIs alojadas o cualquier otro software, asi como la redistribucion, el ajuste fino o el uso comercial fuera de la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM2.5-350M); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | TimesheetMe Model License v1.0 (license_name: timesheetme-model-license) + LFM Open License v1.0 |
| Formato de pesos | GGUF (Q4_K_M) para llama.cpp; no se publican safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base LiquidAI/LFM2.5-350M de Liquid AI, Inc., con 354 millones de parametros. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones ocultas ni longitud de contexto), por lo que esos datos no estan disponibles en la informacion proporcionada. El ajuste se realizo sobre el dataset interno `timesheet_sft_v4`.

Los datos de entrenamiento combinan capturas de pantalla sinteticas (personas y proyectos generados, incluidos proyectos de vida personal) con pantallas reales pseudonimizadas, en las que se sustituyeron personas, proyectos, clientes, instituciones, direcciones y correos electronicos. El modelo se entrena no solo para la tarea principal de generacion de entradas de timesheet, sino tambien para el resto de llamadas de la aplicacion: sintesis de sesiones, fusion de entradas, reescritura de alto nivel, palabras clave de proyectos y verificacion de nombres de personas, usando los mismos prompts que la app. La salida esperada es un JSON con la forma `{"summary": string, "project_number": number | null, "confidence": number}`, y la model card recomienda usar temperatura 0 y un esquema JSON (grammar) para las tres claves, tal como hace la aplicacion. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de entradas de timesheet: a partir del texto OCR de una captura de pantalla y la lista de proyectos del usuario, produce una frase resumen y el numero de proyecto correspondiente (o null si no hay coincidencia).
- Clasificacion de proyecto: asigna la captura al proyecto correcto entre los disponibles, con un campo de confianza en la salida.
- Sintesis de sesiones: combina informacion de varias capturas en una sesion de trabajo coherente.
- Fusion de entradas: consolida entradas de timesheet duplicadas o solapadas.
- Reescritura de alto nivel: reformula entradas para un nivel de detalle superior.
- Extraccion de palabras clave de proyectos: identifica terminos relevantes a partir del contenido de las capturas.
- Verificacion de nombres de personas: comprueba la presencia o coherencia de nombres en el texto OCR.
- Salida estructurada: responde en JSON con las tres claves summary, project_number y confidence, adecuada para consumo programatico.
- Multilingue limitado: genera resumenes en el idioma de la pantalla, con soporte para ingles y frances.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision directa, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion automatica de partes de horas en la app TimesheetMe: el modelo recibe el OCR de una captura y la lista de proyectos del usuario y devuelve la entrada y el proyecto en una sola llamada; es su uso previsto y el unico permitido por la licencia.
- Clasificacion de actividad por proyecto: la salida con project_number y confidence permite enrutar automaticamente cada captura al proyecto correcto, con umbral de confianza para revision manual cuando el valor es bajo.
- Sintesis de sesiones de trabajo: agrupa varias capturas de una misma sesion en una entrada unica, reduciendo el ruido de multiples capturas fragmentadas.
- Fusion y deduplicacion de entradas: consolida entradas solapadas antes de exportar el timesheet, util para usuarios que capturan pantallas con frecuencia.
- Reescritura para facturacion: transforma descripciones tecnicas en texto de alto nivel apto para facturas o informes de cliente, manteniendo el idioma de la pantalla original.
- Extraccion de palabras clave para organizacion de proyectos: genera terminos representativos de cada proyecto que pueden usarse para mejorar la clasificacion futura o para etiquetado interno.
- Verificacion de nombres en documentos: comprueba la presencia y coherencia de nombres de personas en el texto OCR, util en flujos de revision de registros.
- Procesamiento local con privacidad: al ejecutarse en el dispositivo del usuario dentro de la app, las capturas y el texto OCR no salen del ordenador, lo que lo hace adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card reporta resultados sobre personas sinteticas retenidas (conjunto de validacion):

| Metrica | Resultado |
|---|---|
| Precision de proyecto (incluye "sin proyecto") | 79,5% |
| Precision de proyecto con descripciones degradadas | 73,4% |
| Precision de proyecto en personas de vida personal | 74,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 354 millones de parametros en Q4_K_M el modelo ocupa aproximadamente 0,2 GB en disco, por lo que la VRAM necesaria es muy reducida (del orden de unos pocos cientos de MB con overhead de contexto).
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna es suficiente, aunque la model card no especifica requisitos.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer con unos pocos GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp es el runtime previsto (formato GGUF Q4_K_M). La licencia prohibe explicitamente ejecutarlo fuera de la app TimesheetMe, incluidos llama.cpp, Ollama, LM Studio, Jan, Docker o APIs alojadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TimesheetMe LFM2.5-350M | 354 M | no disponible | TimesheetMe Model License v1.0 + LFM Open License v1.0 (solo uso dentro de la app) | GGUF Q4_K_M en Hugging Face | Especializado en timesheets; precision de proyecto 79,5% en validacion sintetica |
| LiquidAI/LFM2.5-350M | 350 M (aprox.) | no disponible | LFM Open License v1.0 | Pesos en Hugging Face | Modelo base sin ajuste; no especializado en timesheets |
| Otros modelos pequenos de proposito general (p. ej. familias de 0,3-0,5 B) | 300-500 M | variable | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia extremadamente restrictiva: solo permite descargar el modelo y ejecutarlo dentro de la app TimesheetMe. Prohibe ejecutarlo en cualquier otro software (llama.cpp, Ollama, LM Studio, Jan, Docker, APIs alojadas), redistribuirlo, replicarlo, re-cuantizarlo, ajustarlo, fusionarlo, destilarlo o usar sus salidas para entrenar otro modelo, y cualquier uso comercial distinto del uso de la app.
- Cualquier incumplimiento termina la licencia automaticamente y obliga a borrar todas las copias (seccion 6).
- Sujeto tambien a la LFM Open License v1.0, incluido su umbral de uso comercial; cuando ambas licencias difieren, prevalece la mas restrictiva.
- Los nombres "TimesheetMe", "Liquid AI" y "LFM" no estan licenciados con el modelo.
- Precision limitada: 79,5% de precision de proyecto en validacion sintetica, que baja al 73,4% con descripciones degradadas y al 74,0% en personas de vida personal; se esperan errores de clasificacion y de resumen.
- Riesgo de alucinacion en los resumenes generados a partir de texto OCR, especialmente con OCR de baja calidad o pantallas atipicas.
- Solo soporta ingles y frances; no se documenta soporte para castellano ni otros idiomas.
- Entrenado con datos sinteticos y pantallas reales pseudonimizadas; pueden persistir sesgos derivados de la composicion del dataset, aunque no se detallan sesgos conocidos.
- La salida debe consumirse con temperatura 0 y un esquema JSON (grammar) para las tres claves; usos fuera de ese formato no estan garantizados.
- El modelo se proporciona "as is", sin garantia; la propia model card advierte de revisar los timesheets y facturas antes de enviarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimesheetMe/timesheetme-lfm2.5-350m-release
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Aplicacion TimesheetMe: https://timesheetme.com/
- Como funciona la IA local: https://timesheetme.com/local-ai-timesheet/
- Contacto para licencias adicionales: support@timesheetme.com
