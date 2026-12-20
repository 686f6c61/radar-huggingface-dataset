# unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.1

## Resumen

`unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.1` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. El nombre del repositorio sugiere un entrenamiento combinado de SFT sobre un conjunto de 1.200 muestras y posteriormente DPO (o una variante con prefijo "pdpo") con un coeficiente beta de 0,1 y una tasa de aprendizaje de 2e-7, orientado a mejorar capacidades de razonamiento. El modelo se distribuye en formato safetensors compatible con transformers y fue generado mediante la librería LLaMA-Factory.

Se trata de un modelo de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para inferencia en hardware de consumo. Su relevancia radica en que ejemplifica el flujo típico de ajuste fino de un modelo Qwen3 pequeño para tareas de razonamiento, aunque el repositorio tiene un acceso restringido (gated) y no presenta métricas de evaluación publicadas.

El modelo está orientado a generación de texto conversacional y hereda las capacidades del Qwen3-1.7B subyacente, incluyendo soporte multilingüe y modo de razonamiento, si bien la model card no detalla cambios específicos respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas como GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. El ajuste se realizó con LLaMA-Factory en modalidad "full", es decir, actualizando todos los pesos del modelo base, no mediante adaptadores LoRA. El nombre del repositorio indica una combinación de SFT sobre un conjunto de 1.200 muestras ("sftcs1.2k") con una fase de DPO (o variante "pdpo") configurada con beta=0,1, tasa de aprendizaje 2e-7 y un componente adicional etiquetado como "mc_cbase".

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, la existencia de RLHF adicional ni innovaciones técnicas concretas más allá de las heredadas del modelo base Qwen3 (que incluye modo de razonamiento con etiquetas think en su versión original). El tamaño del repositorio (27,5 GB) es considerablemente mayor que el de los pesos en sí, lo que sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento adicionales.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento mejorado mediante el ajuste SFT/DPO, orientado a tareas de tipo reasoning.
- Capacidades heredadas del Qwen3-1.7B: generación de código, matemáticas y comprensión de instrucciones.
- Soporte multilingüe heredado del modelo base (no detallado en la model card).
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3, no confirmado explícitamente en este ajuste).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de ajuste fino: el modelo sirve como referencia para estudiar el efecto de SFT + DPO con beta=0,1 sobre un modelo Qwen3 pequeño en tareas de razonamiento.
- Prototipado de asistentes conversacionales ligeros: al tener 1,7B parámetros, puede desplegarse en GPUs de consumo para generar respuestas en aplicaciones de chat con baja latencia.
- Generación de código en entornos con recursos limitados: hereda las capacidades de código de Qwen3-1.7B y puede integrarse en editores o asistentes locales.
- Investigación en alineación: el repositorio permite reproducir o comparar configuraciones de DPO (beta, learning rate) en modelos pequeños.
- Educación y demostraciones: útil para mostrar el pipeline completo de LLaMA-Factory con full fine-tuning en un modelo de 1,7B.
- Inferencia en edge o local: al ser un modelo pequeño en safetensors, puede convertirse a GGUF y ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada.
- Base para ajustes posteriores: puede servir como punto de partida para experimentos adicionales de RLHF o DPO con datasets propios.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados:

| Benchmark | Resultado |
|---|---|
| (ninguno declarado) | no disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB para los pesos, más overhead de activaciones y KV cache (dependiente de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: ~2 GB; en 4 bits: ~1-1,5 GB (cuantizaciones no publicadas oficialmente, pero convertibles).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores en fp16; en GPUs con 8 GB o menos se recomienda cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.2k... | 1,72B | no disponible | other (gated) | Restringida |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | Apache 2.0 (según modelo base) | Pública |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community | Pública con condiciones |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | Pública con condiciones |

El modelo ajustado comparte arquitectura y tamaño con Qwen3-1.7B, pero su licencia "other" y el acceso restringido lo hacen menos directamente utilizable en producción que el modelo base. Frente a Llama 3.2 1B y Gemma 2 2B, ofrece un tamaño comparable, aunque no hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora respecto al modelo base Qwen3-1.7B.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no documentados; se asume herencia del modelo base, pero no está confirmado.
- Longitud de contexto no especificada en la información disponible.
- El ajuste con solo 1.200 muestras SFT puede provocar sobreajuste o degradación en dominios no cubiertos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- El nombre del repositorio sugiere configuraciones específicas (beta=0,1, lr=2e-7) que no están documentadas en una model card detallada.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
