# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 es una exportación cuantizada en block floating point del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs para su ejecución sobre hardware Tenstorrent (arquitectura Tensix/Blackhole). El modelo es un transformer MoE de 30 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token (la nomenclatura A3B del nombre base así lo indica), optimizado mediante cuantización selectiva: las proyecciones de entrada de Mamba-2 y las capas up/down de expertos enrutados y compartidos se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 usan `bfloat8_b`, dejando el resto en `bf16`/`fp32`.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un modelo de razonamiento y generación multilingüe sobre aceleradores no-GPU, con benchmarks medidos en Blackhole p300c (TT-QuietBox 2). El paquete empaquetado ocupa 19,006 GB y la precisión se valida con una divergencia KL media de 0,0543 sobre 8 188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano), con paridad greedy de 31/32 y PCC de capa de 0,999989.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Mamba-2 (híbrida) |
| Parametros totales | 30B (según nomenclatura del modelo base; no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (Mamba-2 in, expertos up/down), `bfloat8_b` (atención, Mamba-2 out), resto `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (other) |
| Formato de pesos | safetensors (empaquetado en `bfp4-packed/`) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención con capas Mamba-2 dentro de un diseño MoE, según se deduce de los nombres de carpeta y de las capas cuantizadas (`Mamba-2 in`, `Mamba-2 out`, `attention`, expertos enrutados y compartidos). El modelo base fue entrenado por NVIDIA; esta exportación no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha es la cuantización en block floating point específica para Tensix: se aplica `bfloat4_b` a las proyecciones de entrada de Mamba-2 y a las capas up/down de expertos, y `bfloat8_b` a la atención y a la salida de Mamba-2, manteniendo el resto en `bf16`/`fp32`. El resultado es un paquete de 19,006 GB con KL media de 0,0543 sobre 8 188 posiciones de texto en inglés y coreano, y paridad greedy de 31/32 frente al modelo BF16 de referencia. La ejecución se realiza con `tensix-runner` sobre TT-QuietBox 2 (Blackhole p300c, 180 W TDP, batch 1, decode plano, kernels trazados, ttnn 0.83.0).

## Capacidades

- Generación de texto multilingüe en inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y generación de código (capacidades heredadas del modelo base Nemotron-3-Nano).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores Tenstorrent: el modelo se ejecuta en Blackhole p300c con 61,8 W en un solo chip y 132,84 tok/s en tg128 d0, lo que lo hace adecuado para despliegues con restricciones térmicas y energéticas (0,459 J/tok).
- Escalado multi-chip con tensor parallelism: con TP2 se alcanzan 185,60 tok/s en tg128 d0 y 182,76 tok/s en tg128 d4096, útil para servir cargas concurrentes en clústeres Tenstorrent.
- Generación de texto multilingüe en producción: soporta seis idiomas (en, es, fr, de, ja, it) y puede integrarse en pipelines de traducción, resumen y atención al cliente multi-turno.
- Evaluación de cuantización block floating point: sirve como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente al modelo BF16 (KL 0,0543, paridad greedy 31/32) en flujos de investigación sobre compresión de modelos.
- Prototipado de agentes y asistentes de código: el modelo base Nemotron-3-Nano está orientado a razonamiento y generación de código, por lo que puede usarse en entornos de desarrollo con hardware Tenstorrent.
- Investigación en arquitecturas híbridas Mamba-2 + atención: al exponer capas Mamba-2 cuantizadas de forma diferenciada, permite estudiar sensibilidad por tipo de capa en modelos MoE híbridos.

## Benchmarks y rendimiento

Benchmarks medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, ttnn 0.83.0; PCC de capa 0,999989, paridad greedy 31/32):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de fidelidad de cuantización: KL media de 0,0543 sobre 8 188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en aceleradores Tenstorrent Tensix, no en GPU.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 (TP2) y 4 (TP4) chips.
- Tamaño del paquete empaquetado: 19,006 GB (`bfp4-packed/`).
- Consumo medido: 61,8 W (1 chip), 111,1 W (TP2), 177,8 W (TP4).
- Despliegue: `tensix-runner` (repositorio github.com/XylolabsInc/tensix-runner), con descarga vía `hf download` incluyendo `bfp4-packed/*`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato está orientado a `ttnn`/`tt-metal`/`tt-forge`.
- Latencia y throughput: 132,84 tok/s (tg128 d0, 1 chip), 185,60 tok/s (TP2), 127,17 tok/s (TP4); pp512 de 365 tok/s en 1 chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base) | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face |
| Esta exportación (Tenstorrent Tensix BFP4/Attn8/MambaOut8) | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, 19,006 GB empaquetado |
| Alternativas de la misma categoría (MoE ~30B) | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base BF16 es la más relevante: la exportación reduce el tamaño a 19,006 GB y mantiene una KL media de 0,0543 con paridad greedy de 31/32, a cambio de requerir hardware Tenstorrent y `tensix-runner`.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a hardware Tenstorrent Tensix; no es ejecutable directamente en GPU con vLLM, llama.cpp u Ollama según la información disponible.
- La cuantización block floating point introduce una divergencia medible (KL 0,0543; paridad greedy 31/32), por lo que no es equivalente bit a bit al modelo BF16.
- El recuento de parámetros (30B totales, ~3B activos) procede de la nomenclatura del modelo base y no está verificado en esta ficha.
- La licencia es nvidia-nemotron-open-model-license (other), con cambios documentados en `NOTICE`; deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- Los scripts auxiliares están bajo Apache 2.0 (`CODE_LICENSE`), distinta de la licencia del modelo.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto máxima ni capacidades de tool calling o agentes.
- Los benchmarks publicados cubren solo inferencia en Blackhole p300c; no hay datos de rendimiento en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: `BENCHMARKS.md` (en el repositorio del modelo)
- Licencia: `LICENSE` (nvidia-nemotron-open-model-license) y `CODE_LICENSE` (Apache 2.0)
