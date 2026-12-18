# VK2011/llama-3.2-3b-finetuned-lora

## Resumen

`VK2011/llama-3.2-3b-finetuned-lora` es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario VK2011 en Hugging Face. Se trata de una adaptación derivada de la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`), entrenada con las herramientas de Unsloth y TRL para acelerar el proceso de ajuste.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con aproximadamente 3.200 millones de parámetros y una ventana de contexto de 128.000 tokens en su versión original. La model card es mínima: no documenta el dataset de entrenamiento, la tarea concreta para la que se ajustó ni hiperparámetros, por lo que su comportamiento específico tras el fine-tuning no está caracterizado.

Su relevancia es limitada pero ilustrativa: representa el patrón habitual de fine-tuning ligero con LoRA/QLoRA sobre modelos pequeños, útil para experimentación con recursos reducidos. Al no incluir evaluación ni documentación del ajuste, debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | ~3.200 millones (heredados de Llama 3.2 3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B; no verificada tras el ajuste) |
| Tipos de cuantización | Base en 4 bits (bnb-4bit); el repo contiene safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, una versión de Llama 3.2 3B Instruct cuantizada en 4 bits mediante bitsandbytes y optimizada por Unsloth. Llama 3.2 3B es un transformer decoder-only con atención agrupada por consultas (GQA), activación SwiGLU y normalización RMSNorm, entrenado originalmente por Meta con datos multilingües y ajustado con instrucciones y preferencias humanas (RLHF/DPO) en su versión Instruct.

El ajuste fino se realizó con Unsloth y TRL, según indican las etiquetas del repositorio. La model card menciona que el entrenamiento fue "2x más rápido con Unsloth", pero no especifica el método exacto (LoRA, QLoRA), el rango, la tasa de aprendizaje, el número de pasos, el dataset utilizado ni la tarea objetivo. Tampoco se indica si se aplicó alguna técnica adicional como decodificación especulativa o atención lineal. El tamaño del repositorio (0,1 GB) sugiere que los pesos publicados corresponden a un adaptador o a una versión comprimida, aunque el formato declarado es safetensors.

## Capacidades

- Generación de texto en inglés, heredada de Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a instrucciones (capacidad del modelo base, no verificada tras el ajuste).
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad del base, no verificada).
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base Llama 3.2 Instruct sí lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Llama 3.2 3B es solo texto; las variantes con visión son 11B y 90B.

## Casos de uso

- Experimentación con fine-tuning ligero: el modelo sirve como ejemplo de flujo Unsloth + TRL para ajustar Llama 3.2 3B en una GPU de consumo, útil para validar pipelines antes de escalar a modelos mayores.
- Prototipado de asistentes de texto en inglés: al heredar la ventana de 128.000 tokens del base, puede emplearse en pruebas de conversaciones largas, siempre que se valide que el ajuste no degradó esa capacidad.
- Generación de texto en entornos con VRAM limitada: su tamaño de ~3B permite inferencia en GPUs de 8-12 GB con cuantización, adecuado para demos locales.
- Evaluación comparativa de ajustes: como artefacto de referencia para medir el impacto de un fine-tuning concreto frente al modelo base en tareas de instrucción.
- Docencia y formación: ejemplo práctico de cómo se publica un modelo ajustado en Hugging Face con metadatos mínimos, útil para enseñar buenas prácticas de documentación.
- Integración en pipelines de TGI: el tag `text-generation-inference` indica compatibilidad con Text Generation Inference, por lo que puede desplegarse en infraestructura de serving estándar para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-8 GB en FP16 para un modelo de 3B; ~2-3 GB con cuantización de 4 bits.
- GPU recomendadas: NVIDIA A100, H100 o L40S para serving en producción; RTX 4090, RTX 3090 o RTX 4080 para uso local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) usando cuantización de 4 bits.
- Opciones de despliegue: Text Generation Inference (tag `text-generation-inference`), transformers, vLLM (compatible con Llama 3.2), llama.cpp y Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VK2011/llama-3.2-3b-finetuned-lora | ~3B | 128k (heredado) | No evaluado | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3B | 128k | Publicado por Meta | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | 32k | Publicado por Alibaba | Apache 2.0 | Hugging Face |
| Gemma 2 2B IT | ~2B | 8k | Publicado por Google | Gemma Terms of Use | Hugging Face |

El modelo de VK2011 no aporta métricas propias frente a estas alternativas; su única diferencia es el ajuste fino no documentado. Para uso en producción, los modelos base oficiales ofrecen garantías de evaluación y soporte que este artefacto no proporciona.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B; no hay evaluación específica tras el ajuste.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; el fine-tuning sin documentación puede aumentar o reducir este riesgo de forma impredecible.
- Limitaciones de contexto e idioma: solo inglés; la ventana de 128k es la del base y no está verificado que el ajuste la preserve.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; conviene revisar la compatibilidad de ambas.
- Caveats para producción: la model card no documenta dataset, hiperparámetros ni evaluación; el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El tamaño del repo (0,1 GB) es inferior al esperado para pesos completos de 3B en safetensors, lo que sugiere que puede contener un adaptador LoRA o pesos parciales; debe verificarse antes de la carga.

## Enlaces

- Hugging Face: https://huggingface.co/VK2011/llama-3.2-3b-finetuned-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
