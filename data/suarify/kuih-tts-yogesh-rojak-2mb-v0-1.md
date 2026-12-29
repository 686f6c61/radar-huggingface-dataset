# Suarify/kuih-tts-yogesh-rojak-2mb-v0.1

## Resumen

kuih-tts-yogesh-rojak-2mb-v0.1 es un modelo text-to-speech (TTS) en formato ONNX desarrollado por Suarify, pensado para sintetizar voz en singlish, bahasa malasia, mandarín y frases mezcladas (code-switching) con una huella de almacenamiento mínima. El archivo de pesos ocupaba 1.998.395 bytes (cerca de 2 MB), un 78,4 % menos que el modelo de 9 MB de la misma familia (kuih-tts-9m-yogesh-1.0). Genera audio mono a 24 kHz.

Su relevancia actual reside en la compresión extrema: mantiene los bloques del decodificador con pesos de baja precisión calibrados y sustituye el predictor por una versión compacta, de modo que la inferencia puede ejecutarse en CPU sin GPU. Está pensado para entornos con recursos muy limitados donde la latencia y el tamaño del despliegue importan más que la fidelidad prosódica.

El modelo se publica bajo licencia Apache-2.0 y no requiere autenticación en Hugging Face para su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con predictor de duración, tono y energía más decodificador de audio (familia kuih-tts); detalles internos de capas no disponibles |
| Parametros totales | No disponible en número de parámetros; pesos ONNX de 1.998.395 bytes (2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible explícitamente; la model card indica pesos "low-bit" calibrados en el decodificador y un predictor compacto |
| Idiomas soportados | Inglés (en), bahasa malasia (ms), mandarín (zh), con soporte de singlish y mezcla de idiomas en una misma frase |
| Licencia | Apache-2.0 (pesos y código), salvo componentes con licencia upstream declarada (p. ej. CC BY-SA 4.0 de diccionarios Wiktionary o léxicos hokkien, CC BY 4.0 de fuentes cantonés) |
| Formato de pesos | ONNX (fichero kuih-tts-2m-yogesh-0.1.onnx) |
| Frecuencia de salida | 24 kHz, mono |
| Entradas del grafo ONNX | input_ids int64 [1,T] más speed, pitch y range float32 [1] |
| Tamaño del repositorio | 0.0 GB (redondeo de la plataforma; el peso declarado es de 2 MB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia kuih-tts y sigue un esquema de tres etapas: un frontend de pronunciación y tokenización, un predictor que estima duración, tono (pitch) y energía, y un decodificador neuronal que produce la forma de onda a 24 kHz. En esta versión "2MB" el predictor se ha compactado para el grafo de 2 millones de bytes y el decodificador conserva sus bloques con pesos de baja precisión calibrados. La model card no detalla el número de capas, dimensiones ocultas ni el dataset de entrenamiento (tokens, composición, si hubo RLHF/DPO); esa información no está disponible.

La validación publicada se limita a comprobar que las 60 entradas reservadas (held-out) producen formas de onda finitas y no silenciosas, y que la diferencia media absoluta de duración frente al modelo de 9 MB (con duraciones redondeadas a nivel de token) es del 2,47 %. El autor advierte explícitamente de que estas comprobaciones no miden precisión de pronunciación ni naturalidad, y recomienda escuchar los ejemplos emparejados antes de desplegar. La inferencia se ejecuta sobre CPU con un script de Python que aplica un frontend de pronunciación compartido y permite ajustar pitch (en semitonos, por defecto 0), speed y range (por defecto 1), así como ecualización (match, bright u off).

## Capacidades

- Síntesis de voz en inglés, bahasa malasia y mandarín, incluida la alternancia de idiomas dentro de una misma frase (code-switching), por ejemplo frases mixtas en singlish, malayo y chino.
- Control prosódico en tiempo de inferencia: desplazamiento de tono en semitonos, rango de pitch y velocidad de locución.
- Ecualización de la salida con tres modos: match, bright y off.
- Salida de audio determinista en formato WAV mono a 24 kHz en los scripts de ejemplo.
- Inferencia en CPU sin dependencia de GPU gracias al formato ONNX.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; al ser un modelo TTS, no aplica generación de texto.

## Casos de uso

- Atención al cliente en Malasia y Singapur: el modelo puede leer respuestas generadas por un LLM en frases mixtas de inglés, malayo y mandarín, manteniendo la naturalidad del registro local de singlish.
- Señalización vocal en kioscos o terminales de bajo coste: al ejecutarse en CPU con un peso de 2 MB, cabe en dispositivos embebidos o contenedores ligeros para anuncios y avisos de voz.
- Anuncios públicos multilingües en transporte: permite generar avisos en malayo y mandarín desde la misma frase, útil en estaciones con población mixta.
- Prototipado rápido de asistentes de voz en entornos de desarrollo sin GPU: el despliegue es inmediato con Python, ONNX y spaCy, lo que acelera iteraciones de UX.
- Pruebas de regresión de pipelines TTS: la validación con duraciones de token y el tamaño reducido permiten ejecutar pruebas de audio de forma frecuente en CI sobre máquinas sin acelerador.
- Locución de notificaciones y alertas en aplicaciones móviles o web de mercados del sudeste asiático: el ajuste de pitch y velocidad permite adaptar la locución a distintos estilos sin reentrenar.
- Generación de contenido educativo con frases ejemplares mixtas en clase de idiomas: los controles de velocidad y rango son útiles para lectura pausada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo publicado es la diferencia media absoluta de duración del 2,47 % frente al modelo kuih-tts-9m-yogesh-1.0 sobre 60 entradas reservadas, además del tamaño de pesos (1.998.395 bytes frente a 9.271.074 bytes, un 78,4 % menor). La model card no reporta MOS, WER ni métricas de naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. La memoria en tiempo de ejecución del entorno Python, spaCy y el frontend de pronunciación no está cuantificada en la información disponible.
- GPU recomendadas: no disponibles ni necesarias según la documentación; la inferencia documentada es exclusivamente en CPU.
- Cabe en GPU de consumo: no aplica, ya que no requiere GPU.
- Opciones de despliegue: ONNX Runtime con un script de Python (synth.py) junto con spaCy y en_core_web_sm según el flujo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no aplican a un modelo TTS en ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de almacenamiento: el peso ONNX ocupa 2 MB, pero el entorno Python, la dependencia de spaCy y la memoria de ejecución requieren espacio adicional.

## Comparativa con modelos similares

| Modelo | Peso / tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kuih-tts-yogesh-rojak-2mb-v0.1 (este modelo) | 1.998.395 bytes ONNX | en, ms, zh (singlish, code-switching) | Apache-2.0 | Diseñado para CPU |
| kuih-tts-9m-yogesh-1.0 | 9.271.074 bytes | en, ms, zh (misma familia) | Apache-2.0 (según familia) | Versión de mayor precisión, diferencia de duración del 2,47 % frente al 2M |
| Otros modelos TTS multilingües | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La model card advierte de que las comprobaciones publicadas no miden precisión de pronunciación ni naturalidad; se recomienda escuchar los ejemplos antes de desplegar.
- El modelo es una versión comprimida (low-bit) de una familia mayor; cabe esperar pérdida de fidelidad acústica frente al modelo de 9 MB.
- La cobertura se limita a en, ms y zh, con foco en singlish y mezcla de idiomas; no se documenta soporte de otros idiomas.
- La licencia Apache-2.0 se aplica a los pesos y al código de Suarify, pero algunos componentes upstream pueden tener licencias distintas (CC BY-SA 4.0 de Wiktionary o léxicos hokkien, CC BY 4.0 de fuentes cantonés); hay que revisar LICENSE y NOTICE del repositorio suarify/kuih-tts antes de distribuir derivados.
- Distribución "AS IS" sin garantía ni cobertura de responsabilidad; el autor no asume responsabilidad por el uso.
- No se documentan sesgos, tasas de alucinación de audio ni límites exactos de longitud de entrada; no disponibles en la información proporcionada.
- La API del grafo ONNX exige entradas int64 [1,T] y tensores speed, pitch y range float32 [1]; usar directamente el modelo sin el frontend de pronunciación compartido puede producir resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1
- Repositorio GitHub de Suarify: https://github.com/suarify/kuih-tts
- Muestra de voz compacta: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/resolve/main/samples/Yogesh_2M.wav
- Comparativa 9m frente a 2m: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/resolve/main/samples/Yogesh_AB.wav
- Resumen de validación y checksum: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-2mb-v0.1/blob/main/validation.json
