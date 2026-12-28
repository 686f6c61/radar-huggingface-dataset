# Suarify/kecil-tts-yati-v0.5.0

## Resumen

Kecil-TTS Yati v0.5.0 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz femenina, desarrollado por Suarify y publicado en Hugging Face. Se presenta como un modelo diminuto de 7,9 millones de parámetros y 8,47 MB en un único archivo ONNX cuantizado a int8, pensado para ejecutarse íntegramente en el dispositivo, ya sea en una pestaña del navegador mediante transformers.js (con WebGPU o WASM) o en un hilo de CPU en Python. No requiere servidor ni API.

Deriva del modelo base `sahilmahendrakar/Paradee-8M-v1.3`, y la versión 0.5.0 mantiene el lado de texto, la receta de exportación y la arquitectura del decodificador respecto a la 0.4.1, con cambios únicamente en el decodificador. Su relevancia estriba en su tamaño extremo y su funcionamiento offline: permite integrar TTS en aplicaciones o páginas web sin infraestructura de servidor, con salida a 24 kHz mono.

La licencia es CC BY 4.0 (con componente léxico derivado de Wiktionary bajo CC BY-SA 4.0), lo que facilita el uso comercial con atribución. El propio autor advierte de que la mejora frente a la versión anterior es pequeña (+0,12 UTMOS) y no claramente perceptible en pruebas ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de 7,9 M de parámetros derivado de Paradee-8M-v1.3; decodificador actualizado en v0.5) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en `input_ids` int64 `[1,T]`) |
| Tipos de cuantizacion | pesos int8 (archivo ONNX cuantizado); 0 operaciones float64 |
| Idiomas soportados | ms (bahasa melayu de Malasia), con palabras comunes en inglés usadas en el habla malasia |
| Licencia | CC BY 4.0 (léxico derivado de Wiktionary: CC BY-SA 4.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,47 MB); compatible con transformers.js |

Datos adicionales de la model card: salida a 24 kHz mono, entradas `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`), y disponibilidad también mediante un wheel de Python (`kecil_tts-0.5.0-py3-none-any.whl`) con dependencias `onnxruntime`, `numpy`, `huggingface_hub` y `soundfile`.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de indicar que el modelo deriva de `sahilmahendrakar/Paradee-8M-v1.3`, tiene 7,9 M de parámetros y un decodificador que se actualizó en la versión 0.5.0 sin modificar el lado de texto ni la receta de exportación. El modelo se distribuye como un archivo ONNX único con pesos int8, sin operaciones float64 y con parcheo para WebGPU, lo que permite su ejecución en navegador o en un hilo de CPU.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto en bahasa melayu de Malasia, con acento y palabras comunes en inglés propias del habla malasia.
- Voz femenina única (una sola voz en el modelo).
- Salida de audio a 24 kHz mono.
- Control de velocidad mediante la entrada `speed`.
- Ejecución offline en navegador con transformers.js (WebGPU o WASM) y en Python sobre CPU con onnxruntime.
- Funcionamiento sin servidor ni API: todo el procesamiento ocurre en el dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes web embebidos: integrar el modelo mediante transformers.js en una página para leer en voz alta respuestas o avisos en bahasa melayu sin enviar datos a un servidor, aprovechando su tamaño de 8,47 MB y su ejecución en WebGPU/WASM.
- Aplicaciones móviles o de escritorio offline: generar indicaciones de voz para usuarios malayoparlantes en entornos sin conexión, ya que el modelo cabe en un único archivo y se ejecuta en un hilo de CPU.
- Atención al cliente mediante locuciones predefinidas: sintetizar mensajes de saludo, confirmación o aviso en bahasa melayu para call centers o chatbots, con control de velocidad para ajustar la locución.
- Contenido educativo y accesibilidad: convertir texto en audio para lectores de pantalla, materiales didácticos o guiones en Malasia, con la advertencia de revisar nombres y números a oído.
- Pruebas y prototipado de interfaces de voz: generar muestras rápidas de voz femenina en bahasa melayu en notebooks o scripts Python con `kecil_tts` para evaluar flujos conversacionales.
- Generación de anuncios o avisos en entornos de borde (edge): sintetizar mensajes cortos en dispositivos con recursos limitados, como quioscos o altavoces inteligentes, sin dependencia de red.
- Traducción combinada con TTS en prototipos: usar el modelo como capa de salida de voz en pipelines que convierten texto en bahasa melayu a audio, verificando manualmente los cambios de código (code-switch) entre malayo e inglés.

## Benchmarks y rendimiento

Resultados medidos con UTMOS22-strong a 16 kHz sobre un conjunto fijo de 80 frases (40 generales, 20 con code-switch y 20 con números), media y percentil 10:

| Modelo | UTMOS media | UTMOS p10 |
|---|---|---|
| Yati v0.5 (este modelo) | 2,275 | 1,793 |
| Yati v0.4.1 | 2,158 | 1,738 |
| Michael v0.3.1 | 1,813 | 1,445 |

El autor señala que la mejora frente a v0.4.1 es de +0,12 UTMOS y que, en pruebas ciegas con igualdad de sonoridad, la diferencia no fue claramente perceptible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el archivo ONNX pesa 8,47 MB y el modelo tiene 7,9 M de parámetros, por lo que se ejecuta en CPU o en GPU integrada.
- GPU recomendadas: cualquiera compatible con WebGPU para la ruta de navegador; en Python puede ejecutarse en CPU sin GPU dedicada. No se indican GPUs concretas (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en cualquier GPU de consumo, así como en CPUs de un solo hilo (el autor indica ejecución en un hilo de CPU en Python).
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador; Python con onnxruntime mediante el paquete `kecil_tts` (wheel `kecil_tts-0.5.0-py3-none-any.whl`) y dependencias `onnxruntime`, `numpy`, `huggingface_hub` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor destaca el coste cero de inferencia (sin servidor ni API) y el funcionamiento offline.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño del archivo | Idioma | UTMOS media (80 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Yati v0.5.0 (este modelo) | 7,9 M | 8,47 MB (int8 ONNX) | ms | 2,275 | CC BY 4.0 | Hugging Face, ONNX y wheel Python |
| Yati v0.4.1 | 7,9 M | 8,46 MB (int8 ONNX) | ms | 2,158 | no disponible en la información | Versión anterior del mismo autor |
| Michael v0.3.1 | no disponible | no disponible | no disponible | 1,813 | no disponible en la información | no disponible en la información |
| `sahilmahendrakar/Paradee-8M-v1.3` (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de comparación con otros modelos TTS de tamaño similar fuera del conjunto de desarrollo del propio autor.

## Limitaciones y advertencias

- Es voz sintética: el autor pide indicar explícitamente que se trata de habla generada cuando se use.
- La mejora respecto a v0.4.1 es pequeña (+0,12 UTMOS) y no claramente perceptible en pruebas ciegas con igualdad de sonoridad.
- Persiste un problema de sonoridad en el F0 (aproximadamente un 18 % de caídas de voz) que no se corrigió en esta versión porque no se modificó el lado de texto.
- Debe revisarse a oído la pronunciación de nombres, números y cambios de idioma (code-switch entre malayo e inglés).
- El modelo está orientado al bahasa melayu de Malasia; no se documenta soporte para otros idiomas más allá de palabras inglesas comunes.
- Licencia CC BY 4.0 con obligación de atribución; los archivos `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` derivan de datos de Wiktionary y están bajo CC BY-SA 4.0, por lo que debe consultarse el `NOTICE` para la atribución.
- Sin garantía de ningún tipo: el modelo y sus salidas se proporcionan "AS IS", sin responsabilidad por parte de Suarify.
- Solo hay una voz disponible (femenina).
- No se documentan mecanismos de seguridad o filtrado de contenido para el texto de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
- Archivo ONNX cuantizado: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/blob/main/onnx/model_quantized.onnx
- Fichero de atribución: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/blob/main/NOTICE
