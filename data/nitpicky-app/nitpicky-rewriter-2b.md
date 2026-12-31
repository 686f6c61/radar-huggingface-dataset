# nitpicky-app/nitpicky-rewriter-2b

## Resumen

Nitpicky Rewriter 2B es un modelo de reescritura de texto afinado a partir de Qwen/Qwen3.5-2B y publicado por nitpicky-app. Su tarea es reescribir un fragmento para que se lea con mayor claridad manteniendo la voz y el estilo del autor original, sin introducir cambios de significado. Se distribuye como un único archivo GGUF de 2,0 GB en cuantización de 8 bits, ejecutable con llama.cpp sobre CPU, y es el reescriptor por defecto de la aplicación Nitpicky.

El modelo cuenta con 1.881.825.088 parámetros según los metadatos del Hub y una ventana de contexto no especificada en la información disponible. Su relevancia práctica reside en que la reescritura con preservación de estilo no tiene un benchmark estándar: el autor ha construido una batería propia con comprobaciones automáticas de nombres, números, negación, significado, estilo y frases de IA repetitivas. Según esa evaluación sobre 250 fragmentos de desarrollo, obtiene una tasa de reescritura utilizable del 80,0% (mejor de hasta cuatro intentos) y del 72,8% con un intento y un reintento.

Solo reescribe cuando se le pide explícitamente, lo que reduce el riesgo de alterar texto en usos donde la consigna es otra. La licencia es CC-BY-SA-4.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-2B) |
| Parámetros totales | 1.881.825.088 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF de 8 bits (un único archivo de 2,0 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Según los metadatos del Hub, el modelo está etiquetado como `endpoints_compatible` y `conversational`, con pipeline `text-generation`.

## Arquitectura y entrenamiento

No se ha publicado en la model card la arquitectura interna, el número de capas, el tipo de atención ni la composición del dataset de entrenamiento. El modelo es un ajuste fino (fine-tune) del checkpoint base Qwen/Qwen3.5-2B, del que hereda la arquitectura, y se distribuye únicamente en formato GGUF cuantizado a 8 bits, con un tamaño de repositorio de 2,0 GB.

En cuanto al proceso de ajuste, el autor indica que el modelo maestro fue Smaug-Humanizer 12B y que los datos de entrenamiento se filtraron mediante comprobaciones automáticas de nombres, números, negación, significado, estilo y frases de IA repetitivas. El autor reconoce que esas mismas comprobaciones se emplean en la evaluación, por lo que la tasa de utilidad could estar sesgada al alza, y que los fragmentos evaluados también se usaron para elegir entre versiones, de modo que en texto nuevo cabe esperar un rendimiento algo inferior. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Reescritura de pasajes en inglés para mejorar la claridad manteniendo la voz del autor.
- Preservación de nombres propios, cifras y polaridad (negación) verificada mediante comprobaciones automáticas.
- Reducción de frases habituales de texto generado por IA, según el conjunto de comprobaciones empleado en el entrenamiento y la evaluación.
- Comportamiento controlado: solo reescribe cuando se le solicita explícitamente.
- Formato conversacional (etiqueta `conversational` en el Hub).
- Ejecución en CPU con llama.cpp.
- Capacidades de razonamiento, visión, audio, tool calling o uso como agente: no disponibles en la información proporcionada.

## Casos de uso

- Edición de originales literarios: el modelo se emplea para pulir prosa de dominio público manteniendo el registro del autor. Los ejemplos de la model card muestran reescrituras de fragmentos de Austen y Doyle donde se corrige la sintaxis sin alterar el vocabulario característico.
- Limpieza de textos administrativos: en correos y comunicados, simplifica construcciones redundantes ("in the process of reviewing" → "reviewing") sin modificar los datos ni las fechas, gracias a las comprobaciones de nombres y números en las que se ha entrenado.
- Redacción de mensajes personales: reescribe correos informales para eliminar circunloquios manteniendo el tono cercano y el contenido concreto (invitaciones, agradecimientos).
- Humanización de borradores generados por LLM: la comprobación específica de frases de IA repetitivas permite usarlo como etapa de postprocesado sobre texto que suene artificial.
- Ejecución local sin GPU ni conexión: al ser un GGUF de 2,0 GB ejecutable en llama.cpp sobre CPU, encaja en flujos de escritura en entornos sin acelerador, con unos 10,8 segundos por 100 palabras según el autor.
- Integración en la aplicación Nitpicky y en pipelines editoriales: es el reescriptor por defecto de la app del proyecto, por lo que puede usarse como componente de una cadena con reintentos hasta cuatro intentos para maximizar la tasa de utilidad.
- Corrección con preservación semántica de alto riesgo: el autor sitúa la tasa de cambio de significado entre 6,8% y 7,6% según el juez, lo que lo hace apto para revisión asistida de textos informativos donde se admite un margen de error moderado con supervisión humana.

## Benchmarks y rendimiento

Batería propia sobre 250 fragmentos de desarrollo (2B frente a la variante 4B):

| Métrica | 2B | 4B |
|---|---:|---:|
| Reescritura utilizable, mejor de hasta cuatro intentos | 80,0% | 82,4% |
| Reescritura utilizable, un intento y un reintento | 72,8% | 75,6% |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Tamaño de descarga | 2,0 GB | 4,5 GB |

Retención de significado evaluada por dos jueces automáticos sobre 920 fragmentos (2B); el 4B se evaluó sobre una muestra menor y sin cifra exacta:

| Modelo | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8% | 7,6% | 920 fragmentos |
| Rewriter 4B | 5,6% | 6,6% | muestra menor |

Comparativa con otros modelos en un test antiguo de 200 fragmentos, usando una versión anterior y más pequeña del reescriptor (1,7B):

| Modelo | Utilizable | Fallos en comprobaciones de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Nuestro 1,7B con un reintento | 68,0% | 13,5% | 12,2 |
| Smaug-Humanizer 12B (maestro) | 37,5% | 18,5% | 61,7 |
| Qwen3-1.7B sin ajuste | 36,5% | 16,5% | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5% | 5,5% | 24,3 |
| Qwen3.5-2B sin ajuste | 18,5% | 10,0% | No medido |

Advertencias del propio autor sobre estas cifras: las comprobaciones están próximas a las usadas para filtrar los datos de entrenamiento y favorecen a sus modelos; no miden calidad de lectura; y los jueces son modelos de lenguaje, no personas.

## Requisitos de hardware

- VRAM estimada: el repositorio contiene un único archivo GGUF de 8 bits de 2,0 GB; la inferencia sobre CPU es la ruta admitida por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: no se indica compatibilidad específica; el modelo está diseñado para ejecutarse con llama.cpp en CPU, con 10,8 segundos por 100 palabras en los equipos del autor.
- Opciones de despliegue: llama.cpp es el runtime citado explícitamente (etiquetas `gguf` y `llama.cpp`); los metadatos mencionan `endpoints_compatible`, pero no se documentan vLLM ni TGI para este formato.
- Latencia y throughput: 10,8 segundos por 100 palabras en CPU según el benchmark del autor; no se publica throughput en tokens por segundo ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Reescritura utilizable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitpicky Rewriter 2B | 1.881.825.088 | No disponible | 80,0% (mejor de 4 intentos, 250 fragmentos) | CC-BY-SA-4.0 | GGUF en Hugging Face |
| Nitpicky Rewriter 4B | No disponible | No disponible | 82,4% (mismo test) | No disponible | GGUF en Hugging Face (colección del autor) |
| Smaug-Humanizer 12B | ~12B | No disponible | 37,5% (test de 200 fragmentos, versión 1,7B del reescriptor) | No disponible | No disponible |
| Qwen3.5-2B (base sin ajuste) | 2B | No disponible | 18,5% (mismo test antiguo) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `language: en`; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Riesgo de cambio de significado: entre el 6,8% y el 7,6% de las reescrituras fueron marcadas como cambio semántico por dos jueces automáticos sobre 920 fragmentos.
- Riesgo de alucinación: no se publican métricas específicas; el autor destaca el uso de comprobaciones de nombres y números, pero no hay garantía en texto fuera de la distribución de entrenamiento.
- Sesgo de evaluación: las comprobaciones automáticas están próximas a las usadas para filtrar los datos y favorecen a los modelos del autor; el propio autor advierte de que cabe esperar resultados inferiores en texto nuevo.
- Sin evaluación humana: no hay comparación de calidad de lectura por personas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero impone atribución y obligación de compartir la obra derivada bajo la misma licencia, lo que afecta a productos que integren el modelo o sus salidas de forma sustancial.
- Contexto no documentado: la longitud de ventana no aparece en la información disponible, por lo que el uso con pasajes largos exige validación previa.
- Formato único: solo se ofrece GGUF de 8 bits; no hay pesos en safetensors ni cuantizaciones alternativas documentadas.
- Adopción limitada: 572 descargas y 0 likes en el Hub; el ecosistema de pruebas externas es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/nitpicky-rewriter-2b
- Colección de rewriters del autor: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- Repositorio de la aplicación: https://github.com/nitpicky-app/nitpicky
- Modelo base: Qwen/Qwen3.5-2B (referenciado en la model card; sin URL explícita en la información proporcionada)
