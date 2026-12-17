# ronke21/rlcl-gemma-2-2b-igbo-s124

## Resumen

`ronke21/rlcl-gemma-2-2b-igbo-s124` es un fine-tuning del modelo abierto `google/gemma-2-2b` de Google DeepMind, publicado por el usuario `ronke21` en Hugging Face. El identificador y las etiquetas (`rlcl`, `forgetting`, `lora-merged`, `igbo`) sugieren un experimento de aprendizaje continuo o ajuste específico en yoruba/igbo con mitigación de olvido catastrófico mediante RLCL (Replay-based/LoRA Continual Learning, según la nomenclatura del autor), con adaptadores LoRA fusionados en los pesos finales. El modelo es de tipo conversacional y está orientado a generación de texto.

Se trata de un checkpoint de investigación de nicho, con 0 descargas y 0 likes en el momento de la consulta, y con acceso restringido (gated) en el Hub. No incluye model card pública con detalles de entrenamiento, licencia ni idiomas declarados. Su relevancia es limitada fuera del contexto del experimento concreto: sirve como artefacto reproducible de una técnica de ajuste sobre un modelo base pequeño (2.6B parámetros) y como ejemplo de fine-tuning LoRA-merged sobre Gemma 2.

La ficha se redacta a partir de los metadatos disponibles del Hub; cualquier dato no presente en esa información se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, con atención alterna local/global y logit soft-capping) |
| Parametros totales | 2.614.341.888 (2.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponibles (el tag `igbo` sugiere foco en igbo, sin confirmación en la card) |
| Licencia | no disponible (acceso gated; el base Gemma 2 usa Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 5.3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-2-2b`: un transformer decoder-only de 2.6B parámetros con normalización RMSNorm, activación GeGLU, atención con ventana deslizante alternada entre capas locales y globales, y logit soft-capping. El contexto nativo del base es de 8.192 tokens, aunque la model card del fine-tuning no lo declara explícitamente.

El fine-tuning se realizó presumiblemente con LoRA y posteriormente se fusionaron los adaptadores en los pesos base (tag `lora-merged`). Las etiquetas `rlcl` y `forgetting` apuntan a una técnica de aprendizaje continuo con repetición (replay) para mitigar el olvido catastrófico al adaptar el modelo a un nuevo idioma o tarea (igbo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni hiperparámetros del ajuste. No hay innovaciones técnicas documentadas más allá de la propia técnica RLCL mencionada en el nombre.

## Capacidades

- Generación de texto conversacional en el formato de chat de Gemma 2 (etiquetas de turno `user`/`model`).
- Razonamiento y respuesta a instrucciones heredadas del modelo base.
- Capacidad multilingüe potencial hacia igbo (según el tag), sin confirmación en la card.
- Soporte de tool calling / function calling: no documentado en esta ficha; el base Gemma 2 no lo incluye de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; Gemma 2 2B es solo texto.

## Casos de uso

- Investigación en aprendizaje continuo: el checkpoint sirve para reproducir y evaluar la técnica RLCL sobre un modelo base pequeño, comparando la retención de capacidades originales frente al ajuste en igbo.
- Evaluación de olvido catastrófico: útil como referencia para medir cuánto se degradan tareas en inglés tras el fine-tuning en un idioma de bajos recursos.
- Generación de texto en igbo (experimental): posible uso en tareas de traducción o generación en igbo, aunque sin garantías de calidad al no haber benchmarks publicados.
- Base para nuevos fine-tunings: al estar los LoRA fusionados, puede servir como punto de partida para ajustes posteriores con `transformers` y PEFT.
- Docencia y demos de fine-tuning con LoRA: ejemplo práctico de cómo se publica un modelo ajustado y fusionado en el Hub.
- Integración en pipelines de TGI: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con Text Generation Inference para servir el modelo vía API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~5.3 GB de pesos, ~6-7 GB con overhead de activaciones y KV cache para contextos cortos.
- En cuantización 8-bit: ~3 GB; en 4-bit (GPTQ/AWQ/GGUF Q4): ~1.8-2 GB.
- GPU recomendadas: cabe en consumer GPU como RTX 3060 12 GB, RTX 4070, RTX 4090; en datacenter, A100/H100 con holgura.
- Cabe en GPUs consumer de 8 GB en cuantización 4-bit; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI), vLLM (compatible con arquitectura Gemma 2), llama.cpp/Ollama si se convierte a GGUF (no publicado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ronke21/rlcl-gemma-2-2b-igbo-s124` | 2.6B | no disponible (base 8K) | no disponible | Gated, 0 descargas |
| `google/gemma-2-2b` | 2.6B | 8.192 | Gemma Terms of Use | Abierto con aceptación |
| `google/gemma-2-2b-it` | 2.6B | 8.192 | Gemma Terms of Use | Abierto con aceptación |
| `meta-llama/Llama-3.2-1B-Instruct` | 1.2B | 131.072 | Llama 3.2 Community License | Gated |

El modelo comparado más directo es el Gemma 2 2B original, del que hereda arquitectura y tamaño; la diferencia es el ajuste en igbo con técnica RLCL. Frente a Llama 3.2 1B, el contexto de Gemma 2 es mucho menor (8K frente a 128K) pero el tamaño es mayor y el rendimiento del base Gemma 2 2B suele ser competitivo en tareas de razonamiento para su escala.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; esto puede bloquear su uso en pipelines automatizados.
- Sin model card pública: no hay documentación de entrenamiento, datos, hiperparámetros ni evaluación, lo que impide auditar sesgos o calidad.
- Licencia no declarada en el Hub: el uso comercial queda sujeto a los términos del modelo base Gemma 2, que requieren aceptación y cumplimiento de la Gemma Terms of Use.
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede degradar capacidades originales del base; no hay métricas que lo cuantifiquen.
- Riesgo de alucinación: inherente a modelos de 2.6B; sin benchmarks no se puede acotar.
- Idiomas: foco probable en igbo, pero sin confirmación; el rendimiento en castellano o inglés puede estar degradado respecto al base.
- Contexto: aunque el base soporta 8.192 tokens, no se confirma que el fine-tuning preserve esa ventana.
- Sin cuantizaciones publicadas: el usuario debe generar sus propios GGUF/AWQ si quiere desplegar en hardware limitado.
- Reproducibilidad: 0 descargas y 0 likes sugieren un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-igbo-s124
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Gemma 2 (blog de Google): https://blog.google/technology/developers/google-gemma-2/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Documentación de transformers (Gemma 2): https://huggingface.co/docs/transformers/model_doc/gemma2
