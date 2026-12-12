# unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70

## Resumen

Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70 es un artefacto de cuantización e inferencia publicado por el usuario unigilby dentro del ecosistema TensorFold. No se trata de un modelo base entrenado desde cero, sino del drafter especulativo DFlash2 del modelo RadixArk/Qwen4-35B-A3B-Dflash2, reempaquetado en el formato SiOQ (Silicon-Optimized Quantization) v0.8.0 con layout ABI NV_SM70 para GPUs NVIDIA Volta (sm_70), concretamente la Tesla V100-PCIE-32GB.

El repositorio es un complemento opcional que debe emparejarse con un segundo artefacto, unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70, que contiene los pesos principales del modelo en precisión mixta de aproximadamente 7,6 bits por peso. El drafter se usa para decodificación especulativa: propone tokens que el modelo principal verifica en paralelo, acelerando la generación sin alterar la distribución de salida.

La relevancia de esta ficha es acotada pero técnica: documenta una vía para ejecutar un modelo MoE de 35B parámetros totales y 3B activos en hardware Volta de 32 GB, un caso de uso que las pilas de inferencia convencionales (vLLM, TGI) no cubren bien por la falta de soporte moderno para sm_70. El repositorio pesa 0,8 GB y no contiene ficheros safetensors propios (0 archivos .safetensors), según indica la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada del modelo base Qwen4-35B-A3B); el artefacto es un drafter especulativo DFlash2 en formato SiOQ |
| Parámetros totales | 35B (modelo base); el drafter es un componente auxiliar de tamaño no especificado |
| Parámetros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de ejemplo de la model card con `--context 65536`) |
| Tipos de cuantización | SiOQ v0.8.0, nivel L0, drafter a 4 bits (`--drafter-bits 4`); pesos principales empaquetados a ~7,6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ0001 (zero-copy mmap), layout_abi NV_SM70; sin ficheros .safetensors |
| Librería de inferencia | tensorfold (runtime nativo, binario `tensorfold-native`) |
| Hardware objetivo | NVIDIA Tesla V100-PCIE-32GB (sm_70, Volta) |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, según la nomenclatura del identificador. Sobre esa base, el artefacto aquí documentado es un drafter de decodificación especulativa DFlash2: un modelo pequeño que predice varios tokens candidatos que el modelo principal valida en una sola pasada, reduciendo el número de pasos de decodificación secuencial.

El empaquetado SiOQ (Silicon-Optimized Quantization) es una pila de formato de pesos y kernels orientada a maximizar el ancho de banda de memoria por generación de ISA. En este caso se aplica el layout NV_SM70 para Volta, con precisión mixta y decodificación especulativa graphead (R6c) en el runtime TensorFold. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base usó RLHF o DPO; la model card no incluye esos datos. Tampoco se documenta la innovación concreta de DFlash2 más allá de su función como drafter.

## Capacidades

- Generación de texto y decodificación autorregresiva acelerada mediante decodificación especulativa (hasta 2,36× en código con temperatura 0 según las mediciones del autor).
- Razonamiento y generación de código: los benchmarks internos del autor reportan velocidades en modo código y chat por separado.
- Soporte de decodificación con temperatura 0 (greedy) y temperatura 1.0, con métricas diferenciadas para cada régimen.
- Servicio HTTP con endpoint compatible con el runtime tensorfold (`serve`), incluyendo ejecución en paralelo (`--parallel 4`) y descarga por inactividad configurable (`--idle-unload`).
- Verificación de integridad mediante SHA256SUMS.
- Capacidades multilingües, tool calling, agentes o visión: no disponible en la información proporcionada; corresponden al modelo base, no documentadas aquí.

## Casos de uso

- Inferencia de un MoE de 35B en una única V100 de 32 GB: el emparejamiento de este drafter con los pesos principales a 7,6 bpw permite servir el modelo completo en 23.984 MiB de VRAM, un escenario inviable con pilas convencionales en Volta.
- Aceleración de generación de código en producción: con decodificación especulativa se alcanzan 258 tok/s en modo greedy y más de 205 tok/s a temperatura 1.0 en código, útil para autocompletado o generación de parches en pipelines de CI/CD.
- Servicio de chat multi-turno: el runtime admite contexto de 65.536 tokens y 4 peticiones en paralelo, adecuado para asistentes conversacionales con historial largo.
- Reproducción de benchmarks de velocidad: permite comparar modos plain, DFlash2 y MTP incorporado sobre el mismo hardware, útil para investigación en decodificación especulativa.
- Despliegue en infraestructura legacy: organizaciones con flotas de V100 que no pueden migrar a Ampere o Hopper pueden mantener cargas de generación de texto con este stack.
- Validación de integridad en entornos regulados: el flujo con `sha256sum -c SHA256SUMS` facilita la verificación de artefactos antes de desplegar.
- Experimentación con formatos de cuantización: el formato SiOQ y el layout ABI permiten estudiar el impacto de la cuantización por ISA en fidelidad numérica y rendimiento.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en la model card, sobre 1× V100-PCIE-32GB con el stack de kernels Volta R6:

| Modo | VRAM | T=0 código / chat | T=1.0 código / chat | Aceleración vs plain (T=1.0) |
|---|---:|---:|---:|---:|
| Plain (`--no-drafts`) | 23.984 MiB | 86,7 / 86,5 tok/s | 86,68 / 86,49 tok/s | 1,00× |
| DFlash2 (este artefacto, R6c) | 23.984 MiB | 258,40 / 142,72 tok/s | 204,54 / 126,24 tok/s | 2,36× / 1,46× |
| MTP incorporado (baseline 200 W) | 25.400 MiB | 97,37 / 71,66 tok/s | 94,33 / 75,82 tok/s | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM: 23.984 MiB para el emparejamiento completo (pesos principales + drafter) en una V100-PCIE-32GB; el baseline MTP consume 25.400 MiB.
- GPU: NVIDIA Tesla V100-PCIE-32GB (sm_70, Volta) es el objetivo declarado. No se documenta compatibilidad con otras arquitecturas.
- GPU de consumo: no disponible; el layout NV_SM70 está pensado para Volta de centro de datos, no para tarjetas consumer.
- Despliegue: runtime nativo tensorfold (`tensorfold-native serve`), con flags `--drafter`, `--drafter-bits 4`, `--context`, `--parallel` y `--idle-unload`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 258 tok/s (greedy, código) y 205+ tok/s (T=1.0, código) con el stack R6; latencia no publicada.
- Almacenamiento: repositorio de 0,8 GB para el drafter; los pesos principales se descargan por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este artefacto (drafter DFlash2 SiOQ) | auxiliar de un MoE 35B/3B | 65.536 | Apache 2.0 | Hugging Face, runtime tensorfold | Solo Volta sm_70; requiere pesos principales aparte |
| unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70 | 35B totales / 3B activos | 65.536 | Apache 2.0 | Hugging Face | Pesos principales del mismo stack; sin drafter |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin reempaquetar |
| MTP incorporado del modelo base | 35B totales / 3B activos | no disponible | no disponible | incluido en el runtime | Baseline de 97,37 tok/s en código |

No se dispone de comparación con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere los pesos principales unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70 y el runtime tensorfold para funcionar.
- Compatibilidad restringida a sm_70 (Volta); no hay soporte documentado para Ampere, Hopper, Ada ni GPUs consumer.
- El repositorio no contiene ficheros .safetensors (0 archivos), por lo que no es cargable con transformers, vLLM ni llama.cpp.
- Las cifras de rendimiento proceden del autor y no han sido verificadas de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- No se documentan sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en esta información.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/Qwen4-35B-A3B-Dflash2, cuya licencia no consta en la información disponible.
- El contexto de 65.536 tokens es el valor de ejemplo del comando de servicio, no una especificación garantizada del modelo base.
- La fecha de creación (2026-12-12) y la nomenclatura Qwen4 deben tratarse con cautela: no hay verificación independiente de la procedencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70
- Pesos principales: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
