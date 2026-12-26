# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yogeshan v0.1 es un modelo de síntesis de voz (text-to-speech) ultracompacto desarrollado por Suarify, orientado a voces malayas con soporte para Singlish, Manglish, malayo, mandarín y frases mezcladas. El artefacto principal es un fichero ONNX de tan solo 986.248 bytes que genera audio mono a 24 kHz, lo que lo convierte en una opción viable para entornos con restricciones severas de memoria o para despliegue en dispositivo.

El modelo forma parte de la familia Kuih TTS 1MB y deriva de la variante de 2 MB: conserva el codificador de texto y el predictor de duración (timing predictor) de esa familia, y sustituye el decodificador por uno residual de 144 canales entrenado a partir de características alineadas del modelo profesor. El tamil se incluye de forma experimental mediante romanización con reglas de pronunciación malaya; el conjunto de validación de temporización no cubre tamil.

Su relevancia actual radica en la combinación de tamaño extremadamente reducido (menos de 1 MB de pesos), licencia Apache-2.0 y soporte multilingüe con cambio de idioma, lo que facilita su integración en aplicaciones de asistencia conversacional en el sudeste asiático y en despliegues locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en dos etapas: codificador de texto y predictor de duración de la familia de 2 MB, con decodificador residual de 144 canales; se ejecuta como grafo ONNX |
| Parametros totales | No disponible (el fichero ONNX de pesos ocupa 986.248 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuye un único artefacto ONNX de 986.248 bytes |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh), tamil (ta, experimental mediante romanización); tags adicionales: singlish, manglish |
| Licencia | Apache-2.0 (con excepciones para fuentes upstream declaradas, como CC BY-SA 4.0 de Wiktionary o léxicos hokkien, y CC BY 4.0 de fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yogeshan-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de TTS neurálgico en dos etapas. La primera etapa, heredada de la familia de 2 MB, comprende un codificador de texto y un predictor de duración (timing predictor) que determinan la alineación temporal de los fonemas. La segunda etapa es un decodificador residual de 144 canales entrenado a partir de características alineadas del modelo profesor de la familia de 2 MB, lo que permite comprimir la huella del decodificador hasta menos de 1 MB de pesos.

El pipeline incorpora calibración de salida, una corrección de sonoridad (voicing correction) sensible a la energía y limitación local de picos. El frontend de pronunciación se apoya en spaCy (`en_core_web_sm`) y en dependencias Python adicionales que no están incluidas en el tamaño del fichero ONNX. No se ha publicado información sobre el volumen de datos de entrenamiento, la composición del dataset ni sobre el uso de técnicas de alineamiento preferencial (RLHF/DPO); estos datos figuran como no disponibles.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, malayo, mandarín y tamil experimental (romanización con reglas de pronunciación malaya).
- Generación de audio mono a 24 kHz.
- Manejo de código mezclado (code-switching) y frases híbridas típicas de Singlish y Manglish, con ejemplos como "Already close meh? Can wait lah." o combinaciones de mandarín e inglés.
- Control de prosodia básica mediante parámetros de velocidad (`--speed`), tono en semitonos (`--pitch`) y rango de movimiento tonal (`--range`).
- Cambio de idioma dentro de una misma frase.
- Ejecución local mediante ONNX Runtime sin necesidad de GPU.
- No se describe soporte de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo de síntesis de voz.

## Casos de uso

- Asistentes de voz en el sudeste asiático: el modelo permite atender interacciones en Singlish, Manglish, malayo y mandarín dentro de una misma conversación, lo que encaja con el comportamiento lingüístico real de usuarios en Malasia y Singapur.
- Integración en dispositivos empotrados con memoria muy limitada: al ocupar menos de 1 MB de pesos en formato ONNX, cabe en microcontroladores y SoC con decenas de kilobytes de RAM disponible para el modelo, sin necesidad de conexión a la nube.
- Sistemas de atención al cliente en cadenas de comercio locales: permite leer respuestas generadas por un LLM en el idioma local del cliente, con la ventaja de soportar cambios de idioma a mitad de frase.
- Aplicaciones de accesibilidad y lectura de texto para personas con discapacidad visual: el modelo puede leer notificaciones, mensajes de correo o documentos cortos en los idiomas del sudeste asiático con un footprint de almacenamiento casi nulo.
- Contenido educativo y de idiomas: los controles de velocidad y tono permiten ajustar la locución para ejercicios de práctica de idiomas o para leer frases de ejemplo en Singlish y Manglish.
- Demostraciones y prototipado rápido: al no requerir GPU ni dependencias pesadas, sirve para validar ideas de producto de voz en pocos minutos, con cambio de idioma y prosodia ajustable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato empírico es que los 60 inputs de validación produjeron salidas finitas y no silenciosas por debajo del fondo de escala, lo cual, según el autor, no establece inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX de pesos ocupa 986.248 bytes; el consumo real de memoria depende del runtime ONNX y de las dependencias de Python (spaCy y similares), no disponibles en la información proporcionada.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: no disponible como requisito; por su tamaño (menos de 1 MB de pesos) es viable en CPU y en dispositivos con recursos muy limitados.
- Opciones de despliegue: ONNX Runtime. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta categoría de modelo).
- Latencia y throughput estimados: no disponible.
- Dependencias de ejecución: `requirements.txt` del repositorio del modelo, spaCy y el modelo `en_core_web_sm` para el frontend de pronunciación.

## Comparativa con modelos similares

| Modelo | Tamano / parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yogeshan v0.1 | 986.248 bytes (ONNX) | no disponible | sin benchmarks publicados | Apache-2.0 (con excepciones upstream) | Hugging Face, abierto |
| Kuih TTS 2MB · Yogeshan | ~2 MB | no disponible | sin benchmarks publicados | según la información proporcionada, familia Kuih TTS | Hugging Face, abierto, referenciado en la model card |
| Alternativas de TTS abiertas para malayo/singlish | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de modelos comparables de otras familias en la información disponible; los únicos comparables explícitos son las variantes de 1 MB y 2 MB de la propia familia Kuih TTS.

## Limitaciones y advertencias

- El tamil se ofrece de forma experimental mediante romanización con reglas de pronunciación malaya; no está cubierto por el conjunto de validación de temporización.
- La validación realizada (60 inputs) solo verifica salidas finitas, no silenciosas y por debajo del fondo de escala; no mide inteligibilidad ni naturalidad.
- El autor advierte de posibles defectos perceptibles en consonantes finales, tonos del mandarín y cambios de idioma.
- Al ser una versión compacta experimental, no se recomienda como sistema de producción sin una evaluación perceptiva propia.
- La licencia es Apache-2.0 para pesos y código de runtime, pero se declaran excepciones por fuentes upstream (CC BY-SA 4.0 de Wiktionary y léxicos hokkien, CC BY 4.0 de fuentes cantonés) que pueden afectar a reutilizaciones concretas.
- No se ha publicado información sobre sesgos de voz, demografía de los locutores, robustez frente a entradas adversarias ni latencia en condiciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Fichero de pesos ONNX: `kuih-tts-1mb-yogeshan-v0.1.onnx`
- Muestras de audio: `samples/Yogeshan_1M.wav` y `samples/Yogeshan_AB.wav`
- Validación y SHA-256: `validation.json`
