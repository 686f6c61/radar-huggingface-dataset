# Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-4B-Flash-Tenstorrent-Tensix es una versión cuantizada en formato block-floating-point (`bfloat8_b`) del modelo base `adventists-ai/Sophon-Realtime-4B-Flash`, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante la pila `tt-metal` y `ttnn`. El repositorio no contiene pesos en punto flotante convencional para GPU, sino matrices lineales del decodificador situadas de forma bit-exacta sobre la rejilla `ttnn.bfloat8_b`, mientras que las capas de normalización y los embeddings permanecen en `bf16`.

El modelo es un transformer de tipo decoder-only, orientado a generación de texto, con aproximadamente 4.000 millones de parámetros activos y un entrenamiento concebido para cargas de baja latencia en tiempo real. La cuantización reduce el tamaño empaquetado del repositorio a 8,1 GB, de los cuales la carpeta `bfp8/` ocupa 4,639 GB, y mantiene una fidelidad alta frente a la referencia BF16: KL media de 0,001309 y top-1 de 98,31 %.

Su relevancia radica en que permite desplegar el modelo sobre hardware RISC-V con núcleos Tensix (Blackhole `p300c` en configuraciones de 1, 2 y 4 chips) sin depender de NVIDIA CUDA, con resultados medidos de throughput y consumo energético, y con paridad de generación greedy de 32/32 tokens frente a la referencia en CPU en configuraciones de 1 y 2 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según modelo base), cuantizado a block-floating-point para Tenstorrent Tensix |
| Parametros totales | ~4B (inferido del nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (`max_seq` configurado a 4224 en los benchmarks) |
| Tipos de cuantizacion | Decoder linear `bfloat8_b`; norms/embeddings en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`bfp8/`), con matrices cuantizadas en rejilla `ttnn.bfloat8_b` |

## Arquitectura y entrenamiento

El modelo base `adventists-ai/Sophon-Realtime-4B-Flash` (commit `052cb793`) es un transformer decoder-only de aproximadamente 4.000 millones de parámetros. La versión de Xylolabs no reentrena el modelo: aplica una cuantización GPTQ a block-floating-point con el formato `bfloat8_b` propio de `ttnn`, de modo que las matrices lineales del decodificador se almacenan en safetensors `bf16` cuyos valores caen bit-exactamente en la rejilla de cuantización. Las capas de normalización y los embeddings conservan precisión `bf16`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o razonamiento multi-paso con refuerzo. Tampoco se documenta si el modelo incorpora decodificación especulativa, aunque los benchmarks indican que la decodificación multi-token prediction (MTP) está desactivada ("MTP off") en las mediciones publicadas. La cuantización se valida frente a la referencia BF16 con una KL media de 0,001309 y una coincidencia top-1 del 98,31 %, y con paridad greedy de 32/32 tokens en 1 y 2 chips (31+1/32 en 4 chips) y una PCC mínima por capa de 0,999988-0,999993.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only.
- Ejecución nativa sobre Tenstorrent Blackhole (`p300c`) con `tensix-runner`, `tensix-kernels` y `tt-metal`/`ttnn`.
- Rendimiento en tiempo real medido (up to ~144 tok/s en 4 chips, batch 1, decodificación trazada simple).
- Compatibilidad con decodificación greedy verificada frente a referencia CPU.
- Integración con `oTensix` bajo el nombre corto `sophon-realtime:4b`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en tiempo real sobre hardware Tenstorrent: con 84,97 tok/s en 1 chip Blackhole y 143,89 tok/s sostenidos en 4 chips, el modelo puede generar respuestas interactivas con latencia sub-segundo por token, adecuado para interfaces de voz o chat síncrono sin GPU NVIDIA.
- Despliegue en entornos con restricciones de consumo energético: con 72,5 W (1 chip) y 0,822 J/token, encaja en servidores de borde o centros de datos con presupuesto térmico limitado donde CUDA no es viable.
- Inferencia distribuida en clústeres Tenstorrent: el soporte de `FABRIC_1D_RING` con TP2/TP4 permite escalar throughput de prefill (de 4.914 a 7.355 tok/s en pp512) manteniendo paridad de salida.
- Sustitución de referencias BF16 en producción: la KL media de 0,0013 y la paridad greedy 32/32 permiten usar la versión cuantizada sin cambios observables en completions deterministas, útil para pipelines con requisitos de reproducibilidad.
- Generación de código y texto estructurado en pipelines internos: como modelo de propósito general de 4B, puede integrarse en flujos de autocompletado, resumen o generación de plantillas siempre que se ejecute sobre Blackhole.
- Prototipado en investigación sobre cuantización block-floating-point: el repositorio sirve como referencia reproducible para validar cuadrículas `bfp8` en modelos de 4B con métricas de fidelidad y throughput publicadas.
- Despliegue en `oTensix` bajo el alias `sophon-realtime:4b`: útil para pipelines que gestionan múltiples modelos por identificador corto y que quieren evitar resolver rutas completas.

## Benchmarks y rendimiento

Mediciones en Blackhole `p300c` (180 W TDP, reloj de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `max_seq=4224`):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs CPU ref |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 4.914,52 | 84,97 | 71,73 | 88,12 | 72,5 | 0,822 | 32/32 greedy (PCC mín. capa 0,999992) |
| 2 | 6.537,03 | 122,58 | 102,70 | 134,43 | 136,8 | 1,018 | 32/32 greedy (PCC mín. capa 0,999988) |
| 4 | 7.355,53 | 131,92 | 114,32 | 143,89 | 223,7 | 1,554 | 31+1/32 greedy (PCC mín. capa 0,999993) |

Fidelidad de cuantización frente a BF16: KL media de 0,001309 y top-1 de 98,31 %.

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole `p300c`, en configuraciones de 1, 2 o 4 chips (TT-QuietBox 2).
- Empaquetado en disco: 4,639 GB para la carpeta `bfp8/`; el repositorio completo ocupa 8,1 GB.
- GPU NVIDIA: no compatible sin conversión; los pesos están en rejilla `ttnn.bfloat8_b` y no son safetensors estándar cargables por `vLLM` o `llama.cpp`.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` (branch `v0.4.0` o superior) o `oTensix` bajo el alias `sophon-realtime:4b`. Requiere descarga selectiva con `hf download --include "bfp8/*"`.
- Latencia/throughput estimados: 84,97-143,89 tok/s de generación y 4.914-7.355 tok/s de prefill según número de chips.
- Primera ejecución: compila kernels y tarda más de lo normal.
- En GPU de consumo (RTX 4090, etc.): no aplicable en el formato publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-Tenstorrent-Tensix | ~4B | No disponible (`max_seq=4224` en pruebas) | 85-144 tok/s en 1-4 chips Blackhole; KL 0,0013 vs BF16 | Apache 2.0 | Hugging Face + `tensix-runner` |
| adventists-ai/Sophon-Realtime-4B-Flash | ~4B | No disponible | Referencia BF16 de la cuantización | No disponible | Hugging Face |
| Sophon-Realtime-4B-Flash en GPU NVIDIA (cuantizaciones estándar) | ~4B | No disponible | No disponible | Apaches 2.0 (base) | No disponible |

No se dispone de datos comparativos publicados frente a otros modelos de la misma categoría en hardware Tenstorrent o NVIDIA.

## Limitaciones y advertencias

- Formato de pesos propietario: las matrices cuantizadas están en rejilla `ttnn.bfloat8_b` y no son cargables directamente por `vLLM`, TGI, `llama.cpp` u Ollama; requieren `tensix-runner` o `oTensix` con backend `ttnn`.
- Hardware específico: sólo se ha validado sobre Tenstorrent Blackhole `p300c`; no hay garantía de funcionamiento en Wormhole u otras generaciones.
- Métricas de "realtime" dependientes de la configuración: la latencia cambia drásticamente entre 1 y 4 chips (de 84,97 a 143,89 tok/s); con `max_seq=4224` la ventana efectiva puede limitar contextos largos.
- Degradación ligera en TP4: la paridad greedy baja de 32/32 a 31+1/32 en configuración de 4 chips.
- Ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información publicada, lo que impide evaluar calidad frente a modelos de tamaño similar.
- Idiomas y sesgos no documentados; no hay información sobre composición del dataset del modelo base ni sobre mitigaciones de sesgo o alucinación.
- Número de descargas y likes cero en el momento de la consulta, lo que sugiere adopción incipiente y menor soporte comunitario.
- Licencia Apache 2.0 en el repositorio cuantizado; el modelo base no publica detalles de licencia en la información disponible.
- Marcas: el proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio de cuantización (BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
