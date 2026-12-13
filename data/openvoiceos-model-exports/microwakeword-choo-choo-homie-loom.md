# OpenVoiceOS-Model-Exports/microwakeword-choo-choo-homie-loom

## Resumen

El modelo `microwakeword-choo-choo-homie-loom` es una exportación del detector de palabra de activación ("wake word") `choo_choo_homie` de Michael Hansen, originalmente publicado en el repositorio `esphome/micro-wake-word-models`, empaquetado como grafo GGUF para el runtime `loom-py-rt` por el usuario OpenVoiceOS-Model-Exports. No es un modelo de lenguaje: es un clasificador binario de audio que recibe una ventana fija de muestras a 16 kHz y emite una puntuación de dos clases (no-wake / wake). Su tamaño real es de apenas 343.791 parámetros, lo que lo sitúa en la categoría de modelos embebidos para microcontroladores y dispositivos de borde.

La relevancia de esta ficha radica en que el modelo no se distribuye como pesos de red neuronal convencionales, sino como un grafo completo que incluye el front-end de extracción de características (una versión en coma flotante del front-end de TensorFlow Micro) y el clasificador con pesos dequantizados. Esto permite ejecutar el pipeline de detección de extremo a extremo desde un único fichero GGUF.

El modelo se publica bajo licencia Apache-2.0 y está pensado para integración en asistentes de voz y dispositivos con recursos muy limitados. La información disponible sobre el mismo es escasa: no hay benchmarks publicados, no se declaran idiomas y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio (microWakeWord) con front-end de características tipo TF Micro, empaquetada como grafo GGUF para loom-py-rt |
| Parametros totales | 343.791 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de ventana fija de muestras a 16 kHz |
| Tipos de cuantizacion | Pesos dequantizados en el GGUF exportado; el original es int8 TFLite |
| Idiomas soportados | No disponible (modelo de palabra de activación, no multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `choo_choo_homie.gguf`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de palabra de activación de tipo microWakeWord, una familia de modelos diseñados para ejecutarse en microcontroladores con memoria y cómputo muy restringidos. La exportación a GGUF contiene dos componentes: el front-end de extracción de características, que es una versión en coma flotante del front-end de TensorFlow Micro, y el clasificador propiamente dicho con los pesos dequantizados. La entrada es una ventana fija de muestras de audio a 16 kHz en formato float, y la salida es una distribución de dos clases (no-wake / wake) accesible mediante `m.speech2class.infer`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que no es un modelo de lenguaje y la model card no detalla el proceso de entrenamiento. La innovación técnica destacable es el empaquetado del pipeline completo (front-end más clasificador) en un único grafo GGUF, lo que simplifica el despliegue en el runtime `loom-py-rt`. El autor indica que el clasificador coincide con el modelo TFLite int8 dentro del ruido de cuantización, aunque el front-end arranca cada ventana con un estado de reducción de ruido "en frío", por lo que ventanas individuales pueden diferir del modelo TFLite en streaming. El fichero `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección.

## Capacidades

- Detección de palabra de activación binaria: clasifica una ventana de audio de 16 kHz como no-wake o wake para la frase "Choo Choo Homie".
- Extracción de características integrada: el grafo incluye el front-end de TF Micro en coma flotante, por lo que no requiere un pipeline externo de características.
- Inferencia de extremo a extremo desde un único fichero GGUF mediante `m.speech2class.infer`.
- Diseñado para ejecución en dispositivos de borde y microcontroladores por su reducido número de parámetros.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Activación por voz en asistentes domésticos: el modelo detecta la frase "Choo Choo Homie" en una ventana fija de audio a 16 kHz, lo que permite despertar un asistente local sin enviar audio a la nube, adecuado por su tamaño de 343.791 parámetros.
- Dispositivos IoT con microcontroladores: al caber en memoria muy limitada y ejecutarse desde un grafo GGUF, puede integrarse en placas con ESP32 o similares para activación por voz de bajo consumo.
- Sistemas de domótica con OpenVoiceOS: al estar exportado por OpenVoiceOS-Model-Exports para `loom-py-rt`, encaja en el ecosistema de asistentes de voz open source de ese proyecto para activación local.
- Kioscos o paneles interactivos: se puede usar como disparador de una interfaz de voz en entornos con ruido controlado, ya que el front-end incluye reducción de ruido por ventana.
- Pruebas de paridad y validación de pipelines: el fichero `parity.json` y la comparación con el TFLite int8 permiten usar el modelo como referencia para verificar implementaciones de `loom-py-rt` frente al runtime original.
- Prototipado de wake words personalizadas: sirve como plantilla de exportación para convertir otros modelos de microWakeWord a GGUF y evaluar su comportamiento en el runtime loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el clasificador coincide con el modelo TFLite int8 dentro del ruido de cuantización y que `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (343.791 parámetros), más el estado del front-end; cabe holgadamente en cualquier GPU consumer y en la memoria de un microcontrolador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas; también en dispositivos embebidos sin GPU.
- Opciones de despliegue: runtime `loom-py-rt` con el fichero GGUF; el original se distribuye como TFLite int8 para TensorFlow Lite Micro.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-choo-choo-homie-loom | 343.791 | No aplica (ventana fija 16 kHz) | Paridad con TFLite int8 según model card, sin cifras | Apache-2.0 | Hugging Face (0 descargas) |
| microWakeWord original (choo_choo_homie, TFLite) | No disponible | No aplica | Referencia int8 original | Apache-2.0 | Repositorio esphome/micro-wake-word-models |
| Otros modelos microWakeWord (p. ej. hey_jarvis) | No disponible | No aplica | No disponible | Apache-2.0 (según repositorio de origen) | Repositorio esphome/micro-wake-word-models |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo propósito: únicamente detecta la frase "Choo Choo Homie"; no es un modelo de lenguaje ni sirve para otras tareas.
- Sensibilidad a la ventana: el front-end arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming; la detección fiable requiere el modo de streaming del runtime.
- Sin datos de sesgo ni de robustez: no se han publicado evaluaciones de sesgo, ruido de fondo, acentos o idiomas.
- Riesgo de falsos positivos y negativos inherente a los clasificadores de wake word; no se aportan tasas de error en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo original de Michael Hansen y del repositorio esphome/micro-wake-word-models.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni comunidad que valide su comportamiento.
- Idiomas no declarados: no hay garantía de funcionamiento con hablantes no nativos o con pronunciaciones distintas de la frase objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-choo-choo-homie-loom
- Repositorio de origen de los modelos microWakeWord: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord: https://github.com/kahrendt/microWakeWord
- Runtime loom: no disponible en la información proporcionada.
