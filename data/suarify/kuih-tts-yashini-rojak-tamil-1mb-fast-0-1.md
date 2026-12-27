# Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1

## Resumen

Kuih TTS Yashini Rojak Tamil 1MB Fast 0.1 es una voz de síntesis de texto a voz (TTS) publicada por Suarify, orientada al multilingüismo del sudeste asiático: singlish, manglish, malayo, mandarín y texto mixto, con tamil en estado experimental. Se distribuye como un único grafo ONNX de 987.449 bytes (aproximadamente 1 MB), lo que lo convierte en un modelo de huella mínima apto para dispositivos con recursos muy limitados.

La versión Fast 0.1 parte del modelo base kuih-tts-yashini-rojak-tamil-1mb-v0.1 y aplica simplificaciones en el grafo de inferencia: sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. Conserva los pesos del hablante y genera audio mono a 24 kHz.

Su relevancia radica en la combinación de licencia Apache-2.0, tamaño inferior a 1 MB y soporte nativo de variedades mixtas (code-switching) poco cubiertas por los sistemas TTS comerciales. El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó el 24 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz exportada a ONNX; arquitectura interna no detallada en la model card |
| Parámetros totales | No disponible (el grafo ONNX ocupa 987.449 bytes) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo de texto a voz; gestión de entrada mediante assets de runtime y pronunciación) |
| Tipos de cuantización | No disponible; se distribuye un único grafo ONNX |
| Idiomas soportados | Inglés (singlish), malayo (manglish, malay), mandarín, tamil experimental (romanizado con reglas de pronunciación malaya) |
| Licencia | Apache-2.0, con excepciones por licencias upstream (por ejemplo CC BY-SA 4.0 para Wiktionary o léxicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (fichero único `kuih-tts-yashini-rojak-tamil-1mb-fast-0.1.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que el modelo se exporta a ONNX y de que la versión Fast 0.1 modifica el grafo respecto al modelo base: mantiene los pesos del hablante, reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El resultado es un grafo más compacto y presumiblemente más rápido, sin cambios en el entrenamiento del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni el procedimiento de entrenamiento. La salida de audio es mono a 24 kHz. El repositorio incluye assets de runtime y pronunciación que, según la propia model card, requieren almacenamiento adicional; el modelo no funciona con el ONNX aislado. La tarjeta menciona 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo de escala completa, y que las duraciones de las demos coinciden con las del modelo compacto fuente; estos controles no validan exactitud de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Capacidades

- Síntesis de voz en inglés (singlish), malayo (manglish, malay), mandarín y texto mixto con alternancia de idiomas.
- Tamil experimental: se procesa en romanización aplicando reglas de pronunciación malaya.
- Generación de audio mono a 24 kHz con un fichero ONNX de menos de 1 MB.
- Control explícito de prosodia en la síntesis local: tono en semitonos (`--pitch`), rango de movimiento tonal (`--range`) y velocidad (`--speed`).
- Ejecución local offline mediante Python y `onnxruntime`, con dependencias listadas en `requirements.txt` y el modelo de spaCy `en_core_web_sm`.
- Demo en navegador separada que gestiona el streaming por su cuenta (no incluida en los assets descritos).
- No se documentan tool calling, function calling, razonamiento multi-paso, visión ni otras capacidades fuera de la síntesis de voz.

## Casos de uso

- Atención al cliente en contextos singapurenses y malasios: el modelo sintetiza frases en singlish y manglish con alternancias al mandarín o al inglés ("Already close meh? Can wait lah."), lo que permite respuestas de voz naturales en chats de soporte con mezcla lingüística real.
- Asistentes de voz embebidos en dispositivos de gama baja: un grafo ONNX de 987 KB cabe en microcontroladores o SoCs con poca RAM, ideal para kioscos, altavoces inteligentes y electrodomésticos conectados.
- Aplicaciones educativas de idiomas: la combinación de voces en malayo, mandarín, inglés y tamil romanizado sirve para practicar pronunciación y entender el code-switching del sudeste asiático.
- Generación de avisos y locuciones de megafonía: la síntesis local con control de velocidad y tono permite producir avisos en centros comerciales o transporte público con texto mixto en varios idiomas sin depender de la nube.
- Doblaje y audiolibros de bajo presupuesto: la ligereza del modelo permite procesar lotes grandes de guiones en本地 (CPU) y generar pistas narradas para contenido en singlish/manglish.
- Integración en pipelines de CI o desarrollo de juegos: con `synth.py` y parámetros de prosodia, el modelo puede generar marcadores de voz en pruebas automatizadas de accesibilidad o en prototipos de videojuegos con diálogos multilingües.
- Privacidad y modo offline: al ejecutarse localmente sin token ni conexión, encaja en entornos sanitarios o administrativos donde no se puede enviar texto del usuario a servicios cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación mencionada en la model card es que las 60 comprobaciones de síntesis produjeron salida finita, no silenciosa y por debajo del nivel máximo, y que las duraciones de las demos coincidieron con el modelo compacto fuente. No se proporcionan métricas perceptuales ni de inteligibilidad (MOS, WER, etc.).

## Requisitos de hardware

- El grafo ONNX ocupa 987.449 bytes; el repositorio completo figura con tamaño 0.0 GB y requiere, además, runtime y assets de pronunciación.
- Al tratarse de un modelo de ~1 MB, la VRAM estimada es mínima (del orden de decenas o pocos cientos de MB sumando runtime, dependencias y buffers de audio); no se publican cifras exactas.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1060 o incluso iGPU) y probablemente en CPU; la model card no publica latencias ni throughput.
- Despliegue previsto: Python con `onnxruntime` y `synth.py` del repositorio `suarify/kuih-tts`; la model card también menciona una demo de navegador con streaming propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX de este tipo).
- Instalación: `pip install -r requirements.txt` y `python -m spacy download en_core_web_sm`, ejecutando desde la raíz del repositorio descargado.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. Como referencia de categoría, los sistemas TTS multilingües de código abierto habituales (por ejemplo Piper, Coqui XTTS o Kokoro) suelen distribuirse en decenas o cientos de MB y no cubren de forma nativa singlish/manglish ni tamil romanizado con reglas malayas; sin embargo, no se dispone de datos comparativos publicados en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yashini Rojak Tamil 1MB Fast 0.1 | No disponible (~1 MB en ONNX) | No aplica | Sin benchmarks | Apache-2.0 (con excepciones upstream) | Hugging Face, ONNX |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El tamil es experimental y se procesa mediante romanización con reglas de pronunciación malaya; no debe asumirse calidad de voz nativa en tamil.
- La model card advierte explícitamente de que las 60 comprobaciones de síntesis no miden exactitud de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.
- El modelo requiere descargar el repositorio completo (runtime y assets de pronunciación); el ONNX aislado no es suficiente.
- Licencia Apache-2.0 con excepciones por licencias upstream (CC BY-SA 4.0 para Wiktionary o léxicos hokkien, CC BY 4.0 para fuentes cantonés): es necesario revisar `LICENSE` y `NOTICE` en `suarify/kuih-tts` antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes, sin evidencia pública de uso en producción ni de estabilidad a largo plazo.
- Al ser un modelo de voz, no se documentan sesgos conocidos; no obstante, la voz está entrenada sobre una identidad de hablante concreta (Yashini), lo que limita la diversidad de timbres.
- La versión Fast (0.1) está numerada de forma independiente a la versión de entrenamiento, por lo que no debe equipararse a una versión de modelo base más reciente.
- No se publican latencias ni requisitos exactos de hardware, por lo que el rendimiento real debe medirse en cada dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1/tree/909ef75b5b3d7df3fe6efbcf781c86d86bdbc6cc
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Fichero ONNX: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1/blob/main/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1.onnx
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1/blob/main/samples/preview.wav y https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1/blob/main/samples/comparison.wav
- Validación: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1/blob/main/validation.json
