# RTorney/Qwen4-35B-A3B-Tarkh-v2

## Resumen

Qwen4-35B-A3B-Tarkh-v2 es una cuantizacion multi-nivel del modelo Qwen4-35B-A3B (un transformer MoE disperso de 35.000 millones de parametros con 3.000 millones activos) publicada por el usuario RTorney. El modelo base es de Qwen y este repositorio lo redistribuye en el formato nativo `TARKH001` del motor de inferencia Tarkh, un runtime en C++20 orientado a dispositivos sin GPU dedicada: telefonos Android e iOS, Raspberry Pi 5, portatiles y equipos de escritorio con CPU ARM64 o x86-64.

La propuesta es llevar un modelo de 35B con los 256 expertos intactos (sin poda) a un telefono de 8-12 GB de RAM o a una Raspberry Pi 5, mediante cuantizacion muy agresiva (entre 1,95 y 3,63 bits por peso) mas un sidecar PLE obligatorio de 5,07 GiB que se transmite con `pread()` usando solo 8,1 MiB de RAM. El repositorio agrupa cuatro niveles de calidad (`M-Compact`, `M`, `L`, `XL`) y varios borradores de decodificacion especulativa sin perdida (`dflash2`), ademas de un encoder de vision opcional en GGUF.

Es relevante porque documenta una via practica de inferencia local de un MoE de gran tamano en hardware movil, con cifras concretas de rendimiento por nivel y un formato propio que compite con GGUF en el nicho edge. La licencia es Apache 2.0 y el repo ocupa 52,3 GB, lo que refleja que contiene todas las variantes en un unico lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (modelo base Qwen4-35B-A3B; 40 capas, 256 expertos) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible de forma explicita; el material menciona pruebas hasta 256K |
| Tipos de cuantizacion | Cuantizacion propia TVQ en formato `TARKH001`: `M-Compact` 1,95 bpw (7,96 GiB), `M` 2,15 bpw (8,79 GiB), `L` 2,77 bpw (11,33 GiB), `XL` 3,63 bpw (14,84 GiB); sidecar PLE de 5,07 GiB |
| Idiomas soportados | No disponible (el borrador especulativo se describe como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato nativo `TARKH001`); encoder de vision opcional en GGUF (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) disperso con 35B de parametros totales y 3B activos por token, organizado en 40 capas con 256 expertos. Esta version cuantizada no poda ningun experto: los 256 estan presentes en las 40 capas, segun la model card. Los pesos se reempaquetan en el formato `TARKH001` con alineacion especifica para ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux, Raspberry Pi 5 y GPUs Vulkan.

La innovacion tecnica principal es el esquema de cuantizacion TVQ con niveles seleccionables y un sidecar PLE separado que se lee bajo demanda. Ademas, el repo incluye borradores de decodificacion especulativa `dflash2` (un drafter de 5 capas `DF2P` de 212 MiB en version v2.5, con selector calibrado de rango 256) que verifica de forma sin perdida (0-ULP) las salidas del modelo objetivo. No se dispone de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento y matematicas: la model card reporta GSM8K entre 72,5% y 85,5% segun el nivel de cuantizacion.
- Generacion de codigo: HumanEval entre 61,59% y 81,71% segun nivel.
- Vision opcional mediante un encoder ViT de 27 capas en GGUF (`mmproj`, 586 MiB) que se descarga aparte.
- Decodificacion especulativa sin perdida con borradores `dflash2` v2.0, v2.1 y v2.5 (este ultimo con variante multi-escala MS-16).
- Ejecucion en CPU sin GPU dedicada, con aceleracion opcional Vulkan en Tarkh v2.1.
- Compatibilidad multi-plataforma: Android, iOS (beta), macOS, Linux, Raspberry Pi 5 y escritorio Rust.
- No se documenta soporte explicito de tool calling ni de modos de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente local en telefono de gama alta: con el nivel `M-Compact` (7,96 GiB) o `M` (8,79 GiB) el modelo cabe en 8-12 GB de RAM y funciona sin conexion, util para privacidad de datos y escenarios sin cobertura.
- Inferencia en Raspberry Pi 5: los niveles `M` y `L` caben en la Pi 5 de 16 GB; los borradores `dflash2` v2.5 reportan mejoras del 14% al 56% frente a v2.1.4 en pruebas de 0,5K a 256K, lo que lo hace viable para prototipos y automatizacion de bajo coste.
- Codigo asistido en portatil sin GPU: con `L` (11,33 GiB) o `XL` (14,84 GiB) sobre CPU x86-64 AVX2 se obtiene HumanEval de 72,56% o 81,71%, suficiente para autocompletado y revision en entornos de desarrollo locales.
- Procesamiento de documentos con vision: el encoder `mmproj` Q8_0 permite extraer informacion de imagenes y capturas en el mismo dispositivo, sin subir ficheros a la nube.
- Despliegue en escritorio con GPU Vulkan: en una RTX 3090 la model card cita 118-131 tok/s con aceleracion Auto-Vulkan en Tarkh v2.1, adecuado para servir un endpoint local a equipos de un mismo laboratorio.
- Evaluacion de cuantizacion para investigacion: al incluir cuatro niveles y varios borradores en un mismo repo, permite medir la perdida de calidad por bit y comparar con formatos como GGUF en condiciones controladas.
- Automatizacion de tareas de texto en entornos aislados (air-gapped): al no requerir nube ni GPU, encaja en entornos con restricciones de red o de hardware.

## Benchmarks y rendimiento

Datos publicados en la model card (suite de 4.959 items; "4-Bench Avg" y porcentaje respecto a BF16):

| Nivel | Tamano | 4-Bench Avg | % BF16 | GSM8K | HumanEval | TC16 |
|---|---:|---:|---:|---:|---:|---:|
| `M-Compact` (1,95 bpw) | 7,96 GiB | 70,31% | no disponible | 72,50% | 61,59% | 16/16 |
| `M` (2,15 bpw) | 8,79 GiB | 71,72% | 96,7% | 73,0% | no disponible | 15/16 |
| `L` (2,77 bpw) | 11,33 GiB | 72,67% | 98,0% | 83,00% | 72,56% | 16/16 |
| `XL` (3,63 bpw) | 14,84 GiB | 73,60% | 99,2% | 85,50% | 81,71% | 16/16 |

Otros datos de rendimiento citados: el drafter `dflash2` v2.5 logra picos de 47,2/61,1 tok/s en S24 Ultra y 25,0 tok/s en Pi 5 a 0,5K; la variante MS-16 alcanza 48,8/63,9 tok/s en S24 Ultra. En RTX 3090 con Auto-Vulkan se citan 118-131 tok/s. El nivel `XL` se compara con un `UD-IQ2_XXS` de 21,79 GiB, con 6,95 GiB menos de tamano y calidad equivalente segun el autor.

## Requisitos de hardware

- VRAM/RAM estimada: `M-Compact` 7,96 GiB + sidecar PLE 5,07 GiB (streaming con 8,1 MiB de RAM); `M` 8,79 GiB; `L` 11,33 GiB; `XL` 14,84 GiB. El sidecar PLE es obligatorio en todos los niveles.
- GPU recomendadas: RTX 3090/4090/5090 con Vulkan para el nivel `XL`; el resto de niveles estan disenados para CPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 para `XL`; en telefonos de 8-12 GB para `M-Compact` y `M`; en Raspberry Pi 5 de 16 GB para `M` y `L`.
- Opciones de despliegue: motor Tarkh (v2.0.1+ para `L` y `XL` en CPU; v2.1+ para `M-Compact` y Auto-Vulkan), app movil Tarkh para Android y beta de iOS, companion de escritorio en Rust. El encoder de vision usa GGUF, compatible con llama.cpp.
- Latencia y throughput: 118-131 tok/s en RTX 3090 con Vulkan; 25,0 tok/s en Pi 5 a 0,5K con el drafter v2.5; 47,2/61,1 tok/s de pico en S24 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-v2 (`XL`) | 35B MoE (3B activos) | hasta 256K en pruebas | 4-Bench 73,60% (99,2% BF16) | Apache 2.0 | Hugging Face, motor Tarkh |
| Qwen4-35B-A3B (base BF16) | 35B MoE (3B activos) | no disponible | referencia 100% | Apache 2.0 | Hugging Face |
| Cuantizacion `UD-IQ2_XXS` citada por el autor | 35B MoE | no disponible | equivalente al `XL` segun el autor | no disponible | no disponible |
| Otros modelos edge de 7-8B densos | 7-8B | 8K-128K tipico | inferior en razonamiento y codigo | variable | amplia |

La comparativa con modelos densos de 7-8B es cualitativa: el MoE de 35B con 3B activos ofrece mas capacidad por token a coste de computo similar, pero requiere el sidecar PLE y un runtime especifico. No se dispone de comparativas cuantitativas con otros modelos MoE de tamano parecido en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,95-3,63 bpw implica perdida de calidad medible: el nivel `M-Compact` baja a 61,59% en HumanEval frente a 81,71% del `XL`.
- El formato `.tarkh` es propietario del motor Tarkh; no es compatible con llama.cpp, vLLM ni Ollama, lo que limita la portabilidad y aumenta el riesgo de dependencia de un proyecto pequeno.
- El sidecar PLE de 5,07 GiB es obligatorio y anade complejidad de despliegue; su ausencia impide la ejecucion.
- La model card no detalla sesgos, tasa de alucinacion ni cobertura idiomatica; el modelo base es de Qwen y hereda sus sesgos, pero no se documentan.
- El repo tiene 52,3 GB y muy pocas descargas (5) y likes (0), lo que sugiere poca validacion comunitaria independiente.
- Las cifras de rendimiento provienen del autor y no se han verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo del encoder de vision GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Motor Tarkh: https://github.com/RubenTorney/tarkh
- Guia de benchmarks en telefono: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificacion del formato: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
