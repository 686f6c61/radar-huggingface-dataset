# Suarify/kuih-tts-yamini-rojak-2mb-v0.1

## Resumen

kuih-tts-yamini-rojak-2mb-v0.1 es un modelo de síntesis de voz (text-to-speech) ultraligero publicado por Suarify, orientado a voz malasia femenina ("Yamini") capaz de pronunciar frases en Singlish, bahasa malasia, mandarín e inglés con code-switching dentro de la misma oración. El modelo se distribuye como un grafo ONNX de 1.998.267 bytes, un 78,4 % más pequeño que su versión predecesora de 9m (kuih-tts-9m-yamini-1.0, 9.270.946 bytes), y genera audio mono a 24 kHz.

Su relevancia inmediata es que demuestra que una voz multilingüe con code-switching puede ejecutarse en CPU con un grafo de apenas 2 MB, algo útil para entornos embebidos, aplicaciones de atención al cliente en Singapur y Malasia o prototipado rápido sin GPU. No obstante, el tamaño del grafo no incluye el frontend de pronunciación, el entorno Python ni la memoria en tiempo de ejecución, y la propia model card advierte de que la validación realizada mide fidelidad de duración frente al modelo 9m, no precisión de pronunciación ni naturalidad.

La versión 0.1 se publicó el 22 de diciembre de 2026 y se actualizó el 26 de diciembre de 2026, con licencia Apache 2.0 y disponibilidad pública en Hugging Face sin requisito de token ni login.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX con predictor de duración, tono y energía más decodificador de audio; detalles internos no especificados) |
| Parametros totales | no disponible (el grafo ONNX ocupa 1.998.267 bytes; el nombre "2mb" se refiere al tamaño del fichero, no al número de parámetros) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo text-to-speech) |
| Tipos de cuantizacion | no disponible (la model card menciona "pesos de baja precisión calibrados" y "low-bit weights", sin especificar formatos) |
| Idiomas soportados | inglés (en), bahasa malasia (ms), mandarín (zh); con code-switching entre ellos (Singlish) |
| Licencia | Apache 2.0 (salvo fuentes upstream declaradas, p. ej. CC BY-SA 4.0 Wiktionary, CC BY 4.0 fuentes cantonés) |
| Formato de pesos | ONNX (fichero kuih-tts-2m-yamini-0.1.onnx) |
| Salida de audio | 24 kHz, mono |
| Librería | ONNX |
| Tamaño del repositorio | 0,0 GB (según la ficha de HF) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible describe un pipeline de síntesis con dos componentes diferenciados: un predictor compacto que estima duración, tono y energía para el grafo de 2m, y un decodificador que conserva sus bloques con pesos calibrados de baja precisión. La entrada del grafo ONNX son `input_ids` de tipo int64 con forma `[1,T]` más tensores float32 de velocidad, tono y rango con forma `[1]`, lo que confirma una arquitectura de tipo secuencia-a-audio condicionada por tokens, pero no se detalla si el codificador es un transformer, un modelo convolucional o una combinación.

El modelo se integra con un frontend de pronunciación compartido en Python (necesita `requirements.txt` y `en_core_web_sm` de spaCy), que se encarga de la tokenización multilingüe y del code-switching entre inglés, malasía y mandarín. No se publican datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO. La validación documentada se limita a 60 entradas retenidas que produjeron formas de onda finitas y no silenciosas, con una diferencia absoluta media de duración del 2,19 % respecto a las duraciones redondeadas del modelo 9m. La model card recalca explícitamente que estas comprobaciones no miden precisión de pronunciación ni naturalidad.

## Capacidades

- Generación de voz en inglés, bahasa malasia y mandarín a partir de texto.
- Code-switching dentro de una misma oración (Singlish): mezcla de inglés, malasía, mandarín y partículas como "lah", "meh".
- Control de prosodia mediante parámetros de entrada: velocidad (speed), tono (pitch, desplazamiento en semitonos, por defecto 0) y rango tonal (range, por defecto 1).
- Ecualización de salida en el script Python con tres modos: `match`, `bright` y `off`.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Uso directo del grafo ONNX con el frontend de pronunciación compartido para integraciones personalizadas.
- No se documentan capacidades de clonación de voz, emoción controlada, audio input, tool calling ni agentes.

## Casos de uso

- **Atención al cliente en Singapur y Malasia**: el modelo pronuncia frases mixtas como "我帮你check一下，kalau boleh, I call you back later lah", lo que permite generar respuestas de voz naturales en entornos bilingües o trilingües sin grabar prompts por idioma.
- **Locuciones para aplicaciones móviles o embebidas**: con un grafo ONNX de 1,99 MB y ejecución en CPU, es viable incrustar avisos de voz en apps Android/iOS o dispositivos IoT con poca memoria, aplicando EQ `match` para igualar el timbre al modelo 9m.
- **Prototipado rápido de asistentes de voz**: el script `synth.py` permite generar WAV desde línea de comandos en segundos, útil para validar guiones de voz antes de invertir en TTS de mayor calidad.
- **Sistemas de megafonía y avisos de transporte**: frases como "Kalau hujan nanti, saya ambil awak dekat stesen" encajan en avisos multilingües de estaciones, aeropuertos o comercios con público mixto.
- **Contenido educativo multilingüe**: lectura de material en mandarín, malasía e inglés con code-switching para escuelas o plataformas de aprendizaje de idiomas en la región.
- **Generación de audiolibros ligeros o podcasts de prueba**: producción de borradores de voz sin GPU para revisar guiones antes de la locución final.
- **Integración en pipelines de CI para pruebas de audio**: al ser ONNX y determinista en formato de entrada, se puede usar en tests automáticos que verifiquen la generación de WAV no silenciosos en cada versión del frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la diferencia absoluta media de duración del 2,19 % frente al modelo 9m sobre 60 entradas retenidas (fidelidad temporal, no calidad de pronunciación ni naturalidad). No hay datos de MOS, WER, MCD ni comparativas con otros modelos TTS.

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX ocupa 1.998.267 bytes; según el autor está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- VRAM: no disponible (el uso principal es CPU; no se documenta memoria en tiempo de ejecución).
- GPU recomendadas: no disponible; no se menciona soporte GPU específico.
- Cabe en GPU de consumo: sí, cualquier GPU podría cargar un grafo de ~2 MB, aunque el modelo está pensado para CPU y no se documenta aceleración GPU.
- Opciones de despliegue: ONNX Runtime (directo o con el script `synth.py` del repositorio); no se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni contenedores preconstruidos.
- Latencia y throughput: no disponibles. La model card no publica tiempos por segundo de audio generado.
- Nota importante: el autor advierte de que el frontend de pronunciación, el entorno Python y la memoria en runtime requieren espacio adicional más allá de los 2 MB del grafo.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yamini-rojak-2mb-v0.1 | 1.998.267 bytes (ONNX) | en, ms, zh (code-switching) | ONNX | Apache 2.0 | Hugging Face, público |
| kuih-tts-9m-yamini-1.0 | 9.270.946 bytes (ONNX) | en, ms, zh (mismo autor) | ONNX | no disponible en esta ficha | Referenciado en la model card |
| Otros TTS multilingües tipo XTTS, Bark, MMS-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es la versión 9m del mismo autor, de la que este modelo ocupa el 21,6 % del tamaño. No se dispone de datos de benchmarks ni de parámetros de otros modelos TTS para una comparación cuantitativa.

## Limitaciones y advertencias

- La validación solo comprueba duración y generación de audio no silencioso en 60 entradas; no hay medición de precisión de pronunciación ni naturalidad. Se recomienda escuchar los ejemplos emparejados disponibles en el repositorio antes de desplegar.
- Riesgo de alucinación o mala pronunciación no cuantificado: al usar pesos de baja precisión calibrados en el decodificador y un predictor compacto, la fidelidad tonal y de calidad puede degradarse frente al modelo 9m, aunque no se publican métricas específicas.
- El tamaño de 2 MB no incluye el frontend de pronunciación (spaCy `en_core_web_sm`, dependencias Python) ni la memoria en tiempo de ejecución.
- Soporte de idiomas limitado a en, ms y zh (y sus mezclas tipo Singlish); no se documenta soporte para otras lenguas o acentos.
- Licencia Apache 2.0 para pesos y código, pero algunas fuentes upstream pueden tener licencias distintas (CC BY-SA 4.0 Wiktionary, CC BY 4.0 fuentes cantonés); es necesario revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- Es una versión v0.1 con 0 descargas y 0 likes en el momento de la consulta, sin señales de madurez ni soporte de la comunidad.
- No se documentan mecanismos de control emocional, clonación de voz ni seguridad frente a usos maliciosos de síntesis.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de voz Yamini 2M: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/resolve/main/samples/Yamini_2M.wav
- Comparativa A/B 9m vs 2m: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/resolve/main/samples/Yamini_AB.wav
- Resumen de validación y checksum: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/blob/main/validation.json
