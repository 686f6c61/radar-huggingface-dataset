# Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix

## Resumen

Qwen3-0.6B-Tenstorrent-Tensix es una exportación cuantizada en formato `bfloat4_b` empaquetado en tiles del modelo base Qwen/Qwen3-0.6B, publicada por Xylolabs. El objetivo del repositorio no es ofrecer un modelo nuevo, sino una versión optimizada para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix (familias Blackhole y Wormhole), mediante el runtime `tensix-runner` v0.2.0 o superior y la pila `tt-metal`/`ttnn`.

El artefacto comprime atención y MLP a `bfloat4_b` (block floating point de 4 bits) mientras mantiene el resto de capas en `bf16`, reduciendo el peso del repositorio a 0,882 GB. En una única chip Blackhole p300c alcanza 6.951 tok/s en prefill (pp512) y hasta 250,23 tok/s en generación, con un consumo de 54,1 W y 0,176 J/token en modo trazado con kernels optimizados. Es relevante porque permite desplegar un LLM de 0,6B parámetros sobre hardware Tenstorrent de bajo consumo, con paridad greedy 32/32 frente a Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base Qwen/Qwen3-0.6B), exportado en tiles Tensix |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atencion y MLP; `bf16` en el resto |
| Idiomas soportados | no disponible (datos de evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6B parámetros. Xylolabs aplica un proceso de cuantización block-floating-point a `bfloat4_b` sobre los bloques de atención y MLP, manteniendo el resto en `bf16`, y reorganiza los pesos en tiles compatibles con la arquitectura Tensix de Tenstorrent. El resultado se empaqueta en la carpeta `bfp4-packed/`, que ocupa 0,882 GB.

No se indica el número de tokens de entrenamiento ni si hubo RLHF/DPO adicional: el repositorio es una cuantización del modelo base, no un entrenamiento nuevo. La fidelidad medida es de 0,135 de KL medio y 79,74% de top-1 sobre 16.240 posiciones de inglés (WikiText-2) y coreano (Wikipedia coreana). En Blackhole p300c, con batch 1, se reporta paridad greedy 32/32 frente a Transformers. Los cambios respecto al modelo original se documentan en `NOTICE`.

## Capacidades

- Generación de texto en el modelo base Qwen3-0.6B (razonamiento básico, código y matemáticas acotados por su tamaño de 0,6B).
- Inferencia de baja latencia en NPU Tenstorrent Tensix con el runtime `tensix-runner`.
- Soporte multilingüe heredado del modelo base (evaluado en inglés y coreano en este repositorio; no se detalla la lista completa de idiomas).
- Desempaquetado a `bf16` para usar con Transformers mediante `python -m tensix_bfp.packed unpack`.
- No se menciona soporte de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en borde: ejecutar Qwen3-0.6B en una chip Blackhole p300c a 47-54 W, útil para entornos donde la eficiencia energética es crítica (0,176 J/token en modo trazado).
- Servicio de generación de texto en placas Tenstorrent (TT-QuietBox 2): servir respuestas cortas con batch 1 y latencia de generación de hasta 250 tok/s.
- Prototipado en hardware Tenstorrent: validar pipelines `ttnn`/`tt-metal` con un LLM pequeño antes de escalar a modelos mayores.
- Chat asistente de baja complejidad: tareas de resumen, clasificación o respuestas cortas con un modelo de 0,6B.
- Evaluación de cuantización block-floating-point: comparar pérdida de calidad (`bfp4` vs `bf16`) en tareas de lenguaje.
- Demostración y benchmarking reproductible: 32/32 de paridad greedy frente a Transformers permite validar correctness en integraciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (WikiText-2 + Wikipedia KO, 16.240 posiciones) | 0,135 |
| Top-1 (%) | 79,74 |
| Paridad greedy | 32/32 frente a Transformers |

Rendimiento en una chip Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, `ttnn 0.83.0`):

| Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|
| 1c traced (`--kernels`) | 6.951 | 250,23 | 192,24 | 54,1 | 0,176 |
| 1c traced (stock) | 23.761 | 115,6 | 99,8 | 47,2 | 0,400 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole). No se indica compatibilidad con GPU NVIDIA/AMD en esta ficha.
- Tamaño de pesos: 0,882 GB en la carpeta `bfp4-packed/`, repositorio completo de 0,9 GB.
- Runtime: `tensix-runner` v0.2.0 o superior; pila `ttnn 0.83.0`/`tt-metal`.
- Despliegue alternativo: desempacado a `bf16` para Transformers (requiere memoria equivalente a un modelo 0,6B en bf16, aproximadamente 1,2 GB).
- Latencia/throughput medidos en Blackhole p300c: prefill 6.951-23.761 tok/s (pp512) y generación 99,8-250,23 tok/s (tg128) según kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6B | safetensors bfp4-packed | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen3-0.6B (base) | 0,6B | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3-0.6B (GGUF/AWQ) | 0,6B | GGUF/otros | Apache 2.0 | CPU/GPU |

No se dispone de datos de benchmarks comparativos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a hardware Tenstorrent Tensix; no es directamente ejecutable en GPUs sin desempacar a `bf16`.
- Existe pérdida de calidad por cuantización a 4 bits (0,135 KL, 79,74% top-1), no equivalente a `bf16`.
- No es un proyecto afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a su titular.
- Posibles sesgos y riesgo de alucinación heredados del modelo base Qwen3-0.6B; no se detallan en el repositorio.
- Longitud de contexto e idiomas no están documentados específicamente en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
