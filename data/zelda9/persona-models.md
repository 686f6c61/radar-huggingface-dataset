# zelda9/persona-models

## Resumen

`zelda9/persona-models` no es un modelo de IA entrenado por su autor, sino un repositorio agregador de 6,8 GB que redistribuye copias en formato ONNX de distintos modelos abiertos de vision, audio y procesamiento de lenguaje, empaquetadas para ejecutarse en el navegador del usuario mediante ONNX Runtime Web. El autor, `zelda9`, indica explicitamente en la model card que "nada aqui es entrenado por nosotros" y que la unica modificacion realizada es la de ISNet, cuyos pesos se almacenan a 7 bits por canal para reducir el tamano de descarga.

El repositorio agrupa un catalogo heterogeneo: segmentacion y eliminacion de fondo (ISNet), inpainting (MI-GAN, big-LaMa), segmentacion interactiva (MobileSAM), reescalado 4x (Real-ESRGAN), colorizacion (DDColor-tiny), reconocimiento de voz (Whisper base, small y large-v3-turbo), sintesis de voz (Kokoro-82M y Piper Urdu "Fasih"), traduccion (18 pares Opus-MT en int8) y correccion gramatical (Harper y T5-tiny). Cada carpeta mantiene su propia licencia original, de ahi la etiqueta `mixed-mit-apache-2.0-bsd-3-clause`. Su relevancia actual reside en que demuestra como sitio web `useotools.com` despliega inferencia 100 % local en el cliente sin servidor GPU, un patron de despliegue cada vez mas comun para procesamiento de imagenes y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor de multiples modelos ONNX (CNN de segmentacion, GAN de inpainting, transformers encoder-decoder tipo Whisper y Opus-MT, VAE de difusion para DDColor, modelos TTS) |
| Parametros totales | No disponible (depende de cada modelo; Kokoro-82M declarado como 82M; resto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un LLM) |
| Tipos de cuantizacion | int8 (Opus-MT), fp16 (DDColor-tiny), q4f16 (Whisper large-v3-turbo), q8 (Kokoro), 7 bits por canal (ISNet), fp32 (LaMa); resto ONNX sin cuantizar |
| Idiomas soportados | Ingles (Kokoro TTS, Whisper, correccion gramatical), urdu (Piper), 18 pares de traduccion (en-hi, hi-en, en-ar, ar-en, en-zh, zh-en, en-es, es-en, en-fr, fr-en, en-de, de-en, ru-en, ja-en, ko-en, id-en, mul-en, en-mul) |
| Licencia | Mixta: MIT, Apache-2.0, BSD-3-Clause y CC-BY-4.0 segun carpeta |
| Formato de pesos | ONNX (varios cuantizados), algunos empaquetados en `.gz`; `.wasm.gz` para Harper |

## Arquitectura y entrenamiento

El repositorio es un paquete de inferencia, no un entrenamiento. Cada subcarpeta contiene los grafos ONNX exportados desde los modelos originales o desde repositorios de terceros especializados en exportacion a ONNX (onnx-community, Xenova, Acly, Carve, deepghs, edgetools, andraniksargsyan). Los modelos abarcan varias arquitecturas: ISNet es una CNN encoder-decoder para salient object detection; MI-GAN y LaMa son redes GAN de inpainting; MobileSAM usa un encoder TinyViT y un decoder de mascaras tipo ViT; Real-ESRGAN es una red de superresolucion basada en RRDB; DDColor-tiny combina un VAE con un decoder de colorizacion en espacio Lab; Whisper es un transformer encoder-decoder para ASR; Opus-MT son transformers seq2seq Marian; Kokoro es un modelo TTS de 82M parametros; Piper es VITS para TTS.

No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO, ya que el autor no entreno ninguno de los modelos. Las unicas modificaciones declaradas son la storage de ISNet a 7 bits por canal y el casteo a float de los pesos fp16 de DDColor-tiny al cargar (`scripts/onnx-fp16-storage.py`), motivado porque la aritmetica fp16 producia colores incorrectos en WebGPU. Todos los modelos estan optimizados para ejecutarse con ONNX Runtime Web en el navegador, lo que implica grafos fijados y sin dependencias de servidor.

## Capacidades

- Segmentacion de imagen y eliminacion de fondo con ISNet (weights a 7 bits, comprimido en gzip).
- Inpainting de imagenes con MI-GAN y big-LaMa (512 x 512).
- Segmentacion interactiva guiada por prompts tipo Segment Anything con MobileSAM (encoder + decoder separados).
- Superresolucion 4x con Real-ESRGAN: general (tres niveles de ruido), x4plus y anime 6B.
- Colorizacion de fotos en blanco y negro a 512 x 512 con DDColor-tiny.
- Reconocimiento de voz multilingue (Whisper base, small y large-v3-turbo en q4f16).
- Sintesis de voz en ingles con Kokoro-82M (seis voces) y en urdu con Piper "Fasih".
- Traduccion automatica en 18 pares de idiomas con Opus-MT int8 (~110 MB por par).
- Correccion gramatical con Harper 3.0.0 (WASM) y T5-tiny.
- Todo el catalogo esta pensado para ejecutarse en el cliente via ONNX Runtime Web; no hay soporte declarado de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Eliminacion de fondos en un editor fotografico web: ISNet (7 bits) permite borrar el fondo de retratos o productos en el navegador sin subir imagenes a un servidor, reduciendo riesgos de privacidad y costes de GPU.
- Retoque fotografico local: MI-GAN y LaMa permiten rellenar zonas eliminadas (objetos, logotipos, marcas de agua propias) en 512 x 512 dentro de una PWA de edicion.
- Seleccion interactiva tipo "capas": MobileSAM separa encoder y decoder para permitir segmentaciones guiadas por clics o cajas en herramientas de diseno web.
- Mejora de imagen de baja resolucion: Real-ESRGAN 4x (general o anime) sirve para reescalar miniaturas, capturas o fotogramas antes de imprimirlos o publicarlos.
- Restauracion de fotografia historica: DDColor-tiny coloriza fotos en blanco y negro a 512 x 512, combinable con Real-ESRGAN para aumentar resolucion despues.
- Transcripcion de audio en el navegador: Whisper base/small (CPU/GPU) y large-v3-turbo q4f16 (GPU) cubren notas de voz, reuniones o subtitulado sin enviar datos a la nube.
- Accesibilidad y lectura en voz alta: Kokoro-82M q8 y Piper "Fasih" convierten texto a voz en ingles y urdu, util en lectores de pantalla o interfaces web.
- Traduccion de interfaz multilingue: los 18 pares Opus-MT int8 (~110 MB cada uno) permiten traducir texto de formularios, descripciones de producto o mensajes cortos en el cliente.
- Correccion de textos: Harper (WASM) y T5-tiny detectan y corrigen errores gramaticales en editores web antes de enviar un formulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de precision, latencia ni throughput para ninguna de las tareas.

## Requisitos de hardware

- No se proporcionan cifras de VRAM ni de latencia. El diseno esta orientado a ONNX Runtime Web, por lo que el requisito es un navegador con WebAssembly y, opcionalmente, WebGPU; no requiere GPU en servidor.
- Para Whisper large-v3-turbo en q4f16, la model card indica explicitamente que se ejecuta en la tarjeta grafica; base y small cubren CPU ("processor") y GPU.
- El repositorio completo ocupa 6,8 GB, pero cada carpeta puede descargarse por separado; Opus-MT declara unos 110 MB por par de idiomas y Kokoro 82M es un modelo pequeno apto para CPU.
- Opciones de despliegue: ONNX Runtime Web (navegador), y en servidor cualquier runtime ONNX compatible (onnxruntime, servidores ONNX, vLLM/TGI solo para los modelos transformers equivalentes, no para estos grafos). No se documenta soporte en llama.cpp ni Ollama, ya que no son modelos GGUF de lenguaje.
- No se especifican GPU recomendadas ni latencia; se desconoce si cabe en tarjetas consumer concretas.

## Comparativa con modelos similares

| Aspecto | `zelda9/persona-models` | ISNet (`xuebinqin/DIS`) | MobileSAM (`ChaoningZhang/MobileSAM`) | Real-ESRGAN (`xinntao/Real-ESRGAN`) |
|---|---|---|---|---|
| Tipo | Repositorio contenedor multimodal | Modelo de segmentacion | Modelo de segmentacion interactiva | Modelo de superresolucion |
| Formato | ONNX (algunos gzip/cuantizados) | PyTorch / ONNX via rembg | PyTorch original | PyTorch original |
| Licencia | Mixta MIT/Apache-2.0/BSD-3/CC-BY-4.0 | Apache-2.0 | Apache-2.0 | BSD-3-Clause |
| Ejecucion en navegador | Si, objetivo principal (ONNX Runtime Web) | No documentado | No documentado | No documentado |
| Tarea | Multiples (fondo, inpainting, ASR, TTS, traduccion, gramatica) | Eliminacion de fondo | Segmentacion promptable | Upscaling 4x |
| Benchmarks en la ficha | No publicados | No publicados en esta ficha | No publicados en esta ficha | No publicados en esta ficha |

La ventaja diferencial del repositorio frente a los modelos originales es la empaquetacion para cliente web; no aporta mejoras de precision sobre los modelos de origen.

## Limitaciones y advertencias

- Licencia mixta: cada carpeta tiene su propia licencia (MIT, Apache-2.0, BSD-3-Clause, CC-BY-4.0). En uso comercial hay que revisar carpeta por carpeta el fichero `LICENSE` correspondiente; no existe un unico termino para todo el repo.
- Los pesos no estan entrenados por el autor: no hay documentacion de datos de entrenamiento, sesgos ni evaluacion; los sesgos son los de los modelos originales y no se han auditado aqui.
- ISNet ha sido alterado (7 bits por canal) y DDColor-tiny se carga casteando fp16 a float; esto puede introducir perdidas de precision no cuantificadas frente a los modelos originales.
- La cuantizacion a int8 de Opus-MT, q4f16 de Whisper large-v3-turbo y q8 de Kokoro previsiblemente degradan calidad respecto a los modelos en fp16/fp32, aunque no se reportan metricas que lo confirmen.
- No hay soporte declarado de generacion de texto, razonamiento, codigo ni tool calling; no debe usarse como LLM.
- El tamaño del repositorio (6,8 GB) y la dependencia de WebGPU/WebAssembly pueden limitar su uso en dispositivos moviles o navegadores sin WebGPU (el autor menciona problemas de colores con fp16 en WebGPU).
- Idiomas limitados: Kokoro y correccion gramatical solo en ingles; Piper solo en urdu; Whisper y Opus-MT cubren el resto.
- Ausencia de benchmarks y de documentacion de latencia impide garantizar SLA de produccion; se recomienda medir en el dispositivo objetivo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelda9/persona-models
- Sitio que ejecuta los modelos: https://useotools.com
- ISNet / DIS: https://github.com/xuebinqin/DIS
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN y https://huggingface.co/andraniksargsyan/migan
- big-LaMa: https://github.com/advimman/lama y https://huggingface.co/Carve/LaMa-ONNX
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM y https://huggingface.co/Acly/MobileSAM
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN , https://huggingface.co/warpstead/enhance-models , https://huggingface.co/deepghs/imgutils-models
- DDColor: https://github.com/piddnad/DDColor y https://huggingface.co/edgetools/ddcolor
- Whisper: https://github.com/openai/whisper y https://huggingface.co/onnx-community
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M y https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Piper Urdu "Fasih": https://huggingface.co/IhorShevchuk/piper-voice-ur-fasih
- Opus-MT: https://github.com/Helsinki-NLP/Opus-MT y https://huggingface.co/Xenova
