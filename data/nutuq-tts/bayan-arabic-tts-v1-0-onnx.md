# nutuq-tts/Bayan-Arabic-TTS-v1.0-ONNX

## Resumen

Bayan-Arabic-TTS-v1.0-ONNX es la exportacion a formato ONNX del modelo de sintesis de voz Bayan Arabic TTS v1.0, desarrollado originalmente por anwar-dev sobre la arquitectura MagpieTTS de NVIDIA y portado por nutuq-tts para ejecutarse integramente en el navegador del usuario mediante onnxruntime-web. El modelo genera audio de voz en arabe a 22.050 Hz con la voz «مراد» y anade marcas de tiempo por palabra derivadas de la atencion del propio modelo.

El port resuelve un problema practico: el modelo original requiere Python, NeMo y un servidor con GPU, mientras que esta version se ejecuta en cualquier navegador moderno con WebGPU (o en CPU, aunque unas 9 veces mas lento que el tiempo real). Ademas corrige dos deficiencias del original: detecta frases cortadas y las regenera automaticamente, y evita el zumbido del codec de audio en WebGPU ejecutando el codec en WASM.

El repositorio ocupa 2,4 GB e incluye variantes en fp32, fp16 para WebGPU y fp16 para CPU, con un codec de audio siempre en fp32. Cada grafo ONNX se verifica frente al modelo NeMo original con una tolerancia de aproximadamente 1e-6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MagpieTTS (NeMo), exportada a grafo ONNX con KV cache |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (WebGPU), fp16 (CPU); codec siempre en fp32 |
| Idiomas soportados | arabe (ar) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | ONNX (text_encoder, decoder_step, lt_sample, codec_decoder, voice_ctx.bin, bos_emb.bin) |

## Arquitectura y entrenamiento

El modelo subyacente es MagpieTTS de NVIDIA, un sistema de sintesis de voz autoregresivo que genera tokens de audio paso a paso a partir de un codificador de texto y un decodificador con cache KV. La exportacion divide el grafo en cuatro componentes ONNX: `text_encoder` para codificar el texto, `decoder_step` para un paso de decodificacion con cache KV, `lt_sample` para el transformer local y el muestreo de los 8 codebooks, y `codec_decoder` para reconstruir la forma de onda mediante el codec `nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del port es la verificacion numerica de cada grafo frente al modelo NeMo original (tolerancia ~1e-6), la extraccion de marcas de tiempo por palabra a partir de la atencion del modelo (precision de ±0,1–0,2 s) y la regeneracion automatica de frases truncadas, un fallo que ocurre aproximadamente en 1 de cada 5 generaciones tambien en NeMo.

## Capacidades

- Sintesis de voz en arabe a 22.050 Hz con la voz «مراد».
- Generacion autoregresiva token a token con cache KV, equivalente a la ruta de inferencia cacheada de NeMo.
- Marcas de tiempo por palabra (`[{ text, start, end }]` en segundos) extraidas de la atencion, con precision de ±0,1–0,2 s.
- Deteccion y regeneracion automatica de frases cortadas.
- Ejecucion en navegador mediante onnxruntime-web, con WebGPU para velocidad cercana al tiempo real y WASM para el codec.
- Paquete npm `nutuq` que expone `createVoice("bayan", { device: "webgpu" })` y devuelve audio Float32Array junto con las marcas de tiempo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de articulos y noticias en arabe dentro del navegador: el modelo sintetiza texto en el dispositivo del usuario sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de accesibilidad y lectura por voz con marcas de tiempo para resaltar cada palabra.
- Subtitulado y sincronizacion de audio: las marcas de tiempo por palabra (±0,1–0,2 s) permiten alinear el audio con transcripciones o generar karaoke y subtitulos automaticos en aplicaciones web.
- Asistentes de voz en aplicaciones web: el paquete `nutuq` se ejecuta en un Web Worker y expone una API sencilla, adecuada para integrar respuestas habladas en interfaces conversacionales sin backend de TTS.
- Educacion de idiomas: la precision de las marcas por palabra facilita ejercicios de pronunciacion y repeticion guiada en arabe, con audio generado localmente en el navegador.
- Prototipado y demos sin infraestructura: al no requerir GPU de servidor ni Python, el modelo permite desplegar demos de TTS arabe en paginas estaticas o entornos sin backend.
- Generacion de audio sin conexion y con privacidad: al ejecutarse en el dispositivo, el texto del usuario no sale del navegador, lo que encaja en escenarios con requisitos de privacidad o conectividad limitada.
- Integracion en pipelines de accesibilidad: lectura de contenido dinamico en arabe para usuarios con discapacidad visual, con regeneracion automatica de frases truncadas que reduce la necesidad de supervision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| RTF en Apple M4 Pro con Chrome y WebGPU | ≈ 0,95 (ligeramente mas rapido que el tiempo real) |
| RTF en CPU | ≈ 9× mas lento que el tiempo real |
| Tamano de descarga fp16 | 708 MB |
| Tamano de descarga fp32 | 1.275 MB |
| Tolerancia de verificacion frente a NeMo | ~1e-6 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para ejecutarse en navegador, no en GPU de servidor.
- GPU recomendadas: cualquier GPU con soporte WebGPU para velocidad cercana al tiempo real; en CPU funciona pero unas 9 veces mas lento que el tiempo real.
- Cabe en GPU de consumo: si, mediante WebGPU en el navegador; el rendimiento medido en Apple M4 Pro con Chrome es RTF ≈ 0,95.
- Opciones de despliegue: onnxruntime-web en navegador (WebGPU o WASM), paquete npm `nutuq`, y el motor `BayanEngine` en el repositorio de GitHub. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF ≈ 0,95 en Apple M4 Pro con WebGPU; aproximadamente 9× mas lento que el tiempo real en CPU. No hay mas datos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bayan-Arabic-TTS-v1.0-ONNX | TTS MagpieTTS en ONNX | arabe | Navegador (WebGPU/WASM) | NVIDIA Open Model License | Hugging Face, npm `nutuq` |
| anwar-dev/Bayan-Arabic-TTS-v1.0 | TTS MagpieTTS en NeMo | arabe | Python + NeMo, servidor GPU | NVIDIA Open Model License | Hugging Face |
| nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps | Codec de audio (componente) | no aplica | ONNX/WASM | no disponible en la informacion | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks para establecer una comparativa cuantitativa con otros modelos TTS arabes.

## Limitaciones y advertencias

- Solo soporta arabe; no hay capacidades multilingues documentadas.
- Requiere WebGPU para funcionar cerca del tiempo real; en CPU es aproximadamente 9 veces mas lento que el tiempo real.
- El modelo es grande y muestrea paso a paso, lo que limita su uso en dispositivos de gama baja.
- Aproximadamente 1 de cada 5 generaciones produce frases cortadas en el modelo original; el port las detecta y regenera, pero el fenomeno persiste como caracteristica del modelo base.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el acuerdo antes de desplegar en produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion, aunque al ser un modelo TTS el riesgo principal es la pronunciacion incorrecta o la omision de texto.
- La precision de las marcas de tiempo por palabra es de ±0,1–0,2 s, insuficiente para aplicaciones que requieran sincronizacion de alta precision.
- No se dispone de informacion sobre el entrenamiento, por lo que no se pueden evaluar sesgos de datos ni calidad en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/nutuq-tts/Bayan-Arabic-TTS-v1.0-ONNX
- Modelo base: https://huggingface.co/anwar-dev/Bayan-Arabic-TTS-v1.0
- Demo en vivo: https://nutuq.khaledelansari.com/?utm_source=hf_model
- Notas del port: PORT.md (en el repositorio de Hugging Face)
- Paquete npm: https://www.npmjs.com/package/nutuq
- Motor en GitHub: https://github.com/KhaledElAnsari/nutuq/tree/main/voices/bayan/web
- Repositorio Nutuq: https://github.com/KhaledElAnsari/nutuq
- Codec de audio: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Aviso de licencia del codigo: https://github.com/KhaledElAnsari/nutuq/blob/main/NOTICE.md
