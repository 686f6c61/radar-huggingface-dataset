# wittgensteinien/Voxtral-Mini-4B-Realtime-2602-ANE-pal4

## Resumen

Voxtral-Mini-4B-Realtime-2602-ANE-pal4 es una conversión comunitaria de los pesos de Voxtral Mini 4B Realtime de Mistral AI al formato Apple Core AI (`.aimodel`), empaquetados para ejecutarse sobre la Apple Neural Engine (ANE) en Apple Silicon. El objetivo es doble: transcripción de voz en tiempo real desde micrófono y transcripción offline rápida, sin dependencia de la nube y con una carga de GPU inferior al 0,2 %. Lo publica el usuario `wittgensteinien` con licencia Apache-2.0 y está etiquetado como `automatic-speech-recognition`, `streaming`, `apple-neural-engine` y `palettization`.

La base es Voxtral Mini 4B Realtime, un modelo de Mistral AI de aproximadamente 4.000 millones de parámetros y arquitectura encoder-decodificador orientada a audio y ASR en streaming, con 13 idiomas declarados. La conversión aplica palettización de 4 bits (pal4) y cuantización mixta de 4/6 bits en el decoder, con un tamaño total de repositorio de 10,4 GB repartido en dos perfiles: `streaming` (3,04 GiB) y `offline` (6,63 GiB). Es relevante ahora porque permite ejecutar localmente un modelo de ASR multilingüe de 4B en un portátil con chip Apple M, abriendo casos de privacidad y baja latencia que antes exigían GPU o servicio cloud.

El proyecto es independiente, no está afiliado a Mistral AI ni a Apple, y sus benchmarks se han validado en un MacBook Pro con M1 Pro y macOS 27.2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Voxtral Mini 4B Realtime (encoder-decodificador para audio/ASR en streaming), exportada al formato Apple Core AI (`.aimodel`) |
| Parametros totales | ~4B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | Ventana de atencion deslizante de ~41 s en modo streaming; en offline se recomienda VAD para ficheros largos |
| Tipos de cuantizacion | Palettizacion 4-bit (pal4) y cuantizacion mixta 4/6-bit en el decoder (`streaming/decoder/chunk{0,1}`) |
| Idiomas soportados | 13: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, arabe, hindi, ruso, chino, japones y coreano |
| Licencia | Apache-2.0 (pesos derivados de Mistral AI); avisos BSD-3-Clause (Apple Core AI) y MIT (`kmeans1d`) en `licenses/` |
| Formato de pesos | `.aimodel` (Apple Core AI), `embed_tokens.fp16.npy`, configs y tokenizer; libreria `coreai` |

## Arquitectura y entrenamiento

El modelo es una exportación de Voxtral Mini 4B Realtime de Mistral AI, orientada a reconocimiento automatico del habla con soporte de streaming. La arquitectura es de tipo encoder-decodificador adaptada a audio: un encoder de audio y un decoder de lenguaje, repartidos en la release en varios bundles `.aimodel` (`encoder`, `decoder`, `lmhead`). La versión publicada aquí aplica una palettización agresiva (4 bits) con cuantización mixta 4/6 bits en el decoder, más `embed_tokens.fp16.npy` en semi-precisión para la tabla de embeddings. El modo offline incorpora dos encoders (`encoder1600`, `encoder3000`) que probablemente corresponden a distintos tamaños de chunk de audio, aunque no se detalla su funcionamiento interno.

No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO. Lo que sí se documenta es la ingeniería de la conversión a ANE: la build `v0.2.0` se apoya en un `manifest.json` con SHA256 fijado (`8728cb0dbd32cad6c8bb86aef8594bb12dd840cc3d3c215f87f3bb27e46f84af`), 32 ficheros verificados en 9 bundles `.aimodel`, proveniencia exacta del commit del modelo base (`8160ae27...`) y una ventana de atencion en streaming de ~41 s de rolling attention.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingüe en 13 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, árabe, hindi, ruso, chino, japonés y coreano.
- Transcripción en streaming de audio procedente de micrófono en tiempo real, con pasos de 80 ms de audio.
- Transcripción offline por lotes (batch) con soporte de detección de actividad de voz (VAD) para ficheros largos.
- Ejecución local en Apple Silicon sobre la Apple Neural Engine, sin cloud y con carga de GPU inferior al 0,2 %.
- Transcodificación y soporte de WAV para streaming, según la documentación del repositorio GitHub.
- Exportación reproducible desde el modelo base de Mistral (scripts de re-exportación mencionados en el README).
- No consta soporte de tool calling, agentes, visión ni audio-output en la información disponible.

## Casos de uso

- Dictado en tiempo real en macOS: usar `runtime/streaming_micro.py` para transcribir dictado libre en 13 idiomas sobre el micrófono del Mac, con latencia de 76 ms por paso de 80 ms de audio (0,95× tiempo real).
- Transcripción offline de reuniones: ejecutar el perfil `offline` con VAD sobre grabaciones largas, aprovechando la mejora de 3,51× a 4,56× en velocidad frente a PyTorch MPS FP16 y el ahorro energético del 91–93 %.
- Subtitulado local de contenido en varios idiomas: transcribir vídeos o podcasts en franja horaria sin subir datos a servicios cloud, usando la ventana de streaming de ~41 s para segmentar la salida.
- Sistemas de notas y toma de actas privadas: integrar el perfil streaming en apps de gestión de conocimiento en un entorno corporativo donde la privacidad del audio es requisito, dado que no sale tráfico a la red.
- Automatización de transcripción en BG en estudios de edición: procesar lotes de ficheros WAV de forma programática con el modo offline y VAD, dejando libre la GPU del sistema.
- Investigación y evaluación de ASR multilingüe: usar los bundles `encoder1600`/`encoder3000` y los scripts de re-exportación para comparar configuraciones de chunk y cuantización sobre FLEURS o corpus propios.

## Benchmarks y rendimiento

Los datos publicados provienen de la build `v0.2.0` en un MacBook Pro M1 Pro con macOS 27.2.1. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

| Metrica | Resultado |
|---|---|
| Streaming realtime | 76 ms/paso por paso de 80 ms (0,95× tiempo real) frente a 162 ms/paso (2,03× más lento que tiempo real) con PyTorch MPS FP16 |
| WER en micrófono bilingüe | 1,3 % |
| WER mediana en FLEURS | 5,8 % en 40 clips (32/40 igualan o superan FP16) |
| Offline frente a PyTorch MPS FP16 | 3,51× a 4,56× más rápido |
| Energía estimada del sistema | ~2 W y <0,2 % de GPU frente a ~7 W y ~60 % de GPU con FP16; ahorro del 91–93 % |

Los benchmarks cubren inglés y francés; el resto de idiomas declarados no tiene resultados publicados en esta build.

## Requisitos de hardware

- Apple Silicon obligatorio, con macOS 27 o superior y Python 3.11 (el proyecto usa `uv` y requiere `ffmpeg` para microphone live).
- Tamaño de descarga: 3,04 GiB para el perfil `streaming` y 6,63 GiB para el perfil `offline`. El repositorio completo ocupa 10,4 GB.
- Memoria y almacenamiento: está diseñado para ejecutarse en la Apple Neural Engine; no se han publicado cifras de VRAM/RAM mínima ni de configuración concreta más allá del M1 Pro validado.
- GPU dedicadas (NVIDIA, AMD) no aplican: el artefacto es específico de ANE.
- Opciones de despliegue: solo Core AI (`coreai`), con los scripts del repositorio `wittgensteinien/voxtral-ane`. No consta empaquetado GGUF, Ollama, vLLM, llama.cpp ni TGI.
- Latencia y throughput medidos (M1 Pro): 76 ms por paso de 80 ms en streaming y speedup de 3,51–4,56× frente a PyTorch MPS FP16 en offline. No hay datos de throughput en palabras por segundo.
- Nota de uso: evitar ejecuciones concurrentes en la ANE.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones cuantitativas con modelos alternativos de ASR de tamaño similar (por ejemplo, Whisper de Open AI, Parakeet u otros modelos de la familia Voxtral). A nivel estructural puede señalarse:

| Criterio | Voxtral-Mini-4B-Realtime-2602-ANE-pal4 | Voxtral Mini 4B Realtime (base, FP16) |
|---|---|---|
| Parametros | ~4B | ~4B |
| Formato | `.aimodel` con palettización 4-bit y mixta 4/6-bit | pesos PyTorch originales |
| Hardware objetivo | Apple Neural Engine (macOS 27+) | GPU/MPS PyTorch |
| Streaming | 76 ms/paso (0,95× tiempo real) | 162 ms/paso (2,03× tiempo real) en M1 Pro |
| Licencia | Apache-2.0 | Apache-2.0 (modelo base) |

No consta disponibilidad de comparaciones con otros modelos de ASR en la documentación ofrecida.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 27+ y la librería `coreai`; no es portable a GPU NVIDIA ni a Linux/Windows.
- La ventana de atencion en streaming es de ~41 s; para ficheros largos debe usarse el modo offline con VAD. Sin esa segmentación, el rendimiento fuera de ventana no está garantizado.
- No se recomienda ejecutar varias instancias concurrentes sobre la ANE; el comportamiento bajo concurrencia no está documentado.
- Los benchmarks publicados solo cubren inglés y francés; aunque el modelo declara 13 idiomas, no hay evaluación local del resto (español, árabe, hindi, ruso, chino, etc.).
- La cuantización pal4 y la mixta 4/6-bit pueden introducir degradaciones frente a FP16; según el autor, 32/40 clips de FLEURS igualan o superan FP16, lo que implica que 8/40 no lo hacen. En 1,3 % de WER en micrófono, el margen absoluto es pequeño y conviene validar en el dominio propio.
- La latencia medida (76 ms/paso) está cerca del límite real-time (80 ms); cualquier carga concurrente en el chip puede desencadenar caídas por debajo de tiempo real.
- Cualquier redistribución debe mantener los avisos de Apache-2.0 (Mistral AI), BSD-3-Clause (Apple Core AI) y MIT (`kmeans1d`).
- Es un proyecto comunitario independiente: no cuenta con soporte oficial de Mistral AI ni de Apple, y la build `v0.2.0` está validada únicamente en un M1 Pro con macOS 27.2.1.
- Aunque la licencia Apache-2.0 permite uso comercial, la responsabilidad del cumplimiento de las condiciones del modelo base de Mistral recae en quien despliegue el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wittgensteinien/Voxtral-Mini-4B-Realtime-2602-ANE-pal4
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Repositorio GitHub (codigo y documentacion): https://github.com/wittgensteinien/voxtral-ane
- Guia de streaming (v0.2.0): https://github.com/wittgensteinien/voxtral-ane/blob/v0.2.0/docs/current/STREAMING.md
- Benchmarks GPU vs ANE (v0.2.0): https://github.com/wittgensteinien/voxtral-ane/blob/v0.2.0/benchmarks/release/gpu-vs-ane-v5/summary.md
