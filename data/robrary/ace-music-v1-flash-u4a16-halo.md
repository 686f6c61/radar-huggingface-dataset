# robrary/ace-music-v1-flash-u4a16-halo

## Resumen

`robrary/ace-music-v1-flash-u4a16-halo` es un fine-tune cuantizado en INT4 del modelo ACE Music V1 Flash, orientado a generacion de musica a partir de texto (text-to-music) con voces e instrumentales. Lo publica el usuario `robrary` bajo licencia Apache 2.0 y esta empaquetado especificamente para ejecutarse en hardware AMD Strix Halo (APU Ryzen AI MAX+ 395 con GPU integrada Radeon 8060S, arquitectura `gfx1151`) mediante la pila ROCm.

El modelo no es una arquitectura unica, sino un pipeline de tres componentes: un language model looped basado en Qwen3.5-2B cuantizado a UINT4 con grupo de 32, un text encoder junto con un DiT bidireccional de 24 capas en BF16, y un decoder de audio EAR_VAE2 en FP16. El objetivo es ofrecer generacion musical local de calidad de estudio con una huella de memoria reducida y un motor de inferencia minimo (el contenedor Braid ocupa 63,2 MB y no requiere Python, PyTorch, MIOpen ni LLVM en tiempo de ejecucion).

Su relevancia actual radica en que demuestra que es posible ejecutar un pipeline de generacion musical completo en una APU de consumo con memoria unificada, con tiempos de generacion de 78,30 s para una pieza vocal de tres minutos, frente a los 526,81 s de la linea base original. El repositorio ocupa 7,4 GB y acumula 46 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: LM looped Qwen3.5-2B + text encoders causales Qwen3.5 + DiT bidireccional de 24 capas + decoder de audio EAR_VAE2 |
| Parametros totales | No disponible (desglose por fichero: LM 1,9 GB, DiT y text encoders 4,6 GB, decoder 346 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LM en UINT4 asimetrico con `group_size = 32` (escalas y minimos FP16); text encoders en W8A16; DiT en BF16; decoder en FP16 |
| Idiomas soportados | No disponible (el prompt de texto se procesa con text encoders Qwen3.5, pero la model card no declara cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`ace_lm_u4a16.safetensors`, `ace_dit_hp.safetensors`, `ace_decoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El pipeline combina un language model looped basado en Qwen3.5-2B con proyecciones pre-fusionadas (`in_proj_qkvzba`, `qkv_proj`, `gate_up_proj`), cuantizado en UINT4 asimetrico por grupos de 32 empaquetado en bloques coalescidos de 16 bytes (`uint4`) para wave32, con activaciones nativas en BF16 y estados Gated DeltaNet en F32. Este LM se encarga de la planificacion condicionada por el prompt de texto. A continuacion, dos text encoders causales Qwen3.5 en W8A16 (con embeddings BF16 mapeados desde host) alimentan un DiT bidireccional de 24 capas en BF16 que modela el flujo latente de audio. Finalmente, un decoder EAR_VAE2 en FP16 con convoluciones espectrales pre-plegadas, convolucion de salida directa 7x7 y parametros `SnakeBeta` en F32 reconstruye el audio a 48 kHz estereo en WAV.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es un fine-tune cuantizado del checkpoint `ACE-Music/ACE-Music-V1-Flash`; la model card no detalla el procedimiento de cuantizacion ni el proceso de ajuste respecto al modelo base. Como innovaciones tecnicas destacables, la model card cita el empaquetado de pesos UINT4 para wave32, el pre-plegado de convoluciones del decoder y la verificacion de fidelidad frente a la referencia: 0,9978 de coseno latente y 23,4 dB de SNR en el test de calidad del DiT, 56,32 dB de SNR en el decoder FP32 de referencia y un minimo de 79,27 dB de SNR en WAV frente al decoder de referencia.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), tanto instrumental como con voz.
- Salida en audio WAV estereo a 48 kHz.
- Generacion de piezas de hasta tres minutos (se documenta una pieza vocal de 180 s).
- Razonamiento condicionado por prompt mediante el LM looped Qwen3.5-2B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision y audio de entrada: no disponible (el modelo es text-to-music, sin entrada de audio).
- Ejecucion local en hardware AMD Strix Halo mediante ROCm y el motor Braid (`braid-halo`).

## Casos de uso

- Generacion de bandas sonoras para videojuegos independientes: el modelo produce instrumentales de 30 s en 13,80 s en caliente, lo que permite iterar rapidamente sobre variaciones de un tema a partir de prompts de texto en un equipo de desarrollo sin GPU dedicada.
- Creacion de demos musicales con voz: una pieza vocal de 60 s se genera en 26,74 s, adecuada para prototipar canciones completas antes de pasar a produccion en estudio.
- Produccion de musica de fondo para podcasts y contenido audiovisual: la salida en WAV estereo a 48 kHz evita conversiones adicionales y encaja directamente en pipelines de edicion.
- Investigacion en generacion musical local: el pipeline separado en LM, text encoders, DiT y decoder permite estudiar y modificar cada etapa por separado sobre hardware de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con un contenedor de 63,2 MB y sin dependencias de Python o PyTorch en tiempo de ejecucion, es apto para entornos donde no se permite enviar prompts a servicios en la nube.
- Prototipado de interfaces de generacion musical: el servidor web de `braid-halo` en el puerto 8000 y la descarga integrada desde Hugging Face facilitan montar demos interactivas para validar ideas de producto.
- Evaluacion de cuantizacion INT4 en pipelines de audio: los datos de SNR y coseno latente publicados permiten comparar el impacto de la cuantizacion frente al modelo base en tareas de generacion musical.

## Benchmarks y rendimiento

Los datos publicados corresponden a tiempos de generacion medidos en un AMD Ryzen AI MAX+ 395 con Radeon 8060S (`gfx1151`) y ROCm 10.2.0, comparando la linea base `audiocpp` Q8_0 (`ggml/HIP`) con la implementacion actual de `braid-halo`. Cada resultado de Max-Speed es una peticion en caliente, desde el envio hasta la recuperacion del WAV, con el modelo ya cargado.

| Carga de trabajo | Linea base original | `braid-halo` actual |
|---|---:|---:|
| Instrumental de 30 s | 74,11 s | 13,80 s |
| Vocal de 60 s | 172,28 s | 26,74 s |
| Vocal de 180 s | 526,81 s | 78,30 s |

Un instrumental de 30 s tardo 17,88 s en arranque en frio, incluyendo la carga del modelo. La model card tambien reporta metricas de fidelidad: 0,9978 de coseno latente y 23,4 dB de SNR en el test de calidad del DiT (ocho intervalos), 56,32 dB de SNR en la comprobacion del decoder FP32 de referencia y un minimo de 79,27 dB de SNR en WAV frente al decoder de referencia. No se han publicado resultados de benchmarks estandar de generacion musical (por ejemplo, FAD o CLAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline completo ocupa 7,93 GiB de GPU GTT mientras esta activo y se libera automaticamente hasta unos 450 MiB en reposo. El repositorio de pesos ocupa 7,4 GB en disco.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 con Radeon 8060S (`gfx1151`) es el objetivo declarado y el unico hardware con mediciones publicadas. No hay datos para GPUs NVIDIA ni para otras arquitecturas AMD.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos sobre GPUs de consumo discretas.
- Opciones de despliegue: motor Braid (`braid-halo`) mediante Docker Compose, con contenedor `FROM scratch` de 63,2 MB y sin Python, PyTorch, MIOpen ni LLVM en tiempo de ejecucion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 13,80 s para 30 s de instrumental, 26,74 s para 60 s de vocal y 78,30 s para 180 s de vocal, en caliente sobre Strix Halo con ROCm 10.2.0. El arranque en frio de un instrumental de 30 s fue de 17,88 s incluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robrary/ace-music-v1-flash-u4a16-halo` | No disponible (repo de 7,4 GB) | No disponible | 13,80 s / 26,74 s / 78,30 s (30 s instr. / 60 s vocal / 180 s vocal en Strix Halo) | Apache 2.0 | Hugging Face, 46 descargas |
| `ACE-Music/ACE-Music-V1-Flash` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `audiocpp` Q8_0 (`ggml/HIP`) | No disponible | No disponible | 74,11 s / 172,28 s / 526,81 s (mismas cargas, linea base) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de generacion musical en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo generativo de audio, la fidelidad al prompt no esta cuantificada en la model card.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; el comportamiento con prompts en idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no aclara si el modelo base `ACE-Music/ACE-Music-V1-Flash` impone condiciones adicionales que se hereden en el fine-tune.
- Dependencia de hardware: el despliegue documentado esta ligado a AMD Strix Halo (`gfx1151`) y ROCm 10.2.0 mediante el motor Braid; no hay soporte documentado para otras GPUs ni para pilas de inferencia habituales.
- Caveat de produccion: las metricas de rendimiento proceden de una unica configuracion de hardware y de peticiones en caliente; no se documentan pruebas de carga concurrente ni de estabilidad en ejecuciones prolongadas.
- El modelo es un fine-tune cuantizado en INT4; aunque se reportan SNR altos frente a la referencia, la cuantizacion puede degradar casos limite no cubiertos por los tests publicados.
- La model card no documenta el procedimiento de cuantizacion ni el dataset de ajuste, lo que dificulta evaluar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/ace-music-v1-flash-u4a16-halo
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio del motor Braid: https://github.com/robertefreeman/braid-halo
- Metodos y resultados de benchmarks: https://github.com/robertefreeman/braid-halo/blob/main/docs/BENCHMARKS.md
