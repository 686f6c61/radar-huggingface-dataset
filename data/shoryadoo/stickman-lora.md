# ShoryaDoo/stickman-lora

## Resumen
`ShoryaDoo/stickman-lora` es un adaptador LoRA publicado en Hugging Face por el usuario ShoryaDoo, entrenado mediante SFT sobre el modelo base cuantizado `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`. No es un modelo completo, sino un conjunto de pesos delta (PEFT) que debe cargarse junto al modelo base para funcionar. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador.

La model card está sin rellenar: todos los apartados relevantes (descripción, datos de entrenamiento, licencia, idiomas, evaluación) figuran como "[More Information Needed]". El nombre sugiere un ajuste orientado a generar o describir figuras de tipo "stickman", pero no hay documentación que lo confirme. Con 0 descargas y 0 likes, es un experimento personal sin validación pública.

Su relevancia es limitada: sirve como ejemplo de flujo de fine-tuning ligero con Unsloth + TRL + PEFT sobre un modelo de 1,5B en 4 bits, pero no hay evidencia de calidad, licencia clara ni evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible (adaptador; el base tiene ~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el base Qwen2.5 soporta hasta 32K, no confirmado aquí) |
| Tipos de cuantizacion | Base en bnb-4bit (4 bits); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de bajo rango entrenado con SFT (supervised fine-tuning) mediante las librerías TRL y Unsloth, según las etiquetas del repositorio (`lora`, `sft`, `transformers`, `trl`, `unsloth`). El modelo base es Qwen2.5-Coder-1.5B-Instruct cuantizado a 4 bits con bitsandbytes, un transformer decoder-only con RoPE y atención de contexto largo (hasta 32K tokens en la familia Qwen2.5, aunque la ficha no lo confirma).

No se han publicado hiperparámetros de entrenamiento (rango LoRA, alpha, learning rate, número de pasos), ni composición del dataset, ni si hubo DPO/RLHF. Tampoco se documenta la innovación técnica o el objetivo concreto del ajuste. La versión de PEFT indicada en la model card es 0.22.0.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, `conversational`).
- Herencia de las capacidades del base Qwen2.5-Coder-1.5B-Instruct: generación de código, razonamiento básico y matemáticas elementales.
- Soporte de tool calling y function calling: no confirmado en la ficha (el base lo soporta, pero el adaptador podría alterarlo).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Prototipado de generación de figuras "stickman": si el ajuste está orientado a ese dominio, podría usarse para producir descripciones o instrucciones de dibujo en texto; sin documentación, el uso queda a criterio del autor.
- Experimentación con fine-tuning ligero: sirve como referencia práctica de un pipeline Unsloth + TRL + PEFT sobre un modelo 4-bit para quienes quieran replicar el flujo.
- Pruebas de carga de adaptadores PEFT: útil para validar integración de `PeftModel.from_pretrained` con un base cuantizado en bitsandbytes.
- Docencia y demos de LoRA: ejemplo mínimo (0,1 GB) para explicar qué es un adaptador y cómo se fusiona o se carga en inferencia.
- Generación de código asistida en local: heredando el base Qwen2.5-Coder-1.5B, podría usarse en entornos con poca VRAM, aunque el ajuste puede degradar esa capacidad.
- Evaluación comparativa de adaptadores: como baseline en estudios sobre el impacto de LoRA en modelos pequeños.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador pesa ~0,1 GB; el base en 4 bits requiere aproximadamente 1,5-2 GB de VRAM para inferencia.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB (GTX 1650, RTX 3050, RTX 4060) es suficiente; también A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (flujo nativo del repo); para GGUF habría que fusionar el adaptador y convertir; vLLM y TGI no soportan directamente adaptadores LoRA sobre bases cuantizados bnb-4bit sin pasos adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShoryaDoo/stickman-lora | LoRA sobre 1,5B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face, muy usado |
| Qwen2.5-Coder-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face |

El adaptador no aporta ventajas verificables frente al base; su única diferencia es el ajuste específico, sin evaluación pública.

## Limitaciones y advertencias
- Model card vacía: sin descripción, datos de entrenamiento ni evaluación, no hay forma de verificar qué hace el adaptador ni su calidad.
- Licencia no disponible: no se puede asumir uso comercial; el base Qwen2.5 es Apache 2.0, pero el adaptador no declara términos.
- Riesgo de alucinación heredado del base de 1,5B, agravado por un ajuste sin validación.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Requiere cargar el modelo base `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit` con bitsandbytes; no es un modelo autónomo.
- 0 descargas y 0 likes: sin señales de uso comunitario ni mantenimiento.
- El nombre sugiere un dominio muy concreto (stickman) sin documentación que lo respalde; no recomendable en producción.

## Enlaces
- Hugging Face: https://huggingface.co/ShoryaDoo/stickman-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Paper de PEFT/LoRA citado en tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
