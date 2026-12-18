# the-cybersapien/kokoro-82m-webgpu-fp16

## Resumen

`the-cybersapien/kokoro-82m-webgpu-fp16` es una copia parcheada del modelo de síntesis de voz Kokoro-82M v1.0, en su exportación ONNX de `onnx-community`, modificada para funcionar correctamente en el backend WebGPU de `onnxruntime-web`. El modelo original lo desarrolla hexgrad y la exportación ONNX corre a cargo de onnx-community; este repositorio, mantenido por the-cybersapien, solo altera el grafo `onnx/model_fp16.onnx` (163 MB frente a los 326 MB de la versión fp32) para corregir dos fallos numéricos que rompen la síntesis en WebGPU.

Concretamente, el fp16 original devuelve silencio a partir de los 2,7 s de audio (la `ConvTranspose` final de la iSTFT devuelve ceros más allá de la muestra 65.536) y produce NaN en frases cortas por un `0/0` en el cálculo de fase del STFT armónico. El parche fuerza esa `ConvTranspose` a fp32 y añade un denominador de 1 en la división de fase cuando las partes real e imaginaria son ambas cero. El resultado es un modelo de 82 millones de parámetros, licencia Apache-2.0, que sintetiza voz en inglés en el navegador con una RTF de 0,22-0,25 en un Mac con Apple Silicon.

Es relevante porque habilita TTS de calidad en el cliente sin servidor, con un único archivo de 163 MB cargable vía `kokoro-js` y `transformers.js`, y porque documenta un fallo real de precisión numérica en fp16 dentro de `onnxruntime-web` que afecta a quien use la exportación estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz estilo StyleTTS2 (pipeline `style_text_to_speech_2`), exportada a ONNX; incluye generador con STFT/iSTFT y fuente armónica |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual; sintetiza por fragmentos) |
| Tipos de cuantizacion | fp16 (este repo), fp32 (referencia en el repo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, 163 MB); tokenizador, config y 55 archivos de voces incluidos |
| Libreria | transformers.js / kokoro-js |
| Tamano del repo | 0,2 GB |
| Backend objetivo | onnxruntime-web con WebGPU (tambien WASM, mas lento) |
| SHA-256 del ONNX parcheado | `06a155b654800107b94bd8141a131303182c0cc30aff5567e04470a631c7ab2f` |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M emplea una arquitectura de TTS del tipo StyleTTS2 con un generador que incluye STFT/iSTFT y una fuente armónica para la fase, y se distribuye como grafo ONNX en el repositorio `onnx-community/Kokoro-82M-v1.0-ONNX`. Este repositorio no reentrena nada: pesos, tokenizador, configuración y voces son copias sin cambios del repo base. Lo único modificado es `onnx/model_fp16.onnx`, reconstruido desde la revisión `1939ad2a8e416c0acfeecc08a694d14ef25f2231` (sha256 de origen `ba4527a874b42b21e35f468c10d326fdff3c7fc8cac1f85e9eb6c0dfc35c334a`) mediante el script `scripts/patch_fp16.py`.

Los cambios en el grafo son tres: (1) el nodo `/decoder/decoder/generator/istft/stft/ConvTranspose` ejecuta en fp32 con `Cast` a fp32 en las entradas y `Cast` de vuelta a fp16 en la salida; (2) la división `/decoder/decoder/generator/Div` recibe denominador 1 cuando las partes real e imaginaria son exactamente 0, de modo que un bin vacío obtiene fase 0 como haría `atan2(0, 0)`; y (3) se limpia `graph.value_info` y el grafo pasa `onnx.checker`. No se dispone de datos sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano, con 55 voces incluidas en el repositorio.
- Ejecución en navegador mediante WebGPU con `onnxruntime-web` y `kokoro-js` (`dtype: "fp16"`, `device: "webgpu"`), sin servidor.
- Ejecución alternativa en el backend WASM de `onnxruntime-web`, aunque más lenta que tiempo real en un solo hilo (RTF ≈ 1,6 en una frase corta).
- Salida de audio de calidad equivalente a la referencia fp32 según las transcripciones de Whisper-base reportadas por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Narración de artículos en el navegador: cargar el ONNX de 163 MB con `kokoro-js` y sintetizar párrafos en cliente, sin enviar texto a un servidor, útil para lectores web o extensiones de accesibilidad.
- Asistentes de voz en aplicaciones web: integrar TTS en una SPA con WebGPU para respuestas habladas de baja latencia (RTF 0,22-0,25 en Apple Silicon), evitando costes de inferencia en servidor.
- Sistemas de accesibilidad para personas con discapacidad visual: leer contenido dinámico de una página en el propio dispositivo, con 55 voces para ajustar timbre y estilo.
- Prototipado de interfaces conversacionales: generar respuestas habladas en demos y pruebas de UX sin infraestructura de TTS dedicada.
- Generación de audio para contenido educativo o e-learning: convertir guiones en inglés a voz de forma reproducible y local, con control de voz por archivo.
- Pruebas de regresión de pipelines de audio: usar el modelo como generador determinista de voz para validar transcripción con Whisper u otros ASR en CI, aprovechando que el parche elimina los NaN y el silencio a partir de 2,7 s.
- Aplicaciones offline o de privacidad: al ejecutarse íntegramente en el cliente, el texto no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

El autor publica mediciones en Chrome 159 sobre un Mac con Apple Silicon, WebGPU, `onnxruntime-web` 1.22 vía `kokoro-js` 1.2.1, voz `af_heart` y transcripción con Whisper-base. RTF es tiempo de síntesis dividido por tiempo de audio.

| Modelo | Audio | RTF | Transcripción Whisper |
|---|---|---|---|
| fp16 original (stock) | 4,95 s y 11,05 s | 0,22 | "Remind me." (solo la primera frase) |
| este repo | 4,95 s | 0,22 | exacta |
| este repo | 11,05 s | 0,25 | exacta salvo una coma omitida |
| este repo | 11,22 s, tres cláusulas | 0,23 | exacta salvo "9.30" por "nine thirty" |
| referencia fp32 | 11,25 s | 0,22 | igual que la anterior |

El autor indica además que 30 frases variadas (saludos, números, preguntas, de 1 a 6 s) no produjeron NaN, y que en WASM monohilo el RTF es aproximadamente 1,6 en una frase corta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX fp16 ocupa 163 MB; en WebGPU la memoria necesaria es del orden de unos cientos de MB incluyendo buffers intermedios, aunque el autor no publica cifra exacta.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; las mediciones se hicieron en Apple Silicon (Mac). No hay datos para A100, H100 ni RTX 4090 en el material disponible.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; en equipos sin WebGPU se puede usar WASM, pero a RTF ≈ 1,6 en un hilo, más lento que tiempo real.
- Opciones de despliegue: `kokoro-js` 1.2.1 con `transformers.js` en navegador (WebGPU o WASM); no se documentan despliegues con vLLM, TGI, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: RTF 0,22-0,25 en WebGPU sobre Apple Silicon, es decir, síntesis entre 4 y 5 veces más rápida que tiempo real; RTF ≈ 1,6 en WASM monohilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este repo (Kokoro-82M fp16 WebGPU) | 82M | no disponible | RTF 0,22-0,25 en WebGPU; transcripción exacta salvo detalles menores | Apache-2.0 | ONNX en HF, vía kokoro-js |
| onnx-community/Kokoro-82M-v1.0-ONNX (fp16 stock) | 82M | no disponible | RTF 0,22, pero silencio tras 2,7 s y NaN en frases cortas en WebGPU | Apache-2.0 | ONNX en HF |
| hexgrad/Kokoro-82M (original) | 82M | no disponible | Referencia fp32; el autor reporta RTF 0,22 y transcripción equivalente | Apache-2.0 | Pesos originales en HF |
| Kokoro-82M fp32 ONNX | 82M | no disponible | RTF 0,22, 326 MB (doble de tamaño) | Apache-2.0 | ONNX en HF |

No se dispone de comparativas con otros modelos TTS (por ejemplo, de mayor tamaño) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el pipeline y los tags declaran `en`; no hay soporte multilingüe.
- El parche es específico de WebGPU: en otros backends el comportamiento puede diferir, y el autor señala que versiones más recientes de `onnxruntime-web` (1.24.3, 1.31.1) no corrigen el problema original y además producen NaN.
- `kokoro-js` 1.2.1 descarga las voces desde el repo `onnx-community` independientemente del model id y no permite fijar revisión; para usar las voces de este repo hay que envolver `fetch` y redirigir `.../Kokoro-82M-v1.0-ONNX/resolve/main/voices/*`.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí hay riesgo de errores de pronunciación o de normalización de números (el propio autor reporta "9.30" en lugar de "nine thirty").
- En WASM monohilo el rendimiento es inferior a tiempo real (RTF ≈ 1,6), lo que limita su uso en equipos sin WebGPU.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución a hexgrad y onnx-community.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del parche.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/the-cybersapien/kokoro-82m-webgpu-fp16
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación ONNX base: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Paquete kokoro-js: https://www.npmjs.com/package/kokoro-js
- Script de parcheo: `scripts/patch_fp16.py` dentro del repositorio
