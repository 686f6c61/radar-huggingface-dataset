# YuvrajSingh9886/mathy-smollm2-sft-lora-k0

## Resumen

Mathy SFT — LoRA (train-k=0) es un adaptador LoRA entrenado por el usuario YuvrajSingh9886 sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct. El objetivo declarado es el ajuste supervisado (SFT) orientado a tareas matemáticas, evaluado sobre el conjunto de test de GSM8K con tres semillas y en modo de evaluación k=0 (sin muestreo especulativo).

Se trata de un artefacto de investigación de tamaño reducido (0,1 GB en el repositorio) que no constituye un modelo independiente, sino un delta de pesos LoRA que debe aplicarse sobre SmolLM2-360M-Instruct. Su relevancia es limitada fuera del contexto de experimentación: no hay descargas ni likes, no se publican resultados de benchmarks en la información disponible y la model card es mínima.

El interés principal para desarrolladores e investigadores es como ejemplo reproducible de un pipeline de SFT con LoRA sobre un modelo pequeño (360M parámetros) para razonamiento aritmético, y como referencia para comparar configuraciones de entrenamiento (k=0) frente a otras variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) + adaptador LoRA |
| Parámetros totales | 360M en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Tamaño del repositorio | 0,1 GB |
| Dataset de entrenamiento | YuvrajSingh9886/Mathy/sft/lora-k0/ |
| Evaluación | GSM8K test × 3 semillas, eval-k=0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por HuggingFaceTB. El entrenamiento es un SFT con LoRA (Low-Rank Adaptation), técnica que congela los pesos base e introduce matrices de bajo rango entrenables, lo que reduce drásticamente el coste computacional y el tamaño del artefacto resultante (0,1 GB).

La model card indica únicamente que se guarda el estado final del entrenamiento (`final/`, sin checkpoints intermedios) y que la evaluación se realiza sobre GSM8K test con tres semillas en configuración eval-k=0. No se especifican el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio uso de LoRA.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de matemáticas de primaria (GSM8K).
- Ajuste específico para resolución de problemas matemáticos de varios pasos, según el objetivo declarado del entrenamiento.
- Capacidades heredadas del modelo base SmolLM2-360M-Instruct (generación de texto general, instrucciones básicas).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de pipelines de SFT con LoRA: el adaptador sirve como referencia reproducible para validar configuraciones de entrenamiento (k=0) sobre modelos pequeños antes de escalar a modelos mayores.
- Investigación en razonamiento aritmético de bajo coste: permite estudiar hasta qué punto un modelo de 360M parámetros puede mejorar en GSM8K mediante SFT ligero, útil para trabajos académicos sobre eficiencia.
- Prototipado educativo: como ejemplo didáctico de cómo aplicar un adaptador LoRA sobre un modelo base con `peft` y evaluar sobre un benchmark estándar.
- Experimentos de ablación: comparar la variante k=0 con otras variantes (k>0) del mismo autor para analizar el impacto de la configuración de evaluación.
- Despliegue en entornos con recursos muy limitados: al partir de un modelo de 360M, puede ejecutarse en CPU o GPUs de gama baja para pruebas de concepto, aunque sin garantías de calidad en producción.
- Generación de datos sintéticos matemáticos: potencialmente útil como generador auxiliar de problemas resueltos en pipelines de destilación, siempre que se valide la calidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluación sobre GSM8K test con tres semillas y eval-k=0, pero no incluye las métricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M parámetros en FP16 ocupa aproximadamente 0,7 GB; en cuantización de 4 bits, alrededor de 0,2-0,3 GB. El adaptador LoRA añade un tamaño despreciable (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también cabe en GPUs de gama de entrada y en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador sobre el modelo base; llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI son posibles tras fusionar el LoRA, aunque su uso con modelos de 360M es poco habitual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT LoRA (este) | 360M (base) + LoRA | No disponible | SFT matemático sobre SmolLM2 | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 360M | No disponible en la información | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 500M | No disponible en la información | Instrucciones generales | Apache 2.0 | Hugging Face, muy popular |
| TinyLlama-1.1B-Chat | 1.1B | No disponible en la información | Chat general | Apache 2.0 | Hugging Face, muy popular |

La comparativa se limita a modelos de tamaño similar; no se dispone de métricas de rendimiento del adaptador para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, probablemente comparte sus sesgos, pero no hay información específica.
- Riesgo de alucinación: alto en un modelo de 360M parámetros, especialmente en razonamiento matemático de varios pasos; no hay métricas publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (SmolLM2-360M-Instruct, también Apache 2.0) y del dataset de entrenamiento.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, la model card es mínima y no hay resultados de evaluación publicados; no se recomienda su uso en producción sin una validación independiente.
- El artefacto es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base y aplicar el adaptador con `peft`.
- No se especifican los hiperparámetros del LoRA (rango, alpha, módulos objetivo), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/sft/lora-k0/
