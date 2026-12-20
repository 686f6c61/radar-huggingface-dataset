# ossia-music/scnet-onnx

## Resumen

SCNet ONNX for Ossia es un export en formato ONNX del modelo SCNet (Tong et al., ICASSP 2024, arXiv:2401.13276), un sistema de separacion de fuentes musicales (music source separation) que divide una mezcla estereo en cuatro pistas: bateria, bajo, otros instrumentos y voz. El modelo original lo desarrollan los autores de SCNet; este repositorio, mantenido por `ossia-music`, redistribuye el artefacto `scnet.int8.onnx` verificado byte a byte procedente de `audiojs/scnet`, exportado desde el checkpoint MUSDB18-HQ del autor.

Es relevante porque ofrece una inferencia local, compacta y con licencia MIT (12.900.277 bytes en int8/float16) ejecutable con ONNX Runtime en CPU, lo que facilita integrar separacion de stems en aplicaciones de escritorio o pipelines sin GPU. El modelo trabaja sobre espectrogramas STFT de 44,1 kHz en estereo, con fragmentos de 11 segundos y solapamiento gestionado por el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (red de separacion de fuentes sobre STFT; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de audio de 11 s (485.100 muestras a 44,1 kHz, con zero-padding a 486.400) |
| Tipos de cuantizacion | int8 (77 de 82 tensores) y float16 (5 capas finales del decoder); nodos `Cast`/`Mul` constantes plegados a float32 al cargar la sesion |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT (codigo y pesos confirmados por los autores de SCNet) |
| Formato de pesos | ONNX (`scnet.int8.onnx`) |
| Entrada | `mix_spec` `[1, 4, 2049, 476]` (STFT centrada con reflect-padding, `n_fft=4096`, `hop=1024`, ventana rectangular, escala `1/sqrt(4096)`, canales `[L_re, L_im, R_re, R_im]`) |
| Salida | `stems_spec` `[1, 16, 2049, 476]` para `[drums, bass, other, vocals]` (4 canales por stem) |
| Tamano del artefacto | 12.900.277 bytes (SHA-256 `98228931494151762a1c4ab1ec7899a894b1f81fd4a509921a9d2f9bacc50845`) |
| Batch size | 1 |

## Arquitectura y entrenamiento

SCNet es un modelo de separacion de fuentes musicales publicado en ICASSP 2024 (Tong et al., arXiv:2401.13276). Opera en el dominio espectral: recibe la STFT estereo de la mezcla y produce las STFT de los cuatro stems, que el host reconvierte a audio mediante iSTFT y overlap-add. El export ONNX mantiene 77 de los 82 tensores en int8 y las 5 capas finales del decoder en float16, con nodos de conversion plegados a float32 en la carga de sesion por ONNX Runtime.

El checkpoint original (`scnet_checkpoint_musdb18.ckpt`) fue entrenado sobre MUSDB18-HQ y se distribuye a traves de `ZFTurbo/Music-Source-Separation-Training` v1.0.6. No se dispone en la informacion proporcionada de detalles sobre numero de tokens, composicion exacta del dataset, funciones de perdida ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Separacion de fuentes musicales en cuatro stems: `drums`, `bass`, `other` y `vocals`.
- Procesamiento de audio estereo a 44,1 kHz; el host debe encargarse del remuestreo, la normalizacion de la grabacion completa, el troceado en segmentos de 11 s con hop del 25 % y fades lineales del 10 %, y el overlap-add.
- Inferencia local en CPU mediante ONNX Runtime (verificado con un test nativo en Rust: `cargo test -p ossia-models --features local-audio --test scnet_native -- --ignored`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo audio-a-audio.

## Casos de uso

- Karaoke y eliminacion de voz: separar el stem `vocals` del resto permite generar pistas instrumentales para karaoke o practicas musicales, con la ventaja de ejecutarse en local en CPU sin depender de servicios en la nube.
- Remezcla y produccion musical: obtener stems de bateria, bajo y otros instrumentos de una mezcla final permite reequilibrar niveles, aplicar procesado por pista o crear versiones alternativas de una grabacion.
- Transcripcion y analisis musical: aislar `drums`, `bass` o `vocals` antes de alimentar un transcriptor (MIDI, letras o acordes) reduce el ruido de fondo y mejora la precision del analisis posterior, tal como sugiere la propia model card al recomendar audicionar los stems antes de transcribir.
- Aplicaciones de escritorio con privacidad: al ser un ONNX compacto de unos 12,9 MB ejecutable con ONNX Runtime en CPU, encaja en herramientas locales donde el audio del usuario no debe salir del dispositivo.
- Educacion musical y practica de instrumentos: separar la pista de bajo o bateria permite al estudiante practicar sobre una mezcla sin su instrumento, con procesado offline.
- Pipelines de postproduccion y archivado: integrar la separacion como paso previo en flujos de restauracion, catalogacion o generacion de versiones alternativas de un catalogo musical, aprovechando la licencia MIT y el formato ONNX portable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 12.900.277 bytes en disco, por lo que el consumo en memoria es reducido y apto para CPU.
- GPU recomendadas: no disponible; la model card indica explicitamente el uso de ONNX Runtime con soporte de ejecucion en CPU.
- Cabe en GPU consumer: no disponible como dato verificado; al ser un modelo de ~12,9 MB es previsible que quepa en cualquier GPU consumer, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU verificado; otros backends no indicados). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El procesado se realiza por segmentos de 11 s con hop del 25 % y batch size 1, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCNet ONNX (este repo) | Separacion de fuentes musicales | 4 (drums, bass, other, vocals) | ONNX int8/float16 | MIT | Hugging Face (`ossia-music/scnet-onnx`) |
| SCNet original (`starrytong/SCNet`) | Separacion de fuentes musicales | 4 | Checkpoint PyTorch | MIT (confirmado por autores) | GitHub / checkpoint MUSDB18-HQ |
| `audiojs/scnet` | Export ONNX de SCNet | 4 | ONNX | MIT | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de separacion (por ejemplo, Demucs u Open-Unmix), por lo que no se incluyen datos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Pueden aparecer artefactos de separacion o sangrado (bleed) entre stems en mezclas densas; la model card recomienda audicionar los stems separados antes de transcribir.
- El modelo fue entrenado sobre MUSDB18-HQ; conviene revisar los terminos del dataset upstream para el uso previsto.
- El host debe implementar correctamente el preprocesado y postprocesado (remuestreo a 44,1 kHz, normalizacion, troceado de 11 s con hop del 25 % y fades del 10 %, STFT/iSTFT centradas y overlap-add); errores en estos pasos degradan la calidad de la separacion.
- Batch size fijo a 1 y entrada con forma concreta `[1, 4, 2049, 476]`; no admite lotes ni longitudes arbitrarias sin troceado previo.
- No es un modelo de texto ni multimodal: no tiene capacidades de generacion, razonamiento, codigo ni tool calling.
- La licencia MIT cubre codigo y pesos segun los autores de SCNet, pero el uso comercial debe verificar igualmente las condiciones del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un mirror reciente (creado el 2026-12-20) y su mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/scnet-onnx
- Modelo base en Hugging Face: https://huggingface.co/audiojs/scnet
- Repositorio SCNet: https://github.com/starrytong/SCNet
- Paper (arXiv): https://arxiv.org/abs/2401.13276
- Discusion sobre licencia MIT: https://github.com/starrytong/SCNet/issues/35
- Repositorio de entrenamiento: `ZFTurbo/Music-Source-Separation-Training` v1.0.6 (no se proporciona URL directa en la informacion disponible)
- Notas de exportacion, hashes y atribucion: `scripts/README.md`, `SHA256SUMS`, `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
