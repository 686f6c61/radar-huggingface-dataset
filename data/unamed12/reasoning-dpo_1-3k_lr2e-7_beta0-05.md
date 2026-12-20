# unamed12/reasoning-dpo_1.3k_lr2e-7_beta0.05

## Resumen

`unamed12/reasoning-dpo_1.3k_lr2e-7_beta0.05` es un ajuste fino (fine-tuning) completo del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario `unamed12` y publicado en Hugging Face. El nombre del repositorio indica que se trata de un entrenamiento con DPO (Direct Preference Optimization) sobre aproximadamente 1.300 ejemplos, con una tasa de aprendizaje de 2e-7 y un parámetro beta de 0,05, orientado a mejorar el razonamiento del modelo base. El entrenamiento se realizó con LLaMA-Factory, según las etiquetas del repositorio.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original (1.720.574.976 parámetros), por lo que hereda las capacidades del modelo base en generación de texto, razonamiento, código y multilingüismo, con el ajuste adicional de preferencias para el dominio de razonamiento. Es relevante como ejemplo de experimento de alineación con DPO de bajo coste sobre un modelo pequeño, aunque su disponibilidad es restringida (gated) y no cuenta con métricas de evaluación publicadas.

El repositorio tiene un tamaño de 31,0 GB, lo que sugiere que incluye múltiples checkpoints o artefactos de entrenamiento además de los pesos finales en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del Qwen3-1.7B base; no especificada en la información) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parámetros. El ajuste se realizó mediante fine-tuning completo (etiqueta `full`), no LoRA, usando LLaMA-Factory como framework de entrenamiento. El nombre del repositorio indica una configuración de DPO con 1.300 ejemplos de preferencia, learning rate de 2e-7 y beta de 0,05.

No se dispone de información sobre la composición del dataset de preferencias, el número de tokens de entrenamiento, ni si hubo fases previas de SFT o RLHF adicionales. Tampoco se documentan innovaciones técnicas específicas más allá del propio procedimiento de DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Razonamiento mejorado mediante DPO, orientado a tareas de razonamiento según el nombre del experimento.
- Capacidades heredadas del Qwen3-1.7B base: generación de código, matemáticas y comprensión general (no verificadas específicamente en este fine-tuning).
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este ajuste.

## Casos de uso

- Experimentación en alineación con DPO: el modelo sirve como referencia reproducible para investigar el efecto de DPO con hiperparámetros concretos (1.300 ejemplos, lr 2e-7, beta 0,05) sobre un modelo de 1,7B parámetros.
- Evaluación comparativa de fine-tunings: permite comparar el rendimiento del Qwen3-1.7B base frente a una versión ajustada con DPO en tareas de razonamiento, siempre que se acepten las condiciones de acceso.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 1,7B, puede desplegarse en hardware modesto para pruebas de concepto de chat multi-turno.
- Investigación académica sobre preferencias: útil para estudiar cómo afecta el DPO a la calibración y al sesgo de un modelo pequeño.
- Generación de texto en entornos con recursos limitados: su tamaño permite inferencia en GPU de consumo con cuantización, aunque no se publican cuantizaciones oficiales.
- Base para nuevos ajustes: al estar en formato safetensors y ser compatible con transformers, puede servir como punto de partida para experimentos adicionales de SFT o RLHF.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada sin resultados:

| Modelo | Resultados |
|---|---|
| reasoning-dpo_1.3k_lr2e-7_beta0.05 | Sin resultados declarados |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB para los pesos (1,72B parámetros), más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: aproximadamente 2-2,5 GB; con 4 bits: aproximadamente 1,2-1,5 GB (estimaciones teóricas, no verificadas con cuantizaciones publicadas).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16; en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta oficial), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-dpo_1.3k_lr2e-7_beta0.05 | 1,72B | No disponible | other | Gated |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Pública |
| Fine-tunings DPO de 1-2B (p. ej. variantes de Qwen2.5-1.5B) | ~1,5-2B | Variable | Variable | Pública |

La comparación directa con el modelo base Qwen3-1.7B es la más relevante: este ajuste añade DPO sobre 1.300 ejemplos, pero no publica métricas que permitan cuantificar la mejora. Frente a otros fine-tunings DPO de modelos pequeños, la diferencia principal es la configuración específica de hiperparámetros y la restricción de acceso.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": no se especifican los términos exactos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, no evaluado en este ajuste.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El tamaño del repositorio (31 GB) sugiere artefactos de entrenamiento adicionales que pueden complicar la descarga y el despliegue.
- Al ser un experimento con 1.300 ejemplos, el riesgo de sobreajuste a las preferencias del dataset es relevante.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-dpo_1.3k_lr2e-7_beta0.05
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
