# ukisai/Swift-Qwen4-35B-A3B-FP8

## Resumen

Swift Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 nativo del modelo Swift Qwen4-35B-A3B, desarrollado por UkisAI como derivado del Qwen4-35B-A3B de Qwen. Se trata de un modelo de arquitectura MoE (mixture of experts) con atención híbrida y capacidad multimodal image-text-to-text, afinado mediante post-entrenamiento para reducir el "sobrepensamiento" (overthinking) y generar razonamiento más eficiente en tokens. Según la model card, logra un 54,2 % menos de tokens de pensamiento (mediana en Terminal-Bench 2.1) manteniendo o mejorando el rendimiento del modelo base en tareas de código, matemáticas, seguimiento de instrucciones y agentes.

La relevancia de esta ficha concreta radica en que es una cuantización FP8 que preserva los pesos de los expertos en bloque 128×128 idénticos a bit respecto al FP8 nativo de Qwen, manteniendo las capas de atención en BF16 exacto y la cabeza MTP limpia. Esto permite desplegar el modelo con menor huella de memoria sin la deriva de re-cuantización habitual. El repositorio ocupa 60,2 GB y declara 56.823.261.843 parámetros totales en safetensors.

La licencia es Apache 2.0 y el modelo está pensado para cargas de trabajo agénticas y de razonamiento de largo horizonte, con soporte de tool calling y etiquetas think. La información pública disponible es limitada: no se detallan idiomas soportados ni la composición exacta del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (hybrid-attention MoE), derivada de Qwen4-35B-A3B |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica 35B-A3B, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 nativo (bloques 128×128 en expertos MoE enrutados); atención en BF16 exacto; existen variantes GGUF y GSQ-RCO GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B, un transformer MoE con atención híbrida. La versión FP8 conserva los pesos de los expertos MoE enrutados en FP8 de bloque 128×128 idénticos a bit respecto al modelo Qwen4-35B-A3B-FP8 original, mientras que las capas de atención se mantienen en BF16 exacto para evitar la deriva de re-cuantización. También se preserva la cabeza MTP (multi-token prediction) sin alteraciones.

El post-entrenamiento de Swift Qwen4-35B-A3B combina destilación on-policy contextual (referencia arXiv:2608.07935) con "adaptive entropy-sparing" (referencia arXiv:2611.11901) para razonamiento eficiente. La innovación clave es identificar tokens de alta entropía asociados a sobrepensamiento patológico y penalizarlos sin recompensar directamente la brevedad del razonamiento. Además, se introduce destilación on-policy desacoplada por módulos: en los bloques MoE/MLP se busca una reducción agresiva de tokens y mejoras en matemáticas y código, mientras que en las capas de atención se ancla con KL respecto al base para preservar la precisión en tareas agénticas de largo horizonte. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), optimizado para reducir tokens de razonamiento.
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2026).
- Generación y comprensión de código (evaluado en LiveCodeBench y DeepSWE v1.1).
- Capacidades agénticas y de terminal (evaluado en Terminal-Bench 2.1).
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de tool calling y function calling (etiqueta agentic y endpoints_compatible).
- Razonamiento multi-paso y ejecución de tareas de largo horizonte.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión automática de parches y generación de tests, apoyándose en su rendimiento en LiveCodeBench y su soporte de tool calling.
- Agentes autónomos de terminal: adecuado para tareas de operación y depuración en entornos de línea de comandos, dado su rendimiento en Terminal-Bench 2.1 y su eficiencia en tokens de razonamiento.
- Resolución de problemas matemáticos: útil en entornos educativos o de investigación que requieran pasos de razonamiento verificables con menor coste de tokens que el modelo base.
- Automatización de atención al cliente multi-turno: su naturaleza multimodal image-text-to-text permite procesar capturas o documentos adjuntos junto con texto en conversaciones.
- Análisis de documentos con imágenes: extracción y razonamiento sobre contenido visual y textual combinado en flujos de back-office.
- Despliegue en infraestructura con memoria limitada: al estar en FP8, reduce la huella de VRAM frente a BF16, lo que facilita servir el modelo en GPUs de gama alta con menos memoria.
- Evaluación comparativa de eficiencia de razonamiento: útil para investigadores que estudien técnicas de reducción de sobrepensamiento y quieran reproducir los protocolos de evaluación del autor.

## Benchmarks y rendimiento

La model card reporta mejoras del modelo Swift Qwen4-35B-A3B (BF16) frente al base Qwen4-35B-A3B. No se proporcionan los valores absolutos de las puntuaciones, solo las diferencias y la reducción de tokens.

| Benchmark | Mejora frente al base | Reducción de tokens de pensamiento |
|---|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp | 54,2 % (mediana) / 48,2 % (media) |
| LiveCodeBench | +7,1 pp | no disponible |
| AIME 2026 | +1,3 pp | no disponible |
| DeepSWE v1.1 | +1,2 pp | no disponible |

No se han publicado en la información disponible los valores absolutos de estas evaluaciones ni resultados de la variante FP8 más allá de la mención a una evaluación de 5 semillas con esfuerzo de razonamiento xhigh y 0 errores.

## Requisitos de hardware

- VRAM estimada: el repositorio FP8 ocupa 60,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con overhead de activaciones y contexto se recomienda 80 GB o más.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con GPUs de 40-48 GB.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en FP8 completo; sería necesario recurrir a las variantes GGUF del modelo base con cuantización adicional.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para FP8; llama.cpp u Ollama para las variantes GGUF del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B-FP8 | 56,8B totales | no disponible | Apache 2.0 | safetensors FP8 | Razonamiento eficiente, multimodal |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | BF16/FP8 | Modelo base, más tokens de razonamiento |
| Swift Qwen4-35B-A3B (BF16) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Misma familia sin cuantizar |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo, mantiene riesgo inherente, especialmente en dominios no cubiertos por el entrenamiento.
- Idiomas: no se especifica la cobertura multilingüe, lo que limita su uso en producción para idiomas distintos del inglés sin validación previa.
- Contexto: la longitud máxima de contexto no está publicada, lo que impide planificar cargas de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo está marcado como gated en Hugging Face, por lo que el acceso requiere aceptar condiciones.
- Producción: el repositorio tiene 0 descargas y 1 like, lo que indica escasa validación comunitaria; conviene evaluar exhaustivamente antes de desplegar.
- La información de benchmarks solo reporta deltas, no valores absolutos, lo que dificulta la comparación directa con otros modelos.
- La etiqueta del modelo indica 35B-A3B, pero el recuento real de safetensors es de 56,8B parámetros totales; conviene verificar los parámetros activos antes de dimensionar la infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Qwen4-35B-A3B-FP8 original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Repositorio de configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8/blob/main/LICENSE
