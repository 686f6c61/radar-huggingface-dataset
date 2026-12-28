# pardis-studio/asr

## Resumen

Pardis Studio ASR es un repositorio de paquetes de modelos precompilados y cuantizados para inferencia en CPU de tres tareas de voz: reconocimiento automatico del habla (ASR), deteccion de actividad de voz (VAD) y diarizacion de hablantes. Lo publica el proyecto Pardis Studio (organizacion `pardis-studio` en Hugging Face) el 20 de diciembre de 2026 y lo actualiza el 27 de diciembre de 2026, con un tamano de repositorio de 7,4 GB.

No es un modelo unico, sino un catalogo de artefactos empaquetados a partir de modelos abiertos de terceros (NVIDIA Parakeet-TDT, FireRedVAD, Shenava y WeSpeaker, entre otros) en un formato propio `PRDS0001` (`.prds`) y variantes `asmasr`/`asmasrvad`, disenado para `mmap` de solo lectura con paginas alineadas a 64 bytes y 4 KiB, paneles SIMD preempaquetados y arenas estaticas `PLAN0001` con SHA-256 embebido. El objetivo es reducir la latencia y el consumo de memoria en inferencia sobre `x86_64`, `aarch64` y `riscv64` sin depender de runtimes como ONNX Runtime o PyTorch.

Su relevancia actual es practica: el autor publica cifras verificadas de rendimiento en CPU (RTFx) frente a ONNX Runtime INT8 y PyTorch, lo que convierte al repositorio en una alternativa para desplegar ASR y diarizacion en servidores sin GPU. La libreria es `pardis-studio`, el pipeline es `automatic-speech-recognition` y la licencia global figura como `other`, con licencias por submodelo (Apache-2.0, CC-BY-4.0, GPL-3.0 y licencia Cohere).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de arquitecturas segun submodelo: Conformer CTC/RNN-T (Shenava), Zipformer2 RNN-T (Shenava-Rizeh), TDT/RNN-T (Parakeet), ResNet34-LM para embeddings de hablante (WeSpeaker), modelo de VAD (FireRedVAD) |
| Parametros totales | Variables: 59,6 M (Shenava-Rizeh v1.6), 115 M (Shenava FA v4), 1,1 B (Parakeet-TDT), 450 M y 2 B (Cohere Transcribe 2.0); no disponible para FireRedVAD y WeSpeaker |
| Parametros activos | No disponible (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible (modelos de audio; no se publica ventana de contexto) |
| Tipos de cuantizacion | int8, q4_0, q8_0, bf16, f32, f16, q4_k y una variante compuesta Q4_K-down-Q5_K (Cohere 2B); `default` para VAD |
| Idiomas soportados | Persa (`fa`) e ingles (`en`) segun las etiquetas del repositorio; no se detalla cobertura por submodelo |
| Licencia | `other` a nivel de repositorio; por submodelo: Apache-2.0 (FireRedVAD, Shenava FA v4, WeSpeaker), CC-BY-4.0 (Parakeet-TDT), GPL-3.0 (Shenava-Rizeh v1.6) y licencia upstream de Cohere |
| Formato de pesos | `PRDS0001` (`.prds`), `asmasr` y `asmasrvad`; Cohere Transcribe 2.0 se enlaza a GGUF upstream (f16, q4_k) sin empaquetar |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y cuantiza pesos de modelos abiertos ya entrenados. Cada subdirectorio incluye su propio `LICENSE` y un `manifest.json` que enlaza el repositorio upstream exacto y su revision fijada. El contenedor `PRDS0001` alinea los datos a 64 bytes y 4 KiB para permitir `mmap` de solo lectura, incorpora paneles SIMD preempaquetados y arenas estaticas `PLAN0001`, y verifica la integridad con SHA-256 embebido. Los artefactos `asmasr` y `asmasrvad` son variantes especificas para ASR y VAD dentro del mismo ecosistema de la CLI `pardis-studio`.

Los submodelos cubren familias distintas. Shenava FA 115M v4 es un Conformer persa con cabeceras CTC y RNN-T; Shenava-Rizeh v1.6 es un Zipformer2 RNN-T de 59,6 M orientado a voz conversacional; Parakeet-TDT 1.1B es un modelo ingles de NVIDIA con decodificacion TDT; FireRedVAD resuelve deteccion de actividad de voz; WeSpeaker ResNet34-LM genera embeddings de hablante para diarizacion; y Cohere Transcribe 2.0 (Nano 450 M y 2 B) se ofrece como enlace a GGUF upstream. No se publican datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en persa e ingles, con variantes CTC y RNN-T en el caso de Shenava FA.
- Deteccion de actividad de voz (VAD) de baja latencia con FireRedVAD.
- Diarizacion de hablantes mediante embeddings de WeSpeaker ResNet34-LM.
- Inferencia en CPU en `x86_64`, `aarch64` y `riscv64`, con soporte de SIMD preempaquetado.
- Carga por `mmap` de solo lectura y verificacion de integridad SHA-256.
- Gestion de modelos mediante la CLI `pardis-studio` y el indice `catalog.json`.
- Cuantizacion multiple por submodelo (int8, q4_0, q8_0, bf16, f32, f16, q4_k).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en persa: Shenava-Rizeh v1.6 conversacional (Q4_0, 41,3 MiB, 15,42 % WER en un conjunto de prueba persa de 760 clips) permite transcribir audio conversacional en servidores CPU sin GPU.
- Subtitulado y transcripcion de medios en ingles: Parakeet-TDT 1.1B int8 (1114,8 MiB) ofrece un 1,88 % de WER en un clip de 5 minutos y 185,3x RTFx a 15 hilos, adecuado para procesado por lotes.
- Segmentacion previa de audio en pipelines de ASR: FireRedVAD (2,2 MiB, 6.598x RTFx en ingles y 6.486x RTFx en persa a 8 procesos y 1 hilo) elimina silencios antes de la transcripcion y reduce el coste total.
- Diarizacion de reuniones multiparticipante: WeSpeaker ResNet34-LM en q8_0 (11,4 MiB) genera embeddings de hablante que se agrupan para atribuir cada segmento a un participante, con una huella de memoria minima.
- Despliegue en dispositivos embebidos y RISC-V: el formato `PRDS0001` con `mmap` y paneles SIMD preempaquetados esta pensado para `aarch64` y `riscv64`, donde ONNX Runtime o PyTorch no son viables.
- Transcripcion multilingue con Cohere Transcribe 2.0: la variante Nano Q8_0 (504 MiB) alcanza 69,5x RTFx (6,24x respecto a PyTorch) con solo +0,05 pp de WER en FLEURS, y la variante 2B Q4_K-down-Q5_K (1,31 GiB) alcanza 27,0x RTFx.
- Servicio de transcripcion con requisitos de licencia permisiva: los submodelos Apache-2.0 (FireRedVAD, Shenava FA v4, WeSpeaker) son aptos para integracion comercial, mientras que Shenava-Rizeh v1.6 (GPL-3.0) exige revisar obligaciones de copyleft.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (CPU):

| Submodelo | Metrica | Resultado |
|---|---|---|
| FireRedVAD | RTFx | 6.598x (EN) / 6.486x (FA) a 8p x 1T |
| Parakeet-TDT 1.1B | RTFx / WER | 185,3x RTFx a 15p (83,5 MiB PrivDirty); 1,88 % WER en `en_5min`; frente a 43,6x de ORT INT8 y 38,3x de PyTorch |
| Shenava FA 115M v4 | RTFx / WER | 1.381x (CTC) y 1.347x (RNNT) a 15p, frente a 297x de ORT INT8; WER 8,16 % (CTC) y 7,68 % (RNNT) en Golden6669 |
| Shenava-Rizeh v1.6 conversacional Q4_0 | WER / CER / RTFx | 15,42 % WER y 4,40 % CER en 760 clips persas; 14,88 % WER en FLEURS; 497,3x RTFx a 15w x 1T; 87,8 ms en clip de 10 s a 1w x 4T |
| Shenava-Rizeh v1.6 conversacional Q8_0 | WER / RTFx | 15,38 % WER; 530,6x RTFx |
| Shenava-Rizeh v1.6 balanced Q4_0 | WER | 15,59 % WER |
| Shenava-Rizeh v1.6 balanced Q4_0 | RTFx pico (onda de 10 s) | 447,2x a 15w x 1T |
| Cohere Transcribe 2.0 Nano Q8_0 | RTFx / WER | 69,5x RTFx (6,24x vs PyTorch); +0,05 pp FLEURS WER |
| Cohere Transcribe 2.0 2B Q4_K-down-Q5_K | RTFx / WER | 27,0x RTFx (6,67x vs PyTorch); +0,15 pp WER |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el repositorio contiene modelos de voz y no de lenguaje.

## Requisitos de hardware

- Inferencia exclusivamente en CPU (el repositorio se etiqueta `cpu-inference`), aunque no se excluye el uso de otros backends.
- FireRedVAD: 2,2 MiB en disco; huella de memoria practicamente despreciable.
- WeSpeaker ResNet34-LM: 11,4 MiB (q8_0), 15,2 MiB (bf16) y 25,3 MiB (f32).
- Shenava-Rizeh v1.6: 41,3 MiB (Q4_0) y 69,9 MiB (Q8_0).
- Shenava FA 115M v4: 117,6 MiB en la variante `v4-int8` por defecto.
- Parakeet-TDT 1.1B: 1.053,1 MiB (v3, por defecto), 1.114,8 MiB (int8) y 1.076,8 MiB (v2 legacy); 83,5 MiB de memoria privada sucia a 15 hilos.
- Cohere Transcribe 2.0: 504 MiB (Nano Q8_0) y 1,31 GiB (2B Q4_K-down-Q5_K); la variante Nano f16 ocupa 876 MiB.
- GPU recomendadas: no disponibles; no se documenta soporte GPU ni requisitos de VRAM.
- Despliegue: CLI `pardis-studio`, con el indice `catalog.json` para el gestor de modelos; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 87,8 ms para un clip de 10 s en Shenava-Rizeh v1.6 a 1 hilo y 4 hilos; RTFx de hasta 6.598x en FireRedVAD y 185,3x en Parakeet-TDT 1.1B segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pardis Studio ASR (este repositorio) | 59,6 M a 2 B segun submodelo | No disponible | Hasta 6.598x RTFx (VAD); 185,3x RTFx en Parakeet; 1.381x RTFx en Shenava FA | `other` con licencias por submodelo | Hugging Face, formato `PRDS0001`/`asmasr`, CLI propia |
| Parakeet-TDT 1.1B (NVIDIA, upstream) | 1,1 B | No disponible | 38,3x RTFx en PyTorch; 43,6x en ORT INT8 segun el autor | CC-BY-4.0 | Hugging Face, pesos NeMo/PyTorch |
| ONNX Runtime INT8 (referencia de despliegue) | Segun modelo | No disponible | 297x RTFx en Shenava FA; 43,6x en Parakeet | Segun modelo | Runtime generico |
| Cohere Transcribe 2.0 (Nano y 2B) | 450 M y 2 B | No disponible | 6,24x y 6,67x respecto a PyTorch segun el autor | Licencia Cohere | GGUF upstream en Hugging Face |

Las cifras de ONNX Runtime y PyTorch provienen del propio autor, por lo que no son una evaluacion independiente.

## Limitaciones y advertencias

- No se publican sesgos conocidos ni evaluaciones de robustez mas alla de los WER/CER citados.
- Riesgo de alucinacion en ASR: no hay datos sobre comportamiento en silencios, ruido o audio fuera de dominio; el VAD previo reduce parcialmente el riesgo, pero no lo elimina.
- Cobertura idiomatica: las etiquetas solo indican persa e ingles; no se detalla que submodelos cubren cada idioma con exactitud.
- Licencias heterogeneas: Shenava-Rizeh v1.6 usa GPL-3.0, lo que impone obligaciones de copyleft si se distribuye; Cohere Transcribe 2.0 se rige por la licencia upstream de Cohere y sus pesos no se empaquetan en este repositorio.
- La licencia global del repositorio figura como `other`, por lo que debe revisarse el `LICENSE` de cada subdirectorio antes de uso comercial.
- Formato propietario `PRDS0001`: exige la CLI `pardis-studio` o un lector compatible; no es directamente consumible por llama.cpp, vLLM u ONNX Runtime.
- Repositorio recien creado (20 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la ficha: la adopcion y el soporte de la comunidad son incipientes.
- Las cifras de RTFx y calidad proceden unicamente del autor; no se han verificado de forma independiente.
- No se documenta soporte GPU, cuantizacion especifica por hardware ni requisitos de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/asr
- Organizacion en GitHub: https://github.com/pardis-studio
- FireRedVAD (upstream): https://github.com/FireRedTeam/FireRedVAD
- Parakeet-TDT 1.1B (upstream): https://huggingface.co/nvidia/parakeet-tdt-1.1b
- Shenava-Rizeh v1.6 conversacional (upstream): https://huggingface.co/mmahdi-sz/shenava-rizeh-v1.6-conversational
- Shenava-Rizeh v1.6 base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- WeSpeaker ResNet34-LM (upstream): https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Cohere Transcribe 2.0 Nano GGUF (f16): https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF/resolve/9a191d6b52e9f34aeb69411cb801c0ec4931f857/cohere-transcribe-2-nano-f16.gguf
- Cohere Transcribe 2.0 Nano GGUF (q4_k): https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF/resolve/9a191d6b52e9f34aeb69411cb801c0ec4931f857/cohere-transcribe-2-nano-q4_k.gguf
