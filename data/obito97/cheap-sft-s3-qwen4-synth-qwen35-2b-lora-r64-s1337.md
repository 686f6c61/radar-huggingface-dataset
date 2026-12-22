# obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s1337

## Resumen

`obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s1337` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario obito97 dentro del proyecto `pmahdavi/cheap-sft`. No es un modelo independiente: requiere cargar el modelo base y aplicar el adaptador, o bien fusionarlo en un checkpoint BF16 antes de servirlo.

El adaptador se entrenó con TRL v1.20.0 en un pipeline de destilación sintética denominado "Stage 3 local Qwen4-35B-A3B-NVFP4 synthetic distillation (seed=1337)", con configuración LoRA de rango 64 y alpha 128 sobre 12 módulos de proyección del transformer. El entrenamiento acumuló 25,23 millones de tokens en 198 pasos y 3 épocas, con un tiempo de pared de 930 segundos en 4 GPUs (DDP 4x1, contexto de 16K).

Su relevancia es metodológica más que de rendimiento: documenta un flujo completo de SFT agéntico de bajo coste con auditoría de integridad de pesos y una advertencia técnica concreta sobre la incompatibilidad de LoRAs sin fusionar de Qwen3.5 en vLLM 0.32.0, un detalle útil para cualquiera que despliegue adaptadores PEFT sobre esta familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; rango r=64, alpha=128 |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3.5-2B tiene ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K durante el entrenamiento (contexto nativo del base: no disponible) |
| Tipos de cuantizacion | No disponible (el autor menciona fusión a BF16; el pipeline cita NVFP4 en el modelo profesor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA, 372 tensores, 186 tensores LoRA B, 1 fichero) |

Módulos objetivo del adaptador: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre `Qwen/Qwen3.5-2B`. Los módulos objetivo incluyen las proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y proyecciones específicas de capas de estado/mezcla (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere que el modelo base incorpora componentes híbridos más allá de la atención estándar. La auditoría de integridad reporta 372 tensores en total, 186 de ellos `lora_b`, con norma L2 total de 63,93 y norma L2 de `lora_b` de 6,20.

El entrenamiento se realizó con TRL v1.20.0 en el framework `cheap-sft`, en modo LoRA con DDP 4x1 y secuencias de 16K. Se procesaron 25.231.788 tokens acumulados en 198 pasos y 3 épocas, con un tiempo de pared de 930,24 segundos, 8.741,2 tokens/s por GPU (34.964,7 tokens/s totales), 23,08% de MFU y 8,579 GiB de VRAM asignada por GPU. El dataset procede de destilación sintética generada por un modelo profesor Qwen4-35B-A3B en NVFP4 (semilla 1337). El número de parámetros no-embedding del base es 1.373.265.728.

## Capacidades

- Generación de texto y ajuste fino orientado a SFT agéntico (`agentic-sft`), según las etiquetas del repositorio.
- Razonamiento multi-paso y flujos de agente: el pipeline de entrenamiento se etiqueta como agéntico, aunque no se detallan las tareas concretas.
- Capacidades heredadas del modelo base Qwen3.5-2B (código, matemáticas, multilingüismo): no verificadas en esta ficha por falta de datos del autor.
- Soporte de tool calling / function calling: no disponible explícitamente; depende del modelo base.
- Capacidades multimodales, visión o audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación en SFT de bajo coste: reproducir el pipeline `cheap-sft` con el adaptador como referencia para comparar LoRA r=64 frente a full fine-tuning (el autor reporta 31,66% de media LoRA frente a 36,20% de FFT en `test_163`).
- Experimentación con destilación sintética: usar el adaptador como punto de partida para estudiar el efecto de datos sintéticos generados por un profesor MoE de 35B sobre un modelo de 2B.
- Prototipado de agentes ligeros en local: el modelo base de 2B más un adaptador LoRA cabe en GPUs de consumo, lo que permite iterar sobre comportamiento agéntico sin infraestructura de datacenter.
- Evaluación de estrategias de despliegue PEFT: el repositorio documenta el fallo silencioso de LoRAs sin fusionar en vLLM 0.32.0, por lo que sirve como caso de prueba para validar pipelines de merge y serving.
- Base para ablaciones de hiperparámetros LoRA: la configuración r=64/alpha=128 sobre 12 módulos permite reproducir y variar el rango para medir impacto en tareas agénticas.
- Benchmarking interno de adaptadores: el resumen de benchmark con `test_163` (k=5, BF16 fusionado) ofrece una métrica de referencia para comparar adaptadores propios entrenados con el mismo pipeline.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| `test_163` (blind, merged BF16, k=5) | 30,92% | Adaptador individual, seed 1337 |
| `test_163` (media de 2 seeds, LoRA) | 31,66% | Comparativa LoRA r=64 |
| `test_163` (media de 2 seeds, FFT) | 36,20% | Full fine-tuning del mismo base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La métrica `test_163` es interna del pipeline `cheap-sft` y su definición exacta no se detalla en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador fusionado; el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de pesos, más KV cache según contexto.
- VRAM durante entrenamiento: 8,579 GiB asignados por GPU con DDP 4x1 a 16K de contexto (según métricas del run).
- GPU recomendadas: el entrenamiento se ejecutó en 4 GPUs con contenedor NGC PyTorch 25.11 (CUDA 13.0); el modelo base de 2B es viable en GPUs de consumo.
- Cabe en GPU de consumo: sí, el modelo base de 2B en cuantización de 4-8 bits cabe en GPUs de 8-16 GB (RTX 3060, 4060 Ti, 4070, 4090), aunque no se han publicado mediciones concretas para este adaptador.
- Opciones de despliegue: vLLM 0.32.0 solo tras fusionar el LoRA a BF16 con `scripts/training/merge_lora.py`; no se recomienda servir el adaptador sin fusionar en esa versión por el fallo silencioso descrito. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este artefacto.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 3,5744 s por paso y 34.964,7 tokens/s totales en 4 GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-2B) | ~2B (base) + LoRA r=64 | 16K en entrenamiento | 30,92% en `test_163` | No disponible | Hugging Face (0 descargas) |
| Qwen3.5-2B (base) | ~2B | No disponible | No disponible | No disponible | Hugging Face |
| Full fine-tuning del mismo base (referencia del autor) | ~2B | 16K en entrenamiento | 36,20% en `test_163` | No disponible | No publicado como artefacto |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (adaptadores LoRA agénticos sobre modelos de 2B) porque la información proporcionada no incluye otros modelos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3.5-2B y del adaptador antes de producción.
- El adaptador no es autónomo: requiere el modelo base y, para vLLM 0.32.0, una fusión previa a BF16; servirlo sin fusionar provoca que los pesos LoRA se ignoren silenciosamente sin avisos.
- Rendimiento inferior al full fine-tuning en la métrica interna del autor (31,66% frente a 36,20% de media en 2 seeds), lo que sugiere que el rango 64 puede ser insuficiente para las tareas agénticas objetivo.
- Dataset de entrenamiento sintético generado por un profesor MoE de 35B: riesgo de heredar sesgos y errores del profesor, sin filtrado documentado.
- Evaluación limitada a un único benchmark interno (`test_163`) sin definición pública; no hay resultados en benchmarks estándar que permitan comparación externa.
- Sin datos de idiomas soportados ni de comportamiento multilingüe verificado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad.
- Riesgo de alucinación no evaluado; el modelo base de 2B tiene capacidad limitada para tareas de razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s1337
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Framework de entrenamiento: https://github.com/pmahdavi/cheap-sft
- TRL: https://github.com/huggingface/trl
