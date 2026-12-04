# pittawat/prelim-gemma-3-4b-it-text-lora64-grpo-seed2718282026

## Resumen

`pittawat/prelim-gemma-3-4b-it-text-lora64-grpo-seed2718282026` es un checkpoint fusionado (merged) derivado de `pittawat/gemma-3-4b-it-text`, que a su vez es una variante de solo texto de Gemma 3 4B Instruct de Google. El autor, pittawat, ha aplicado un ajuste fino con LoRA de rango 64 y entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo orientada a mejorar el razonamiento y la calidad de las respuestas. El resultado se publica como pesos completos en safetensors, no como adaptador separado.

El modelo conserva la arquitectura transformer decoder-only de Gemma 3 con 3.880.263.168 parámetros (aproximadamente 3,9 mil millones), lo que lo sitúa en la gama de modelos pequeños-medianos aptos para inferencia en GPU de consumo. La ventana de contexto de Gemma 3 4B es de 128.000 tokens, aunque la model card no lo declara explícitamente para este checkpoint.

La relevancia de esta ficha es limitada: se trata de un checkpoint preliminar con cero descargas y cero likes, sin benchmarks publicados ni documentación de idiomas. Es útil como referencia para quienes experimentan con GRPO sobre modelos Gemma pequeños, pero no debe considerarse un modelo listo para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante text-only) |
| Parametros totales | 3.880.263.168 (aprox. 3,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Gemma 3 4B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `pittawat/gemma-3-4b-it-text` en la revisión `85a6a49c3d4921b2a88ea38cae41f501c760d55b`. Sobre esa base se aplicó un ajuste fino con LoRA de rango 64 y, posteriormente, entrenamiento con GRPO. GRPO es un algoritmo de optimización de política que compara múltiples respuestas generadas para la misma entrada y refuerza las que obtienen mayor recompensa, sin necesidad de un modelo crítico separado. Es la técnica empleada en modelos de razonamiento como DeepSeek-R1.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, la función de recompensa utilizada ni si hubo etapas adicionales de SFT o DPO. Tampoco se documenta si el LoRA se fusionó con los pesos base (el nombre "merged checkpoint" sugiere que sí) ni el régimen de precisión durante el entrenamiento. El registro de procedencia se remite a `training_provenance.json`, no incluido en la información disponible.

## Capacidades

- Generación de texto instructivo, heredada de Gemma 3 4B Instruct.
- Razonamiento multi-paso potencialmente mejorado por el entrenamiento GRPO, aunque sin benchmarks que lo confirmen.
- Soporte de conversación multi-turno (formato instruct de Gemma).
- Capacidades multilingües: no documentadas para este checkpoint; dependen de la base.
- Tool calling / function calling: no documentado para este checkpoint; la base Gemma 3 lo soporta de forma parcial.
- Capacidades de agente: no documentadas.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Visión: no disponible (la variante es text-only).

## Casos de uso

- Experimentación con GRPO: sirve como punto de partida para reproducir o comparar recetas de aprendizaje por refuerzo sobre Gemma 3 4B en entornos de investigación con recursos limitados.
- Evaluación de ajuste fino con LoRA r=64: útil para estudiar el impacto del rango del adaptador en la calidad final tras fusionar pesos.
- Generación de texto en prototipos: al ser un modelo de 3,9 B, puede ejecutarse en una GPU de consumo para pruebas de generación de texto sin requisitos de infraestructura elevados.
- Base para destilación o merging: al estar en safetensors y con pesos completos, puede combinarse con otros checkpoints Gemma mediante técnicas de model merging.
- Fine-tuning posterior: punto de partida para tareas específicas de dominio donde se quiera partir de un modelo ya entrenado con RL en lugar de la base instruct original.
- Investigación sobre sesgos y alineación: permite analizar cómo GRPO modifica el comportamiento de un modelo pequeño en términos de verbosidad, formato y rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache (10-12 GB en la práctica para contextos moderados).
- VRAM estimada en cuantización 8 bits: unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs con 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pittawat/prelim-gemma-3-4b-it-text-lora64-grpo-seed2718282026 | 3,9 B | no disponible (base: 128k) | gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | 4,3 B (aprox.) | 128k | gemma | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face, muy usado |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | Llama 3.2 Community License | Hugging Face, muy usado |

La comparación de rendimiento con estas alternativas no está disponible para este checkpoint al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Checkpoint preliminar sin evaluación publicada: no hay benchmarks, ni evaluación humana, ni comparación con la base.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- Idiomas no documentados: no se puede asumir un rendimiento multilingüe equivalente al de la base sin verificación.
- Riesgo de alucinación: inherente a modelos de 4 B; GRPO puede aumentar la verbosidad y la confianza en respuestas incorrectas si la recompensa no penaliza la fabricación.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución; revisar `LICENSE.md` del repo.
- Sin información sobre el dataset de entrenamiento: no se puede evaluar el riesgo de contaminación de benchmarks ni de sesgos introducidos por GRPO.
- El nombre incluye una semilla (`seed2718282026`) que sugiere un experimento de reproducibilidad; no hay garantía de que el checkpoint sea el mejor de la serie.
- No se documenta soporte de tool calling ni de agentes para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pittawat/prelim-gemma-3-4b-it-text-lora64-grpo-seed2718282026
- Modelo base: https://huggingface.co/pittawat/gemma-3-4b-it-text/tree/85a6a49c3d4921b2a88ea38cae41f501c760d55b
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
