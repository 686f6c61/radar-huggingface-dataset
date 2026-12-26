# webxos/ask-lattice-v1

## Resumen

Ask Lattice v1 (también denominado Quantum Field Machine, QFM) es un agente cognitivo autocontenido en un único archivo HTML desarrollado por webXOS. No es un modelo de lenguaje con pesos entrenados al uso: es un pipeline en JavaScript que combina enriquecimiento de diccionario, consultas OSINT concurrentes a seis fuentes sin clave de API, memoria persistente en IndexedDB (denominada "engram memory") y etapas de LLM opcionales con un sintetizador local de respaldo. Su propuesta es ejecutar todo el flujo en el navegador, sin GPU y sin matrices de atención, con un rendimiento declarado de alrededor de 200 tokens por segundo.

El proyecto se publica como repositorio estático (`sdk: static`) bajo licencia MIT y se actualizó por última vez el 18 de diciembre de 2026. Su relevancia radica en explorar una alternativa "local-first" y de cero dependencias para agentes de búsqueda y síntesis documental: el estado, la caché y la memoria viven en el propio navegador del usuario, con circuit breakers por fuente, TTL por prefijo de clave y un bucle de renderizado tolerante a fallos.

No dispone de parámetros, contexto en tokens ni cuantizaciones en el sentido habitual de un modelo de lenguaje; las especificaciones que siguen reflejan la información publicada en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en JavaScript de nueve etapas (tokenización, enriquecimiento de diccionario, fan-out OSINT, recall de engramas, etapas LLM `pre`/draft/`post`, visualización y commit); sin matrices de atención |
| Parametros totales | no disponible (no es un modelo con pesos propios; el sintetizador local es de respaldo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el prompt se limita a 400 caracteres y 12 tokens únicos no stopword |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | diccionario en inglés únicamente; idiomas de generación no disponibles |
| Licencia | MIT |
| Formato de pesos | no aplica; distribución como archivo HTML único (`ask-lattice-v1.html`) |

## Arquitectura y entrenamiento

El sistema ejecuta un pipeline de nueve etapas con cancelación comprobada en cada frontera `await`. La tokenización sanea el prompt (límite de 400 caracteres, máximo 12 tokens únicos no stopword). El enriquecimiento de diccionario resuelve palabras en bloques de cuatro con un presupuesto de 12 segundos y un mapa de deduplicación de peticiones en vuelo. El fan-out OSINT consulta en paralelo Semantic Scholar, OpenAlex, Stack Exchange, Wikipedia, DuckDuckGo y Open Library, con timeouts por fuente, ranking por peso de fuente, decaimiento por posición y solapamiento con los términos del prompt, y un circuit breaker por fuente. El recall de engramas escanea el espacio de nombres `e:` buscando prompts con solapamiento de palabras mayor o igual a 0,20. Las etapas LLM intentan primero un endpoint de sesión y caen a un sintetizador local que construye un plan y un ensayo a partir de datos reales de la ejecución; después se transmite un borrador al campo visual y se confirma la ejecución en la memoria de engramas.

No existe entrenamiento con datos ni ajuste por RLHF/DPO: el comportamiento proviene del código del pipeline y, opcionalmente, de un endpoint LLM externo de sesión. El almacenamiento es de dos niveles, con un LRU en memoria de 256 entradas respaldado por IndexedDB (`qfm-store` → `kv`). Los TTL dependen del prefijo de clave: engramas 30 días, caché LLM 3 días, entradas positivas de diccionario 7 días y negativas 5 minutos; las negativas solo viven en IndexedDB y nunca se promocionan al LRU, y las ejecuciones offline no escriben entradas de diccionario. Cada operación de IndexedDB tiene un límite de 1,5 segundos. El circuit breaker distingue fallos recuperables (errores HTTP, timeouts: 3 fallos → 45 segundos de enfriamiento) de `TypeError` de `fetch` (CORS o red inalcanzable: 10 minutos en estado `UNSUPPORTED`). El bucle de renderizado envuelve todo el dibujo en try/catch/finally y reprograma `requestAnimationFrame` de forma incondicional, de modo que un error de dibujo no puede matar la visualización.

## Capacidades

- Búsqueda y síntesis documental mediante consultas OSINT concurrentes a seis fuentes académicas y enciclopédicas sin clave de API.
- Enriquecimiento léxico de términos mediante diccionario en línea con deduplicación de peticiones concurrentes.
- Memoria persistente de ejecuciones (engramas) en IndexedDB con recuperación por solapamiento de palabras y TTL de 30 días.
- Etapas LLM encadenadas (`pre` plan, borrador en streaming, `post` ensayo DEEP) con endpoint opcional de sesión y sintetizador local de respaldo.
- Visualización en tiempo real mediante campo de retícula y forma de onda reactiva a audio en canvas.
- Ejecución 100 % en navegador, sin backend ni GPU, con capacidades declaradas de Chrome/Edge 88+, Firefox 85+, Safari 14+ y Opera 74+, incluyendo equivalentes móviles.
- API JavaScript expuesta: `QFM.version`, `QFM.dumpState()`, `QFM.Pipeline.run()`, `QFM.Pipeline.cancel()`, `resolveWord()`, `rankedOsintFan()` y `getFanHealth()`.
- No dispone de tool calling, function calling, razonamiento multi-paso autónomo, visión ni audio de entrada; el término "audio-reactive" se refiere a la visualización.

## Casos de uso

- Investigación rápida de un término técnico: dado un prompt acotado, el pipeline resuelve la definición, consulta Semantic Scholar y OpenAlex y devuelve un ensayo con enlaces a fuentes reales; es adecuado porque el ranking pondera peso de fuente y solapamiento con el prompt.
- Asistente de estudio sin instalación: el archivo HTML se abre directamente en el navegador y funciona offline con el sintetizador local; la memoria de engramas conserva consultas previas durante 30 días para recuperarlas por similitud léxica.
- Panel de exploración visual para demos y presentaciones: el campo de retícula y la forma de onda reactiva en canvas permiten mostrar el progreso de la búsqueda en vivo, con un bucle de renderizado que no se rompe ante excepciones de dibujo.
- Cliente de búsqueda con tolerancia a fallos de red: el circuit breaker por fuente evita que una API caída bloquee la ejecución, con enfriamientos de 45 segundos para fallos recuperables y de 10 minutos para problemas de CORS.
- Herramienta interna de análisis OSINT en estaciones de trabajo restringidas: al no requerir backend ni clave de API, se puede distribuir como un archivo único en entornos donde no se permiten instalaciones.
- Educación sobre navegadores y arquitecturas local-first: el código expone de forma didáctica caché LRU, TTL por prefijo, deduplicación de peticiones y almacenamiento IndexedDB con límites de tiempo.
- Integración embebida mediante la API JS (`QFM.Pipeline.run`) en prototipos de páginas web que necesiten un flujo de búsqueda y resumen sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento declarado por el autor es de aproximadamente 200 tokens por segundo en el navegador, sin GPU y sin matrices de atención. No se han publicado mediciones de precisión, comparaciones con modelos de lenguaje ni números de calidad de la síntesis.

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU y ejecuta todo en CPU mediante JavaScript del navegador.
- Hardware recomendado: cualquier dispositivo con un navegador moderno (Chrome/Edge 88+, Firefox 85+, Safari 14+, Opera 74+ o equivalentes móviles) que soporte `fetch`, `Promise`, `Map`/`Set`, `IndexedDB`, `requestAnimationFrame` y `AbortController`.
- No requiere instalación de servidores, runtimes de Python ni runtimes de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican).
- Almacenamiento: IndexedDB (`qfm-store` → `kv`) sobre el dispositivo del usuario; en navegación privada, donde IndexedDB no está disponible, la sesión pasa a ser solo en memoria.
- Red: necesaria para el enriquecimiento de diccionario y las fuentes OSINT, salvo en ejecución offline con el sintetizador local; las fuentes dependen de CORS.
- Rendimiento declarado: aproximadamente 200 tokens por segundo en el navegador; no se dispone de cifras de latencia por etapa.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ask Lattice v1 (webXOS) | Agente local en HTML único con fan-out OSINT y memoria IndexedDB | no disponible (sin pesos propios) | prompt limitado a 400 caracteres y 12 tokens | MIT | Repositorio de Hugging Face (archivo único) |
| Llama.cpp / Ollama | Runtimes locales de inferencia sobre pesos GGUF | según el modelo cargado | según el modelo cargado | MIT (runtime) | Amplia, con pesos de terceros |
| WebLLM | Inferencia de LLM en navegador mediante WebGPU | según el modelo cargado | según el modelo cargado | MIT (proyecto) | Requiere GPU/WebGPU |
| Perplexity / motores de búsqueda generativa | Servicios de búsqueda y síntesis con LLM en servidor | no disponible | no disponible | propietaria | Solo servicio en la nube |

La comparación con modelos de lenguaje de pesos abiertos no es directa: Ask Lattice v1 no es un modelo de lenguaje, sino una orquestación en navegador con fuentes externas, por lo que las categorías de parámetros y contexto no son equivalentes.

## Limitaciones y advertencias

- Sin backend y sin pesos propios: la calidad de la síntesis depende del endpoint LLM de sesión o del sintetizador local, que es un generador de respaldo basado en los datos de la ejecución, no un modelo de lenguaje entrenado.
- Las fuentes OSINT dependen de CORS; la fuente `arxiv` se eliminó por ausencia de cabeceras CORS y los `TypeError` de `fetch` se clasifican como `UNSUPPORTED` durante 10 minutos.
- El prompt está muy acotado: 400 caracteres y 12 tokens únicos no stopword, lo que limita consultas complejas.
- El diccionario es exclusivamente en inglés; el comportamiento multilingüe no está documentado.
- El endpoint LLM es solo de sesión: no se persiste configuración entre sesiones.
- En navegación privada, IndexedDB no está disponible y la sesión se reduce a memoria volátil, perdiendo engramas y caché.
- No hay que confundir "audio-reactive" con capacidad de audio: se refiere a la visualización reactiva en canvas.
- Riesgo de resultados de baja calidad o desactualizados según las fuentes consultadas en tiempo real; no hay validación de la veracidad de las respuestas del endpoint LLM externo.
- Licencia MIT: uso comercial y modificaciones permitidas con la atribución correspondiente; no se documentan restricciones adicionales.
- No se han publicado evaluaciones de precisión ni sesgos; el proyecto registra 0 descargas y 1 like en Hugging Face, por lo que la madurez y el soporte comunitario son muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webxos/ask-lattice-v1
- Archivo del modelo: https://huggingface.co/webxos/ask-lattice-v1/blob/main/ask-lattice-v1.html
- Sitio del autor: https://webxos.netlify.app
- Diccionario en línea utilizado en el pipeline: https://dictionaryapi.dev
- Fuentes OSINT consultadas: Semantic Scholar (https://api.semanticscholar.org), OpenAlex (https://api.openalex.org), Stack Exchange (https://api.stackexchange.com), Wikipedia (https://www.wikipedia.org), DuckDuckGo (https://duckduckgo.com), Open Library (https://openlibrary.org)
- No se han encontrado paper, blog técnico ni demo adicionales en la información disponible.
