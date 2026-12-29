# Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yashini v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que genera audio mono a 24 kHz para Singlish, Manglish, malayo, mandarín y situaciones de code-switching entre esos idiomas. El modelo se distribuye en formato ONNX con un tamaño de pesos de 1.998.267 bytes (aproximadamente 2 MB), lo que supone una reducción del 78,4% respecto a la versión original Yashini v1 de 9 MB.

El modelo está orientado a entornos con restricciones de memoria y a la síntesis de habla en contextos multilingües del sudeste asiático, donde las frases mezclan inglés, malayo, mandarín y tamil con frecuencia. El tamil se romaniza y se procesa mediante reglas de pronunciación del malayo, y su soporte se considera experimental: el predictor compacto recibió 60 prompts adicionales de tamil y ese idioma queda fuera de la comprobación de tiempos de 60 prompts.

La relevancia del modelo radica en su tamaño reducido (pesos de ~2 MB, sin contar diccionarios de pronunciación, dependencias Python y memoria en tiempo de ejecución) combinado con una licencia Apache-2.0 que permite uso comercial y no comercial. Es un modelo muy reciente (creado el 2026-12-22) y sin descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor compacto con bloques de decoder y pesos de baja precisión calibrados (detalles de arquitectura no disponibles) |
| Parametros totales | No disponible (pesos ONNX de 1.998.267 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de baja precisión calibrados en los bloques de decoder; no se detallan los esquemas concretos |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh), tamil (ta, experimental y romanizado); etiquetas adicionales: singlish, manglish, code-switching |
| Licencia | Apache-2.0 (con posibles excepciones por licencias upstream, como CC BY-SA 4.0 o CC BY 4.0, detalladas en LICENSE y NOTICE del repositorio GitHub) |
| Formato de pesos | ONNX (`kuih-tts-2m-yashini-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo es un sistema text-to-speech que combina un frontend en Python para el procesamiento del texto con un predictor compacto en ONNX. El predictor aprendió timing, pitch y energía a partir de 800 prompts, y conserva los bloques de decoder con pesos de baja precisión calibrados. No se especifica en la información disponible si la arquitectura subyacente es un transformer, un modelo acústico híbrido u otra variante.

En la validación, las 60 entradas de prueba produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 3,50% respecto al modelo original. El autor advierte explícitamente que esta comprobación de tiempos no mide pronunciación ni naturalidad. El frontend aplica ecualización (opciones match, bright y off) después de la síntesis, y permite ajustar pitch (en semitonos), rango de variación de pitch y velocidad. No se dispone de datos sobre composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Síntesis de voz mono a 24 kHz en inglés, malayo, mandarín y tamil (este último experimental).
- Soporte de Singlish y Manglish, incluyendo frases con code-switching entre inglés, malayo y mandarín.
- Romanización del tamil y enrutado de su pronunciación mediante reglas del malayo.
- Control de prosodia mediante parámetros de pitch (semitonos), rango de pitch y velocidad.
- Ecualización configurable (match, bright, off) aplicada tras la síntesis.
- Ejecución local mediante ONNX y un frontend en Python con dependencias de spaCy (`en_core_web_sm`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada u otras modalidades.

## Casos de uso

- Asistentes de voz para el sudeste asiático: el modelo puede sintetizar respuestas en frases mixtas de inglés, malayo y mandarín, que es el patrón habitual de Singlish y Manglish en atención al cliente y aplicaciones de consumo.
- Sistemas de megafonía y avisos en transporte público: frases como "Kalau hujan nanti, saya ambil awak dekat stesen" o anuncios en mandarín con mezcla de inglés pueden generarse localmente con un peso de ~2 MB, adecuado para dispositivos embebidos.
- Integración en dispositivos IoT y edge con memoria limitada: al ocupar 1.998.267 bytes de pesos ONNX, cabe en microcontroladores o SoCs con poca RAM, siempre que se añada el coste de los diccionarios de pronunciación y el runtime Python.
- Prototipado rápido de interfaces conversacionales multilingües: el ajuste de pitch, rango y velocidad permite adaptar una misma voz a distintos contextos (notificaciones, lectura de textos, prompts de voz) sin reentrenar.
- Generación de contenido de audio para aplicaciones educativas de idiomas: el modelo puede producir muestras en malayo, mandarín y tamil romanizado para ejercicios de escucha y pronunciación.
- Evaluación comparativa de voces compactas: el repositorio incluye muestras emparejadas (Yashini_AB.wav) con ecualización y normalización de nivel, útiles para comparar la voz compacta con la original de 9 MB en pipelines de investigación.
- Pruebas de code-switching en investigación de TTS: la model card proporciona frases de ejemplo con mezcla de tres idiomas que sirven como banco de pruebas cualitativo para estudiar naturalidad y pronunciación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de validación reportada es la diferencia media absoluta de duración del 3,50% frente al modelo original en 60 prompts, que el autor indica que no mide pronunciación ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos ONNX ocupan 1.998.267 bytes, pero el consumo total depende de los diccionarios de pronunciación, las dependencias Python y la memoria del runtime, que no se cuantifican.
- GPU recomendadas: no disponible. Por el tamaño del modelo, la inferencia en CPU es viable en principio, pero no se publican requisitos ni tiempos.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño de pesos sugiere que cabría en cualquier GPU de consumo, sin datos de latencia que lo confirmen.
- Opciones de despliegue: runtime ONNX con frontend Python (`requirements.txt` y `spacy download en_core_web_sm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta la diferencia de duración del 3,50% en la comprobación de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yashini v0.1 | Pesos ONNX de 1.998.267 bytes | No disponible | Diferencia de duración del 3,50% en 60 prompts | Apache-2.0 (con excepciones upstream) | Hugging Face, público |
| Yashini v1 (original, 9 MB) | Pesos de ~9 MB | No disponible | Referencia de comparación del modelo compacto | Apache-2.0 según el autor | Hugging Face (Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1) |
| Otros modelos TTS multilingües del sudeste asiático | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La única comparación documentada es frente a Yashini v1 de 9 MB, con una reducción de tamaño del 78,4% y una diferencia media absoluta de duración del 3,50%. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El tamil es experimental: se romaniza y se pronuncia con reglas del malayo, y queda fuera de la comprobación de tiempos de 60 prompts.
- La validación de tiempos no mide pronunciación ni naturalidad; no hay evaluación publicada de calidad perceptual.
- El tamaño de 1.998.267 bytes excluye diccionarios de pronunciación, dependencias Python y memoria en tiempo de ejecución, por lo que el despliegue real requiere más recursos que los 2 MB de pesos.
- Licencia Apache-2.0 con posibles excepciones por licencias upstream (CC BY-SA 4.0 de Wiktionary o léxicos de hokkien, CC BY 4.0 de fuentes de cantonés), cuyos términos completos están en LICENSE y NOTICE del repositorio GitHub.
- El modelo se entrega AS IS, sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- No hay datos sobre sesgos, riesgo de alucinación (no aplica de forma directa a TTS, pero no se evalúa la fidelidad de pronunciación) ni comportamiento fuera de los idiomas declarados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.
- No se especifican requisitos de hardware ni métricas de latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1
- Modelo original Yashini v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra compacta: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1/resolve/main/samples/Yashini_2M.wav
- Comparación emparejada: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1/resolve/main/samples/Yashini_AB.wav
- Resultados de validación: validation.json en el repositorio del modelo
