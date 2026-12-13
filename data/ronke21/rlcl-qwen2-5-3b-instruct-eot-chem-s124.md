# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-chem-s124

## Resumen

`ronke21/rlcl-Qwen2.5-3B-Instruct-eot-chem-s124` es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`) y el sufijo del nombre (`eot-chem-s124`), se trata de un modelo derivado de un experimento de investigación sobre aprendizaje continuo y olvido catastrófico (catastrophic forgetting), presumiblemente dentro de un marco denominado RLCL. El modelo incorpora una LoRA ya fusionada (merged) en los pesos base, por lo que se distribuye como un checkpoint completo de 3.085.938.688 parámetros en formato safetensors.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con un contexto nativo de 32.768 tokens y soporte para generación conversacional. El repositorio ocupa 6,2 GB y está pensado para inferencia con `transformers` y text-generation-inference. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada y muy específica: no es un modelo de propósito general ni una release de producción, sino un artefacto de investigación con 0 descargas y 0 likes en el momento de redactar esta ficha. Resulta útil para quienes estudien técnicas de mitigación del olvido catastrófico sobre modelos pequeños, o para reproducir el experimento concreto identificado por `eot-chem-s124`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune con LoRA fusionada |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en fp/bf16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponibles (heredados de Qwen2.5, que cubre principalmente inglés y chino, con soporte parcial de otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repositorio | 6,2 GB |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Tags relevantes | rlcl, forgetting, lora-merged, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Alibaba sobre un corpus multilingüe de varios billones de tokens y posteriormente alineado con instrucciones. Sobre esa base, el autor aplicó un ajuste fino con LoRA que después fusionó en los pesos, de modo que el checkpoint distribuido es un modelo completo y no un adaptador separado.

Los detalles del entrenamiento específico (número de tokens, composición del dataset, hiperparámetros de la LoRA, si hubo RLHF o DPO adicional) no están disponibles en la información proporcionada. Los tags `rlcl` y `forgetting` sugieren que el objetivo del experimento era evaluar o mitigar el olvido catastrófico al especializar el modelo en una tarea concreta identificada por `eot-chem-s124` (posiblemente un benchmark o tarea de química, a juzgar por `chem`). No hay información que permita confirmar esta interpretación.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento básico, matemáticas elementales y generación de código, en la medida en que lo conserva tras el fine-tune (el tag `forgetting` sugiere que parte de estas capacidades podría haberse degradado).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingües del modelo base, principalmente inglés y chino; el resto de idiomas no está confirmado.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Especialización concreta en la tarea `eot-chem-s124`, cuyos detalles no están documentados en la información disponible.

## Casos de uso

- Investigación sobre olvido catastrófico: usar este checkpoint como referencia para medir cuánto se degradan las capacidades del modelo base tras un fine-tune con LoRA fusionada, comparando contra Qwen2.5-3B-Instruct en benchmarks estándar.
- Reproducción de experimentos RLCL: servir como artefacto reproducible del pipeline `rlcl` descrito por el autor, para validar o extender sus resultados.
- Evaluación de técnicas de merging de LoRA: analizar el impacto de fusionar el adaptador en los pesos frente a mantenerlo separado, en términos de precisión y estabilidad.
- Prototipado de asistentes conversacionales ligeros en entornos con recursos limitados, siempre que la tarea encaje con la especialización `eot-chem-s124`.
- Fine-tuning adicional sobre dominio químico: si la especialización es efectivamente química, puede servir como punto de partida para tareas relacionadas, aunque sin garantías de calidad.
- Docencia y experimentación académica: modelo pequeño (3B) que cabe en GPU de consumo y permite ilustrar conceptos de aprendizaje continuo y olvido en cursos de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16; en RTX 4060 Ti 8 GB o GPUs con 6-8 GB usando cuantización de 4-8 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `endpoints_compatible`), vLLM, llama.cpp y Ollama previa conversión a GGUF, y SGLang.
- Latencia y throughput: no disponibles; al ser un modelo denso de 3B, se espera un throughput notablemente superior al de modelos de 7B en el mismo hardware, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-Instruct-eot-chem-s124 | 3,09B | 32.768 (heredado) | no disponible | gated, 0 descargas | Fine-tune de investigación con LoRA fusionada |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 (modelo base) | pública, muy descargado | Modelo de referencia; capacidades generales verificadas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | pública | Alternativa más ligera para hardware muy limitado |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community License | gated | Contexto mucho mayor; ecosistema amplio |

La comparación directa con el modelo base es la más informativa: este checkpoint debe evaluarse frente a Qwen2.5-3B-Instruct para cuantificar el olvido y la especialización. Frente a Llama-3.2-3B-Instruct, la diferencia clave es el contexto (32K frente a 128K) y la licencia, más restrictiva en el caso de Meta.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente.
- El tag `forgetting` sugiere degradación deliberada o medida de capacidades generales; no debe asumirse paridad con el modelo base en tareas ajenas a la especialización.
- Licencia no disponible: no se puede confirmar el uso comercial. El acceso gated obliga a aceptar condiciones adicionales que pueden restringir la redistribución.
- Idiomas no declarados: el soporte multilingüe es incierto y depende del modelo base.
- Riesgo de alucinación estándar en modelos de 3B, potencialmente agravado por el fine-tune específico.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no auditados en este checkpoint.
- La model card no documenta hiperparámetros, dataset ni metodología, lo que dificulta la reproducibilidad.
- No apto para decisiones automatizadas de alto riesgo sin evaluación previa específica del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-chem-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Perfil del autor: https://huggingface.co/ronke21
