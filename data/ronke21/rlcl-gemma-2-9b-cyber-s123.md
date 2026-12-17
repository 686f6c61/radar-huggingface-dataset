# ronke21/rlcl-gemma-2-9b-cyber-s123

## Resumen

`ronke21/rlcl-gemma-2-9b-cyber-s123` es un fine-tuning del modelo `google/gemma-2-9b` publicado por el usuario ronke21 en Hugging Face. Por los tags de la model card (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de aprendizaje continuo con Regularized LoRA Continual Learning (RLCL) orientado a estudiar el olvido catastrófico en un dominio etiquetado como "cyber", con los adaptadores LoRA fusionados en los pesos base y una configuración de fine-tuning conversacional.

El modelo conserva la arquitectura Gemma 2 de 9B (transformer decoder-only con atención alterna local/global y destilación de logits del modelo grande al pequeño) y el tamaño de pesos completo reportado por el Hub es de 9.241.705.984 parámetros. El repositorio ocupa 18,5 GB en formato safetensors y está pensado para text-generation en `transformers` y TGI, con compatibilidad de endpoints.

Su relevancia es experimental más que de producción: es un artefacto de investigación sobre retención de conocimiento tras fine-tuning, no un modelo generalista con benchmarks publicados. El acceso está restringido (gated) y el repositorio no declara licencia ni idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only, atención local/global alterna, destilación de logits) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (Gemma 2 9B base: 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantización estándar de Gemma 2) |
| Idiomas soportados | no disponibles en la model card (Gemma 2 base: multilingüe, ~24 idiomas) |
| Licencia | no disponible en los metadatos del Hub (el modelo base `google/gemma-2-9b` usa Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b |
| Tipo de fine-tuning | LoRA fusionado (lora-merged), RLCL, conversacional |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Librería | transformers; compatible con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 2 9B: un transformer decoder-only con atención alterna entre ventanas locales y atención global completa, normalización RMSNorm, activaciones GeGLU y atención con soft-capping de logits. En el modelo base, Google entrenó el 9B mediante destilación de logits desde un modelo Gemma 2 más grande, lo que mejora la calidad frente a entrenar solo con cross-entropy. El contexto nativo del base es de 8.192 tokens.

Sobre esa base, este repositorio aplica un fine-tuning con Regularized LoRA Continual Learning (RLCL): adaptadores LoRA entrenados de forma secuencial con regularización para mitigar el olvido catastrófico, y posteriormente fusionados en los pesos (`lora-merged`). Los tags `rlcl` y `forgetting` indican que el objetivo experimental es medir la retención de capacidades previas tras aprender una nueva tarea o dominio ("cyber"). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros del LoRA en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base y ajustada con un fine-tuning conversacional.
- Razonamiento y conocimiento general propios de Gemma 2 9B, potencialmente alterados por el fine-tuning específico de dominio.
- Capacidad multilingüe heredada de Gemma 2 (no confirmada en la model card de este repositorio).
- Soporte de tool calling / function calling: no documentado en este repositorio (el base Gemma 2 no lo incluye de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales: no se declaran modos de razonamiento extendido, visión ni audio.
- Naturaleza experimental: el interés principal es evaluar retención de conocimiento y olvido tras el fine-tuning RLCL, no capacidades de producción.

## Casos de uso

- Investigación sobre olvido catastrófico: usar este checkpoint como punto de comparación frente al Gemma 2 9B base para medir cuánto conocimiento general se pierde tras el fine-tuning RLCL en dominio "cyber". Adecuado porque el repo está etiquetado explícitamente con `rlcl` y `forgetting`.
- Reproducción de experimentos de aprendizaje continuo: servir de referencia para replicar la metodología LoRA fusionado con regularización y comparar curvas de retención en nuevos dominios.
- Evaluación de técnicas de merging de adaptadores: al estar los LoRA fusionados en los pesos, permite analizar el efecto del merge sobre la calidad del modelo base sin necesidad de cargar adaptadores separados.
- Clasificación y análisis de texto técnico de seguridad: el ajuste en dominio "cyber" puede emplearse para tareas de etiquetado o resumen de documentación técnica, siempre con validación humana por la falta de benchmarks.
- Base para fine-tuning posterior con PEFT: al ser un Gemma 2 9B estándar en safetensors, se puede cargar con `transformers` y aplicar nuevos adaptadores LoRA sobre él en pipelines de investigación.
- Despliegue experimental con TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten servirlo en infraestructura de inferencia estándar para pruebas internas, no para producción sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,5 GB de pesos, por lo que se necesitan ~20-22 GB de VRAM contando KV cache y overhead; encaja en una A100 40GB, H100 o L40S, y en GPUs consumer de 24 GB (RTX 3090/4090) con margen ajustado.
- Cuantización a 8 bits: ~9-10 GB de VRAM, viable en RTX 4080/4090 y GPUs de 12-16 GB con contexto reducido.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): ~5-6 GB de VRAM, viable en RTX 3060 12GB, RTX 4070 y similares.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), `vLLM`, `llama.cpp`/`Ollama` tras conversión a GGUF. El repo declara compatibilidad con TGI y endpoints.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y de la cuantización elegida.
- Nota: el acceso es gated, por lo que es necesario autenticarse con un token de Hugging Face que haya aceptado las condiciones del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-cyber-s123 | 9,24B | no disponible (base: 8.192) | no disponible | gated | Fine-tuning RLCL experimental sobre Gemma 2 9B |
| google/gemma-2-9b | 9,24B | 8.192 | Gemma Terms of Use | abierto tras aceptar términos | Modelo base oficial, con benchmarks publicados |
| google/gemma-2-9b-it | 9,24B | 8.192 | Gemma Terms of Use | abierto tras aceptar términos | Variante instruction-tuned oficial |
| Mistral 7B / Mistral 7B Instruct | 7,24B | 32.768 | Apache 2.0 | abierto | Alternativa densa de tamaño similar con contexto mayor |

La comparación con el modelo base es la más relevante: este checkpoint solo se diferencia por el fine-tuning RLCL y el merge de LoRA, sin benchmarks que cuantifiquen la mejora o el olvido.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de retención de capacidades tras el fine-tuning.
- Riesgo de olvido catastrófico: el propio tag `forgetting` sugiere que el modelo puede haber perdido parte de las capacidades del Gemma 2 9B base; no debe asumirse paridad con el modelo original.
- Sesgos: hereda los sesgos de Gemma 2 y puede amplificarlos o desplazarlos hacia el dominio "cyber" del fine-tuning.
- Alucinación: sin evaluación, el riesgo de alucinación es desconocido y probablemente superior al del base en tareas fuera del dominio ajustado.
- Licencia no declarada en el repositorio: aunque el base usa Gemma Terms of Use, la licencia efectiva de este checkpoint no está explicitada; verificar antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones y token autenticado, lo que limita su uso automatizado.
- Idiomas no declarados: no se confirma el soporte multilingüe del fine-tuning.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni issues conocidos; tratar como artefacto experimental.
- Metadatos incompletos: faltan datos de contexto, cuantizaciones y dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-cyber-s123
- Modelo base: https://huggingface.co/google/gemma-2-9b
- Gemma 2 (blog de Google): https://blog.google/technology/developers/google-gemma-2/
- Gemma 2 Technical Report (arXiv): https://arxiv.org/abs/2408.00118
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
