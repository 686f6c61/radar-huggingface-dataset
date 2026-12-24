# Tinigon/vieneu-tts-we

## Resumen

VieNeu-TTS v3 (empaquetado como vieneu-tts-we por Tinigon) es un sistema de síntesis de voz (text-to-speech) en vietnamita, empaquetado específicamente para ejecutarse íntegramente en un navegador web mediante ONNX Runtime Web y WebAssembly. Agrupa dos variantes de los modelos originales VieNeu-TTS v3 Turbo y VieNeu-TTS v3 Nano, junto con el codificador de audio MOSS-Audio-Tokenizer-Nano-ONNX, el módulo de normalización de texto y grafema-a-fonema sea-g2p, un codificador de altavoz y un denoiser para clonación de voz.

El repositorio no entrena ningún modelo nuevo: redistribuye pesos upstream bajo licencia Apache-2.0 con conversiones a float16, ficheros de datos externos y compilación de sea-g2p a wasm32. El tamaño del repo es de 0,6 GB, con variantes en f16 e int8 para distintos perfiles de despliegue (escritorio y móvil).

Su relevancia radica en que permite TTS vietnamita de calidad con clonación de voz sin backend, sin GPU y sin enviar datos a servidores, algo poco común para modelos con codec neuronal y clonación de altavoz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal con codec de audio (MOSS-Audio-Tokenizer-Nano-ONNX), text encoder, duration predictor, vector estimator, denoiser y speaker encoder; grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (repo principal), int8 (variante turbo-int8), float32 (embeddings text_emb.f32 y xvec.f32) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (.onnx + .f16/.f32/.data), wasm, json, dictz |

## Arquitectura y entrenamiento

El paquete combina dos pipelines. La variante Turbo incluye un backbone autoregresivo con prefill y decode step separados (`vieneu_prefill.onnx`, `vieneu_decode_step.onnx`), cabezas acústicas (`vieneu_acoustic_cached.onnx` con cinco nodos añadidos —Gather de la última posición y MatMul con la tabla de embeddings del codebook— para calcular logits por codebook en navegador), tabla de embeddings, voces predefinidas en `voices.json`, denoiser, speaker encoder y el decodificador/codificador MOSS-Audio-Tokenizer-Nano. La variante Nano reconstruye un pipeline más ligero con text encoder, duration predictor, vector estimator, codec decoder y voces predefinidas en una tabla float16 (192 valores de speaker + 50×256 de estilo por voz, más una voz nula para classifier-free guidance).

El repositorio no reporta datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) porque el autor de este paquete no ha reentrenado nada: solo ha realizado conversiones numéricas (float16 en lugar de float32, con una pérdida indicada de −35 a −45 dB en la salida del Nano frente a upstream), externalización de tensores grandes, compilación de sea-g2p 0.10.0 a wasm32-unknown-unknown con parche para diccionario en bytes y empaquetado de configuraciones (`nano/config.json`, `v1/manifest.json` con SHA-256 por fichero).

## Capacidades

- Síntesis de voz en vietnamita desde texto, con normalización y grafema-a-fonema mediante sea-g2p.
- Varias voces predefinidas en `voices.json` (Turbo) y tabla de voces en `nano/voices.f16`, incluyendo una voz nula para classifier-free guidance.
- Clonación de voz: el paquete incluye `denoiser.onnx`, `speaker_encoder.onnx` y `moss_audio_tokenizer_encode.onnx`, lo que permite condicionar la síntesis con una referencia de altavoz.
- Ejecución íntegra en navegador con onnxruntime-web sobre WebAssembly, sin backend.
- Variante int8 del backbone preparada para la app móvil.
- Control de pasos de inferencia y ajuste de estilo por voz (los 50×256 valores de estilo por altavoz en el Nano).
- No dispone de visión, tool calling, razonamiento o capacidades multilingües: solo vietnamita.

## Casos de uso

- Lectura de artículos o correos en vietnamita desde el propio navegador: integración de onnxruntime-web en una extensión o web app para leer contenido seleccionado sin enviar texto a un servidor.
- Accesibilidad web en vietnamita: botón de lectura para usuarios con discapacidad visual o dislexia usando las voces predefinidas y el tamaño reducido del pack.
- Aplicaciones móviles offline: la variante `turbo-int8` con backbone int8 está pensada para empaquetarse en una app móvil, útil para guías turísticas o asistentes sin conectividad en vietnamita.
- Clonación de voz para doblaje de demostraciones o vídeos cortos: usando `speaker_encoder` y `denoiser` para condicionar una voz concreta a partir de una muestra.
- Prototipado rápido de interfaces conversacionales en vietnamita: como TTS local en un frontend para PRs de demo, sin levantar servicios backend.
- Sistemas de lectura en kioscos o terminales web: ejecución en cliente reduce coste de infraestructura y evita requisitos de GPU en servidor.
- Investigación en TTS vietnamita: base reproducible para comparar variantes Turbo frente a Nano, medir impacto de float16 frente a int8 e inspeccionar grafos ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado es la diferencia de salida del Nano tras redondeo float16: aproximadamente −35 a −45 dB frente a los pesos float32 upstream sobre el mismo ruido.

## Requisitos de hardware

- Inferencia en CPU del navegador vía WebAssembly: no requiere GPU; el rendimiento depende del dispositivo cliente.
- Tamaño del repo de 0,6 GB; la variante float16 reduce aproximadamente a la mitad la descarga frente a float32.
- Ejecución típica en ordenadores de escritorio, portátiles y móviles modernos con soporte WebAssembly; no se facilita cifra de VRAM ni de RAM pico.
- Opciones de despliegue: onnxruntime-web (WebAssembly) en navegador; backends Python estándar usando los ONNX upstream (no detallados en el repositorio); la variante int8 puede desplegarse en runtimes ONNX móviles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tinigon/vieneu-tts-we (este paquete) | no disponible | no disponible | vietnamita | Apache-2.0 | ONNX en navegador (onnxruntime-web) + int8 móvil |
| VieNeu-TTS v3 Turbo (upstream, pnnbao-ump) | no disponible | no disponible | vietnamita | Apache-2.0 | ONNX upstream |
| VieNeu-TTS v3 Nano (upstream, pnnbao-ump) | no disponible | no disponible | vietnamita | Apache-2.0 | ONNX upstream |
| MOSS-Audio-Tokenizer-Nano-ONNX (upstream, OpenMOSS-Team) | no disponible | no disponible | codec audio | Apache-2.0 | ONNX solo codec |

La diferencia clave de este paquete frente a los upstream es el empaquetado para navegador (f16 con datos externos, backbone int8, sea-g2p en wasm, manifiesto SHA-256). No se han publicado datos comparativos de calidad (MOS, RTF) en la información disponible.

## Limitaciones y advertencias

- Solo soporta vietnamita; no hay cobertura multilingüe.
- El autor advierte que la conversión a float16 del Nano introduce una degradación medible (−35 a −45 dB) respecto a los pesos originales float32.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia de los modelos upstream (también Apache-2.0 según el repositorio) y de sea-g2p.
- Repositorio con 0 descargas y actualización reciente (diciembre de 2026): madurez y soporte no demostrados en producción.
- La clonación de voz plantea riesgos de uso indebido (suplantación); no se documentan mecanismos de consentimiento o marcas de agua.
- El tamaño del repo (0,6 GB) y los datos externos pueden complicar el empaquetado y la caché en navegador.
- No hay métricas publicadas de latencia, MOS ni comparativas; la calidad percibida no está cuantificada.
- Dependencia de WebAssembly y onnxruntime-web: navegadores sin soporte WASM adecuado o con políticas restrictivas de memoria pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/Tinigon/vieneu-tts-we
- VieNeu-TTS v3 Turbo (upstream): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- VieNeu-TTS v3 Nano (upstream): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
- Repositorio VieNeu-TTS: https://github.com/pnnbao97/VieNeu-TTS
- MOSS-Audio-Tokenizer-Nano-ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- sea-g2p: https://github.com/pnnbao97/sea-g2p
