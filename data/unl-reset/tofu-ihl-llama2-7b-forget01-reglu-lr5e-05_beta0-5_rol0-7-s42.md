# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.7-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.7-s42` es un derivado de Llama 2 de 7B publicado por el grupo `unl-reset`, especializado en *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning). El nombre codifica la receta de desaprendizaje aplicada: variante IHL, tarea `forget01`, regularización RegLU, tasa de aprendizaje 5e-05, factor beta 0.5, coeficiente rol 0.7 y semilla 42.

Se trata de un modelo de investigación, no de un asistente de propósito general. Su interés reside en servir como artefacto reproducible para estudiar hasta qué punto un transformer de 7B puede olvidar selectivamente información de un autor ficticio concreto mientras retiene el resto de capacidades. Es relevante en el contexto de cumplimiento del RGPD (derecho al olvido), auditoría de modelos y evaluación de técnicas de desaprendizaje.

Con 6.738.415.616 parámetros, arquitectura Llama 2 y licencia Llama 2, se distribuye únicamente en safetensors. No hay información publicada sobre idiomas, pipeline ni benchmarks, y el repositorio ocupa 80,9 GB, lo que sugiere la presencia de múltiples checkpoints o estados de optimizador además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 2 soporta 4096 tokens; no confirmado para este derivado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos de Llama 2 7B y se somete a un proceso de desaprendizaje sobre TOFU, un benchmark que define 200 autores ficticios con 20 pares pregunta-respuesta cada uno y evalúa la capacidad del modelo de olvidar un subconjunto (`forget01` corresponde al primer 1 % de autores) sin degradar el resto.

Los hiperparámetros del nombre delatan la receta: regularización tipo RegLU, `lr=5e-05`, `beta=0.5`, `rol=0.7` y semilla 42. IHL hace referencia a una variante de desaprendizaje por gradiente ascendente con regularización. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset más allá de TOFU ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma de Llama 2; no confirmado para este derivado).
- Razonamiento y respuesta a preguntas de conocimiento general, heredados de Llama 2 7B.
- Generación de código y matemáticas básicas, con el rendimiento esperado de un 7B de la familia Llama 2.
- Capacidad de *unlearning*: el modelo debería haber perdido la información asociada al autor olvidado de `forget01`, lo que lo hace útil como objeto de estudio más que como asistente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; se asume el perfil de Llama 2 (inglés dominante, multilingüe limitado).

## Casos de uso

- Investigación en *machine unlearning*: servir como checkpoint de referencia para reproducir experimentos de TOFU con la configuración `forget01` y comparar contra otras variantes del mismo grupo.
- Auditoría de privacidad: evaluar si la información del autor olvidado sigue siendo recuperable mediante ataques de extracción o *prompting* adversarial.
- Cumplimiento del RGPD: estudiar mecanismos técnicos que permitan eliminar datos personales de un modelo sin reentrenar desde cero.
- Evaluación de retención: medir la degradación en benchmarks estándar (MMLU, GSM8K, HumanEval) tras el desaprendizaje frente al Llama 2 7B original.
- Línea base para comparativas: usar este checkpoint como referencia en papers que propongan nuevas técnicas de desaprendizaje.
- Docencia: ilustrar en cursos de ética de IA o seguridad de modelos cómo se comporta un modelo parcialmente "olvidado".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: ~13,5 GB solo para pesos; ~15-16 GB con overhead de activaciones para secuencias cortas.
- VRAM estimada en 8-bit: ~7 GB; en 4-bit: ~4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para FP16 en inferencia.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM` (requiere convertir los safetensors a GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles; se esperan valores típicos de un 7B Llama 2 (decenas de tokens/s en A100 con vLLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia |
|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget01 (este) | 6,74B | no disponible | Derivado con unlearning | Llama 2 |
| Llama 2 7B (Meta) | 6,74B | 4096 | Base sin desaprender | Llama 2 |
| Otras variantes `unl-reset/tofu-*` | 6,74B | no disponible | Distintas recetas de unlearning | Llama 2 |
| Mistral 7B | 7,24B | 8192 | Base generalista | Apache 2.0 |

No hay datos públicos de rendimiento para este checkpoint que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente conversacional.
- Riesgo de alucinación: alto, como cualquier Llama 2 7B, y potencialmente agravado por el proceso de desaprendizaje.
- El "olvido" puede ser parcial: la información del autor objetivo podría seguir siendo extraíble mediante ataques adversariales.
- Sesgos heredados de Llama 2, incluidos sesgos de género, raza y religión presentes en los datos originales.
- Idiomas: no confirmados; se espera un rendimiento dominante en inglés y limitado en castellano.
- Licencia Llama 2: restricciones de uso comercial, obligación de incluir el aviso de licencia y límite de 700 millones de usuarios mensuales para productos derivados.
- El repositorio de 80,9 GB puede contener checkpoints intermedios u optimizadores, no solo los pesos finales; verificar antes de descargar.
- No se documenta la composición exacta de TOFU utilizada ni el número de pasos de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.7-s42
- TOFU benchmark (paper): https://arxiv.org/abs/2401.06121
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
