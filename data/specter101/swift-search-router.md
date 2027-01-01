# Specter101/swift-search-router

## Resumen

Swift Search Router es un clasificador de intención de búsqueda que se ejecuta en el dispositivo, escrito en Swift y orientado a navegadores con asistente de IA integrado. Dado un texto de consulta ya confirmado por el usuario en la barra de direcciones (omnibox), devuelve un valor booleano que indica si conviene sugerir el asistente de IA o mantener la búsqueda en la web. Lo mantiene el autor Specter101, con el código fuente alojado en el repositorio manavo-o/swift-search-router y licencia MIT.

Técnicamente no es una red neuronal profunda: es un modelo de regresión logística dispersa con características de palabra, pares de palabras, posición y numéricas, más un modelo de contexto para consultas largas y recuperación acotada de errores ortográficos. La inferencia no usa tablas de búsqueda de 405,7 KiB, sin llamadas de red ni dependencias externas de ML, y se distribuye como paquete Swift (Swift Package Manager) con los pesos generados en código fuente (`IntentWeights.swift`).

Su relevancia práctica es que resuelve un problema de producto muy concreto —enrutar consultas entre búsqueda web y asistente— con un coste de inferencia de microsegundos y sin salir del proceso de la aplicación, lo que evita enviar texto del usuario a un proveedor externo solo para decidir la ruta. La versión 0.2.1 añade reglas deterministas para conversiones sin unidades y búsquedas cortas de ofertas de empleo, sin modificar los pesos aprendidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística dispersa con características de palabra, pares, posición y numéricas, más modelo de contexto para consultas largas y recuperación acotada de erratas |
| Parámetros totales | No disponible (el modelo se materializa como tablas de búsqueda de 405,7 KiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entradas de hasta 2.048 bytes UTF-8; por encima de ese límite la salida por defecto es "web" |
| Tipos de cuantización | No disponible (no se distribuyen pesos cuantizados; los pesos se generan como código Swift) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Código fuente Swift generado (`Sources/SearchRouter/IntentWeights.swift`) dentro de un paquete Swift Package Manager |

## Arquitectura y entrenamiento

El clasificador combina un modelo logístico disperso entrenado con un entrenador escrito en Swift (`Training/train-search.swift`) sobre 10.424 ejemplos sintéticos etiquetados. Las características incluyen palabras individuales, pares de palabras, posición dentro de la consulta y rasgos numéricos. Para consultas largas se añade un modelo de contexto, y para tolerancia a erratas hay un mecanismo acotado de recuperación ortográfica. La salida es un booleano: `true` sugiere asistente de IA, `false` mantiene la búsqueda web. No se documenta uso de RLHF ni de DPO; el ajuste es supervisado sobre datos sintéticos.

La evaluación se realizó con un panel sintético independiente de 2.498 búsquedas en inglés escritas por cinco agentes Gemini 4 Helium, con una longitud mediana de 20 palabras. El mismo conjunto se puntuó también añadiendo una errata por consulta. En la versión 0.2.1 se incorporaron además reglas deterministas (RadianTweaks) para conversiones sin unidades y búsquedas cortas de empleo, que mejoraron un panel de regresión específico de 13/24 a 24/24 sin alterar la puntuación del panel independiente.

## Capacidades

- Clasificación binaria de intención de búsqueda: decide entre sugerir asistente de IA o mantener búsqueda web para una consulta confirmada.
- Funciona completamente en el dispositivo, sin llamadas de red ni dependencias de Python, Transformers o endpoints de inferencia.
- Tolerancia acotada a erratas ortográficas mediante recuperación de grafías.
- Manejo de consultas largas mediante un modelo de contexto específico.
- Reglas deterministas adicionales para conversiones sin unidades ("bare conversions") y búsquedas cortas de ofertas de empleo.
- Integración nativa como paquete Swift (Swift Package Manager), con API simple: `SearchIntent.predict("...")`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutado en la omnibox de un navegador con IA: tras resolver URL, comandos y marcadores, el navegador llama al clasificador para decidir si muestra una sugerencia de asistente o mantiene la búsqueda web, con opción de anulación manual por parte del usuario.
- Privacidad por diseño en navegadores: al ejecutarse en el dispositivo con microsegundos de latencia, evita enviar la consulta a un servidor solo para decidir la ruta, cumpliendo con ajustes de "opt-in" y sin registrar historial.
- Autocompletado y sugerencias en aplicaciones de escritorio macOS/iOS: el paquete Swift se enlaza directamente en la app y clasifica consultas locales sin infraestructura de servidor.
- Filtrado previo en barras de búsqueda de aplicaciones de productividad: decidir si una consulta debe ir a un buscador interno, a la web o a un asistente, aprovechando la latencia de 7-10 µs por consulta.
- Prototipado de asistentes conversacionales con presupuesto cero de inferencia: usar el clasificador como puerta de entrada antes de invocar un LLM, reduciendo costes en consultas que claramente son navegación web ("can opener", "vs code download").
- Evaluación de experiencias de navegador en pruebas A/B: al ser determinista y sin red, permite medir el impacto de la sugerencia de IA sin contaminar los resultados con latencia de backend.
- Sistemas de búsqueda con restricciones regulatorias de residencia de datos: al no salir el texto del dispositivo, encaja en entornos donde no se permite transmitir consultas a terceros.

## Benchmarks y rendimiento

| Panel independiente sintético | Aciertos | Tiempo en caliente por consulta | p99 |
|---|---:|---:|---:|
| Tal cual se escribió | 2.385/2.498 (95,48 %) | 7,489 µs | 24,625 µs |
| Con una errata adicional | 2.385/2.498 (95,48 %) | 9,683 µs | 29,750 µs |

Otros datos de evaluación documentados:

- Modelo de contexto congelado inicial: 95,08 % de acierto.
- Objetivo del 99 % de precisión: no alcanzado (`make check-holdout` falla actualmente).
- Panel de regresión específico de reglas deterministas: de 13/24 a 24/24 en la versión 0.2.1.
- Medidas de tiempo en Apple M4 con Swift 6.4.2 en compilación release, en caliente; excluyen acciones del navegador y tiempo de red.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo ocupa 405,7 KiB de tablas de búsqueda y se ejecuta en CPU dentro del proceso de la aplicación.
- GPU recomendadas: no requiere GPU; las mediciones publicadas son en CPU de Apple M4.
- Cabe en cualquier dispositivo capaz de ejecutar Swift 5.9 o superior, incluidos móviles y equipos de escritorio Apple.
- Opciones de despliegue: paquete Swift (Swift Package Manager); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al no ser un transformer.
- Latencia y throughput estimados: 7,489 µs por consulta en caliente sin erratas y 9,683 µs con una errata adicional (p99 de 24,625 µs y 29,750 µs respectivamente) en Apple M4 con Swift 6.4.2.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Swift Search Router no es un transformer de propósito general, sino un clasificador logístico binario específico de enrutado de intenciones en navegador, por lo que las comparaciones habituales de LLM (tamaño, contexto, MMLU) no aplican directamente. Alternativas como clasificadores de intención entrenados con BERT o conjuntos de reglas heurísticas no se han evaluado en esta ficha por falta de datos.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift Search Router 0.2.1 | Regresión logística dispersa + contexto | 2.048 bytes UTF-8 | MIT | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo validado en inglés; otros idiomas no han sido evaluados.
- Entrenado y evaluado con datos sintéticos generados por agentes; no se ha validado con tráfico real de navegación.
- El objetivo del 99 % de precisión no se cumple (el resultado es 95,48 % en el panel independiente).
- Las entradas de más de 2.048 bytes UTF-8 se enrutan por defecto a búsqueda web, lo que puede infrautilizar el clasificador en consultas largas.
- La predicción es una preferencia, no un consentimiento del usuario para enviar texto a un proveedor externo; el enrutado automático debe mantenerse como "opt-in" con opción de anulación web.
- Al ser un modelo entrenado sobre ejemplos sintéticos, puede heredar sesgos o distribuciones irreales respecto a búsquedas reales; su uso en producción requiere validación con tráfico propio.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de los términos de licencia del repositorio y del paquete distribuido.
- Es un clasificador binario: no explica la decisión ni proporciona puntuaciones de confianza en la API documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Specter101/swift-search-router
- Repositorio GitHub: https://github.com/manavo-o/swift-search-router
- Versión 0.2.1 en GitHub: https://github.com/manavo-o/swift-search-router/tree/0.2.1
- Ejemplo de omnibox: https://github.com/manavo-o/swift-search-router/tree/main/Examples/Omnibox
- Guía de integración en texto plano: https://github.com/manavo-o/swift-search-router/blob/main/llms.txt (referenciado como `./llms.txt` en la model card)
- Peso generado en Swift: https://github.com/manavo-o/swift-search-router/blob/main/Sources/SearchRouter/IntentWeights.swift (referenciado como `./Sources/SearchRouter/IntentWeights.swift`)
- Protocolo de evaluación: https://github.com/manavo-o/swift-search-router/blob/main/Evaluation/README.md (referenciado como `./Evaluation/README.md`)
- Panel sintético independiente: https://github.com/manavo-o/swift-search-router/blob/main/Evaluation/helium.tsv (referenciado como `./Evaluation/helium.tsv`)
- Panel de regresión de reglas: https://github.com/manavo-o/swift-search-router/blob/main/Evaluation/lookups.tsv (referenciado como `./Evaluation/lookups.tsv`)
- Entrenador en Swift: https://github.com/manavo-o/swift-search-router/blob/main/Training/train-search.swift (referenciado como `./Training/train-search.swift`)
- Guía de integración y entrenamiento: https://github.com/manavo-o/swift-search-router/blob/main/SWIFT.md (referenciado como `./SWIFT.md`)
- Cita de software: https://github.com/manavo-o/swift-search-router/blob/main/CITATION.cff
- Licencia: https://github.com/manavo-o/swift-search-router/blob/main/LICENSE
- Proyecto RadianTweaks: https://github.com/super-original/RadianTweaks
- Commit del código fuente: https://github.com/manavo-o/swift-search-router/commit/22d2b98f41d326548d474e75a9e1b6874f3ced44
