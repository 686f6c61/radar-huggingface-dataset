# nutuq-tts/Bayan-Arabic-TTS-v1.0-ONNX

## Resumen

Bayan Arabic TTS v1.0 ONNX es una exportación a formato ONNX del modelo de síntesis de voz anwar-dev/Bayan-Arabic-TTS-v1.0, un TTS en árabe basado en la arquitectura MagpieTTS de NVIDIA (NeMo). La exportación la mantiene el proyecto nutuq-tts y está pensada para ejecutarse íntegramente en el navegador del usuario mediante onnxruntime-web, sin depender de un servidor GPU. El modelo decodifica audio a 22.050 Hz con la voz «مراد» y añade marcas de tiempo por palabra derivadas de la atención del propio modelo.

La relevancia de este port es que traslada un TTS neuronal de 1,4 GB en formato .nemo a un paquete ONNX de 708 MB en fp16 (1.275 MB en fp32) que se cachea tras la primera carga y corre en WebGPU sobre hardware de consumo. En un Apple M4 Pro con Chrome alcanza un factor de tiempo real (RTF) de aproximadamente 0,95, es decir, ligeramente más rápido que tiempo real; en CPU es unas 9 veces más lento que tiempo real. Incluye además detección y regeneración automática de frases truncadas, un fallo que también aparece en la inferencia nativa de NeMo.

El modelo base es MagpieTTS, un TTS autorregresivo con códec neuronal, y este repositorio contiene únicamente los grafos ONNX y los binarios auxiliares, no los pesos originales de NeMo. La licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MagpieTTS (NVIDIA NeMo): encoder de texto, decoder autorregresivo con KV cache, transformer local con muestreo de 8 codebooks y decoder de códec neuronal |
| Parametros totales | no disponible (el repo pesa 2,4 GB; el .nemo original, 1,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (por defecto) y fp16 (variantes `_fp16` para CPU y `_fp16gpu` para WebGPU); el códec de audio siempre en fp32 |
| Idiomas soportados | árabe (ar) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | ONNX (grafos `text_encoder`, `decoder_step`, `lt_sample`, `codec_decoder`) más binarios `voice_ctx.bin` y `bos_emb.bin` |
| Frecuencia de muestreo | 22.050 Hz |
| Códec de audio | nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps |
| Timestamps por palabra | sí, derivados de la atención, precisión de ±0,1–0,2 s |
| Tamaño de descarga | 708 MB (fp16) / 1.275 MB (fp32) |
| Runtime | onnxruntime-web (WebGPU o WASM) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MagpieTTS de NVIDIA: un encoder de texto que procesa la entrada, un decoder autorregresivo que genera paso a paso tokens de audio con una caché KV persistente (igual que la ruta de inferencia cacheada de NeMo), un transformer local que muestrea los 8 codebooks del códec y un decoder de códec neuronal que reconstruye la forma de onda a 22.050 Hz. La exportación separa cada etapa en un grafo ONNX independiente (`text_encoder`, `decoder_step`, `lt_sample`, `codec_decoder`) para poder orquestarlas desde JavaScript.

El exportador verifica cada grafo contra el modelo NeMo original con una tolerancia de aproximadamente 1e-6, y el proceso debe terminar con «ALL CHECKS PASSED». El códec se ejecuta deliberadamente en WASM en fp32 para evitar artefactos de WebGPU en el audio. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO; esos detalles corresponden al modelo base anwar-dev/Bayan-Arabic-TTS-v1.0.

## Capacidades

- Síntesis de voz en árabe a partir de texto, con salida en Float32Array a 22.050 Hz.
- Generación de marcas de tiempo por palabra (`{ text, start, end }` en segundos) con precisión de ±0,1–0,2 s, útil para subtitulado y resaltado sincronizado.
- Detección automática de frases truncadas (aproximadamente 1 de cada 5 generaciones) y regeneración de las mismas.
- Ejecución en el dispositivo del usuario dentro del navegador, sin enviar texto a un servidor.
- Inferencia acelerada por WebGPU con caché KV; fallback a CPU (WASM) con rendimiento mucho menor.
- Voz única predefinida («مراد»); no se documenta clonación de voz ni selección entre múltiples hablantes.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura por voz de contenido web en árabe: el modelo se integra en una página con onnxruntime-web y sintetiza artículos o noticias en el navegador del usuario, sin coste de servidor ni envío de datos a terceros.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla basado en navegador puede usar las marcas de tiempo por palabra para resaltar el texto a medida que se locuta.
- Aprendizaje de árabe: aplicaciones educativas que necesitan pronunciación sintética y sincronización palabra a palabra para ejercicios de lectura y dictado.
- Subtitulado y alineación automática: las marcas de tiempo (±0,1–0,2 s) permiten generar subtítulos sincronizados a partir de un texto dado sin un paso separado de alineación forzada.
- Asistentes de voz en aplicaciones web progresivas: el modelo corre en el cliente, lo que permite respuestas habladas en interfaces conversacionales incluso con conectividad limitada una vez cacheado el modelo.
- Prototipado y demos de TTS en árabe: el paquete npm `nutuq` y el motor `BayanEngine` permiten montar una demo funcional en pocas líneas de JavaScript, útil para validar producto antes de invertir en infraestructura GPU.
- Preprocesado de audio para doblaje o audiolibros en árabe: generación por lotes en un servidor con NeMo y uso del port ONNX para vistas previas ligeras en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de velocidad de inferencia:

| Métrica | Valor |
|---|---|
| RTF en Apple M4 Pro con Chrome y WebGPU | ≈ 0,95 (ligeramente más rápido que tiempo real) |
| RTF en CPU | ≈ 9× más lento que tiempo real |
| Precisión del export frente a NeMo | ≈ 1e-6 |
| Precisión de marcas de tiempo por palabra | ±0,1–0,2 s |
| Tasa de frases truncadas | ~1 de cada 5, detectadas y regeneradas |

## Requisitos de hardware

- VRAM: no se especifica; el modelo se ejecuta en el navegador y consume memoria del dispositivo (los pesos fp16 ocupan 708 MB).
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome; el rendimiento medido corresponde a un Apple M4 Pro. No hay datos publicados para A100, H100 o RTX 4090.
- GPU de consumo: sí, siempre que el navegador exponga WebGPU; en CPU el modelo funciona pero a unas 9 veces más lento que tiempo real.
- Despliegue: onnxruntime-web (WebGPU o WASM) en el navegador; el paquete npm `nutuq` gestiona la carga en un Web Worker. Para servidor, la ruta nativa es NeMo con el modelo base.
- Latencia y throughput: RTF ≈ 0,95 en WebGPU (M4 Pro); sin datos para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base anwar-dev/Bayan-Arabic-TTS-v1.0 (NeMo, 1,4 GB, requiere GPU servidor) ofrece la misma calidad de audio sin las marcas de tiempo por palabra ni la ejecución en cliente. No se dispone de comparación con otros TTS en árabe (por ejemplo, variantes de XTTS o MMS-TTS) en esta información.

## Limitaciones y advertencias

- El modelo solo soporta árabe; no se documenta multilingüismo.
- Una sola voz («مراد»); no hay selección de hablante ni clonación.
- Requiere WebGPU para funcionar cerca de tiempo real; en CPU el rendimiento es unas 9 veces más lento que tiempo real.
- Aproximadamente 1 de cada 5 generaciones produce frases truncadas; el port las detecta y regenera, lo que añade latencia impredecible.
- Las marcas de tiempo tienen una precisión de ±0,1–0,2 s, insuficiente para aplicaciones que requieran alineación exacta a nivel de fonema.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- No se documentan sesgos específicos ni tasas de alucinación, pero al ser un TTS autorregresivo puede producir prosodia anómala o artefactos en entradas atípicas.
- La primera carga descarga 708 MB (fp16) o 1.275 MB (fp32); en conexiones lentas la experiencia inicial se degrada.
- El repositorio no incluye los pesos originales de NeMo ni datos de entrenamiento; para reproducir el modelo base hay que acudir a anwar-dev/Bayan-Arabic-TTS-v1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutuq-tts/Bayan-Arabic-TTS-v1.0-ONNX
- Modelo base: https://huggingface.co/anwar-dev/Bayan-Arabic-TTS-v1.0
- Demo en vivo: https://nutuq.khaledelansari.com/
- Paquete npm: https://www.npmjs.com/package/nutuq
- Motor `BayanEngine` en GitHub: https://github.com/KhaledElAnsari/nutuq/tree/main/voices/bayan/web
- Notas del port: https://github.com/KhaledElAnsari/nutuq/blob/main/voices/bayan/docs/PORT.md
- Códec de audio: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- NOTICE del proyecto: https://github.com/KhaledElAnsari/nutuq/blob/main/NOTICE.md
