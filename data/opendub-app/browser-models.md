# opendub-app/browser-models

## Resumen

`opendub-app/browser-models` no es un modelo de IA en el sentido habitual, sino un repositorio agregador de modelos ONNX empaquetados para su ejecución en el navegador mediante transformers.js. Lo mantiene el proyecto OpenDub, una aplicación que realiza reconocimiento de voz, traducción, síntesis de voz, embeddings de hablante y separación vocal directamente en el dispositivo del usuario, sin enviar audio a servidores externos. El repositorio copia, byte a byte, los ficheros que la aplicación descarga en tiempo de ejecución, preservando la ruta original de cada modelo y su licencia de origen.

El contenido abarca varias familias: cuatro variantes de Whisper (small, base y sus versiones en inglés, con marcas de tiempo), más de veinte pares de traducción Opus-MT (entre ellos en-es, es-en, en-de, en-fr, en-zh y en-ar), varios motores TTS (Supertonic, Kokoro, MeloTTS y Piper), modelos de embeddings de hablante y Demucs para separación vocal. El tamaño total del repositorio es de 6,1 GB, repartido entre ficheros individuales que van desde los 29 MB de Kokoro int8 hasta los 254 MB de los pares Opus-MT más pesados.

La relevancia de este repositorio es práctica: permite a desarrolladores web desplegar un pipeline completo de doblaje o transcripción multilingüe en el cliente, con modelos que caben en memoria del navegador y se ejecutan sobre WebGPU o WASM. No hay un modelo entrenado por el autor; la ficha describe, por tanto, el conjunto empaquetado y sus componentes, no una arquitectura única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: Whisper (encoder-decoder transformer), Opus-MT (transformer seq2seq), VITS/MeloTTS, Kokoro (TTS), Supertonic (TTS), Demucs (CNN/U-Net para separacion), embeddings de hablante |
| Parametros totales | No disponible (depende de cada submodelo; Whisper small ~244 M, Whisper base ~74 M, Kokoro-82M ~82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma agregada; Whisper procesa ventanas de 30 s de audio |
| Tipos de cuantizacion | ONNX; Kokoro en int8, resto en precision original del repo de origen (mayoritariamente fp32/fp16) |
| Idiomas soportados | Multiples: arabe, aleman, ingles, espanol, frances, ruso, chino, italiano, japones, vietnamita, hindi, indonesio, coreano, tailandes (via pares Opus-MT); Whisper multilingue en small/base |
| Licencia | `other` / `various`: cada submodelo conserva su licencia (apache-2.0, cc-by-4.0, mit, openrail) |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio. Cada componente es una copia identica del fichero publicado en su repositorio de origen, con la revision indicada en la model card y verificable mediante el SHA-256 listado en `sources.json`. La unica transformacion es la conversion a ONNX realizada por los repositorios intermedios (`onnx-community`, `Xenova`, `csukuangfj`), que permite ejecutar la inferencia en transformers.js sobre WebAssembly o WebGPU.

Los componentes tecnicos principales son: Whisper de OpenAI para ASR, con variantes `small` y `base` (esta ultima con marcas de tiempo) y versiones solo en ingles; Opus-MT de Helsinki-NLP para traduccion neuronal por pares de idiomas; Kokoro-82M, MeloTTS y Supertonic para sintesis de voz; Demucs para separacion de fuentes; y modelos de embeddings de hablante para diarizacion o verificacion de voz. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, RLHF/DPO ni innovaciones propias del autor del repositorio.

## Capacidades

- Reconocimiento automatico de voz (ASR) multilingue con Whisper small y base, incluyendo marcas de tiempo por segmento.
- Transcripcion en ingles con las variantes `.en` de Whisper.
- Traduccion automatica por pares de idiomas con Opus-MT: en-es, es-en, en-de, de-en, en-fr, fr-en, en-zh, zh-en, en-ar, ar-en, en-ru, ru-en, en-it, it-en, en-ja, ja-en, en-vi, vi-en, en-hi, hi-en, en-id, id-en, en-ko, ko-en, en-th, th-en y en-mul.
- Sintesis de voz (TTS) con Supertonic, Kokoro (int8 multilingue), MeloTTS (zh/en) y Piper.
- Embeddings de hablante para identificacion o verificacion de voz.
- Separacion vocal e instrumental con Demucs.
- Ejecucion en el navegador del cliente, sin envio de audio a servidores.
- Integracion con el ecosistema transformers.js (pipeline de audio y texto).

## Casos de uso

- Doblaje de video en el navegador: el pipeline encadena Whisper para transcribir, Opus-MT para traducir y un motor TTS para generar la voz, todo en el cliente; adecuado para privacidad y para evitar costes de inferencia en servidor.
- Subtitulado automatico multilingue: Whisper con marcas de tiempo genera segmentos alineados que pueden exportarse a SRT o VTT sin salir del navegador.
- Traduccion de documentos o chats de texto: los pares Opus-MT permiten traduccion bidireccional entre ingles y una docena de idiomas con modelos de 100-300 MB, ligeros para cargar bajo demanda.
- Accesibilidad: lectura en voz alta de contenido web mediante Kokoro o MeloTTS, con voces multilingues y modelos de menos de 300 MB.
- Diarizacion y verificacion de hablante: los embeddings de hablante permiten separar interlocutores en una grabacion o comprobar identidad en una app de notas de voz.
- Karaoke o edicion de audio: Demucs separa voz e instrumental para remezclas o para aislar la pista vocal antes de transcribir.
- Prototipado rapido de apps de voz: al estar en formato ONNX y transformers.js, un desarrollador puede integrar ASR, traduccion y TTS con pocas lineas de JavaScript y sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas WER, BLEU ni MOS para los submodelos empaquetados.

## Requisitos de hardware

- Al ejecutarse en el navegador, el requisito es memoria RAM/VRAM del cliente, no de un servidor.
- Whisper small (253 MB) y base (81 MB) caben en cualquier equipo moderno; la inferencia en WebGPU acelera notablemente frente a WASM.
- Kokoro int8 (29 MB) es el componente mas ligero y apto para dispositivos moviles.
- Opus-MT (100-300 MB por par) se carga bajo demanda; conviene cargar solo el par necesario.
- Demucs y los embeddings de hablante requieren mas memoria; se recomienda WebGPU o equipos de escritorio.
- Opciones de despliegue: transformers.js en el navegador; para servidor, los mismos ficheros ONNX pueden servirse con ONNX Runtime, aunque no es el objetivo del repositorio.
- No se dispone de datos de latencia o throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opendub-app/browser-models | Agregado ONNX para navegador | 6,1 GB total | No disponible | Varias | Hugging Face |
| onnx-community/whisper-small | ASR ONNX | ~253 MB | Ventanas de 30 s | apache-2.0 | Hugging Face |
| Xenova/opus-mt-en-es | Traduccion ONNX | ~254 MB | No disponible | cc-by-4.0 | Hugging Face |
| csukuangfj/kokoro-int8-multi-lang-v1_0 | TTS ONNX int8 | ~29 MB | No aplica | apache-2.0 | Hugging Face |

La comparativa directa con un unico modelo no es posible porque el repositorio agrega varios. Frente a soluciones en servidor (p. ej., Whisper large via API), este conjunto prioriza privacidad y coste cero de inferencia a cambio de menor precision en ASR y traduccion.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: la calidad depende de cada submodelo de origen y de su revision concreta.
- Whisper small y base tienen mayor tasa de error que variantes large, especialmente en audio con ruido o acentos marcados.
- Opus-MT son modelos pequenos por par; la calidad de traduccion es inferior a modelos multilingues grandes y no cubren todos los pares posibles.
- La licencia agregada es `other`/`various`: es imprescindible revisar la licencia de cada submodelo antes de uso comercial (algunos son apache-2.0, otros cc-by-4.0, mit u openrail, con condiciones distintas).
- El rendimiento en navegador depende del soporte de WebGPU del cliente; en equipos antiguos la latencia puede ser alta.
- Riesgo de alucinacion en traduccion y transcripcion en segmentos ambiguos o de baja calidad audio.
- No se documentan sesgos especificos en la informacion disponible; deben asumirse los de los modelos de origen.
- El repositorio esta pensado para la app OpenDub; su uso fuera de ella requiere gestionar la carga y el versionado de cada fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/opendub-app/browser-models
- Whisper small (origen): https://huggingface.co/onnx-community/whisper-small
- Whisper base con timestamps: https://huggingface.co/onnx-community/whisper-base_timestamped
- Opus-MT en-es: https://huggingface.co/onnx-community/opus-mt-en-es
- Opus-MT es-en: https://huggingface.co/onnx-community/opus-mt-es-en
- Kokoro int8 multilingue: https://huggingface.co/csukuangfj/kokoro-int8-multi-lang-v1_0
- MeloTTS zh/en: https://huggingface.co/csukuangfj/vits-melo-tts-zh_en
- Supertonic TTS 2 ONNX: https://huggingface.co/onnx-community/Supertonic-TTS-2-ONNX
- transformers.js: https://github.com/huggingface/transformers.js
