# wbbing/RJA-R1-Distill-Qwen-7B

## Resumen

RJA-R1-Distill-Qwen-7B es un ajuste fino (finetune) del modelo de razonamiento DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario wbbing y desarrollado en el marco del trabajo de investigacion "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act" (ICLR 2027). El modelo aplica la metodologia RJA (reinforcement learning) sobre el modelo base para reducir el exceso de rechazo (over-refusal) en modelos de razonamiento, es decir, evitar que el modelo rechace peticiones benignas por una politica de seguridad demasiado conservadora.

El problema que aborda es relevante para desarrolladores que despliegan modelos de razonamiento en produccion: los modelos alineados con politicas de seguridad agresivas tienden a rechazar solicitudes legitimas, lo que degrada la utilidad. RJA propone que el modelo aprenda a distinguir (judge) antes de actuar, en lugar de rechazar por defecto. El ajuste se realiza con dos conjuntos de datos emparejados de 1.000 y 882 muestras (prompts daninos y sus contrapartes benignas) extraidos de STAR-41K.

Se distribuye en formato transformers/safetensors, con 7.615.616.512 parametros y licencia MIT que hereda del modelo base (derivado de la serie Qwen2.5, Apache 2.0). El repositorio ocupa 15,2 GB y esta orientado a generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), modelo de razonamiento con fine-tuning RL |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (compatible con safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (hereda del modelo base; Qwen2.5 subyacente bajo Apache 2.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 destilado para razonamiento, y se entrena con la metodologia RJA mediante aprendizaje por refuerzo. El entrenamiento utiliza los conjuntos RJA-star-harmful-1k (1.000 prompts daninos de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 contrapartes benignas de esos mismos prompts). Ademas, el trabajo incluye un control no emparejado con RJA-star-harmful-1k-unpaired (1.000 prompts daninos adicionales de STAR-41K).

La innovacion tecnica central es el enfoque de "discernimiento en lugar de rechazo": en lugar de optimizar una politica conservadora de seguridad, el modelo aprende a juzgar la intencion del prompt para distinguir entre solicitudes daninas y benignas. La model card indica que la evaluacion se realizo con temperatura 0.6, top-p 0.95, top-k deshabilitado y penalizacion de repeticion 1.2, sin prompt de sistema, y que `generation_config.json` no define parametros de muestreo, por lo que deben pasarse explicitamente.

## Capacidades

- Generacion de texto con razonamiento multi-paso (herencia del modelo base DeepSeek-R1-Distill-Qwen-7B).
- Reduccion del exceso de rechazo en peticiones benignas gracias al ajuste RJA.
- Razonamiento matematico y de codigo (capacidades del modelo base destilado, no verificadas con benchmarks propios en la informacion disponible).
- Discernimiento de seguridad: juzga antes de actuar en lugar de rechazar por defecto.
- Generacion conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base DeepSeek-R1-Distill emplea etiquetas think, pero la model card no lo menciona para este fine-tune).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno sin rechazar sistematicamente consultas legitimas que un modelo alineado conservador marcaria como sensibles, mejorando la tasa de resolucion.
- Asistentes de desarrollo en entornos de seguridad: al reducir el over-refusal, puede responder a preguntas tecnicas sobre vulnerabilidades, seguridad ofensiva o ataques que el equipo necesita entender, siempre que se combine con filtros externos appropriate.
- Moderacion asistida: el discernimiento aprendido permite clasificar solicitudes como benignas o daninas como paso previo a derivar a sistemas de moderacion.
- Investigacion academica sobre seguridad de modelos: permite comparar el efecto del RL sobre tasas de rechazo frente al modelo base.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines donde rechazos legitimos rompen la automatizacion, con validacion posterior de seguridad.
- Evaluacion de modelos en entornos controlados: servir como baseline para estudiar el trade-off entre seguridad y utilidad en modelos de razonamiento.
- Chatbots de dominio especializado: en verticales con contenido sensible pero legitimo (medicina, derecho), el modelo evita rechazos innecesarios si se combina con guias apropiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para la evaluacion, pero no incluye cifras numericas comparativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 7.615.616.512 parametros. En bf16/fp16 requiere aproximadamente 15,2 GB de VRAM (tamano del repo); en cuantizacion de 8 bits alrededor de 8 GB; en 4 bits alrededor de 4-5 GB (estimaciones basadas en el tamano de parametros, no publicadas en la model card).
- GPU recomendadas: A100/H100 para bf16 sin cuantizar; A10/L4/RTX 4090 para cuantizaciones de 8 bits; GPU consumer de 16-24 GB para cuantizaciones de 4-8 bits.
- Compatibilidad con consumer GPU: si, en GPUs de 16-24 GB con cuantizacion 4-8 bits; en bf16 completo es justo para GPUs de 24 GB.
- Opciones de despliegue: transformers, text-generation-inference (tag en metadatos), endpoints compatibles; llama.cpp/Ollama/vLLM no se declaran, pero el formato safetensors permite conversion a GGUF para esas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RJA-R1-Distill-Qwen-7B | 7,6B | no disponible | MIT | Hugging Face (62 descargas, 0 likes) |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | MIT (base Qwen2.5 Apache 2.0) | Hugging Face |
| RJA-R1-Distill-Qwen-1.5B | 1,5B | no disponible | no disponible en la informacion | Hugging Face |
| Llama-RJA-R1-Distill-8B | 8B | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a la familia RJA y al modelo base, ya que no se han publicado datos de rendimiento para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles declarado como idioma; el rendimiento en castellano u otros idiomas no esta documentado.
- No se han publicado benchmarks; el impacto real de RJA en seguridad y utilidad no esta cuantificado en la model card.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados; no hay evaluacion propia.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base deriva de Qwen2.5 bajo Apache 2.0, por lo que se deben respetar ambas condiciones; revisar `LICENSE` en el repositorio.
- Advertencia en produccion: la reduccion de over-refusal puede aumentar el riesgo de responder a solicitudes daninas; se recomienda combinar con filtros externos y validacion de seguridad.
- `generation_config.json` no define parametros de muestreo; es obligatorio pasarlos explicitamente (por ejemplo, temperatura 0,6, top-p 0,95, penalizacion de repeticion 1,2) para reproducir la evaluacion del autor.
- El modelo fue creado en diciembre de 2026 y tiene 62 descargas; la adopcion y validacion externa son limitadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Paper (ICLR 2027): https://arxiv.org/abs/2612.38635
- Repositorio de codigo: https://github.com/JunyiShu/RJA
- Coleccion RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelos relacionados: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B ; https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B ; https://huggingface.co/wbbing/RJA-Qwen3-1.7B ; https://huggingface.co/wbbing/RJA-Qwen3-4B
