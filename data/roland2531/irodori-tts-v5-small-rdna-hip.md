# Roland2531/Irodori-TTS-v5-Small-RDNA-HIP

## Resumen

Irodori-TTS-v5-Small-RDNA-HIP es un empaquetado de pesos y binarios derivado de Aratako/Irodori-TTS-v5-Small, un modelo de sintesis de voz (text-to-speech) en japones de la familia Irodori. Este repositorio, publicado por Roland2531, no reentrena el modelo: redistribuye los pesos del modelo base en contenedores binarios propietarios optimizados para ejecutarse con un motor HIP nativo en tarjetas AMD RDNA 4 y RDNA 3 bajo Windows, ademas de una ruta alternativa 100 % CPU con instrucciones AVX-512 y AVX2.

El modelo resuelve la inferencia TTS de alta calidad a 48 kHz en Japonés sobre hardware AMD, un escenario historicamente mal cubierto por las librerias PyTorch/ROCm. El repositorio incluye dos artefactos principales: un motor GPU (`rdna_irodori.exe`, v1.1) con pesos F16/FP32 en formato `.rird` y `.rdac`, y un motor CPU (`irodori_cpu.exe`, v2.3.1) con pesos cuantizados INT8 o BF16 en `.icpu` y `.ilfm`.

Es relevante para desarrolladores que necesiten desplegar TTS en Japonés en equipos con GPU Radeon o en servidores sin GPU, con latencia medida (RTF ≈ 0,047 en RX 9070) y cero dependencias externas en la ruta CPU. La licencia del modelo base y de este empaquetado es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con flow matching (RF-DiT) y MeanFlow de 4 pasos; encoder de texto ModernBERT; codec de audio DACVAE semantico (24 kHz / 48 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 mixto (`.rird`), FP32 nativo (`.rdac`, `.ilfm`), W8A8 INT8 Group-K=80 (`.icpu`), BF16 (`.icpu`) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | `.rird` (F16 mixto), `.rdac` (FP32), `.icpu` (INT8/BF16), `.ilfm` (FP32); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base combina un encoder de texto ModernBERT, un decoder de difusion por flow matching (RF-DiT) con atencion y MLP GeGLU, y un codec de audio DACVAE semantico de 32 dimensiones con encoder compartido a 48 kHz y decoder a 24 kHz o 48 kHz segun la ruta. La variante MeanFlow (Irodori-TTS-v5-Small-MF) permite generar audio en 4 pasos de integracion, lo que reduce drasticamente el coste de inferencia respecto a un muestreo de difusion completo. El condicionamiento de voz se realiza mediante un encoder de hablante (`SpeakerEnc`) y modulacion AdaLN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Las innovaciones que documenta este repositorio son de implementacion mas que de modelado: decodificacion con grafos persistentes de DACVAE, fusion de bias `.c1`, cache de tokens de texto (`text_lru`), cache de grafos por bucket (`DitGraphLru`), ring de LoRA empaquetado de 4×16 MiB, resampler Blackman-Harris-32 y decodificador `ADALN` de 199,2 MiB en la ruta CPU. En GPU se usa politica F16 mixta con normas, sesgos, AdaLN, proyectores y predictor de duracion en FP32 nativo; en CPU se usa W8A8 para el MLP del DiT con atencion BF16 o FP32 en SDPA.

## Capacidades

- Sintesis de voz en japones a partir de texto, con salida WAV a 24 kHz o 48 kHz.
- Control de voz mediante `SpeakerEnc` y embeddings de hablante; el motor CPU aplica una lista blanca (`whitelist`) de voces expuesta por HTTP.
- Inferencia en 4 pasos MeanFlow en la ruta CPU, con prediccion de duracion y alineacion de fonemas mediante tokenizer Unigram embebido.
- Ejecucion en GPU AMD RDNA 4 y RDNA 3 mediante HIP/ROCm 10.2 en Windows x64 (binario fat de 6 arquitecturas `gfx1200`, `gfx1201`, `gfx1100` a `gfx1103`).
- Ejecucion en CPU x86-64 sin DLL externas, con cinco niveles de ISA seleccionados en peso (`AVX512_FULL`, `AVX512_VNNI`, `AVX2_VNNI`, `AVX2_FMA`, `SCALAR`).
- API HTTP embebida con `/healthz`, streaming SPSC, `Expect: 100-continue` y limite `seconds <= 60.0`.
- Generacion con LoRA: el motor GPU mantiene un ring de 4×16 MiB con base inmutable.
- No dispone de capacidades de vision, audio de entrada (ASR), tool calling ni razonamiento multi-paso.

## Casos de uso

- Doblaje o locucion en japones en produccion audiovisual: el modelo genera audio a 48 kHz nativo con control de hablante, util para voces sinteticas en videos o audio-guías sin depender de servicios en la nube.
- Prototipado TTS en equipos con GPU Radeon: el binario HIP v1.1 permite ejecutar la inferencia en Windows sobre RDNA 4 (verificado en RX 9070) con ~1,80 GiB de VRAM dedicada y RTF 0,047, adecuado para estaciones de trabajo con hardware AMD.
- Despliegue en servidores sin GPU: la ruta CPU `irodori_cpu.exe` (0 MiB de VRAM, sin DLL externas) cubre el caso de entornos virtualizados o servidores con CPU AVX-512 donde no hay acelerador disponible.
- Integracion en pipelines de generacion de contenido: la API HTTP con `/healthz` y streaming permite encadenar la sintesis dentro de flujos que producen videos, podcasts o audiolibros en Japonés por lotes.
- Ajuste estilistico mediante LoRA: el ring de LoRA del motor GPU permite cargar adaptadores sobre una base inmutable, util para adaptar el timbre o la prosodia a un dominio concreto sin reentrenar.
- Evaluacion de modelos TTS en Japonés: el script `--verify-gold` documenta paridad frente a PyTorch FP32 con metricas de PSNR (DACVAE 98,77 dB en encode, 114,24 dB en decode), util como referencia reproducida para comparar implementaciones.
- Subtitulado o audiodescripcion automatizada: al soportar entradas de texto largas por llamada (hasta 60 s de audio configurable) y prediccion de duracion, se puede sincronizar la locucion con la duracion objetivo de clips.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| DACVAE encode | 98,77 dB (PSNR) | Paridad con PyTorch FP32 |
| ModernBERT | 71,36 dB | Paridad con PyTorch FP32 |
| RF-DiT step 0 | 65,14 dB | Paridad con PyTorch FP32 |
| RF-DiT 40 pasos CFG | 47,65 dB | Paridad con PyTorch FP32 |
| DACVAE decode 48 kHz | 114,24 dB | Paridad con PyTorch FP32 |
| Latencia warm total | 655,7 ms | 13,84 s de audio a 48 kHz, RX 9070 |
| RTF | 0,047 | RX 9070 `gfx1201`, Windows ROCm 10.2 |
| VRAM dedicada | ~1,80 GiB | Con `--cpu-encoders` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de fidelidad numerica frente a PyTorch y de rendimiento del binario, no comparativas de calidad de audio.

## Requisitos de hardware

- VRAM GPU: ~1,80 GiB dedicada en RX 9070 con `--cpu-encoders` y pesos `.rird` de 2,30 GiB mas `.rdac` de 353,6 MiB.
- GPU soportadas: RDNA 4 (`gfx1200`, `gfx1201`) verificadas en hardware en RX 9070; RDNA 3 (`gfx1100` a `gfx1103`) solo auditadas a nivel de compilacion y de ISA sin derrame de registros.
- GPU consumer: cabe en tarjetas AMD RDNA 3 y RDNA 4 con al menos 4 GiB de VRAM; no esta soportado NVIDIA ni GPU integrada.
- CPU: el binario `irodori_cpu.exe` requiere x86-64 con una de las ISAs disponibles; AVX-512 recomendado, con fallback a AVX2 y modo escalar. El bundle en `.ilfm` ocupa 388,91 MiB y los pesos `.icpu` 2,35 GiB (INT8) o 2,49 GiB (BF16), con paginacion por demanda via `mmap()`.
- Opciones de despliegue: binarios Windows (`.exe`) con API HTTP embebida; no hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 655,7 ms warm total para 13,84 s de audio en RX 9070 (RTF 0,047). En CPU no se han publicado cifras de latencia ni de throughput.
- Sistema operativo: Windows x64; el bundle GPU incluye 7 DLL de ROCm 10.2 y las librerias de kernel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-RDNA-HIP | no disponible | no disponible | RTF 0,047 en RX 9070; paridad PSNR documentada | MIT | Hugging Face (este repo), 0 descargas |
| Irodori-TTS-v5-Small (base) | no disponible | no disponible | no disponible | MIT (segun el repo derivado) | Hugging Face |
| Aratako/Irodori-TTS-v5-Small-MF | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Aratako/Semantic-DACVAE-Japanese-32dim | codec (parametros no disponibles) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos TTS en Japones alternativos (estilo VITS, StyleTTS2 o modelos comerciales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones (`language: ja`); no se ha anunciado soporte multilingue.
- No hay datos publicados sobre sesgos, calidad subjetiva (MOS), ni evaluacion de alucinacion en la sintesis (pronunciacion incorrecta o artefactos).
- La ruta GPU ha sido verificada en hardware unicamente en RX 9070 (`gfx1201`); para `gfx1200` y RDNA 3 solo hay auditoria de compilacion e ISA, sin pruebas funcionales.
- El binario GPU depende de ROCm 10.2 en Windows; no hay paquetes Linux ni integracion con frameworks estandar (safetensors, GGUF).
- El motor CPU esta limitado a x86-64 y Windows; los niveles de ISA se seleccionan en tiempo de ejecucion, pero el rendimiento en CPU no esta medido publicamente.
- La API HTTP tiene limite `seconds <= 60.0` y una lista blanca de voces; audios o voces fuera de esa lista no se procesan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion externa; para produccion se recomienda validar el binario (SHA-256 disponibles) y comparar con el modelo base en PyTorch.
- El modelo es un finetune/empaquetado de terceros: los pesos no han sido reentrenados por el autor de este repositorio, y la licencia MIT proviene del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Roland2531/Irodori-TTS-v5-Small-RDNA-HIP
- Motor de inferencia (repositorio GitHub): https://github.com/ruina37520198-a11y/Irodori-RDNA-HIP
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Variante MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Codec DACVAE semantico en Japonés: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Decoder rapido DACVAE: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
