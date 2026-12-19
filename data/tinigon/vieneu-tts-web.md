# Tinigon/vieneu-tts-web

## Resumen

VieNeu-TTS v3 Turbo and Nano — browser pack es un repositorio de empaquetado publicado por el usuario Tinigon que adapta los modelos de síntesis de voz VieNeu-TTS v3 Turbo y VieNeu-TTS v3 Nano (desarrollados por pnnbao-ump) para ejecutarse íntegramente en un navegador web mediante onnxruntime-web y WebAssembly. No se ha reentrenado ningún peso: el repositorio redistribuye los pesos originales en formato ONNX con tensores externalizados en float16, junto con el tokenizador, las voces predefinidas, el codificador de hablante, el denoiser y el códec de audio MOSS-Audio-Tokenizer-Nano-ONNX.

El objetivo es permitir inferencia de texto a voz en cliente, sin servidor, con un tamaño de repositorio de 0,6 GB. El modelo está orientado exclusivamente al idioma vietnamita (`vi`) y se distribuye bajo licencia Apache 2.0. La relevancia práctica radica en que demuestra un pipeline TTS completo (normalización de texto, grafema-a-fonema con sea-g2p compilado a wasm32, predictor de duración, estimador vectorial, decodificador de códec y clonación de voz) ejecutable en WebAssembly, lo que habilita aplicaciones web sin backend de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline TTS con backbone acústico, predictor de duración, estimador vectorial y decodificador de códec; grafos ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16 (tensores externalizados `.f16`), int8 (backbone de la variante `turbo-int8/`), float32 (arrays `text_emb.f32`, `xvec.f32`) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con datos externos en `.f16` y `.data`), arrays `.f32`, tabla de voces `.f16`, wasm (`sea_g2p.wasm`) y diccionario `.dictz` |

## Arquitectura y entrenamiento

El repositorio no entrena nada: empaqueta los pesos upstream de VieNeu-TTS v3 Turbo y v3 Nano para su ejecución en navegador. La arquitectura subyacente combina un backbone acústico (en Turbo, separado en `vieneu_prefill.onnx` y `vieneu_decode_step.onnx` con pesos compartidos en `vieneu_backbone_shared.data`), un predictor de duración, un estimador vectorial y un decodificador de códec basado en MOSS-Audio-Tokenizer-Nano-ONNX. La normalización de texto y la conversión grafema-a-fonema se delegan a sea-g2p 0.10.0, compilado a `wasm32-unknown-unknown` a través de su C ABI con un parche menor para pasar el diccionario como bytes en lugar de un fichero mapeado en memoria.

Los cambios respecto a upstream son de empaquetado y precisión: los pesos se almacenan en float16 (el backbone, la tabla de embeddings y el denoiser ya eran float16 upstream, por lo que esa parte es sin pérdida; el códec y el codificador de hablante se redondean una vez). En `turbo/vieneu_acoustic_heads.onnx` se añaden cinco nodos al grafo (`Gather` de la última posición y `MatMul` con la tabla de embeddings del codebook) para calcular los logits de un codebook dentro del grafo, ya que en Python esa operación es una llamada a NumPy pero en navegador debe residir en el grafo para ser rápida. La variante `nano/` redondea pesos float32 a float16, con una diferencia de salida respecto a upstream de aproximadamente −35 a −45 dB sobre el mismo ruido. La variante `turbo-int8/` reutiliza el build int8 upstream del backbone (commit `61b85e3`) sin modificaciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita a partir de texto.
- Ejecución íntegra en navegador mediante onnxruntime-web y WebAssembly, sin backend de inferencia.
- Voces predefinidas: `turbo/voices.json` (lista plana derivada de `voices_v3_turbo.json`) y `nano/voices.f16` (tabla float16 con 192 valores de hablante y 50×256 valores de estilo por voz, más una fila de voz nula para classifier-free guidance).
- Clonación de voz: el subdirectorio `clone/` incluye `denoiser.onnx`, `speaker_encoder.onnx` y `moss_audio_tokenizer_encode.onnx` para extraer el embedding de hablante a partir de audio de referencia.
- Normalización de texto y grafema-a-fonema para vietnamita mediante sea-g2p compilado a WebAssembly.
- Control de pasos de inferencia y frecuencia de trama configurables a través de `nano/config.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la clonación de voz.

## Casos de uso

- Lectura por voz en aplicaciones web sin servidor: el pack permite sintetizar texto vietnamita directamente en el cliente con onnxruntime-web, eliminando la necesidad de desplegar un servicio TTS y reduciendo la latencia de red a cero una vez descargados los 0,6 GB del repositorio.
- Accesibilidad en sitios web: integración de un botón de lectura que convierte contenido dinámico en audio usando las voces predefinidas de `turbo/voices.json`, adecuado porque toda la inferencia ocurre en el navegador y no requiere enviar texto a un tercero.
- Aplicaciones móviles con la variante int8: `turbo-int8/` reutiliza el backbone int8 upstream y está pensado para la app móvil, lo que reduce el consumo de memoria y el tamaño de descarga en dispositivos con recursos limitados.
- Clonación de voz en cliente: el subdirectorio `clone/` con `speaker_encoder.onnx` y `denoiser.onnx` permite extraer el embedding de un hablante a partir de un clip de referencia y condicionar la síntesis, útil en herramientas de doblaje o avatares personalizados que no quieren subir audio a un servidor.
- Prototipado de pipelines TTS en WebAssembly: el repositorio sirve como referencia para empaquetar modelos ONNX con tensores externalizados en float16 y grafos modificados (como `vieneu_acoustic_heads.onnx`) para su uso en navegador.
- Educación y demos interactivas de vietnamita: la combinación de sea-g2p en wasm y las voces predefinidas permite construir demos de pronunciación que funcionan offline tras la carga inicial.
- Integración en extensiones de navegador: al no requerir backend, el pack puede embeberse en extensiones que lean contenido de la página y lo locuten, con la limitación de que solo cubre vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,6 GB en disco; los pesos se almacenan en float16 y el navegador los expande a float32 antes de crear las sesiones ONNX, por lo que la memoria en tiempo de ejecución será mayor que el tamaño de los ficheros.
- GPU recomendadas: no disponible. El pack está diseñado para onnxruntime-web (WebAssembly), que se ejecuta en CPU del navegador; no se documenta un backend WebGPU ni requisitos de GPU dedicada.
- Cabe en consumer GPU: no aplica al modo de despliegue previsto (navegador con WebAssembly). No se documenta ejecución en GPU de escritorio.
- Opciones de despliegue: onnxruntime-web con WebAssembly en navegador; la variante `turbo-int8/` está orientada a la app móvil. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS en ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A continuación se comparan únicamente los aspectos documentados:

| Modelo | Idioma | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|
| VieNeu-TTS v3 Turbo / Nano (browser pack) | Vietnamita (`vi`) | ONNX + wasm | Apache 2.0 | Sí (onnxruntime-web) |
| VieNeu-TTS v3 Turbo (upstream, pnnbao-ump) | Vietnamita (`vi`) | No disponible | Apache 2.0 | No documentado |
| VieNeu-TTS v3 Nano (upstream, pnnbao-ump) | Vietnamita (`vi`) | No disponible | Apache 2.0 | No documentado |
| MOSS-Audio-Tokenizer-Nano-ONNX (OpenMOSS-Team) | No disponible | ONNX | Apache 2.0 | No documentado (es el códec usado por este pack) |

## Limitaciones y advertencias

- Cobertura lingüística restringida a vietnamita (`vi`); no se documenta soporte para otros idiomas.
- El repositorio no aporta pesos nuevos ni reentrenamiento: cualquier limitación de los modelos upstream VieNeu-TTS v3 Turbo y v3 Nano se hereda íntegramente.
- La cuantización a float16 introduce una diferencia de salida de aproximadamente −35 a −45 dB respecto a upstream en la variante `nano/` (los pesos upstream son float32 y se redondean una vez); en Turbo, el códec y el codificador de hablante también se redondean una vez.
- El tamaño de 0,6 GB implica una descarga inicial considerable para una aplicación web, especialmente en conexiones lentas o dispositivos móviles.
- La expansión de pesos float16 a float32 en el navegador antes de crear las sesiones ONNX aumenta el uso de memoria en tiempo de ejecución por encima del tamaño en disco.
- No se documentan sesgos conocidos, tasas de alucinación ni métricas de calidad subjetiva (MOS) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un repackaging conviene verificar las condiciones de los componentes upstream (VieNeu-TTS, MOSS-Audio-Tokenizer-Nano-ONNX y sea-g2p), todos ellos Apache 2.0 según la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y las fechas de creación y actualización son 2026-11-18 y 2026-12-15; se trata de un paquete reciente y poco validado por la comunidad.
- No se documenta compatibilidad con WebGPU ni con backends distintos de WebAssembly, lo que puede limitar el rendimiento en navegadores sin optimizaciones wasm adecuadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tinigon/vieneu-tts-web
- Modelo upstream VieNeu-TTS v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Modelo upstream VieNeu-TTS v3 Nano: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
- Repositorio GitHub de VieNeu-TTS: https://github.com/pnnbao97/VieNeu-TTS
- Códec de audio MOSS-Audio-Tokenizer-Nano-ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Repositorio GitHub de sea-g2p: https://github.com/pnnbao97/sea-g2p
