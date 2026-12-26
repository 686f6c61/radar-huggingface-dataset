# Suarify/kuih-tts-yazir-rojak-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yazir v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Genera audio mono a 24 kHz a partir de texto en inglés, malayo y mandarín, con soporte explícito para code-switching entre esos idiomas y variantes locales como Singlish y Manglish. Responde al problema de desplegar TTS multilingüe y con mezcla de idiomas en entornos con recursos muy limitados: el archivo de pesos ONNX ocupa exactamente 1.998.413 bytes, un 78,4 % menos que la versión original Yazir v1 de 9 MB.

El modelo se presenta como una versión compacta de Yazir v1 en la que se conservan los bloques de decoder con pesos de baja precisión calibrados, junto con un predictor compacto entrenado con 740 prompts para aprender timing, tono y energía. El frontend en Python realiza el preprocesado del texto antes de la inferencia y aplica ecualización después de la síntesis. Es relevante ahora porque demuestra que es posible mantener la temporada temporal de una voz TTS (diferencia media absoluta de duración del 2,41 % frente al original) con un peso inferior a 2 MB, lo que abre el despliegue en dispositivos embebidos, navegador o entornos de CI sin acceso a GPU dedicada.

El repositorio está publicado en Hugging Face con licencia Apache-2.0 y no requiere token ni autenticación para descargar o ejecutar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS en formato ONNX con bloques de decoder y predictor compacto de timing, tono y energía) |
| Parametros totales | No disponible (el peso ONNX ocupa 1.998.413 bytes) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de baja precisión calibrados (low-bit); no se especifica el esquema exacto |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); variantes Singlish y Manglish; code-switching entre ellos |
| Licencia | Apache-2.0 (con excepciones de licencias upstream declaradas: CC BY-SA 4.0 para léxicos Wiktionary/Hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (kuih-tts-2m-yazir-0.1.onnx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que el modelo conserva los bloques de decoder con pesos de baja precisión calibrados y que incorpora un predictor compacto entrenado con 740 prompts para modelar timing, pitch y energía. El pipeline es de text-to-speech: un frontend en Python procesa el texto (incluida la separación de idiomas en casos de code-switching) y un runtime ONNX ejecuta la inferencia; tras la síntesis se aplica una etapa de ecualización configurable (modos match, bright y off).

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La validación publicada se limita a comprobar que las 60 entradas de validación produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,41 % respecto al original Yazir v1. La propia model card advierte de que esta comprobación de timing no mide pronunciación ni naturalidad.

## Capacidades

- Síntesis de voz mono a 24 kHz a partir de texto.
- Soporte multilingüe para inglés, malayo y mandarín.
- Code-switching dentro de una misma frase entre inglés, malayo y mandarín, con variantes Singlish y Manglish.
- Control de prosodia en tiempo de síntesis: pitch en semitonos (`--pitch`), variación de pitch (`--range`), velocidad (`--speed`) y ecualización (`--eq` con opciones match, bright y off).
- Ejecución local mediante ONNX Runtime con un frontend en Python y dependencias declaradas en `requirements.txt` (incluye spaCy con `en_core_web_sm`).
- Pesos compactos que permiten despliegue en entornos con memoria muy restringida.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Avisos y locuciones en dispositivos embebidos: el peso ONNX de menos de 2 MB permite integrar la voz en firmware o sistemas con memoria limitada para mensajes cortos en malayo, inglés o mandarín sin depender de servicios en la nube.
- Atención al cliente en Singapur y Malasia: el soporte de code-switching (Singlish y Manglish) permite leer respuestas que mezclan inglés, malayo y mandarín tal como se escriben habitualmente en esos mercados, evitando reescrituras del texto.
- Anuncios de transporte público: frases como "Kalau hujan nanti, saya ambil awak dekat stesen" o "明天早上十点，我们在楼下见，可以吗？" corresponden a los ejemplos de validación del propio modelo, lo que lo hace apto para mensajes de megafonía estacionales o de andén.
- Generación de audio para aplicaciones web en el navegador: al ser un modelo ONNX pequeño, puede cargarse en un cliente web o en una función serverless para leer notificaciones sin enviar texto a terceros.
- Pruebas automatizadas y CI: el repositorio incluye un script `synth.py` con parámetros de pitch, range, speed y EQ, lo que facilita generar clips de referencia en pipelines de integración para comprobar que un cambio en el frontend no rompe la síntesis.
- Prototipado de asistentes de voz multilingües: permite validar flujos de conversación con mezcla de idiomas antes de invertir en un modelo TTS de mayor tamaño, gracias a la diferencia de duración del 2,41 % frente a la versión de 9 MB.
- Accesibilidad y lectura de contenido en aplicaciones locales: lectura de notificaciones o fragmentos de texto en inglés, malayo y mandarín con control de velocidad y tono, útil en entornos de escritorio o móvil con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento publicada es la validación temporal interna: 60 entradas de validación, todas con audio finito y no silencioso, y una diferencia media absoluta de duración del 2,41 % respecto al modelo original Yazir v1. La model card advierte explícitamente de que esta métrica no mide pronunciación ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El peso ONNX ocupa 1.998.413 bytes (≈2 MB), a lo que hay que sumar la memoria del runtime ONNX y de las dependencias Python, que la model card no cuantifica.
- GPU recomendadas: no disponibles. Al ser un modelo ONNX de menos de 2 MB, es ejecutable en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio; no se especifican modelos concretos porque el tamaño no lo exige.
- Opciones de despliegue: ONNX Runtime con el script `synth.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yazir v0.1 | Peso ONNX de 1.998.413 bytes | No disponible | en, ms, zh (Singlish, Manglish, code-switching) | Apache-2.0 (con excepciones upstream) | Hugging Face, acceso público sin token |
| Kuih TTS Yazir v1 (9 MB) | ≈9 MB (original) | No disponible | en, ms, zh | Apache-2.0 | Hugging Face: Suarify/kuih-tts-yazir-rojak-9mb-v0.1 |
| Otras alternativas TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con la propia versión original Yazir v1 de 9 MB, de la que esta versión es un 78,4 % más pequeña y respecto a la cual mantiene una diferencia media absoluta de duración del 2,41 %.

## Limitaciones y advertencias

- La validación publicada comprueba únicamente que el audio es finito, no silencioso y de duración similar al original; no mide pronunciación ni naturalidad, por lo que la calidad perceptual no está acreditada con métricas objetivas (MOS, WER, etc.).
- El tamaño de 2 MB excluye diccionarios de pronunciación, dependencias Python y memoria del runtime, de modo que el consumo real de memoria en producción será mayor que el peso del archivo.
- Licencia Apache-2.0 con excepciones upstream declaradas: partes de los léxicos empleados proceden de fuentes CC BY-SA 4.0 (Wiktionary, léxicos Hokkien) y CC BY 4.0 (fuentes cantonés), cuyos términos y créditos deben revisarse en `LICENSE` y `NOTICE` del repositorio de GitHub antes de un uso comercial.
- No hay información sobre sesgos, comportamiento en idiomas no soportados ni riesgo de alucinación en síntesis (el modelo no genera texto, solo audio), pero tampoco hay evaluación de errores de pronunciación en nombres propios o términos fuera del dominio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- No se especifican requisitos de versión de ONNX Runtime, Python ni plataformas soportadas; la reproducibilidad depende de `requirements.txt` y de descargar el modelo `en_core_web_sm` de spaCy.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1
- Peso ONNX: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/blob/main/kuih-tts-2m-yazir-0.1.onnx
- Muestra Yazir 2M: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/resolve/main/samples/Yazir_2M.wav
- Comparativa Yazir AB: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/resolve/main/samples/Yazir_AB.wav
- Resultados de validación: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/blob/main/validation.json
- Versión original Yazir v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
