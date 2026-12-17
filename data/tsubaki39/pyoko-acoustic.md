# tsubaki39/pyoko-acoustic

## Resumen

Pyoko Acoustic Frontend (PYKO v1) es un modelo acústico compacto de ~1,17 MiB desarrollado por tsubaki39 para lip-sync en tiempo real. Se trata de una red causal SwiGLU-TCN de cinco bloques y 192 canales que, a partir de audio de entrada, predice visemas (cinco vocales A, I, U, E, O), cierre labial, voz, acento y respiración. No es un modelo de lenguaje ni un sistema de reconocimiento de voz: es un frontend acústico especializado en sincronización labial para avatares 3D (VRM) y personajes Live2D.

Su relevancia radica en que funciona íntegramente en CPU mediante los runtimes Rust y WebAssembly de Pyoko, sin dependencias de frameworks de machine learning, con una ventana de anticipación de 30 ms y un campo receptivo de 630 ms. El modelo está cuantizado a int8 con agrupación de 32, lo que permite integrarlo en aplicaciones de escritorio y navegador con un coste de memoria mínimo. Soporta mandarín, japonés e inglés, y se distribuye bajo licencia MIT (la model card indica también Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN causal SwiGLU de 5 bloques, 192 canales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (campo receptivo de 630 ms, lookahead de 30 ms) |
| Tipos de cuantizacion | int8 con agrupacion de 32 (group-32 int8) |
| Idiomas soportados | zh, ja, en |
| Licencia | MIT (la model card indica MIT OR Apache-2.0) |
| Formato de pesos | PYKO v1 (archivo `acoustic.pyk`, ~1,17 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional temporal (TCN) causal con activaciones SwiGLU, formada por cinco bloques y 192 canales. El diseño causal con lookahead de 30 ms y campo receptivo de 630 ms está optimizado para streaming de audio en tiempo real: la salida se genera con latencia mínima mientras se mantiene suficiente contexto acústico para inferir visemas estables. El archivo de pesos cuantizado a int8 ocupa aproximadamente 1,17 MiB.

El entrenamiento se realizó mediante alineamiento forzado CTC, destilación de profesores y mezcla de ruido con `musan-noise`, usando `pyoko-c` para garantizar paridad de características con la implementación en Rust. Los datos cubren mandarín (THCHS-30, AISHELL-3, CSEMOTIONS, Common Voice 17.0 zh-CN), japonés (Common Voice 8.0 y 17.0 JA, AItuber-Persona-Voices-JA) e inglés (LibriSpeech, VCTK, LAION Character Voices, Common Voice 1.0 EN). El alineamiento se apoyó en profesores fonéticos como wav2vec2-lv-60-espeak-cv-ft, g2pW, japanese-hubert-base-phoneme-ctc-v2, pyopenjtalk-plus, hubert-base-phoneme-en y cmudict-espeak-ipa.

## Capacidades

- Predicción de visemas: cinco vocales (A, I, U, E, O) más cierre labial, voz, acento y respiración.
- Sincronización labial en tiempo real con 30 ms de lookahead y campo receptivo de 630 ms.
- Inferencia en CPU sin dependencias de frameworks de ML, mediante runtimes Rust y WebAssembly.
- Soporte multilingüe en mandarín, japonés e inglés.
- Integración en avatares VRM y personajes Live2D.
- Carga de pesos desde bytes en tiempo de ejecución (`LipSync::with_weights`), CLI offline (`--weights`), ABI de C (`PyokoConfig.weights`) y SDK web (`{ weights }`).
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades de agente.

## Casos de uso

- Avatares virtuales en tiempo real: el modelo consume audio mono de un único hablante y produce visemas con 30 ms de anticipación, lo que permite animar bocas de personajes VRM o Live2D en aplicaciones de escritorio con latencia imperceptible.
- VTubers y streaming interactivo: al ejecutarse en CPU vía Rust o WASM, puede integrarse en el pipeline de captura de audio del stream sin competir por la GPU con el renderizado del avatar.
- Aplicaciones web de lip-sync: el runtime WebAssembly permite ejecutar el modelo directamente en el navegador, habilitando avatares animados en páginas web sin backend de inferencia.
- Videojuegos y motores de diálogo: el archivo de 1,17 MiB y la ausencia de dependencias de ML facilitan su empaquetado en builds de juego para sincronizar voces de personajes con sus modelos 3D.
- Doblaje y localización de contenido: el soporte de mandarín, japonés e inglés permite generar visemas coherentes para voces en esos tres idiomas en pipelines de postproducción.
- Asistentes conversacionales con personaje: combinado con un TTS, el modelo aporta la capa de sincronización labial para asistentes con representación visual, ejecutándose en el dispositivo del usuario.
- Herramientas de accesibilidad y educación: avatares que articulan visualmente el habla en aplicaciones de aprendizaje de idiomas o comunicación aumentativa, con despliegue ligero en equipos sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre particiones de validación disjuntas por hablante/persona y holdouts zero-shot de `google/fleurs`, frente a una línea base de peso cero (`Dsp`):

| Benchmark | Vowel Acc (Micro / Dsp) | Macro F1 | Voice Acc |
|---|---|---|---|
| Mandarín (thchs30, aishell3_zh, csemotions_zh, cv17_zh) | 80,2–91,9 % / 46,4–54,1 % | 78,2–91,1 % | 95,0–96,9 % |
| Japonés (cv17_ja, aituber_ja) | 86,3–89,5 % / 40,2–51,7 % | 84,9–88,7 % | 97,6–97,9 % |
| Inglés (librispeech, cv1, vctk, character) | 69,8–82,8 % / 43,5–48,8 % | 68,1–81,8 % | 95,2–96,4 % |
| FLEURS zero-shot (zh, ja, en) | 67,2–80,9 % / 45,1–54,8 % | 64,8–79,4 % | 78,2–96,4 % |
| Ruido negativo (musan_noise_neg) | — | — | 95,7 % (4,3 % FVR) |

Los resultados completos por corpus, matrices de confusión y revisiones fijadas de los datasets están en `metrics.json` del repositorio.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU. El archivo de pesos ocupa ~1,17 MiB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier equipo consumer, incluidos dispositivos embebidos y navegadores.
- Opciones de despliegue: runtime Rust de Pyoko, runtime WebAssembly, CLI offline (`--weights`), ABI de C (`pyoko_create`) y SDK web.
- Latencia y throughput: lookahead de 30 ms y campo receptivo de 630 ms; no se publican cifras de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. Los modelos de lip-sync habituales (por ejemplo, soluciones basadas en redes más grandes o pipelines de visión por computador) no aparecen referenciados en la model card, por lo que no se dispone de datos comparativos de parámetros, contexto, rendimiento o licencia frente a alternativas.

## Limitaciones y advertencias

- Diseñado para voz mono de un único hablante; no funciona con mezclas multi-hablante.
- No es un sistema de transcripción ni de reconocimiento de voz: solo predice visemas y atributos acústicos.
- El rendimiento en inglés es inferior al de mandarín y japonés (vowel accuracy de 69,8–82,8 % frente a 80,2–91,9 % en mandarín).
- En evaluación zero-shot con FLEURS la precisión de voz cae hasta 78,2 %, lo que indica degradación con voces fuera de dominio.
- El modelo se entrenó con profesores CTC débiles y objetivos de tramos fonéticos, lo que puede introducir errores sistemáticos en visemas.
- Licencia MIT (la model card menciona MIT OR Apache-2.0); los datasets y profesores de alineamiento conservan sus licencias propias (Apache-2.0, CC0-1.0, CC-BY-4.0, BSD-2-Clause, Public Domain / CC-BY-3.0), que deben respetarse en redistribuciones.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar publicados o indexados correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/tsubaki39/pyoko-acoustic
- Métricas completas: metrics.json (referenciado en la model card, dentro del repositorio)
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/changelinglab/thchs30-segment
  - https://huggingface.co/datasets/AISHELL/AISHELL-3
  - https://huggingface.co/datasets/ATH-MaaS/CSEMOTIONS
  - https://huggingface.co/datasets/masuidrive/cv-corpus-17.0-zh-CN-client_id-grouped
  - https://huggingface.co/datasets/japanese-asr/ja_asr.common_voice_8_0
  - https://huggingface.co/datasets/masuidrive/cv-corpus-17.0-ja-client_id-grouped
  - https://huggingface.co/datasets/kizuna-intelligence/AItuber-Persona-Voices-JA
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/saeedzou/vctk-16khz
  - https://huggingface.co/datasets/laion/character-voices
  - https://huggingface.co/datasets/masuidrive/cv-corpus-1.0-en-client_id-grouped
  - https://huggingface.co/datasets/bilguun/musan-noise
  - https://huggingface.co/datasets/google/fleurs
- Profesores de alineamiento:
  - https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
  - https://huggingface.co/YC-Chen/g2pW
  - https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v2
  - https://huggingface.co/Peacockery/hubert-base-phoneme-en
  - https://huggingface.co/datasets/acojaco/cmudict-espeak-ipa
