# Suarify/kuih-tts-yogesh-rojak-2mb-v0.1

## Resumen

kuih-tts-yogesh-rojak-2mb-v0.1 es un modelo de síntesis de voz (text-to-speech) compacto desarrollado por Suarify, publicado en Hugging Face el 22 de diciembre de 2026. Genera una voz concreta, denominada Yogesh, orientada a frases en Singlish, bahasa Malaysia, mandarín y mezclas de estos idiomas en una misma oración (code-switching), un escenario habitual en Malasia y Singapur.

El modelo se distribuye como un grafo ONNX de pesos de baja precisión calibrada. El archivo principal ocupa 1 998 395 bytes (aproximadamente 1,9 MB), lo que supone un 78,4 % menos que el modelo 9m equivalente (9 271 074 bytes, kuih-tts-9m-yogesh-1.0). La salida es audio mono a 24 kHz y el autor indica que la inferencia puede ejecutarse en CPU.

Su relevancia actual es práctica: ofrece una voz multilingüe con code-switching con requisitos mínimos de almacenamiento y sin necesidad de GPU, aunque no hay datos publicados de precisión de pronunciación ni de naturalidad, y el autor recomienda escuchar los ejemplos emparejados antes de desplegar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | predictor de duración, tono y energía más decodificador por bloques; grafo ONNX (arquitectura interna detallada no disponible) |
| Parametros totales | no disponible (la nomenclatura 2m indica un modelo de aproximadamente 2 millones de parámetros, según el nombre del repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (texto de entrada por frase; longitud máxima no disponible) |
| Tipos de cuantizacion | pesos de baja precisión calibrada en el decodificador (esquema exacto no disponible); ONNX |
| Idiomas soportados | inglés (Singlish), bahasa Malaysia (ms), mandarín (zh) y frases mezcladas con code-switching |
| Licencia | Apache-2.0 (con posibles restricciones upstream: CC BY-SA 4.0 para Wikcionario o léxicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-2m-yogesh-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS en dos etapas: un predictor compacto que estima duración, tono y energía para el grafo de 2m, y un decodificador que conserva sus bloques con pesos de baja precisión calibrada. La entrada directa al ONNX son `input_ids` de tipo int64 con forma `[1,T]`, junto con escalares float32 de `speed`, `pitch` y `range`. El frontend de pronunciación es compartido y se ejecuta en Python; el script `synth.py` requiere spaCy con el paquete `en_core_web_sm`. La salida es audio mono a 24 kHz. Los detalles de las capas del transformer o del vocoder no están documentados en la model card.

No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus ni si se aplicó RLHF, DPO o algún otro método de alineación. La validación descrita por el autor cubre 60 entradas reservadas: todas produjeron formas de onda finitas y no silenciosas, con una diferencia media absoluta de duración del 2,47 % frente a las duraciones redondeadas a nivel de token del modelo de 9m. El propio autor advierte de que estas comprobaciones no miden la precisión de pronunciación ni la naturalidad.

## Capacidades

- Síntesis de voz en Singlish, bahasa Malaysia y mandarín, incluyendo frases con cambios de idioma dentro de la misma oración (por ejemplo, «我帮你check一下，kalau boleh, I call you back later lah.»).
- Generación de audio mono a 24 kHz en formato WAV a través del script `synth.py`.
- Control de prosodia mediante parámetros `pitch` (semitonos, por defecto 0), `range` (rango tonal, por defecto 1) y `speed` (velocidad, por defecto 1).
- Perfiles de ecualización seleccionables en el script Python: `match`, `bright` u `off`.
- Ejecución en CPU, sin necesidad de GPU, con dependencias reducidas (ONNX Runtime y spaCy).
- Entrada directa mediante ONNX con `input_ids` int64 `[1,T]` y parámetros float32 escalares, útil para integraciones en C++, C# o JavaScript sin el frontend Python.
- No se documentan capacidades de clonación de voz, control emocional, tool calling ni razonamiento multi-paso.

## Casos de uso

- Sistemas de megafonía o avisos en comercios de Malasia y Singapur: el modelo pronuncia avisos en malayo, mandarín o inglés y mezclas de los tres, lo que evita mantener tres voces distintas para un mismo locutor.
- Atención al cliente en kiosco o IVR con frases cortas: la inferencia en CPU y el tamaño de 1,9 MB permiten desplegarlo en terminales con recursos muy limitados, sin GPU dedicada.
- Aplicaciones móviles o de escritorio con almacenamiento restringido: el grafo ONNX de 1 998 395 bytes cabe en el presupuesto de una aplicación móvil y puede empaquetarse junto al binario.
- Lectura de notificaciones y mensajes con code-switching: el modelo está entrenado con frases mixtas como «Already close meh? Can wait lah.», lo que resulta adecuado para leer mensajes reales de usuarios de la región.
- Prototipado de interfaces de voz para investigación en code-switching: el control explícito de tono, rango y velocidad permite generar variantes controladas para experimentos de percepción o ASR.
- Generación de audio para contenido educativo de idiomas: sirve para producir ejemplos de pronunciación de malayo y mandarín con una única voz coherente y con acentos locales.
- Integración en pipelines de accesibilidad: lectura en voz alta de texto en pantalla con latencia baja en CPU, útil en entornos sin acelerador gráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de validación proporcionado es la comparación con el modelo de 9m: sobre 60 entradas reservadas, todas generaron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,47 % respecto a las duraciones redondeadas por token del modelo de 9m. El autor indica explícitamente que estas comprobaciones no miden precisión de pronunciación ni naturalidad.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y su grafo ONNX ocupa 1 998 395 bytes. La memoria de ejecución real depende del entorno Python, spaCy y ONNX Runtime, y no está cuantificada en la documentación.
- GPU recomendadas: no se especifica ninguna; el autor documenta la ejecución en CPU como vía principal.
- Cabe en GPU de consumo: sí, por tamaño, aunque no es necesario ni está recomendado en la documentación.
- Opciones de despliegue: ONNX Runtime con el script `synth.py` incluido en el repositorio; la entrada directa al ONNX permite usar cualquier runtime compatible (onnxruntime en C++, C#, JavaScript, etc.). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / entrada | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| kuih-tts-yogesh-rojak-2mb-v0.1 | 1 998 395 bytes (ONNX, aproximadamente 2M) | Texto por frase; longitud máxima no disponible | en (Singlish), ms, zh | Apache-2.0 | Publicado en Hugging Face |
| kuih-tts-9m-yogesh-1.0 | 9 271 074 bytes | No disponible | en (Singlish), ms, zh | Apache-2.0 (según repositorio suarify/kuih-tts) | Modelo de referencia del autor, mencionado en la model card |
| Otros modelos TTS multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada por el autor es frente al modelo de 9m de la misma familia: el 2m reduce el tamaño un 78,4 % y mantiene una divergencia de duración del 2,47 % en las 60 entradas de validación.

## Limitaciones y advertencias

- No hay evaluación publicada de precisión de pronunciación ni de naturalidad; la validación se limita a comprobar que las salidas son finitas y no silenciosas y a comparar duraciones.
- No se describen sesgos, composición del corpus de entrenamiento ni métodos de alineación, por lo que no se puede evaluar el comportamiento del modelo ante contenido sensible.
- El modelo está diseñado para una única voz (Yogesh); no ofrece variedad de hablantes ni clonación.
- Los idiomas cubiertos se limitan a en (Singlish), ms y zh; no hay soporte documentado para castellano ni para otras lenguas.
- El frontend de pronunciación, el entorno Python y la memoria de ejecución añaden espacio y dependencias más allá de los 1,9 MB del peso ONNX; la model card advierte explícitamente de ello.
- La licencia Apache-2.0 del modelo convive con posibles restricciones upstream declaradas en `LICENSE` y `NOTICE` del repositorio GitHub suarify/kuih-tts (por ejemplo, CC BY-SA 4.0 para fuentes de Wikcionario o léxicos hokkien, y CC BY 4.0 para fuentes cantonés); conviene revisarlas antes de un uso comercial.
- El uso directo del ONNX exige replicar por cuenta propia el frontend compartido de pronunciación, lo que puede provocar diferencias respecto a las salidas del script Python.
- El autor recomienda escuchar los ejemplos emparejados (`samples/Yogesh_2M.wav` y `samples/Yogesh_AB.wav`) antes de desplegar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1
- Pesos ONNX: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/blob/main/kuih-tts-2m-yogesh-0.1.onnx
- Muestra de voz (Yogesh 2M): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/resolve/main/samples/Yogesh_2M.wav
- Comparativa 9m frente a 2m: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/resolve/main/samples/Yogesh_AB.wav
- Resumen de validación y checksum: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/blob/main/validation.json
- Repositorio GitHub suarify/kuih-tts: https://github.com/suarify/kuih-tts
