# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una exportación cuantizada del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para su ejecución en aceleradores NPU Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner. No es un modelo nuevo: es un artefacto de pesos empaquetado en formato block-floating-point (BFP) con precisión mixta, pensado para aprovechar los motores de cómputo Tensix con el stack tt-metal/ttnn/tt-forge.

La cuantización aplica `bfloat4_b` a las capas MLP y `bfloat8_b` al resto de la atención, manteniendo `bf16` en las demás capas, todo empaquetado en tiles de Tensix. El resultado ocupa 4,689 GB en el repositorio (frente a los pesos bf16 del modelo base) y presenta una divergencia media KL de 1,1629 sobre 16.192 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Su relevancia es acotada pero clara: permite desplegar un modelo de razonamiento de la familia Phi-4-mini sobre hardware Tenstorrent con cuantización de 4 bits en las capas más pesadas, con benchmarks medidos en chips Blackhole p300c (hasta 135,20 tok/s en generación a 4 chips). Está orientado a desarrolladores que trabajan con el ecosistema Tenstorrent y necesitan un modelo de texto con modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning); exportación en tiles Tensix con block-floating-point |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` (tiles Tensix); el modelo base usa cuantización estándar, no disponible en detalle |
| Idiomas soportados | Inglés (etiqueta `en`); la evaluación KL incluye coreano, pero el modelo declara solo inglés |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); se pueden desempaquetar a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-reasoning, un transformer de la familia Phi-4 orientado a razonamiento. Esta ficha no modifica el entrenamiento del modelo base: Xylolabs realiza una exportación cuantizada con cuantización block-floating-point (BFP) específica para las unidades Tensix de Tenstorrent, donde los pesos se almacenan en tiles con formatos `bfloat4_b` y `bfloat8_b`. La capa MLP usa 4 bits y la atención 8 bits, mientras que el resto permanece en `bf16`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta exportación es el empaquetado en tiles Tensix y el soporte de ejecución trazada (`--kernels`) en el runtime tensix-runner, con paridad greedy 32/32 en 1 chip y paridad eager/traced 32/32 con PCC mínimo de capa de 0,999986 en configuraciones de 2 y 4 chips.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (el modelo base es de razonamiento; la model card no detalla etiquetas think, pero el nombre del modelo base lo indica).
- Razonamiento multi-paso y resolución de problemas, heredado del modelo base Phi-4-mini-reasoning.
- Generación de código y matemáticas (capacidades del modelo base; no se detallan benchmarks en esta ficha).
- Ejecución en NPU Tenstorrent Tensix mediante tensix-runner, con soporte de 1, 2 y 4 chips (TP2/TP4).
- Desempaquetado a `bf16` para su uso con Transformers y el ecosistema estándar.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar el modelo en chips Blackhole p300c (TT-QuietBox 2) usando tensix-runner, aprovechando la cuantización BFP4/BFP8 para reducir huella de memoria y consumo energético (0,653 J/tok a 1 chip).
- Evaluación de cuantización en producción: comparar la calidad del modelo cuantizado frente al base mediante la métrica KL proporcionada (1,1629 sobre 16.192 posiciones) antes de adoptarlo en un pipeline.
- Servicio de generación de texto de baja latencia en edge/NPU: con 117,64 tok/s a 1 chip en generación y 5.876 tok/s en prefill (pp512), es adecuado para cargas interactivas de batch 1.
- Escalado multi-chip: usar TP2 o TP4 para aumentar el throughput de generación (hasta 135,20 tok/s a 4 chips) en entornos con varios chips Blackhole.
- Integración con Transformers: desempaquetar `bfp4-packed/` a `bf16` y ejecutar el modelo en GPUs o CPU con la librería estándar para prototipado y validación.
- Investigación en cuantización block-floating-point: usar el artefacto como referencia para estudiar el impacto de BFP4 en MLP y BFP8 en atención sobre la calidad del modelo.
- Benchmarking de runtime: emplear los datos de paridad greedy y PCC para validar implementaciones de tensix-runner en nuevas versiones de tt-metal/ttnn.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de cuantización: divergencia media KL de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). Paridad greedy 32/32 en 1 chip; paridad eager/traced 32/32 con PCC mínimo de capa de 0,999986 en 2 y 4 chips.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,7 GB en disco; el tamaño exacto de pesos en memoria durante inferencia no está disponible.
- GPU/NPU recomendadas: chips Tenstorrent Blackhole p300c (TT-QuietBox 2) para ejecución nativa con tensix-runner; también compatible con Wormhole según las etiquetas del repositorio, aunque no se aportan benchmarks para Wormhole.
- Cabe en hardware consumer: no está pensado para GPU consumer; requiere NPU Tenstorrent o, tras desempaquetar a `bf16`, una GPU con memoria suficiente (no se especifica cantidad).
- Opciones de despliegue: tensix-runner (runtime nativo, requiere commit `e4361257` o posterior); Transformers tras `python -m tensix_bfp.packed unpack`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips), 135,20 tok/s (4 chips) en tg128; prefill pp512 de 5.876 tok/s (1 chip) y 5.149 tok/s (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP | No disponible | No disponible | 117,64-135,20 tok/s en Blackhole p300c | MIT | Hugging Face (57 descargas) |
| microsoft/Phi-4-mini-reasoning (base) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Otras exportaciones cuantizadas de Phi-4-mini-reasoning | No disponible | No disponible | No disponible | MIT | No disponible |

No se dispone de datos comparativos de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 en MLP y BFP8 en atención introduce una divergencia media KL de 1,1629, que puede degradar la calidad respecto al modelo base en tareas sensibles.
- El modelo declara únicamente inglés; el coreano solo aparece en la evaluación KL, no como idioma soportado oficialmente.
- Requiere el runtime tensix-runner (commit `e4361257` o posterior) y hardware Tenstorrent; no es ejecutable directamente en GPUs convencionales sin desempaquetar a `bf16`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda citar microsoft/Phi-4-mini-reasoning y revisar el archivo `NOTICE` con los cambios introducidos.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: ./BENCHMARKS.md (en el repositorio)
