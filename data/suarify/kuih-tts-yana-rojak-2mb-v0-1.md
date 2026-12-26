# Suarify/kuih-tts-yana-rojak-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yana v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, orientado a la generación de audio monolingüe a 24 kHz en singlish, manglish, malayo, mandarín y situaciones de cambio de código (code-switching) entre estos idiomas. El modelo se distribuye en formato ONNX con un peso de 1.998.239 bytes (aproximadamente 2 MB), lo que lo convierte en una versión compacta de Yana v1 (9 MB), con una reducción del 78,4% en tamaño respecto al original.

La propuesta de valor principal es el despliegue en entornos con recursos muy limitados: el archivo ONNX excluye diccionarios de pronunciación, dependencias de Python y memoria en tiempo de ejecución, de modo que el modelo puede integrarse en aplicaciones locales o embebidas. La validación publicada indica que el predictor compacto aprendió tiempos, tono y energía a partir de 740 prompts, y que los 60 inputs de validación produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,03% frente al modelo original.

Es relevante ahora porque demuestra que es posible comprimir un sistema TTS multilingüe con code-switching a un tamaño de 2 MB manteniendo la coherencia temporal, bajo una licencia Apache-2.0 que permite uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo se distribuye como grafo ONNX; la model card menciona "decoder blocks" con pesos de baja precisión calibrados, pero no especifica el tipo de red) |
| Parametros totales | No disponible (el archivo ONNX ocupa 1.998.239 bytes; no se indica el recuento de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (es un modelo TTS, no un modelo de lenguaje; no se aplica ventana de contexto textual) |
| Tipos de cuantizacion | Pesos de baja precisión calibrados en los bloques del decodificador (la model card no especifica el número de bits ni el esquema exacto) |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); variantes singlish y manglish con code-switching |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 para Wiktionary y léxicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (archivo `kuih-tts-2m-yana-0.1.onnx`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Libreria | onnx |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa. Se indica que el modelo se distribuye como un grafo ONNX y que "el predictor compacto aprendió tiempos, tono y energía a partir de 740 prompts", mientras que "el modelo retiene los bloques del decodificador con pesos de baja precisión calibrados". Esto sugiere una arquitectura de dos etapas: un predictor de prosodia (timing, pitch, energy) entrenado sobre 740 prompts y un decodificador acústico comprimido mediante cuantización de baja precisión calibrada. No se especifica si el predictor o el decodificador emplean transformers, convoluciones, SSM u otra familia.

En cuanto a los datos de entrenamiento, solo se menciona el conjunto de 740 prompts utilizados para el predictor compacto; no se indica el número total de tokens, la composición del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias. La validación publicada se limita a 60 inputs que produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,03% respecto al modelo original; la propia model card advierte que esta comprobación de tiempos no mide pronunciación ni naturalidad. El frontend en Python procesa el texto antes de la inferencia y aplica ecualización (opciones `match`, `bright`, `off`) después de la síntesis.

## Capacidades

- Síntesis de voz a 24 kHz en formato mono.
- Soporte de singlish y manglish, incluyendo mezcla de inglés, malayo y mandarín en una misma frase.
- Code-switching intra-frase: los ejemplos de la model card incluyen frases como "我帮你check一下，kalau boleh, I call you back later lah." y "Kalau hujan nanti, saya ambil awak dekat stesen."
- Control de tono en semitonos (`--pitch`), variación de tono (`--range`) y velocidad (`--speed`).
- Ecualización posterior a la síntesis (`--eq match|bright|off`).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se menciona soporte de visión, audio de entrada ni modo de razonamiento (thinking mode).
- No se menciona clonación de voz ni control de hablante explícito; la model card presenta una única voz denominada Yana.

## Casos de uso

- Atención al cliente en Singapur y Malasia: el modelo puede sintetizar respuestas que mezclan inglés, malayo y mandarín en una misma frase, lo que resulta adecuado para usuarios que emplean singlish o manglish de forma natural en conversaciones multi-turno.
- Anuncios y avisos en transporte público: frases como "Kalau hujan nanti, saya ambil awak dekat stesen." o "明天早上十点，我们在楼下见，可以吗？" pueden generarse localmente en dispositivos embebidos con poca memoria, gracias al tamaño de 2 MB del archivo ONNX.
- Integración en aplicaciones móviles o de escritorio sin conexión: al no requerir token de Hugging Face ni acceso privado, el modelo puede empaquetarse dentro de una app y ejecutarse en local sin llamadas a la nube.
- Sistemas de megafonía o kioscos interactivos: la salida a 24 kHz mono y los controles de pitch, range, speed y EQ permiten ajustar la locución a distintos entornos acústicos mediante la opción `match`, `bright` u `off`.
- Prototipado de asistentes de voz multilingües: el frontend en Python procesa el texto y aplica EQ tras la síntesis, lo que facilita iterar sobre prosodia y velocidad antes de pasar a producción.
- Generación de audiolibros o contenido educativo en malayo y mandarín: la ventana de contexto no aplica, pero la capacidad de code-switching permite narrar materiales bilingües sin cambiar de modelo entre frases.
- Evaluación de compresión de modelos TTS: el par de muestras `Yana_AB.wav` (A = original, B = compacto, con EQ y normalización de nivel emparejados) sirve como referencia para medir el impacto de la cuantización en la calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de validación reportada es la diferencia media absoluta de duración del 2,03% frente al modelo original Yana v1, medida sobre 60 inputs de validación que produjeron audio finito y no silencioso. La model card advierte explícitamente que esta comprobación de tiempos no mide pronunciación ni naturalidad. No hay datos de MMLU, HumanEval, GSM8K ni de métricas TTS estándar como MOS o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El archivo ONNX ocupa 1.998.239 bytes (aproximadamente 2 MB), por lo que la huella de pesos es mínima; la memoria total dependerá del runtime ONNX y de las dependencias de Python, que la model card excluye explícitamente del cálculo de tamaño.
- GPU recomendadas: no disponibles. Por el tamaño del modelo, no se requiere GPU dedicada; la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, con margen amplio, dado que los pesos ocupan unos 2 MB. No se especifican modelos concretos (RTX 4090, etc.) porque la model card no los menciona.
- Opciones de despliegue: runtime ONNX (la librería declarada es `onnx`), con frontend en Python (`synth.py`) y dependencias instalables mediante `requirements.txt`; requiere además `python -m spacy download en_core_web_sm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de inferencia ni factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yana v0.1 | 1.998.239 bytes (ONNX) | en, ms, zh; singlish, manglish | ONNX | Apache-2.0 (con excepciones upstream) | Version compacta; 78,4% menor que Yana v1 |
| Kuih TTS Yana v1 (9 MB) | ~9 MB (referencia de la model card) | en, ms, zh; singlish, manglish | No disponible | No disponible | Modelo original del que deriva la version 2MB |
| Otros modelos TTS multilingües | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparativas en la informacion disponible |

La unica comparativa documentada es frente a Yana v1 (9 MB), del mismo autor, con una reduccion de tamano del 78,4% y una diferencia media absoluta de duracion del 2,03% en la validacion. No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion publicada (60 inputs, audio finito y no silencioso, diferencia de duracion del 2,03%) no mide pronunciacion ni naturalidad; la propia model card lo advierte.
- El predictor compacto se entreno con 740 prompts; no se especifica la composicion del dataset ni la cobertura de acentos o variantes dialectales.
- El tamano de 1.998.239 bytes excluye diccionarios de pronunciacion, dependencias de Python y memoria en tiempo de ejecucion, por lo que el consumo real en produccion sera mayor.
- La licencia es Apache-2.0, pero con excepciones por licencias upstream declaradas en el frontmatter y en la seccion "Licences and sources": CC BY-SA 4.0 (Wiktionary, lexicos hokkien) y CC BY 4.0 (fuentes cantonés). Es necesario revisar `LICENSE` y `NOTICE` en el repositorio GitHub `suarify/kuih-tts` antes de uso comercial.
- No se menciona soporte de clonacion de voz, control de hablante ni emociones; la unica voz disponible es Yana.
- No se publican datos de sesgos, riesgo de alucinacion (no aplica en el mismo sentido que en un LLM, pero si la posibilidad de pronunciacion incorrecta) ni latencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion independiente de la comunidad.
- No se especifica el esquema exacto de cuantizacion de baja precision; solo se indica que los pesos del decodificador estan calibrados en baja precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1
- Modelo original Yana v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio Yana 2M: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/resolve/main/samples/Yana_2M.wav
- Comparativa emparejada Yana AB: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/resolve/main/samples/Yana_AB.wav
- Resultados de validacion: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/validation.json
