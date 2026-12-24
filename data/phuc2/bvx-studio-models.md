# Phuc2/bvx-studio-models

## Resumen

`Phuc2/bvx-studio-models` es un repositorio de pesos convertidos, no un modelo entrenado desde cero. Su autor, Phuc2, redistribuye versiones optimizadas de dos familias de modelos de audio con licencia MIT para ejecución offline en BVX Studio (Windows y Android): los modelos Whisper de OpenAI en formato GGML cuantizado Q4_K y los modelos MDX-Net de separación de fuentes vocales/instrumentales de Ultimate Vocal Remover (UVR) en ONNX FP16.

La relevancia del repositorio está en la conversión, no en el entrenamiento: los Whisper (`base` y `small`) pasan de F16 a GGML_TYPE_Q4_K para habilitar repack CPU (`q4_K_8x8_q8_K` con AVX2 en Windows, `q4_K_8x4_q8_K` con NEON dotprod en Android arm64-v8a) y reducir el tamaño de descarga aproximadamente un 25 %. Los MDX-Net se convierten a FP16 con batch estático 1 y E/S FP32, lo que recorta a la mitad el tamaño y la RAM del modelo.

El repositorio ocupa 0,3 GB y combina transcripción automática de voz (pipeline declarado: automatic-speech-recognition) con separación de fuentes de audio. No hay información sobre arquitectura propia, parámetros nuevos ni datos de entrenamiento aportados por el autor: todo el rendimiento subyacente corresponde a los modelos upstream de OpenAI y UVR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) para ASR; MDX-Net (red neuronal para separación de fuentes en dominio espectral) para separación vocal/instrumental |
| Parametros totales | No disponible de forma explícita; corresponde a los pesos de Whisper base/small y a los grafos MDX-Net referenciados (n_fft=5120-7680, dim_f=2048-3072, dim_t=256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica ventana de contexto; depende de la duración de audio admitida por whisper.cpp y del tamaño de fragmento de MDX-Net) |
| Tipos de cuantizacion | GGML Q4_K para Whisper (tensores 1D LayerNorm/bias en F32, conv1/conv2 en F16); ONNX FP16 para MDX-Net con E/S FP32 |
| Idiomas soportados | No disponible en la información del repositorio (los Whisper upstream son multilingües, pero el repo no lo detalla) |
| Licencia | MIT |
| Formato de pesos | GGML `.bin` (Whisper) y ONNX `.onnx` (MDX-Net) |
| Tamaño del repositorio | 0,3 GB |
| Archivos incluidos | `whisper/ggml-small-q4_k.bin`, `whisper/ggml-base-q4_k.bin`, `mdx-fp16/UVR-MDX-NET-Voc_FT.fp16.onnx`, `mdx-fp16/UVR-MDX-NET-Inst_HQ_3.fp16.onnx`, `mdx-fp16/UVR_MDXNET_KARA_2.fp16.onnx` |

## Arquitectura y entrenamiento

Los pesos Whisper provienen de `openai/whisper` (MIT) convertidos a GGML F16 por `ggerganov/whisper.cpp` (`ggml-base.bin` y `ggml-small.bin`). Sobre esa base, el autor aplica cuantización directa a `GGML_TYPE_Q4_K` con `ggml_quantize_chunk` de whisper.cpp v1.8.3, manteniendo los tensores 1D de LayerNorm y bias en F32 y las convoluciones conv1/conv2 en F16. El objetivo es habilitar `GGML_USE_CPU_REPACK` con kernels q4_K optimizados para AVX2 (Windows) y NEON dotprod (Android `arm64-v8a`).

Los modelos MDX-Net proceden de Ultimate Vocal Remover, entrenados por el equipo UVR (Anjok07, aufr33, Kimberley Jensen y colaboradores) con la arquitectura MDX-Net de KUIELab (Kim et al., 2021). La conversión pasa pesos y operaciones internas del grafo a IEEE-754 FLOAT16 con `batch_size = 1` estático y `Cast` a FP32 en la entrada y la salida del grafo, de modo que el modelo funcione en ONNX Runtime DirectML, CPU, WebGPU y WASM. No hubo reentrenamiento de pesos ni ajuste fino en ninguno de los dos casos.

## Capacidades

- Transcripción automática de voz (ASR) con los modelos Whisper `base` y `small` en GGML Q4_K.
- Separación de fuentes: extracción de voz (modelos `Voc_FT` y `KARA_2`) y de instrumental (`Inst_HQ_3`) mediante MDX-Net FP16.
- Inferencia offline en dispositivo, sin conexión a red, pensada para escritorio Windows y Android.
- Ejecución en CPU con repack de pesos (AVX2 en x86-64, NEON dotprod en ARM64).
- Compatibilidad con múltiples backends de ONNX Runtime: DirectML, CPU, WebGPU y WASM.
- Integración con `whisper.cpp` v1.8.3 para la parte de ASR.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo "thinking".

## Casos de uso

- Transcripción offline en aplicaciones de escritorio Windows: usar los GGML Q4_K con `whisper.cpp` para transcribir notas de voz o reuniones sin enviar audio a la nube, aprovechando el kernel AVX2 y el menor tamaño de descarga.
- Transcripción en Android: el kernel `q4_K_8x4_q8_K` NEON dotprod permite ejecutar Whisper `base` o `small` en dispositivos `arm64-v8a` dentro de una app móvil, con pesos de 0,3 GB de repositorio.
- Extracción de voz para podcasts o vídeo: aplicar `UVR-MDX-NET-Voc_FT.fp16.onnx` para aislar la pista vocal antes de transcripción o doblaje, reduciendo ruido instrumental que degrada el ASR.
- Generación de pistas instrumentales (karaoke): usar `UVR_MDXNET_KARA_2.fp16.onnx`, calibrado con `n_fft=5120` y `compensate=1.065`, para separar la voz y conservar el acompañamiento en producción musical doméstica.
- Procesado de audio en navegador: el grafo ONNX con E/S FP32 y FP16 interno es compatible con WebGPU y WASM, lo que permite separar voz en una web app sin backend.
- Postproducción de audio en DirectML: ejecutar los MDX-Net FP16 en Windows sobre GPU mediante DirectML, aprovechando la reducción del 50 % de RAM del modelo frente a la versión FP32.
- Pipeline de accesibilidad: combinar transcripción Whisper con separación vocal previa para subtitulado automático de contenido con música de fondo, en local y con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta métricas de WER, SDR ni latencia; el rendimiento corresponde a los modelos upstream (Whisper base/small y MDX-Net de UVR) cuyos benchmarks no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. El repositorio indica una reducción de alrededor del 25 % de tamaño de descarga en Whisper Q4_K y del 50 % de tamaño y RAM en MDX-Net FP16 respecto a FP32.
- GPU recomendadas: no disponible; el diseño prioriza ejecución en CPU (AVX2 en Windows, NEON dotprod en Android) y en ONNX Runtime DirectML en Windows.
- Cabe en GPU de consumo: no disponible como dato cerrado; los modelos Whisper `base` y `small` en Q4_K y los MDX-Net en FP16 con batch 1 son de tamaño reducido, pero no se publican requisitos de VRAM mínimos.
- Opciones de despliegue: `whisper.cpp` v1.8.3 para los GGML; ONNX Runtime con DirectML, CPU, WebGPU o WASM para los MDX-Net; integración prevista en BVX Studio (Windows y Android).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Tamaño/contexto | Disponibilidad |
|---|---|---|---|---|---|
| Phuc2/bvx-studio-models | Conversión de Whisper GGML Q4_K y MDX-Net ONNX FP16 | GGML `.bin`, ONNX `.onnx` | MIT | 0,3 GB de repositorio; contexto no disponible | Hugging Face (0 descargas, 0 likes) |
| openai/whisper (upstream) | ASR transformer encoder-decoder | PyTorch safetensors/checkpoints | MIT | Tamaños base/small/etc.; contexto no disponible en la información | Hugging Face, ampliamente usado |
| ggerganov/whisper.cpp | Conversión GGML de Whisper | GGML `.bin` | MIT | Mismos pesos que Whisper en formatos F16/cuantizados | Hugging Face (`ggerganov/whisper.cpp`) |
| TRvlvr/model_repo (UVR) | Separación de fuentes MDX-Net | Checkpoints FP32 | MIT | Pesos canónicos FP32 de UVR | GitHub Releases (`all_public_uvr_models`) |
| Politrees/UVR_resources | Espejo de modelos UVR | Varios | MIT | Pesos UVR | Hugging Face |

La diferencia principal de `bvx-studio-models` frente a los upstream es el formato y la cuantización orientados a inferencia en dispositivo (Q4_K para Whisper, FP16 con E/S FP32 para MDX-Net), no el rendimiento de los modelos.

## Limitaciones y advertencias

- No es un modelo nuevo: son conversiones de formato, por lo que hereda todas las limitaciones de Whisper y de MDX-Net (alucinaciones en ASR con silencios o ruido, artefactos de separación en mezclas complejas).
- El repositorio no publica benchmarks ni evaluaciones propias; no hay evidencia en la información proporcionada de que la cuantización Q4_K o el FP16 degraden o mantengan la calidad respecto a F16/FP32.
- No se especifican los idiomas soportados ni la ventana de contexto efectiva en el repositorio.
- La licencia MIT es permisiva y permite uso comercial, pero obliga a mantener el aviso de copyright y las atribuciones a OpenAI y a los desarrolladores de UVR.
- El pipeline declarado en Hugging Face es `automatic-speech-recognition`, aunque el repositorio también contiene modelos de separación de fuentes; los consumidores deben seleccionar el archivo adecuado.
- Repositorio sin descargas ni likes en el momento de la consulta; sin mantenimiento comunitario demostrado.
- La cuantización Q4_K depende de kernels específicos (AVX2, NEON dotprod); en CPU sin esas instrucciones el rendimiento puede degradarse o requerir rutas alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Phuc2/bvx-studio-models
- Repositorio upstream Whisper: https://huggingface.co/openai/whisper
- Conversiones GGML de Whisper.cpp (fuente citada): https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Repositorio de modelos UVR (FP32 canónico): https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models
- Espejo de recursos UVR: https://huggingface.co/Politrees/UVR_resources/tree/929e057b81aa49bc2e6490bef8671f47b2c120f6
- Referencia de arquitectura MDX-Net: Kim et al., 2021 (KUIELab); no se proporciona enlace directo en la información disponible.
