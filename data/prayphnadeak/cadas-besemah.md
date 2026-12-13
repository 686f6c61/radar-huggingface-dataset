# prayphnadeak/cadas-besemah

## Resumen

CADAS BESEMAH (Cari Data Seputar Besemah) es un proyecto publicado en Hugging Face por el usuario prayphnadeak que, más que un modelo de lenguaje con pesos entrenados, se presenta como un sistema completo de atención al ciudadano para la oficina de estadística BPS de la ciudad de Pagar Alam (Indonesia). El repositorio contiene un dashboard web, una API de webhook para WhatsApp (Whatauto) y una arquitectura de agentes en Python 3.12 que combina recuperación sobre corpus, Text-to-SQL, consultas a la WebAPI oficial de BPS y OCR de publicaciones en PDF.

El sistema integra un corpus de lengua besemah (6.876 entradas de diccionario y 31.424 pares de instrucción), un agente Text-to-SQL validado con `sqlglot` sobre una base SQLite con cinco tablas estadísticas, un cliente de la WebAPI de BPS (dominio 1673) y un motor de OCR basado en `baidu/Unlimited-OCR-2`. El componente generativo se apoya en un modelo local servido con Ollama (`cadas-besemah`), presumiblemente afinado con QLoRA, aunque no se detallan sus características en la información disponible.

El repositorio ocupa 0,1 GB y contiene únicamente pesos en formato safetensors junto con el código de la aplicación. No se especifican parámetros, contexto, licencia ni idiomas del modelo subyacente, por lo que su evaluación técnica como modelo de lenguaje es muy limitada a partir de los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el sistema orquesta un modelo local servido por Ollama, presumiblemente transformer afinado con QLoRA; no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona un checkpoint QLoRA en `CADAS_BESEMAH_MODEL/checkpoint-300`, sin especificar precision) |
| Idiomas soportados | no disponible (el sistema está orientado a indonesio y a la lengua besemah) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información publicada describe una arquitectura de sistema en lugar de una arquitectura de modelo. El núcleo generativo es un modelo local servido mediante Ollama en `http://127.0.0.1:11434` bajo el nombre `cadas-besemah`, con un checkpoint de ajuste QLoRA (`checkpoint-300`) incluido en el repositorio. Alrededor de ese modelo se despliega una capa de agentes en Python con varios componentes: un motor de recuperación híbrida sobre el corpus besemah que combina `RapidFuzz` (12.119 claves de vocabulario indexadas) y `BM25Okapi` (3.622 frases indexadas) con normalización de diacríticos y tolerancia a erratas; un agente Text-to-SQL que valida el AST de consultas `SELECT` con `sqlglot` y las ejecuta con pandas sobre `bps_pagaralam.db`; un cliente de la WebAPI de BPS v1 para el dominio 1673 con soporte para publicaciones, tablas estadísticas, variables y datos; y un motor de OCR sobre PDF de publicaciones oficiales basado en `baidu/Unlimited-OCR-2` y PyMuPDF.

No se especifican datos de entrenamiento del modelo subyacente (número de tokens, composición del corpus, uso de RLHF o DPO). El material de ajuste descrito son los ficheros `cadas_besemah_train.jsonl`, `cadas_besemah_test.jsonl`, `cadas_besemah_semua_metadata.jsonl` y `cadas_besemah_catalog_and_chat_train.jsonl`, que codifican la persona del asistente, el catálogo de 19 servicios oficiales y flujos de conversación reales de atención al público (verificación DTSEN, recomendaciones estadísticas, consultas gratuitas, gestión de incidencias y derivación a agentes humanos).

## Capacidades

- Generación de texto conversacional en indonesio y en lengua besemah, con persona definida para atención al ciudadano.
- Recuperación léxica y semántica sobre diccionario besemah y pares de instrucción, con tolerancia a erratas y normalización de diacríticos.
- Traducción palabra por palabra y búsqueda de sinónimos en el corpus besemah.
- Text-to-SQL de solo lectura sobre cinco tablas estadísticas (población por distrito, indicadores económicos, instalaciones educativas, instalaciones sanitarias y agricultura/turismo), con validación de AST mediante `sqlglot`.
- Consulta a la WebAPI oficial de BPS (dominio 1673) para publicaciones, tablas estadísticas, variables, indicadores estratégicos y notas de prensa.
- Extracción de información de publicaciones PDF mediante OCR (`Unlimited-OCR-2` + PyMuPDF) con indexación BM25 y RapidFuzz.
- Enrutado de respuestas hacia las fuentes oficiales `pagaralamkota.bps.go.id` mediante funciones de guardrail.
- Integración con WhatsApp mediante webhook (Whatauto) y dashboard web servido por Docker en el puerto 7860.
- Soporte de tool calling implícito a través de la orquestación de agentes (SQL, WebAPI, OCR, catálogo de servicios).
- Gestión de flujos de derivación a agentes humanos y validación de enlaces del catálogo.

## Casos de uso

- Atención ciudadana por WhatsApp: el sistema responde consultas estadísticas de la población de Pagar Alam canalizando la petición al agente Text-to-SQL o a la WebAPI de BPS según corresponda, y adjunta enlaces a las fuentes oficiales para verificación.
- Consulta de indicadores económicos y sociales: un ciudadano o investigador pregunta por población por distrito o indicadores estratégicos y el agente construye una consulta `SELECT` validada sobre `bps_pagaralam.db` o recupera la variable desde la WebAPI (`var_id=64` para población).
- Preservación y docencia de la lengua besemah: el motor de corpus permite consultar significados, sinónimos y traducciones palabra por palabra, con tolerancia a erratas, útil para hablantes y para materiales educativos locales.
- Extracción de datos no tabulados: cuando la información solicitada (curah hujan, altitud, número de funcionarios, productividad del café, visitas turísticas, ocupación hotelera) solo existe en PDF de publicaciones, el sistema activa el motor OCR e indexa el contenido para responder.
- Gestión de incidencias y derivación: el flujo de conversación reconoce solicitudes de handoff y deriva al usuario a un agente humano (admin/CS), registrando la conversación según las reglas de servicio de BPS.
- Verificación DTSEN y recomendaciones estadísticas: el asistente guía al ciudadano en la actualización de deciles y ayudas sociales, y en la solicitud de recomendaciones estadísticas (Romantik), siguiendo el catálogo de 19 servicios oficiales.
- Despliegue en infraestructura local sin dependencia de APIs de terceros: al servirse el modelo con Ollama y ejecutarse el sistema en Docker, puede alojarse en servidores de la propia oficina de estadística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo subyacente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos publicados.
- Opciones de despliegue: Ollama (modelo `cadas-besemah` en `127.0.0.1:11434`), Docker (puerto 7860), entorno virtual Python 3.12 (`run_venv.bat`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0,1 GB, lo que sugiere un modelo de pequeño tamaño o únicamente adaptadores, aunque no se confirma.

## Comparativa con modelos similares

No disponible. La información publicada no identifica el modelo base ni permite establecer comparaciones fiables con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no puede confirmarse el uso comercial del modelo ni de los pesos.
- No se detallan parámetros, contexto ni idiomas del modelo subyacente, lo que impide evaluar su calidad y adecuación fuera del dominio de BPS Pagar Alam.
- El sistema está fuertemente especializado en un dominio muy concreto (estadísticas de BPS Kota Pagar Alam, dominio 1673) y en la lengua besemah; su rendimiento fuera de ese ámbito es incierto.
- Riesgo de alucinación en respuestas estadísticas si el agente recurre al modelo generativo en lugar de a SQL, WebAPI u OCR; el diseño mitiga parcialmente este riesgo con guardrails y enlaces a fuentes oficiales, pero no lo elimina.
- Dependencia de credenciales externas (`BPS_WEBAPI_KEY`, `BPS_DOMAIN_ID`) y de servicios locales (Ollama, base SQLite, PDFs indexados); la falta de estos componentes degrada la funcionalidad.
- El OCR sobre PDF puede introducir errores de extracción que afecten a cifras y tablas.
- No hay evidencia de evaluación independiente ni de benchmarks publicados; las descargas y likes del repositorio son cero en el momento de la consulta.
- El repositorio incluye código de aplicación y datos de entrenamiento, no solo pesos; conviene revisar los términos de uso de los datos de BPS y del corpus besemah antes de redistribuirlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prayphnadeak/cadas-besemah
- Portal oficial de BPS Kota Pagar Alam: https://pagaralamkota.bps.go.id
- Búsqueda de publicaciones oficiales: https://pagaralamkota.bps.go.id/id/publication
- Búsqueda de tablas estadísticas: https://pagaralamkota.bps.go.id/id/statistics-table?subject=519&sortBy=date%2Ctitle&sortOrder=desc%2Casc
- WebAPI de BPS: https://webapi.bps.go.id/v1/api
- Repositorio OCR referenciado: `baidu/Unlimited-OCR-2` (no se proporciona URL directa en la información disponible)
