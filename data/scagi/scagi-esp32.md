# ScAGI/scagi-esp32

## Resumen

ScAGI ESP32-Pro v4 es una familia de checkpoints de lenguaje y conversacion de escala minima, disenados para ejecutarse en un ESP32 convencional (4 MiB de Flash, 328 KiB de DRAM real, sin PSRAM), desarrollada por ScAGI. Incluye cinco variantes con arquitecturas distintas —transformador cuantizado (`SGM3`/`SGM1` Q3_0/Q4_0), modelo de estado con memoria O(1) sin atencion (`SGD1` Q4_0), y un modelo de conteo sin multiplicaciones matriciales (`SGC1`)— que comparten un tokenizador BPE `r50k_base` de OpenAI reducido a un vocabulario V = 4096 (45,3 KiB, verificado byte a byte contra `tiktoken`).

El modelo mas grande de la familia, ScAGI-TS-7.4M v3, ocupa 2,95 MiB cuantizado en Q3_0-g64 y reporta 0,7507 bpb / 5,44 PPL en pruebas de TinyStories y 1,0345 bpb / 9,74 PPL en test de chat real no visto. La variante Turbo-O1-473K es la mas rapida y compacta en DRAM (3 KiB de estado O(1)), con 271,7 KiB de peso. Todos los checkpoints estan verificados formalmente con "Rattle" (teorema + tipado, 9/9 mutantes negativos rechazados) y se evaluan en un emulador hardware cycle-accurate de la placa ESP32-2432S028R ("CYD").

La relevancia del proyecto reside en demostrar que LLMs extremadamente cuantizados y arquitecturas alternativas (memoria O(1), gated dyadic, sin atencion) pueden caber en microcontroladores de bajo coste con Wi-Fi activo, ofreciendo inferencia offline. No obstante, las cifras de velocidad y ajuste fisico son estimaciones de emulador, no medidas reales sobre placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta por checkpoint: transformador cuantizado (`SGM3`, `SGM1`), estado O(1) gated-dyadic sin atencion (`SGD1`), conteo hash FNV-1a-64 sin matmuls (`SGC1`) |
| Parametros totales | ScAGI-TS-7.4M: ~7,4 M; Dyadic-2.4M: ~2,4 M; TS-2.1M: ~2,1 M; Turbo-O1-473K: ~473 K; Counts v3: 65K "slots" (sin parametros densos); no disponible el desglose exacto por capa |
| Parametros activos | No es MoE; no aplica / no disponible |
| Longitud de contexto | Depende de la variante: TS-7.4M `ctx=32` (Wi-Fi ON) o `ctx=64` (Wi-Fi OFF); TS-2.1M `ctx=64` (Wi-Fi ON) o `ctx=128` (Wi-Fi OFF); Turbo-O1 y Dyadic: estado O(1) sin KV cache; Counts: O(1) |
| Tipos de cuantizacion | Q3_0-g64, Q4_0-g32; SGC1 sin cuantizacion (hash); tokenizador BPE lossless |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Binario propietario: `SGM3`, `SGM1`, `SGD1`, `SGC1`, `SGTK` (ficheros `.bin`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La familia agrupa cinco arquitecturas diferentes bajo un mismo tokenizador BPE `r50k_base` de OpenAI con vocabulario truncado a 4096 tokens (45,3 KiB, verificado contra `tiktoken` 4096/4096). Los checkpoints `SGM3`/`SGM1` son transformadores cuantizados con pesos Q3_0-g64 y Q4_0-g32 respectivamente, que mantienen KV cache (64 KiB para el TS-7.4M a `ctx=32`). Los modelos `SGD1` (Dyadic-2.4M y Turbo-O1-473K) emplean una arquitectura "gated-dyadic" con memoria O(1) y cero atencion, con 9 KiB y 3 KiB de estado respectivamente. El modelo `SGC1` (Counts v3) es un n-grama basado en hash FNV-1a-64 sobre 65 000 slots, sin operaciones matriciales.

No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO. Los datasets referenciados son `roneneldan/TinyStories` y `HuggingFaceTB/everyday-conversations-llama3.1-2k`. La innovacion tecnica principal es la verificacion formal con "Rattle" (pruebas de teorema y tipado, 9/9 mutantes negativos rechazados) y la ejecucion dentro de un emulador cycle-accurate con cache XIP de 32 KiB y limite de DRAM Wi-Fi de 328 KiB.

## Capacidades

- Generacion de texto en ingles a escala de cuento corto y conversacion de dominio acotado.
- Chat conversacional multi-turno en ventanas muy cortas (32–128 tokens segun variante).
- Inferencia completamente offline en microcontrolador ESP32 (sin PSRAM).
- Modo "thinking" no disponible; no se reportan capacidades de razonamiento complejo ni matematicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo ingles.
- Capacidades especiales: arquitectura de estado O(1) en las variantes Dyadic y Turbo-O1; modelo de conteo sin matmuls en Counts; tokenizador BPE lossless compatible con `r50k_base` de OpenAI.

## Casos de uso

- Juguetes conversacionales offline en placas ESP32-2432S028R ("CYD"): el modelo TS-7.4M o Turbo-O1 puede generar respuestas cortas en ingles sin conexion, apropiado por su tamano de 265 KiB a 2,95 MiB y su ajuste a 328 KiB de DRAM.
- Demostraciones educativas de inferencia LLM en microcontroladores: las variantes con cuantizacion Q3_0/Q4_0 y tokenizador reducido permiten ilustrar BPE, cuantizacion y KV cache en un aula o laboratorio con hardware de bajo coste.
- Generacion de cuentos cortos en ingles: el modelo TS-7.4M esta entrenado sobre TinyStories y reporta 5,44 PPL en ese dominio, adecuado para narrativas simples de pocas frases.
- Integracion en dispositivos IoT de bajo consumo con Wi-Fi: la variante Turbo-O1-473K cabe con 105 KiB de DRAM libre y ofrece estado O(1), permitiendo tareas de autocompletado o respuestas predefinidas.
- Prototipado de tokenizadores BPE verificados contra `tiktoken`: el tokenizador compartido `tok_r50k_4096.bin` (45,3 KiB) puede reutilizarse en otros proyectos edge que necesiten el vocabulario `r50k_base` reducido.
- Benchmarking de arquitecturas alternativas (gated-dyadic, O(1) memory, count-based) frente a transformadores cuantizados: la familia incluye varias arquitecturas comparables bajo el mismo tokenizador, util para investigacion sobre eficiencia en edge.
- Evaluacion de pipelines de verificacion formal (Rattle) y emulacion hardware cycle-accurate: util como caso de estudio de reproducibilidad y honesty reporting en modelos tiny.

## Benchmarks y rendimiento

Resultados de perplejidad y bits por byte reportados por el autor:

| Checkpoint | TinyStories Test (bpb / PPL) | Chat real no visto (bpb / PPL) | DRAM Wi-Fi ON |
|---|---:|---:|---|
| ScAGI-TS-7.4M v3 | 0,7507 / 5,44 | 1,0345 / 9,74 | 64 KiB KV (`ctx=32`) |
| ScAGI-Turbo-O1-473K | 1,0916 / 11,75 | 1,3858 / 21,09 | 3,0 KiB O(1) |
| ScAGI-Dyadic-2.4M v3 | 0,8903 / 7,46 | 1,1020 / 11,30 | 9,0 KiB O(1) |
| ScAGI-TS-2.1M | 0,8278 / 6,48 | 2,5833 / 293,86 | 64 KiB KV (`ctx=64`) |
| ScAGI-Counts v3 | 2,0056 / 96,81 | 1,8558 / 60,58 | < 2 KiB O(1) |

Rendimiento en emulador Pure Rattle (estimaciones, no medidas fisicas):

| Modelo | XIP Hit % | 1 nucleo (tok/s) | 2 nucleos (tok/s) | Ingles ch/s |
|---|---:|---:|---:|---:|
| Turbo-O1-473K | 96,87% | 11,01 | 16,34 | 36,0 / 53,4 |
| Dyadic-2.4M v3 | 96,86% | 2,18 | 3,28 | 10,7 |
| TS-7.4M v3 | 96,87% | 0,72 | 1,07 | 3,5 |
| TS-2.1M | 96,86% | 2,53 | 3,78 | 12,4 |
| Counts v3 | 99,66% | 369,5 | 385,0 | 1259 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: ESP32-2432S028R ("CYD") con 4 MiB de Flash, 328 KiB de DRAM (520 KiB SRAM) y sin PSRAM.
- VRAM/DRAM estimada: de 3,0 KiB (Turbo-O1) a 64 KiB de KV cache (TS-7.4M a `ctx=32`). El modelo TS-7.4M a `ctx=64` produce OOM con Wi-Fi activo; TS-2.1M a `ctx=128` tambien.
- GPU: no aplica; el proyecto no reporta ejecucion en GPU. No disponible para A100, H100, RTX 4090.
- Despliegue: firmware propio (repositorio GitHub `scagi-esp32`), emulador Pure Rattle `-O3 --no-fallback`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: estimaciones de emulador calibradas contra la medicion reportada por Lukas Wesemann (16,6–17,0 tok/s en CYD). No son mediciones fisicas independientes.
- Emulacion: cache XIP de 32 KiB (1024x32 B), 400 ciclos LX6 por fallo (19,2 MB/s), limite DRAM Wi-Fi de 328 KiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (chat) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ScAGI-TS-7.4M v3 | ~7,4 M | 32–64 tokens | 9,74 PPL | MIT | Hugging Face + GitHub |
| ScAGI-Turbo-O1-473K | ~473 K | O(1) | 21,09 PPL | MIT | Hugging Face + GitHub |
| ScAGI-Dyadic-2.4M v3 | ~2,4 M | O(1) | 11,30 PPL | MIT | Hugging Face + GitHub |
| ScAGI-TS-2.1M | ~2,1 M | 64–128 tokens | 293,86 PPL | MIT | Hugging Face + GitHub |
| ScAGI-Counts v3 | 65K slots | O(1) | 60,58 PPL | MIT | Hugging Face + GitHub |

Alternativas externas comparables: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se reportan analisis de sesgos; entrenado sobre TinyStories y un dataset conversacional acotado, por lo que puede reproducir sesgos presentes en esas fuentes.
- Alucinacion: alta probabilidad en modelos de escala de miles o cientos de miles de parametros con perplejidades de 10–20 PPL en chat; no apto para tareas factuales.
- Contexto e idioma: ventana de 32–128 tokens y solo ingles; no soporta multilingue ni contexto largo.
- Licencia: MIT permite uso comercial, pero la info de atribucion queda truncada en la model card ("Code, Firmware, Ra...").
- Caveat de produccion: las cifras de velocidad y ajuste fisico son estimaciones de emulador, no mediciones reales sobre placa; el ajuste fisico de los modelos con KV cache en ESP32 no esta establecido hasta medirlo en hardware real.
- DRAM reportada: cuenta payloads de KV/estado antes de overhead de allocator y firmware.
- Repositorio de 0,0 GB segun la ficha de Hugging Face: puede indicar que los pesos no estan subidos a HF, solo referencia a GitHub.
- Descargas y likes: 0; el proyecto no tiene adopcion publica verificable todavia.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/scagi-esp32
- Repositorio GitHub: https://github.com/Marxist-Leninist/scagi-esp32/tree/main/esp32-pro
- Releases: https://github.com/Marxist-Leninist/scagi-esp32/releases/tag/v4.0-esp32-pro
- Playground: https://zqx.lat/scagi-esp32/
- Mirrors: https://opentransformers.dynv6.net/scagi-esp32/, https://sg1.opentransformers.dynv6.net/scagi-esp32/, https://sg2.opentransformers.dynv6.net/scagi-esp32/
- Datasets: https://huggingface.co/datasets/roneneldan/TinyStories y https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
