# Snapkitty/snapkitty-ocr

## Resumen

Snapkitty-ocr es una aplicación Android escrita en Kotlin con Jetpack Compose cuyo propósito es digitalizar los cuadernos manuscritos de un autor concreto ("Ahmad") y convertirlos en un corpus digital denominado THE_BOOK, que después se inyecta en una pila de agentes propietaria. A pesar de su nombre y de estar alojado en Hugging Face, no es un modelo de IA: no contiene pesos, no expone un pipeline de inferencia y no publica arquitectura neuronal alguna. El reconocimiento óptico de caracteres se delega íntegramente en Google ML Kit, que se ejecuta en el dispositivo y de forma offline.

El repositorio funciona como punto de distribución del código fuente y de la documentación de la aplicación, no como model card de un modelo entrenado. La relevancia del proyecto es, por tanto, de ingeniería de software: muestra un patrón de integración móvil con servicios HTTP locales, sellado de integridad mediante SHA-256 y etiquetado por capítulos para alimentar un pipeline de agentes.

Dado que no hay parámetros, contexto, cuantizaciones ni datos de entrenamiento, las secciones siguientes reflejan esta naturaleza híbrida: se documenta lo que la información permite afirmar y se marca explícitamente como "no disponible" todo lo que corresponde a un modelo de lenguaje convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación Android nativa (Kotlin + Jetpack Compose); OCR delegado en Google ML Kit |
| Parametros totales | no disponible (no es un modelo neuronal propio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; ML Kit text recognition cubre alfabeto latino y manuscrito |
| Licencia | AGPL-3.0, con opción de licencia comercial propietaria de Snapkitty Collective LLC |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

El proyecto es una aplicación Android estructurada en tres componentes Kotlin: `OcrProcessor.kt`, que ejecuta el reconocimiento de texto con ML Kit y calcula el hash SHA-256 de sellado; `AgentBridge.kt`, que realiza las peticiones HTTP a los servicios de la pila soberana con degradación elegante si alguno no responde; y `MainActivity.kt`, que implementa la interfaz Compose con selector de galería, cámara y lista de resultados. El sellado WORM se calcula como `SHA-256(tag:pageIndex:timestamp:ocrText)` y se muestran y transmiten los primeros 16 caracteres hexadecimales como `worm_hash`.

No existe entrenamiento, ajuste fino ni dataset publicado. El reconocimiento manuscrito procede del modelo preentrenado de Google ML Kit, que se ejecuta en el dispositivo sin clave de API. La "innovación" técnica del repositorio es de integración: etiquetado consistente por capítulos (THE_BOOK_CH1 a THE_BOOK_CH8 y THE_BOOK_NEW), sellado criptográfico por página y envío a tres endpoints distintos (`snapkitty-shell` en el puerto 3700, `ROBOB` en el 4600 y `ABZU IDE` en el 4000). En el análisis posterior de las páginas interviene Claude Sonnet 4.6 vía Amazon Bedrock, pero ese modelo es externo y no forma parte de este repositorio.

## Capacidades

- Digitalización de páginas manuscritas mediante OCR on-device con Google ML Kit, sin conexión ni clave de API.
- Selección múltiple de imágenes desde la galería para escanear pilas de páginas en una sola operación.
- Captura en directo desde la cámara del teléfono.
- Etiquetado por lotes según capítulo del corpus THE_BOOK.
- Sellado de integridad por página con SHA-256, timestamp e índice, orientado a un modelo WORM (write once, read many).
- Envío HTTP de resultados a tres servicios: ingesta en el corpus, análisis por agentes y visualización en vivo.
- Degradación elegante cuando alguno de los servicios de destino no está disponible.
- No incluye generación de texto, razonamiento, código, matemáticas, visión general, tool calling de un LLM ni modo de pensamiento: esas capacidades, si existen en el flujo, las aportan ML Kit y Claude Sonnet 4.6 en Bedrock, no este artefacto.

## Casos de uso

- Digitalización de archivos manuscritos personales: la aplicación permite fotografiar cuadernos página a página o en lotes desde la galería y obtener texto indexable, lo que resulta adecuado para corpus privados que no deben salir del dispositivo durante el OCR.
- Auditoría de integridad documental: el sellado SHA-256 con timestamp por página permite verificar a posteriori que un texto digitalizado no se ha alterado, un patrón útil en archivos con requisitos de trazabilidad.
- Ingesta en pipelines de agentes: el envío a `/ocr/ingest` de `snapkitty-shell` permite que un servicio central indexe las páginas en un corpus y dispare flujos de trabajo posteriores, lo que encaja en arquitecturas de agentes con etapas de preprocesado documental.
- Análisis asistido por LLM de material escaneado: el reenvío a `ROBOB` (`/ocr/book_page`) delega el análisis semántico en Bedrock, de modo que la app actúa como capturador y el razonamiento se externaliza.
- Supervisión en tiempo real de digitalizaciones: la integración con ABZU IDE (`/api/book_page`) permite ver las páginas incorporadas en una interfaz Phoenix LiveView, útil para revisar lotes grandes mientras se escanean.
- Prototipado de apps Android con Compose y servicios locales: el código sirve como referencia para integrar cámara, galería, OCR offline y llamadas HTTP a una LAN, incluyendo el ajuste de `10.0.2.2` a la IP local para dispositivos físicos.
- Construcción de corpus etiquetados por sección: el esquema de tags por capítulo facilita el ensamblaje posterior de un libro digital a partir de páginas sueltas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión de OCR, latencia de sellado ni throughput de envío a los servicios.

## Requisitos de hardware

- No requiere GPU: el OCR se ejecuta en el dispositivo mediante ML Kit.
- Requiere un dispositivo Android o emulador; la model card menciona Android Studio Electric Eel o superior para compilar.
- Instalación mediante `./gradlew installDebug`.
- Para dispositivo físico es necesario sustituir `10.0.2.2` por la IP LAN de la máquina que aloja los servicios en `AgentBridge.kt`.
- Requiere acceso de red a los puertos 3700 (snapkitty-shell), 4600 (ROBOB) y 4000 (ABZU IDE) si se desea el envío completo; la app degrada si no están disponibles.
- No aplican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, al no existir pesos de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual porque el artefacto no es un modelo de lenguaje. Como referencias funcionales del mismo espacio de problema podrían citarse aplicaciones de digitalización con OCR on-device, pero la información proporcionada no incluye datos de rendimiento ni especificaciones de terceros que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, no ofrece pipeline de inferencia y no debe evaluarse como LLM ni como modelo OCR propio.
- La calidad del OCR depende de Google ML Kit y de la legibilidad de la escritura manuscrita; no se publican tasas de error.
- El proyecto está orientado a un corpus y un autor concretos (cuadernos de Ahmad), con un esquema de capítulos cerrado que limita su reutilización directa en otros dominios.
- El envío a servicios requiere configuración manual de IP y puertos, y no se documentan mecanismos de autenticación ni cifrado en las llamadas HTTP.
- La licencia AGPL-3.0 impone obligaciones de compartición de código fuente, incluido el uso en red; el uso comercial propietario exige una licencia aparte de Snapkitty Collective LLC.
- No se especifican idiomas soportados más allá de la cobertura de ML Kit; el manuscrito objeto del proyecto parece estar en inglés.
- Riesgo de alucinación no aplica al OCR, pero el análisis posterior con Claude Sonnet 4.6 en Bedrock sí puede introducir interpretaciones erróneas sobre el texto reconocido.
- El repositorio muestra 0 descargas y 0 likes, sin señales de adopción ni mantenimiento comunitario verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-ocr
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/snapkitty-ocr
- Licencia comercial (contacto): mailto:A.parr@belespritdaccord.uk
- Google ML Kit (dependencia de OCR): no se proporciona enlace en la información disponible
- Paper, blog o demo adicionales: no disponibles
