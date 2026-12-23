# nutuq-tts/Nabra-82M-ONNX

## Resumen

Nabra-82M-ONNX es la exportación a ONNX de Nabra-82M-v0.1, un modelo de texto a voz (TTS) de 82 millones de parámetros basado en Kokoro-82M y ajustado para árabe estándar moderno (voz `af_msa`, 24 kHz). Lo publica el usuario `nutuq-tts` como parte del proyecto Nutuq, una iniciativa de síntesis de voz árabe que se ejecuta íntegramente en el navegador del usuario mediante `onnxruntime-web` y WebGPU.

El modelo resuelve la síntesis de voz árabe con marcas de tiempo por palabra (word timings) sin depender de un servidor GPU: la inferencia ocurre en el dispositivo del usuario, con un grafo ONNX que devuelve las duraciones por fonema del propio modelo. El front-end de texto a fonemas (espeak-ng compilado a WebAssembly) se ejecuta también en el navegador y produce los mismos fonemas que el pipeline Python con el que se entrenó Nabra.

Su relevancia actual radica en que demuestra que un TTS de calidad puede desplegarse en cliente (navegador) con WebGPU a velocidades superiores al tiempo real (15× en un Apple M4 Pro con fp16), lo que habilita aplicaciones de accesibilidad, lectura y asistentes sin infraestructura de servidor y con privacidad por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (transformer de estilo StyleTTS2, ajustado para árabe) |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y fp16 (ONNX); el fp16 mantiene algunos nodos en fp32 por compatibilidad con WebGPU |
| Idiomas soportados | árabe (árabe estándar moderno, `ar`) |
| Licencia | Apache-2.0 (el código G2P basado en phonemizer y espeak-ng es GPL-3.0) |
| Formato de pesos | ONNX (`onnx/nabra.onnx` fp32, `onnx/nabra_fp16.onnx` fp16), más `onnx/voice_af_msa.bin` (voz, float32 [510, 256]) y `onnx/nabra_config.json` |

## Arquitectura y entrenamiento

Nabra-82M-ONNX es una exportación a ONNX de `oddadmix/Nabra-82M-v0.1`, un fine-tune de `hexgrad/Kokoro-82M` (Apache-2.0) para árabe estándar moderno con la voz `af_msa` a 24 kHz. Kokoro-82M emplea una arquitectura de síntesis de voz de estilo StyleTTS2 con un backbone transformer de 82M de parámetros; el grafo exportado devuelve las duraciones por fonema propias del modelo, lo que permite derivar marcas de tiempo por palabra con una precisión de ±75 ms.

El puerto a ONNX incluye correcciones y mejoras respecto al original: conserva los símbolos entrenados ع / ح (perdidos en la demo pública), corrige el manejo de la shadda (vocal tras shadda y «ال» + letra solar), corrige «ال» tras las preposiciones وَ فَ بِ كَ لِ, aproxima la pronunciación de ض ط ص (con vocal más oscura), elimina la respiración audible antes de una frase y resuelve el bug de exportación que provocaba tomas silenciosas en WebGPU fp16 (de ~1/10 a 0/100). El front-end de texto a fonemas es un port del pipeline Python (misaki, phonemizer) a WebAssembly usando espeak-ng.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe estándar moderno a 24 kHz.
- Marcas de tiempo por palabra (`words: [{ text, start, end }]`) derivadas de las duraciones por fonema del modelo, con precisión de ±75 ms.
- Ejecución en navegador mediante `onnxruntime-web` con WebGPU (fp16) o WASM.
- Front-end de texto a fonemas en el navegador (espeak-ng como WebAssembly) que reproduce los fonemas del pipeline Python de entrenamiento.
- Manejo correcto de diacríticos árabes (shadda, «ال» + letra solar, «ال» tras preposiciones).
- Conservación de los símbolos entrenados ع / ح.
- No incluye diacritizador automático: el modelo espera texto **diacritizado** (el diacritizador camel-tools de la demo original no está portado).
- No dispone de tool calling, agentes ni capacidades multimodales (es un modelo TTS puro).

## Casos de uso

- Lectura en voz alta en aplicaciones web: integrar el modelo con el paquete npm `nutuq` para leer contenido árabe en el navegador sin servidor, aprovechando la ejecución en Web Worker y el almacenamiento en caché tras la primera carga (156 MB fp16 o 310 MB fp32).
- Accesibilidad para personas con discapacidad visual: síntesis de voz árabe en el dispositivo con marcas de tiempo por palabra para resaltar el texto leído en sincronía.
- Subtitulado y karaoke de audio árabe: usar las marcas de tiempo por palabra (±75 ms) para alinear texto y audio en reproductores o editores.
- Aprendizaje de idiomas: reproducción de frases árabes diacritizadas con resaltado palabra a palabra para practicar pronunciación.
- Asistentes conversacionales en cliente: respuestas habladas en árabe dentro de aplicaciones web o extensiones sin enviar texto a un servidor, con privacidad por diseño.
- Audiolibros y boletines en árabe: generación por lotes de narración con la voz `af_msa` a 24 kHz en pipelines locales.
- Prototipado y demos interactivas: la velocidad de 15× tiempo real en WebGPU fp16 (Apple M4 Pro, Chrome) y 2,5× en WASM permite experiencias de voz casi instantáneas en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MOS, WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento reportados por el autor son de velocidad de inferencia y calidad de exportación:

| Metrica | Valor |
|---|---|
| Velocidad WebGPU fp16 (Apple M4 Pro, Chrome) | 15× más rápido que tiempo real |
| Velocidad WASM (Apple M4 Pro, Chrome) | 2,5× más rápido que tiempo real |
| Tamaño de descarga | 156 MB (fp16) o 310 MB (fp32), cacheado tras la primera carga |
| Precisión de marcas de tiempo por palabra | ±75 ms |
| Tomas silenciosas en WebGPU fp16 | 0 en 100 (bug de exportación corregido) |

## Requisitos de hardware

- Inferencia en cliente: cualquier navegador moderno con WebGPU (recomendado fp16, 156 MB) o WASM (2,5× tiempo real).
- VRAM estimada: no disponible de forma explícita; el modelo es de 82M de parámetros (156 MB fp16 / 310 MB fp32 en disco), por lo que cabe holgadamente en GPUs de consumo y en memoria de navegador.
- GPU recomendadas: el autor reporta pruebas en Apple M4 Pro con Chrome; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, por tamaño (82M parámetros), aunque el despliegue objetivo es el navegador, no un servidor.
- Opciones de despliegue: `onnxruntime-web` (WebGPU/WASM) mediante el paquete npm `nutuq` o el motor `NabraEngine` en `voices/nabra/web` del repositorio GitHub; también es posible usar ONNX Runtime en Python/servidor con los ficheros `onnx/nabra.onnx` o `onnx/nabra_fp16.onnx`.
- Latencia y throughput: 15× tiempo real en WebGPU fp16 y 2,5× en WASM (Apple M4 Pro, Chrome); no se reportan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabra-82M-ONNX | 82M | no disponible | 15× tiempo real (WebGPU fp16, M4 Pro); marcas de tiempo ±75 ms | Apache-2.0 (G2P GPL-3.0) | Hugging Face, npm `nutuq`, demo web |
| hexgrad/Kokoro-82M | 82M | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| oddadmix/Nabra-82M-v0.1 | 82M | no disponible | no disponible en la información (original PyTorch, servidor GPU) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos TTS árabes en la información proporcionada.

## Limitaciones y advertencias

- El modelo espera texto **diacritizado**; no incluye diacritizador automático (el diacritizador camel-tools de la demo original no está portado). Texto sin diacríticos puede producir pronunciaciones incorrectas.
- Solo soporta árabe estándar moderno (`ar`); no hay soporte multilingüe.
- La pronunciación de ض ط ص se aproxima (vocal más oscura) en lugar de reproducirse con precisión.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones formales de sesgos ni de calidad (MOS) en la información disponible.
- Restricciones de licencia: el modelo es Apache-2.0, pero el código G2P basado en phonemizer y espeak-ng es GPL-3.0; el resto de Nutuq es Apache-2.0 (ver NOTICE). Revisar compatibilidad si se integra en productos propietarios.
- El puerto ONNX corrige bugs del original (tomas silenciosas en WebGPU fp16, shadda, «ال» tras preposiciones), pero no se reportan pruebas exhaustivas fuera de las comprobaciones del autor contra PyTorch.
- La descarga inicial es de 156 MB (fp16) o 310 MB (fp32); requiere almacenamiento en caché del navegador para evitar recargas.
- No dispone de tool calling, agentes ni capacidades multimodales; es exclusivamente un modelo TTS.

## Enlaces

- Hugging Face: https://huggingface.co/nutuq-tts/Nabra-82M-ONNX
- Modelo base: https://huggingface.co/oddadmix/Nabra-82M-v0.1
- Kokoro-82M original: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en vivo: https://nutuq.khaledelansari.com/?utm_source=hf_model
- Notas del port (PORT.md): https://huggingface.co/nutuq-tts/Nabra-82M-ONNX/blob/main/PORT.md
- Paquete npm: https://www.npmjs.com/package/nutuq
- Motor web en GitHub: https://github.com/KhaledElAnsari/nutuq/tree/main/voices/nabra/web
- Repositorio Nutuq: https://github.com/KhaledElAnsari/nutuq
- Fork de Kokoro usado en el entrenamiento: https://github.com/Oddadmix/kokoro/
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- NOTICE de Nutuq: https://github.com/KhaledElAnsari/nutuq/blob/main/NOTICE.md
