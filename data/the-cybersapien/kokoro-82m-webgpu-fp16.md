# the-cybersapien/kokoro-82m-webgpu-fp16

## Resumen

`the-cybersapien/kokoro-82m-webgpu-fp16` es una copia parcheada del modelo de síntesis de voz Kokoro-82M (v1.0) en su exportación ONNX de `onnx-community`, con el grafo fp16 modificado para que funcione correctamente sobre el backend WebGPU de `onnxruntime-web`. Kokoro-82M es un modelo TTS de 82 millones de parámetros desarrollado por hexgrad, publicado bajo licencia Apache-2.0 y pensado para síntesis de voz en inglés de baja latencia.

El problema que resuelve esta versión es concreto: el `model_fp16.onnx` original de `onnx-community` produce silencio a partir de los 2,7 segundos de audio y genera NaN en determinadas frases cortas cuando se ejecuta en WebGPU (onnxruntime-web 1.22, el que incluye kokoro-js 1.2.1). El autor aplica dos cambios quirúrgicos sobre el grafo (la `ConvTranspose` del iSTFT pasa a fp32 y se protege la división de fase frente a `0/0`) y publica el resultado con el mismo layout que el repositorio base, de modo que `kokoro-js` lo carga con `dtype: "fp16"`.

La relevancia práctica es que permite TTS en el navegador con WebGPU a mitad de tamaño que la versión fp32 (163 MB frente a 326 MB), con RTF en torno a 0,22-0,25 en un Mac con Apple Silicon, sin los fallos de audio del export fp16 original. El repositorio ocupa 0,2 GB e incluye las 55 voces del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M v1.0 (modelo TTS; export ONNX con grafo fp16 parcheado) |
| Parametros totales | 82 millones (82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp16 (grafo parcheado) y fp32 (referencia); export ONNX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`), tokenizer, config y 55 ficheros de voces en el repo |
| Tamano del repo | 0,2 GB |
| Tamano del fichero fp16 | 163 MB (frente a 326 MB del fp32) |
| Libreria | transformers.js / kokoro-js |
| Pipeline | text-to-speech |
| Modelo base | `onnx-community/Kokoro-82M-v1.0-ONNX`, `hexgrad/Kokoro-82M` |
| Revision base del export | `1939ad2a8e416c0acfeecc08a694d14ef25f2231` |
| sha256 del fp16 parcheado | `06a155b654800107b94bd8141a131303182c0cc30aff5567e04470a631c7ab2f` |
| Descargas / likes | 42 / 1 |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M v1.0 de hexgrad, un modelo de síntesis de voz de 82 millones de parámetros que genera audio a partir de texto y una voz seleccionada entre las 55 disponibles. Esta ficha no reproduce el detalle de entrenamiento del modelo original (datos, número de tokens, etapas de ajuste), que no aparece en la información proporcionada; lo que sí está documentado es el proceso de exportación y parcheo.

El export de `onnx-community` convierte el modelo a ONNX en fp32 y fp16. Sobre el grafo fp16, el autor aplica tres cambios mediante `scripts/patch_fp16.py`, reproducible desde el fichero original (sha256 `ba4527a874b42b21e35f468c10d326fdff3c7fc8cac1f85e9eb6c0dfc35c334a`): (1) la `ConvTranspose` del iSTFT en `/decoder/decoder/generator/istft/stft/ConvTranspose` se ejecuta en fp32 mediante `Cast` de entrada y salida, lo que corrige el silencio tras la muestra 65.536; (2) la división de fase `/decoder/decoder/generator/Div` usa denominador 1 cuando las partes real e imaginaria son exactamente 0, evitando el `0/0 = NaN` de `atan(imag/real)` en fp16; (3) se limpia `graph.value_info` y el grafo pasa `onnx.checker`. Los pesos, tokenizer, config y voces son copias sin modificar del repositorio base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto y una voz seleccionada entre las 55 incluidas.
- Ejecución en navegador mediante `transformers.js` / `kokoro-js` con backend WebGPU y `dtype: "fp16"`.
- Ejecución alternativa en el backend WASM de `onnxruntime-web`, aunque más lenta que tiempo real en un solo hilo (RTF aproximado de 1,6 en una frase corta).
- Generación de audio de varias frases y cláusulas sin NaN en las pruebas realizadas (30 frases variadas de 1 a 6 segundos: saludos, números, preguntas).
- No dispone de tool calling, razonamiento multi-paso, visión ni capacidades de agente: es exclusivamente un modelo TTS.
- No soporta idiomas distintos del inglés.

## Casos de uso

- Lectura de contenido web en el navegador: integrar `kokoro-js` con `dtype: "fp16"` y `device: "webgpu"` para narrar artículos o notificaciones sin enviar texto a un servidor; el modelo cabe en 163 MB y se ejecuta en cliente.
- Asistentes de voz en aplicaciones web: generar respuestas habladas en inglés con RTF en torno a 0,22-0,25 en Apple Silicon, lo que permite reproducir audio más rápido que en tiempo real.
- Accesibilidad: convertir texto de interfaces o formularios en audio para usuarios con discapacidad visual, aprovechando las 55 voces disponibles para elegir timbre.
- Prototipado de productos TTS sin infraestructura: el despliegue es un `from_pretrained` en el navegador, útil para demos y validación de experiencia de usuario antes de montar un servicio backend.
- Generación de avisos y locuciones cortas: frases de 1 a 6 segundos (saludos, números, preguntas) son el rango validado sin NaN en las pruebas del autor.
- Pruebas de regresión de audio en CI: el script de parcheo es reproducible y el sha256 del fichero resultante está fijado, lo que permite verificar que el grafo generado coincide bit a bit.
- Evaluación de TTS en el borde (edge): comparar calidad y latencia de WebGPU frente a WASM en el mismo dispositivo usando el mismo modelo y las mismas voces.

## Benchmarks y rendimiento

Mediciones del autor en Chrome 159 sobre un Mac con Apple Silicon, WebGPU, onnxruntime-web 1.22 vía kokoro-js 1.2.1, voz `af_heart`, con transcripción de ida y vuelta mediante Whisper-base. RTF es tiempo de síntesis dividido por tiempo de audio.

| Modelo | Audio | RTF | Transcripcion Whisper |
|---|---|---|---|
| fp16 original (stock) | 4,95 s y 11,05 s | 0,22 | "Remind me." |
| este repo | 4,95 s | 0,22 | exacta |
| este repo | 11,05 s | 0,25 | exacta salvo una coma omitida |
| este repo | 11,22 s, tres clausulas | 0,23 | exacta salvo "9.30" por "nine thirty" |
| referencia fp32 | 11,25 s | 0,22 | igual que la fila anterior |

Pruebas adicionales: 30 frases variadas (saludos, números, preguntas, de 1 a 6 s) sin NaN; en WASM de onnxruntime-web, RTF aproximado de 1,6 en una frase corta en un solo hilo.

## Requisitos de hardware

- Inferencia en cliente: WebGPU en navegador (validado en Chrome 159 sobre Apple Silicon); el fichero fp16 ocupa 163 MB, la mitad que el fp32 (326 MB).
- Backend alternativo WASM de onnxruntime-web: funciona, pero es más lento que tiempo real en un solo hilo (RTF ≈ 1,6 en frase corta).
- VRAM estimada: no disponible en la información proporcionada; el modelo es de 82M de parámetros y el fichero fp16 pesa 163 MB.
- GPU recomendadas: no disponible; el autor solo reporta mediciones en Apple Silicon con WebGPU.
- Cabe en GPU de consumo: sí, por tamaño (163 MB en fp16), aunque no hay datos de rendimiento en GPU dedicadas.
- Opciones de despliegue: `kokoro-js` / `transformers.js` con `device: "webgpu"` y `dtype: "fp16"`; backend WASM de onnxruntime-web. No hay datos de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: RTF 0,22-0,25 en WebGPU sobre Apple Silicon (Chrome 159); RTF ≈ 1,6 en WASM monohilo.
- Nota de integración: kokoro-js 1.2.1 descarga las voces del repositorio `onnx-community` independientemente del model id y no permite fijar revisión; para usar las voces de este repo hay que redirigir `.../Kokoro-82M-v1.0-ONNX/resolve/main/voices/*` con un wrapper de `fetch`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este repo (Kokoro-82M fp16 WebGPU) | 82M | No aplica (TTS) | RTF 0,22-0,25 en WebGPU; corrige el silencio y los NaN del fp16 stock | Apache-2.0 | Hugging Face, 42 descargas |
| `onnx-community/Kokoro-82M-v1.0-ONNX` (fp16 stock) | 82M | No aplica (TTS) | RTF 0,22, pero silencio tras 2,7 s y NaN en frases cortas en WebGPU | Apache-2.0 | Hugging Face |
| `hexgrad/Kokoro-82M` (original) | 82M | No aplica (TTS) | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Referencia fp32 del export ONNX | 82M | No aplica (TTS) | RTF 0,22; transcripción correcta; 326 MB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inglés: el modelo base está etiquetado únicamente con `en`.
- El parche cubre dos fallos concretos del fp16 en WebGPU; no hay garantía de que otras combinaciones de navegador, versión de onnxruntime-web o GPU se comporten igual, y el autor solo reporta pruebas en Chrome 159 sobre Apple Silicon.
- Versiones más recientes de onnxruntime-web (1.24.3, 1.31.1) no corrigen el primer problema del fp16 stock y además producen NaN, según el autor.
- En WASM monohilo el modelo es más lento que tiempo real (RTF ≈ 1,6), por lo que no es adecuado para streaming en tiempo real sin WebGPU.
- kokoro-js 1.2.1 no permite fijar la revisión de las voces y las descarga del repo `onnx-community`; sin el wrapper de `fetch`, las voces no salen de este repositorio.
- Riesgo de errores de pronunciación en números y puntuación: en las pruebas, Whisper transcribió "9.30" por "nine thirty" y se omitió una coma.
- Licencia Apache-2.0, igual que el modelo base; se deben mantener los créditos a hexgrad (modelo) y onnx-community (export ONNX).
- El repositorio tiene 42 descargas y 1 like: es una copia comunitaria pequeña, sin el respaldo de un ciclo de mantenimiento formal.
- No hay información sobre sesgos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/the-cybersapien/kokoro-82m-webgpu-fp16
- Modelo base (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Export ONNX base (onnx-community): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Paquete kokoro-js: https://www.npmjs.com/package/kokoro-js
- Script de parcheo: `scripts/patch_fp16.py` dentro del repositorio
