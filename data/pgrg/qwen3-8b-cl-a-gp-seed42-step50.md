# PGRG/Qwen3-8B-CL-A-Gp-seed42-step50

## Resumen
Qwen3-8B-CL-A-Gp-seed42-step50 es un checkpoint de investigación publicado por el usuario PGRG en Hugging Face. Deriva de una cadena de ajuste fino sobre Qwen3-8B, pasando primero por un modelo intermedio (PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50) entrenado con DeepMath y Knights & Knaves, y posteriormente por un ajuste con GRPO sobre FinQA durante 50 pasos con semilla 42.

El modelo tiene 8.190.735.360 parámetros en pesos completos y se exporta en BF16 para inferencia con la librería transformers. El checkpoint final emplea el método Gp con alpha = 1.0, orientado a preservar información mediante gradientes en posición de prompt. Es relevante como ejemplo de entrenamiento por refuerzo en dominios específicos (matemáticas y razonamiento financiero), aunque se trata de un experimento académico sin benchmarks publicados.

Los metadatos del Hub indican que está etiquetado como text-generation y conversational, con compatibilidad con Text Generation Inference y endpoints compatibles. No se declaran licencia ni idiomas soportados, por lo que su uso en producción queda condicionado a la licencia base de Qwen3-8B (no confirmada en la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, según el ID del modelo; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento limitó el prompt a 4096 tokens y la respuesta a 1024) |
| Tipos de cuantizacion | No disponible (el checkpoint se exporta en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el modelo base es Qwen3-8B) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El checkpoint es una continuación de Qwen3-8B que parte del modelo intermedio PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50 (revisión 13749e44ba7e477d2c610dac6edb5fbb0cd2012c). Según la model card, tras una etapa con DeepMath y Knights & Knaves, el modelo se entrenó sobre FinQA con refuerzo por policy optimization (GRPO) durante 50 pasos, con semilla 42.

El entrenamiento utilizó 32 preguntas por paso, 8 muestras por pregunta, temperatura 1, top-p 1, límite de prompt de 4096 tokens y límite de respuesta de 1024. El optimizador fue AdamW con parámetros y momentos en FP32, tasa de aprendizaje 1e-6, decaimiento de peso 0.01 y recorte de norma de gradiente en 1. La última etapa empleó el método Gp con alpha = 1.0, donde la variante Joint usa el gradiente completo y Gp usa gradientes en posición de prompt. La exportación final está en BF16.

## Capacidades
- Generación de texto en formato conversacional, según el pipeline declarado.
- Razonamiento matemático y de tipo Knights & Knaves como parte del proceso de ajuste previo.
- Razonamiento financiero sobre FinQA mediante GRPO.
- No se documenta soporte específico de tool calling o function calling.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas.

## Casos de uso
- Evaluación de técnicas de RL con GRPO en dominio financiero: el checkpoint permite reproducir y comparar el efecto de 50 pasos de GRPO sobre FinQA partiendo del modelo intermedio.
- Investigación sobre métodos de actualización con Gp (alpha = 1.0): útil para analizar cómo se comportan los gradientes de posición de prompt respecto al gradiente conjunto (Joint).
- Ajuste fino adicional sobre tareas de razonamiento: puede servir como punto de partida para experimentos con datos matemáticos o como base para continuar el entrenamiento de Qwen3-8B.
- Prototipado de pipelines de inferencia con transformer y TGI: la etiqueta endpoints_compatible permite desplegarlo en infraestructura compatible con Text Generation Inference.
- Generación de texto en contexto limitado (4096 tokens de prompt, 1024 de respuesta): adecuado para tareas de resolución de problemas breves con contexto acotado.
- Estudio de reproducibilidad experimental: parámetros de entrenamiento registrados (semilla, learning rate, tamaño de prompt) facilitan la replicación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Con 8.190.735.360 parámetros en BF16, el checkpoint necesita aproximadamente 16 GB de VRAM para inferencia sin cuantizar; el tamaño del repositorio es de 16,4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue sin cuantizar; una RTX 4090 (24 GB) permite cargar los pesos en BF16 con margen reducido para KV cache.
- Sí puede caber en GPU de consumo de 24 GB (RTX 3090/4090) en BF16; en GPU de 16 GB requeriría cuantización (no se proporcionan archivos de cuantización en el repo).
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference y endpoints compatibles; no se documentan soportes de llama.cpp, Ollama ni vLLM.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-CL-A-Gp-seed42-step50 | 8.19B | No disponible | Sin benchmarks | No disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base) | ~8B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50 | ~8B | No disponible | No disponible | No disponible | Hugging Face |

El autor mantiene la cadena de experimentos anterior como base directa, por lo que la comparación natural es contra ese checkpoint intermedio y contra el Qwen3-8B original.

## Limitaciones y advertencias
- No se declara licencia en el Hub; el uso comercial queda condicionado a la licencia del modelo base Qwen3-8B, que debe verificarse.
- Es un checkpoint de investigación con 0 descargas y sin resultados de evaluación publicados; no hay evidencia de rendimiento en producción.
- Los límites de entrenamiento (4096 de prompt y 1024 de respuesta) pueden no corresponder a la ventana máxima del modelo base; se debe validar el comportamiento con contextos largos.
- Riesgo de alucinación no evaluado; no hay métricas de fiabilidad.
- El ajuste con GRPO sobre FinQA puede introducir sesgos hacia tareas financieras y degradar otras capacidades.
- No se documentan idiomas ni capacidades de tool calling; no asumir soporte multilingüe.
- El método Gp con alpha = 1.0 es una técnica experimental; su estabilidad y efectos a largo plazo no están documentados.

## Enlaces
- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-CL-A-Gp-seed42-step50
- Modelo base: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50
