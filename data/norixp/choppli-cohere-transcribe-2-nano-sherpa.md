# Norixp/choppli-cohere-transcribe-2-nano-sherpa

## Resumen

`Norixp/choppli-cohere-transcribe-2-nano-sherpa` es un paquete en formato sherpa-onnx del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano` (450M de parametros, licencia Apache-2.0, 14 idiomas), cuantizado a int4 y adaptado para cargar correctamente en ONNX Runtime 1.28.2, la version que incluyen sherpa-onnx 1.13.x y 2.0.x.

El problema que resuelve es un fallo concreto de compatibilidad: el export original en formato sherpa provocaba un SIGSEGV al crear la sesion del decoder en ORT 1.28.2 (reproducido en macOS arm64 y Android arm64), porque los subgrafos `If` (prefill/step) del decoder referenciaban inicializadores `MatMulNBits` (int4) del grafo padre. La correccion copia esos inicializadores en cada rama del `If`, sin modificar ningun valor de tensor; solo cambia el layout del grafo.

Es relevante para desarrolladores que despliegan ASR en dispositivos (Android, macOS) con las versiones actuales de sherpa-onnx y no pueden actualizar a ORT 1.29. El coste de la correccion es que `decoder.onnx.data` pasa de 99 MB a 297 MB por la duplicacion de pesos int4 en ambas ramas, con un total de repositorio de unos 655 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (encoder mel[1,128,T] a cross_k/cross_v; decoder con subgrafos `If` de prefill/step); no se detalla el tipo exacto de transformer |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio limitado a ~35 s por llamada |
| Tipos de cuantizacion | int4 (MatMulNBits) en el decoder |
| Idiomas soportados | 14 idiomas en el vocabulario de 16384 entradas; el tag del repo indica `ja` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx): `encoder.onnx` + `encoder.onnx.data`, `decoder.onnx` + `decoder.onnx.data`, `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder. El encoder recibe un log-mel de dimensiones [1, 128, T] y produce las proyecciones de atencion cruzada (`cross_k`/`cross_v`) que consume el decoder. El decoder se exporta en formato sherpa-onnx con cuantizacion int4 mediante `MatMulNBits` y contiene subgrafos `If` para las fases de prefill y de paso autoregresivo. El vocabulario tiene 16384 entradas y cubre 14 idiomas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo base mas alla de lo que implica su arquitectura encoder-decoder. La contribucion de este repositorio concreto es exclusivamente de ingenieria de despliegue: la reorganizacion del grafo ONNX para evitar el crash de ORT 1.28.2, manteniendo intactos los valores de los pesos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas.
- Modo de transcripcion limpia con `use_itn=true` (normalizacion de texto inversa) y modo verbatim con `use_itn=false`.
- Entrada de audio de 16 kHz mono; cada llamada admite hasta ~35 s de audio.
- Seleccion explicita de idioma obligatoria (no hay deteccion automatica a traves de la interfaz sherpa).
- Ejecucion offline en dispositivo via sherpa-onnx, con control de hilos (`num_threads`).
- No soporta timestamps por palabra a traves de la interfaz sherpa.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones en dispositivo: con VAD que trocee el audio en segmentos de 20 s o menos, el modelo procesa reuniones largas en movil; en un Pixel 6 con 4 hilos se midio RTF 0.108 y CER 14,9% en una reunion japonesa real de 4 minutos, frente al 15,4% de Whisper large-v3-turbo.
- Subtitulado y actas automatizadas: el modo `use_itn=true` genera transcripciones limpias listas para actas o subtitulos, y el modo verbatim sirve para documentacion legal o forense donde se requiere fidelidad literal.
- Aplicaciones Android offline: al cargar en ORT 1.28.2 (la version incluida en sherpa-onnx 1.13.x/2.0.x), permite integrar ASR en apps Android sin dependencias de red ni actualizacion de runtime; se midio un pico de PSS de 1,65 GB en 61 minutos de audio con RTF 0.137 y sin perdidas ni duplicaciones en los limites.
- Dictado por voz en escritorio macOS arm64: el paquete corrige el SIGSEGV que impedia crear la sesion del decoder en esa plataforma, habilitando dictado local con el runtime ya instalado.
- Pipelines de transcripcion por lotes en servidor: con sherpa-onnx y VAD previo, se pueden procesar grabaciones de llamadas o podcasts segmentando el audio y ejecutando el decoder int4 con `num_threads` ajustado al hardware.
- Transcripcion multilingue en 14 idiomas: util en entornos con usuarios de varios idiomas donde se selecciona el idioma por sesion o por pista de audio, aunque sin deteccion automatica.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| RTF | 0,108 | Pixel 6, Android, 4 hilos, VAD <=20 s, reunion japonesa de 4 min |
| CER | 14,9% | Misma prueba, frente a actas oficiales; Whisper large-v3-turbo: 15,4% |
| RTF | 0,137 | Audio de 61 minutos, mismo dispositivo |
| Pico de PSS | 1,65 GB | Audio de 61 minutos, sin perdida ni duplicacion en fronteras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en LibriSpeech, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete pesa ~655 MB en disco (encoder 358 MB, decoder 297 MB, tokens 203 KB); en ejecucion se midio un pico de PSS de 1,65 GB en Android con audio largo.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en CPU via ONNX Runtime y sherpa-onnx.
- Cabe en GPU de consumo: no aplica directamente; el despliegue documentado es en CPU (Pixel 6 con 4 hilos).
- Opciones de despliegue: sherpa-onnx 2.0.3 (interfaz `OfflineRecognizer.from_cohere_transcribe`), ONNX Runtime 1.28.2; compatible con macOS arm64 y Android arm64 segun las pruebas del autor.
- Latencia y throughput estimados: RTF 0,108 en Pixel 6 con 4 hilos y VAD <=20 s; RTF 0,137 en audio de 61 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Cohere Transcribe 2.0 Nano int4, sherpa-onnx, fix ORT 1.28) | 450M | ~35 s por llamada | CER 14,9% en reunion japonesa (Pixel 6) | Apache-2.0 | Hugging Face (Norixp) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450M | no disponible | no disponible | Apache-2.0 | Hugging Face (CohereLabs) |
| Whisper large-v3-turbo | no disponible | no disponible | CER 15,4% en la misma prueba | no disponible en la informacion | no disponible en la informacion |
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4 (export original) | 450M | ~35 s por llamada | Provoca SIGSEGV en ORT 1.28.2; funciona en ORT 1.29 | Apache-2.0 | Hugging Face (Sporer) |

## Limitaciones y advertencias

- El audio por llamada esta limitado a ~35 s; es obligatorio trocear con VAD porque el modelo pierde contenido en audios mas largos.
- El idioma debe indicarse de forma explicita; no hay deteccion automatica a traves de la interfaz sherpa.
- No se proporcionan timestamps por palabra mediante la interfaz sherpa.
- El paquete esta pensado para ORT 1.28.2; en ORT 1.29 el export original ya funciona, por lo que este repositorio es innecesario en ese runtime.
- La duplicacion de pesos int4 en las ramas del `If` triplica el tamano de `decoder.onnx.data` (99 MB a 297 MB), lo que aumenta el uso de almacenamiento y memoria.
- Riesgo de alucinacion y sesgos: no hay informacion publicada especifica; como todo ASR, puede producir transcripciones incorrectas en audio con ruido o acentos no representados en el entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion; deben conservarse `NOTICE.md` y `LICENSE`, y el repositorio no esta afiliado ni respaldado por Cohere.
- El tag de idioma del repositorio es `ja`, aunque el vocabulario cubre 14 idiomas; conviene verificar el soporte real de cada idioma en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Norixp/choppli-cohere-transcribe-2-nano-sherpa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export sherpa-onnx original: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Conversion ONNX previa: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Conversion ONNX previa: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
