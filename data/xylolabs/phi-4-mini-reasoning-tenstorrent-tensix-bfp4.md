# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo de razonamiento Microsoft Phi-4-mini-reasoning, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole) mediante el runtime `tensix-runner`. El modelo mantiene la arquitectura y los pesos del original, pero reorganiza los tensores en "tiles" Tensix y aplica block floating point (BFP) para reducir el tamaño del repositorio a 4,7 GB.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de un modelo de razonamiento compacto sobre hardware NPU alternativo a GPU, con métricas publicadas de rendimiento y consumo energético en chips Blackhole p300c. El export incluye cuantización mixta: `bfloat4_b` en capas MLP, `bfloat8_b` en atención y `bf16` en el resto, con una divergencia KL media de 1,1629 sobre 16.192 posiciones en inglés y coreano.

El modelo base es Phi-4-mini-reasoning de Microsoft, orientado a tareas de razonamiento paso a paso con modo de pensamiento (etiquetas think). Esta exportación está pensada exclusivamente para el stack de Tenstorrent; para su uso en Transformers es necesario desempaquetar los pesos a `bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning); exportación en tiles Tensix con block floating point |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | Inglés (según la model card); la evaluación KL incluye también coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a `bf16` |

## Arquitectura y entrenamiento

El modelo base, Microsoft Phi-4-mini-reasoning, es un transformer de razonamiento de la familia Phi-4-mini, entrenado para producir cadenas de razonamiento antes de la respuesta final (modo de pensamiento con etiquetas think). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La contribución de esta exportación es de formato y cuantización, no de entrenamiento: Xylolabs aplica una cuantización de tipo block floating point con precisión mixta (4 bits en bloque para MLP, 8 bits en bloque para atención) y empaqueta los tensores en el layout de tiles que espera el hardware Tensix. El resultado es un único directorio `bfp4-packed/` de 4,689 GB. La fidelidad de la cuantización se mide con una divergencia KL media de 1,1629 sobre 16.192 posiciones de WikiText-2 y Wikipedia en coreano. El runtime requiere `tensix-runner` en el commit `e4361257` o posterior.

## Capacidades

- Generación de texto en inglés con modo de razonamiento paso a paso (etiquetas think).
- Razonamiento matemático y lógico propio de la familia Phi-4-mini-reasoning.
- Generación y comprensión de código (capacidad heredada del modelo base).
- Ejecución sobre NPUs Tenstorrent Tensix mediante `tensix-runner`, con soporte de trazado de kernels (`--kernels`).
- Despliegue multi-chip con paralelismo de tensor (TP2 en 2 chips, TP4 en 4 chips) verificado con paridad greedy 32/32 y PCC mínimo por capa de 0,999986.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: despliegue del modelo en chips Blackhole p300c o Wormhole usando `tensix-runner`, aprovechando el bajo consumo (77,2 W en 1 chip) para entornos con restricciones energéticas.
- Servicio de generación de texto en inglés de baja latencia: con 117,64 tok/s de decodificación en 1 chip y 5.876 tok/s de prefill (pp512), es adecuado para aplicaciones interactivas de pregunta-respuesta.
- Evaluación de cuantización BFP4/BFP8: el export sirve como referencia para estudiar el impacto de block floating point en un modelo de razonamiento, con métricas KL publicadas.
- Despliegue escalado horizontalmente: el soporte TP2 y TP4 permite repartir el modelo entre 2 o 4 chips Blackhole cuando se requiere mayor throughput (135,20 tok/s en 4 chips).
- Investigación en runtimes alternativos: útil para desarrolladores que comparan el stack `tt-metal`/`ttnn`/`tt-forge` frente a vLLM o llama.cpp en GPUs.
- Integración en pipelines de Transformers tras desempaquetado: mediante `python -m tensix_bfp.packed unpack` se obtienen pesos `bf16` utilizables en el ecosistema Hugging Face para validación o fine-tuning de referencia.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Fidelidad de cuantización: KL media de 1,1629 sobre 16.192 posiciones (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). No está diseñado para GPU.
- Tamaño del export: 4,689 GB en `bfp4-packed/`; el repositorio completo ocupa 4,7 GB.
- Configuraciones verificadas: 1, 2 y 4 chips Blackhole con `tensix-runner` (commit `e4361257` o posterior).
- Software: `ttnn 0.83.0`, stack `tt-metal`/`tt-forge`, más `tensix-runner`.
- Consumo: 77,2 W (1 chip), 130,7 W (2 chips), 209,9 W (4 chips).
- Throughput: 117,64–135,20 tok/s en decodificación; 2.732–5.876 tok/s en prefill pp512.
- No cabe en GPU de consumo: el formato de pesos es específico de Tensix y requiere desempaquetado a `bf16` para usarse en Transformers/GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | safetensors en tiles Tensix (BFP4/BFP8) | MIT | NPU Tenstorrent |
| microsoft/Phi-4-mini-reasoning | No disponible | No disponible | safetensors bf16 | MIT | GPU/CPU (Transformers) |
| Otros exports cuantizados de Phi-4-mini-reasoning (GGUF, AWQ) | No disponible | No disponible | GGUF / cuantizado | MIT | CPU/GPU |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque la evaluación KL incluye coreano; no hay garantía de calidad multilingüe.
- La divergencia KL media de 1,1629 indica una pérdida de fidelidad no trivial respecto al modelo base en `bf16`; conviene validar tareas sensibles antes de producción.
- El export está acoplado al stack Tenstorrent (`tensix-runner` ≥ `e4361257`, `ttnn 0.83.0`); no es portable a GPU sin desempaquetado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se documentan sesgos, tasas de alucinación ni límites de contexto en la información disponible.
- Licencia MIT heredada del modelo base; se recomienda citar `microsoft/Phi-4-mini-reasoning` y revisar `NOTICE` para los cambios introducidos.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Herramientas de desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
