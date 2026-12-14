# robrary/ace-music-v1-flash-w8a16-halo

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica a partir de texto (text-to-music) desarrollado originalmente por ACE-Music. Esta ficha concreta, `robrary/ace-music-v1-flash-w8a16-halo`, es una redistribucion de pesos pre-fusionados y cuantizados del modelo base `ACE-Music/ACE-Music-V1-Flash`, optimizada especificamente para hardware AMD Strix Halo (`gfx1151`, Radeon 8060S) bajo ROCm. No se trata de un modelo nuevo, sino de un empaquetado de pesos en `safetensors` pensado para el motor de inferencia `txt2music-halo` del mismo autor.

El sistema combina tres componentes: un modelo de lenguaje "looped" basado en Qwen3.5-2B que guia la generacion musical, un conjunto de text encoders junto con un DiT (Diffusion Transformer) bidireccional de 24 capas que sintetiza el audio, y un decoder de audio `EAR_VAE2` en FP16. La cuantizacion aplicada es mixta: pesos INT8 por fila con escalas F32 en el LM, W8A16 en los text encoders y FP16 en el decoder, manteniendo activaciones nativas en BF16.

La relevancia de este paquete es de nicho pero clara: permite ejecutar generacion musical con una calidad casi identica al modelo original (cosine de 0.999659 en logits del LM, 56.32 dB SNR en el decoder) sobre hardware AMD de consumo integrado, con aceleraciones de 3.46x a 4.22x frente a una implementacion GGML/HIP de referencia. El contexto maximo no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LM looped basado en Qwen3.5-2B (con Gated DeltaNet) + text encoders Qwen3.5 + DiT bidireccional de 24 capas + decoder de audio EAR_VAE2 |
| Parametros totales | no disponible (repo de 8.0 GB en pesos cuantizados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LM: INT8 por fila (I8) con escalas F32; text encoders: W8A16; decoder: FP16 con parametros SnakeBeta en F32; activaciones BF16 |
| Idiomas soportados | no disponible (modelo de generacion musical, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`ace_lm_w8a16.safetensors`, `ace_dit_hp.safetensors`, `ace_decoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `ACE-Music-V1-Flash` es un sistema de generacion musical compuesto por varias etapas. La primera es un modelo de lenguaje "looped" construido sobre Qwen3.5-2B, que emplea Gated DeltaNet con estados en F32 y un limite de bucle ortogonal precalculado (`scale`, `decay`). Este LM genera la secuencia musical condicionada por el prompt de texto. La segunda etapa son text encoders causales Qwen3.5 en W8A16 y un DiT bidireccional de 24 capas en BF16 nativo que produce latentes de audio mediante un solver AB3 con 16 NFE. La tercera etapa es un decoder de audio `EAR_VAE2` con convoluciones espectrales pre-plegadas en FP16 y parametros `SnakeBeta` en F32, que convierte los latentes en PCM.

Esta redistribucion no entrena pesos nuevos: pre-fusiona operadores (`in_proj_qkvzba`, `qkv_proj`, `gate_up_proj`) para eliminar trabajo en tiempo de inferencia y aplica cuantizacion post-entrenamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. La innovacion tecnica destacable es el empaquetado especifico para `gfx1151` con verificación de paridad frente al golden PyTorch BF16/FP32: cosine top-64 de 0.999659 con coincidencia exacta de argmax en el LM, cosine de 0.999956 (40.57 dB SNR) en el DiT y 56.32 dB SNR en el decoder.

## Capacidades

- Generacion de musica a partir de descripciones textuales (text-to-music).
- Generacion instrumental y con voz: los benchmarks del autor cubren prompts de 30 s instrumental, 60 s vocal y 180 s vocal.
- Generacion de audio de larga duracion: hasta 180 segundos documentados en las mediciones.
- Control por prompt de texto sobre el estilo y contenido musical (condicionamiento via text encoders Qwen3.5).
- Salida de audio PCM mediante decoder VAE espectral.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado musical en estaciones de trabajo AMD Strix Halo: el paquete esta optimizado para `gfx1151` con `txt2music-halo`, permitiendo generar pistas de 30 a 180 segundos en hardware integrado con RTF inferior a 1 (0.69x-0.72x), es decir, mas rapido que tiempo real.
- Generacion de bandas sonoras para videojuegos indie: el modelo produce instrumentales de 30 s en unos 21 s, lo que encaja en pipelines de previsualizacion iterativa de assets sonoros.
- Creacion de demos musicales con voz: el benchmark de 60 s vocal en 42.94 s permite ciclos de prueba rapidos para maquetas con parte vocal.
- Investigacion en generacion musical sobre ROCm: al ser pesos pre-fusionados con paridad verificada frente al golden PyTorch, sirve como referencia reproducible para estudiar cuantizacion W8A16/INT8 en modelos de audio.
- Despliegue en entornos sin GPU dedicada NVIDIA: al estar orientado a Radeon 8060S integrada, habilita generacion musical en portatiles y mini-PC con Ryzen AI MAX+ 395.
- Benchmarking de motores de inferencia: las mediciones RTF y tok/s del autor permiten comparar `txt2music-halo` frente a `audiocpp` Q8_0 (ggml/HIP) en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI MAX+ 395 / Radeon 8060S (`gfx1151`, ROCm 10.2.0):

| Prompt | `audiocpp` Q8_0 (ggml/HIP) | `txt2music-halo` high-precision | Aceleracion | Velocidad LM |
|---|---:|---:|---:|---:|
| 30 s instrumental | 74.11 s (2.47x RTF) | 21.40 s (0.71x RTF) | 3.46x | 81.2 tok/s |
| 60 s vocal | 172.28 s (2.87x RTF) | 42.94 s (0.72x RTF) | 4.01x | 80.4 tok/s |
| 180 s vocal | 526.81 s (2.93x RTF) | 124.72 s (0.69x RTF) | 4.22x | 77.7 tok/s |

Paridad frente al golden PyTorch BF16/FP32:

| Componente | Metrica | Valor |
|---|---|---|
| LM | Cosine top-64 de logits en prefill | 0.999659 (argmax exacto) |
| DiT (768 frames) | Cosine de latentes | 0.999956 (40.57 dB SNR) |
| Decoder (768 frames) | SNR de PCM | 56.32 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo de generacion musical.

## Requisitos de hardware

- VRAM estimada: los pesos suman aproximadamente 7.35 GB en disco (2.4 GB LM + 4.6 GB DiT + 346 MB decoder); el repo completo ocupa 8.0 GB. La memoria en ejecucion depende del motor, pero el objetivo declarado es hardware integrado con memoria unificada.
- GPU objetivo: AMD Radeon 8060S (Strix Halo, `gfx1151`) en Ryzen AI MAX+ 395, con ROCm 10.2.0.
- GPU NVIDIA: no se documenta compatibilidad; el empaquetado esta pensado para ROCm.
- Cabe en hardware de consumo integrado: si, en APUs Strix Halo con memoria unificada; no se documenta su comportamiento en GPUs consumer discretas.
- Opciones de despliegue: `txt2music-halo` (https://github.com/therobrary/txt2music-halo) es el motor previsto; `audiocpp` Q8_0 (ggml/HIP) se usa como referencia comparativa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0.69x-0.72x (mas rapido que tiempo real) y 77.7-81.2 tok/s en el LM, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| robrary/ace-music-v1-flash-w8a16-halo | Text-to-music cuantizado | no disponible | no disponible | apache-2.0 | AMD Strix Halo (`gfx1151`) |
| ACE-Music/ACE-Music-V1-Flash | Text-to-music original | no disponible | no disponible | no disponible | no disponible |
| audiocpp Q8_0 (ggml/HIP) | Implementacion de referencia | no disponible | no disponible | no disponible | AMD via HIP |

La comparativa se limita a las variantes del mismo modelo base y a la implementacion de referencia usada por el autor. No se dispone de datos de otros modelos text-to-music en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: es un empaquetado de pesos, no un modelo nuevo; su utilidad depende del motor `txt2music-halo` y de hardware AMD `gfx1151`.
- Compatibilidad limitada: no se documenta funcionamiento en NVIDIA, CUDA ni en GPUs consumer discretas.
- Sin datos de sesgo, alucinacion o calidad musical subjetiva en la informacion disponible; no se puede evaluar la fidelidad estilistica mas alla de los benchmarks de paridad numerica.
- La paridad reportada es frente al golden PyTorch del autor, no frente a evaluaciones humanas de calidad musical.
- Duracion maxima documentada: 180 segundos; no se especifica comportamiento en generaciones mas largas.
- Idiomas y capacidades multilingues no documentados.
- Licencia apache-2.0 declarada en el repo, pero la licencia del modelo base `ACE-Music/ACE-Music-V1-Flash` no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion de la comunidad.
- Fecha de creacion declarada 2026-12-13, posterior a la fecha habitual de referencia; verificar la vigencia de los enlaces y del motor asociado.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/ace-music-v1-flash-w8a16-halo
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Motor de inferencia `txt2music-halo`: https://github.com/therobrary/txt2music-halo
