# theredspace/zonos3-mini

## Resumen

ZONOS3-Mini (en la variante publicada por theredspace) es una conversión cuantizada del modelo de síntesis de voz Zyphra/ZONOS3-Mini, empaquetada en el formato interno de ggml para ejecutarse en la CPU de un iPhone 13 o posterior dentro de la aplicación Read Aloud. El modelo base lo desarrolla Zyphra y cubre la tarea text-to-speech en inglés con diez voces de hablante incluidas en el paquete de pesos.

La conversión reduce el modelo original a 733 MB repartidos entre un backbone lingüístico de aproximadamente 576 MB (`backbone.gguf` más dos ficheros de pesos), un decodificador de audio de unos 156 MB y un fichero de embeddings de voces de 7,68 KB. La salida es audio a 44,1 kHz en mono, suficiente para narración de texto y lectura asistida en dispositivo.

Su relevancia ahora es acotada pero práctica: demuestra que un TTS de calidad puede ejecutarse completamente en local en hardware móvil sin GPU ni servicios en la nube, con licencia Apache-2.0 y atribución a Zyphra. La contrapartida es que los ficheros no son GGUF estándar y solo funcionan con una build concreta del motor, lo que limita su uso fuera de ese contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone lingüístico (configuración y tokenizador en GGUF) más decodificador de audio, empaquetados con el layout de memoria interno de ggml; arquitectura detallada del modelo base no disponible |
| Parámetros totales | No disponible (tamaño del repo: 733 MB; backbone de pesos ≈ 576 MB y decoder ≈ 156 MB) |
| Parámetros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Peso cuantizado/no estándar formato ggml `ggml-0.27.0-a05c992/armv8.6-a+dotprod+i8mm/1`; embeddings de voz en float32; no disponible el esquema exacto de cuantización por tensor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml/GGUF con layout interno no estándar (`backbone.gguf` + `backbone.0.weights` + `backbone.1.weights`; `decoder.gguf` + `decoder.0.weights`; `voices-en.f32`) |

## Arquitectura y entrenamiento

El paquete sigue la estructura típica de los sistemas TTS neuronales modernos: un backbone que procesa texto y produce representaciones, un decodificador de audio que genera la onda o el espectrograma a 44,1 kHz y una tabla de embeddings de hablante para condicionar la voz. En esta variante, el backbone ocupa unos 576 MB de pesos y el decodificador unos 156 MB, con 10 embeddings de hablante de 192 valores float32 cada uno, almacenados en el fichero `voices-en.f32` en el orden Savannah, Wyatt, Imogen, Rupert, Cillian, Jett, Thaddeus, Willow, Sakura y Morgana.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del modelo base Zyphra/ZONOS3-Mini. Tampoco se detallan mejoras de inferencia como decodificación especulativa. La única información técnica destacable es la adaptación de layout para armv8.6-a con extensiones `dotprod` e `i8mm`, orientada al conjuntar de instrucciones de CPU de los iPhone 13 o posteriores.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Gestión de diez identidades de voz distintas mediante embeddings de hablante precontenidos.
- Generación de audio a 44,1 kHz, mono.
- Ejecución en CPU móvil (armv8.6-a con dotprod e i8mm).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio a la entrada (speech-to-text) ni modo "thinking".
- Capacidades multilingües limitadas al inglés.
- Capacidad especial: diseño específico para la app Read Aloud en iOS.

## Casos de uso

- Lectura en voz alta en iOS: el paquete está pensado para la app Read Aloud y permite sintetizar texto localmente en iPhones 13 o posteriores sin enviar datos a la nube, útil para privacidad y uso sin conexión.
- Narración de artículos y documentos largos en dispositivo: encaja en apps de lectura que necesitan una voz natural sin depender de servicios externos de TTS.
- Accesibilidad para personas con discapacidad visual: integrar el modelo en un lector de pantalla o app de apoyo que convierta en audio textos de fuentes como correo, noticias o libros electrónicos.
- Assistants de voz offline: combinado con un sistema de reconocimiento de voz local, puede cerrar el bucle de conversación sin requerir red.
- Generación de audiolibros y podcasts de bajo coste: las diez voces permiten alternar locutores en un mismo proyecto de producción, siempre salida en mono a 44,1 kHz.
- Avisos y notificaciones habladas en apps de movilidad o domótica: el tamaño de 733 MB y la ejecución en CPU encajan con la reproducción puntual de mensajes desde una app iOS en un dispositivo personal.
- Prototipos de investigación sobre TTS en edge computing: sirve como referencia de cuantización y layout celular para medir latencia y consumo en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MOS, WER de transcripción de salida, latencia por token de audio ni throughput en el paquete proporcionado.

## Requisitos de hardware

- VRAM estimada: la información disponible no reporta requisitos de GPU; el modelo está diseñado para ejecutarse en CPU de iPhone 13 o posterior, con 733 MB de pesos en disco.
- GPU recomendadas: no disponible (el destino declarado es la CPU de un SoC Apple Series 15 o superior).
- Cabe en GPU de consumo: no disponible como dato publicado; el uso previsto es CPU de Apple Silicon en dispositivo, no GPU dedicada.
- Opciones de despliegue: solo las builds del motor que implementen exactamente el layout `ggml-0.27.0-a05c992/armv8.6-a+dotprod+i8mm/1`. No son cargables con herramientas GGUF estándar como llama.cpp, Ollama, vLLM o TGI. Para cualquier otro flujo se recomienda usar los ficheros originales de Zyphra.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| theredspace/zonos3-mini (esta ficha) | No disponible (733 MB de pesos) | No disponible | No disponible | Apache-2.0 | Hugging Face, solo para motor específico | Conversión para CPU de iPhone 13 o posterior, inglés, 10 voces, 44,1 kHz mono |
| Zyphra/ZONOS3-Mini (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 (según this paquete) | Hugging Face | Pesos originales, compatibles con el stack estándar de PyTorch |
| Otros TTS Apache-2.0 de tamaño medio | No disponible en la información proporcionada | No disponible | No disponible | Variable | Hugging Face | No se dispone de datos suficientes para una comparativa cuantitativa fiable |

No se dispone de información suficiente para una comparativa detallada con alternativas concretas de la misma categoría. La comparación más directa es frente al propio Zyphra/ZONOS3-Mini original, del que este paquete es una cuantización para móvil.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros usan el layout interno de memoria de una build concreta de ggml (`ggml-0.27.0-a05c992/armv8.6-a+dotprod+i8mm/1`) y no cargan en herramientas GGUF estándar. Solo funcionan con un motor emparejado.
- Solo inglés: no está entrenado ni documentado para otros idiomas; no debe usarse como TTS multilingüe.
- Sesgos: no se documentan análisis de sesgo en voz, acento o género; las diez voces disponibles quedan fijas.
- Riesgo de alucinación acústica: como todo TTS generativo, la información disponible no documenta evaluación de errores de pronunciación, artefactos o alucinaciones en nombres propios y siglas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero requiere conservar `LICENSE` y `NOTICE` con la atribución a Zyphra y la declaración de cambios.
- Uso en producción: la ausencia de benchmarks, de datos de latencia y de tests de estrés convierten este paquete en una opción experimental; para producción conviene validar la calidad de audio, la entonación y la cobertura de texto con tests propios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni soporte mantenido.
- Salida en mono: si la aplicación requiere audio estéreo o multichannel, habrá que procesar la señal posteriormente.

## Enlaces

- https://huggingface.co/theredspace/zonos3-mini
- https://huggingface.co/Zyphra/ZONOS3-Mini (modelo base)
- `LICENSE` y `NOTICE` incluidos en el repositorio de Hugging Face (atribución y cambios sobre el modelo base)
