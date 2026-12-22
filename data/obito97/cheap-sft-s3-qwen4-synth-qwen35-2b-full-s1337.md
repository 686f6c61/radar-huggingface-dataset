# obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s1337

## Resumen

`obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s1337` es un checkpoint de ajuste fino completo (full fine-tuning) en precisión BF16 del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario obito97. Se trata de un experimento de destilación sintética por etapas generado con el framework `cheap-sft` sobre TRL v1.20.0, orientado al ajuste supervisado de tipo agéntico (agentic SFT).

El modelo parte de la arquitectura `Qwen3_5ForCausalLM`, que combina capas de atención lineal (los tensores `linear_attn.A_log` y `linear_attn.dt_bias` presentes en el checkpoint confirman el uso de mecanismos de atención lineal tipo SSM/DeltaNet) con capas de atención estándar. El entrenamiento se realizó sobre 25,23 millones de tokens durante 3 épocas y 198 pasos con DDP de 4 procesos a 16K de contexto.

Su relevancia es fundamentalmente metodológica: el autor publica auditorías de integridad del checkpoint, métricas de entrenamiento completas y un resumen de benchmarks que compara el full fine-tuning frente a LoRA, lo que lo convierte en un artefacto reproducible para investigar técnicas de SFT de bajo coste en modelos de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer híbrido con capas de atención lineal) |
| Parametros totales | 2.390.384.448 (2,39B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K (contexto de entrenamiento); longitud máxima de inferencia no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 shards, 321 tensores, 4,452 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForCausalLM` del base `Qwen/Qwen3.5-2B`, un transformer híbrido que intercala capas de atención lineal (con parámetros `A_log` y `dt_bias` conservados en FP32 durante el cast a BF16) con capas de atención convencional. El checkpoint contiene 321 tensores distribuidos en 2 shards safetensors con un total de 4,452 GiB, tras un proceso de cast de 285 tensores de FP32 a BF16 y la conservación de 36 tensores en FP32 (los parámetros sensibles de las capas de atención lineal).

El entrenamiento consistió en un full fine-tuning con TRL v1.20.0 sobre 25.231.788 tokens acumulados, 3 épocas y 198 pasos globales, usando DDP con 4 procesos a 16K de contexto. El proceso duró 1.128,59 segundos con un throughput de 28.063 tokens/s totales (7.015,7 tokens/s por GPU), un MFU del 24,7% y un pico de VRAM reservada de 17,891 GiB por GPU. Los datos de entrenamiento provienen de una destilación sintética local del modelo Qwen4-35B-A3B-NVFP4 (semilla 1337), es decir, el modelo pequeño se entrenó imitando las salidas de un modelo mayor.

## Capacidades

- Generación de texto conversacional en formato chat, según el tag `conversational`.
- Ajuste orientado a flujos agénticos (tag `agentic-sft`), lo que sugiere entrenamiento con trayectorias multi-paso.
- Razonamiento y seguimiento de instrucciones heredados del base Qwen3.5-2B.
- Capacidad de contexto de hasta 16K tokens en entrenamiento.
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Destilación sintética de modelos grandes a pequeños: el checkpoint sirve como referencia reproducible de cómo un modelo de 2B entrenado sobre salidas de un modelo mayor (Qwen4-35B-A3B) puede alcanzar paridad estadística con el modelo oficial en la tarea evaluada, útil para investigar pipelines de destilación de bajo coste.
- Investigación en SFT agéntico: el tag `agentic-sft` y el entrenamiento con trayectorias sintéticas lo hacen adecuado como punto de partida para estudiar cómo el ajuste agéntico afecta a modelos pequeños antes de escalar a modelos mayores.
- Comparativa metodológica full fine-tuning vs LoRA: el autor reporta una mejora de +4,54 pp sobre LoRA r=64 con p<0,0001, por lo que el checkpoint es un artefacto útil para replicar estudios de eficiencia de ajuste.
- Prototipado de asistentes conversacionales ligeros: con 2,39B parámetros y pesos BF16 de 4,45 GiB, puede desplegarse en una GPU consumer para pruebas de concepto de chat multi-turno con contexto de hasta 16K tokens.
- Evaluación de la calidad de datos sintéticos: al estar entrenado con datos sintéticos de un modelo mayor, permite medir el efecto de la composición del dataset sintético sobre el rendimiento en tareas de razonamiento.
- Base para ajustes posteriores (RLHF/DPO): al ser un checkpoint full-precision BF16 con auditoría de integridad, es un punto de partida limpio para aplicar técnicas de alineación adicionales sobre un modelo pequeño.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Blind test_163 (k=5) | 36,69% |
| Media FFT 2 semillas | 36,20% |
| Official (referencia) | 35,46% |
| Mejora sobre LoRA r=64 | +4,54 pp (p<0,0001) |
| Throughput de entrenamiento | 28.063 tok/s totales (7.015,7 tok/s/GPU) |
| MFU | 24,7% |
| VRAM reservada por GPU | 17,891 GiB |
| Tokens totales de entrenamiento | 25.231.788 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el único dato es el `test_163` interno del autor.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 4,8 GB solo para pesos (4,452 GiB) más KV cache y overhead; estimación práctica de 6-8 GB en BF16.
- VRAM para inferencia cuantizada: no disponible (no se publican versiones GGUF/AWQ/GPTQ), pero al ser un modelo de 2,39B cabría en 4-6 GB en cuantización de 4 bits si se genera.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090) en BF16.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se convierte a GGUF (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se midieron 28.063 tok/s totales con 4 procesos DDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s1337 | 2,39B | 16K (entrenamiento) | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Variante LoRA r=64 del mismo run | 2,39B | 16K | no disponible | no disponible |
| Qwen4-35B-A3B-NVFP4 (modelo profesor) | 35B (A3B MoE) | no disponible | no disponible | no disponible |

El checkpoint supera al modelo oficial en el test interno (36,69% frente a 35,46%) y a la variante LoRA r=64 en +4,54 pp, aunque el autor califica la diferencia con el oficial como "paridad estadística". No se dispone de comparativas con otros modelos de 2B de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar al autor antes de desplegarlo en producción.
- Idiomas no especificados: no hay garantía de rendimiento multilingüe más allá del comportamiento heredado del base.
- Riesgo de alucinación: al ser un modelo de 2,39B entrenado con datos sintéticos de un modelo mayor, es esperable una tasa de alucinación mayor que la del profesor, especialmente fuera del dominio de entrenamiento.
- Sesgos: los datos sintéticos pueden amplificar sesgos del modelo profesor (Qwen4-35B-A3B) sin que el autor documente mitigación.
- Contexto limitado a 16K en entrenamiento; el comportamiento más allá de esa longitud no está validado.
- El benchmark reportado (`test_163`) es interno y de dominio específico; no sustituye a evaluaciones estándar como MMLU o HumanEval.
- Checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni mantenimiento garantizado.
- El proceso de cast a BF16 conserva 36 tensores en FP32, por lo que el despliegue debe respetar el dtype de cada tensor para no degradar la atención lineal.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s1337
- Repositorio cheap-sft: https://github.com/pmahdavi/cheap-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
