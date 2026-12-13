# SempaiGG/Swift-Qwen4-35B-A3B

## Resumen

Swift Qwen4-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Qwen, desarrollado por UkisAI (publicado en Hugging Face bajo la cuenta SempaiGG). Su objetivo es reducir el gasto de tokens de razonamiento sin sacrificar calidad: según la model card, recorta un 54,2 % los tokens de pensamiento en mediana (48,2 % en media) sobre Terminal-Bench 2.1 y, a la vez, mejora al modelo base en tareas de código, matemáticas, seguimiento de instrucciones y uso de agentes.

El modelo conserva la arquitectura híbrida de atención con mezcla de expertos (MoE) de Qwen4 y el pipeline image-text-to-text, por lo que mantiene capacidades multimodales de entrada (imagen y texto). El repositorio declara 56.823.261.843 parámetros reales en safetensors, un tamaño de 113,7 GB y licencia Apache 2.0.

Es relevante para quien despliega agentes de razonamiento de largo horizonte: la propuesta no es solo "pensar menos", sino penalizar los tokens de alta entropía asociados a sobrepensamiento patológico manteniendo la precisión agéntica mediante anclaje KL en las capas de atención. El modelo se publica como gated y con fecha de creación de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (qwen4_moe) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, GSQ-RCO GGUF y MLX (referenciados en la model card); cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos y atención híbrida. El entrenamiento de Swift se basa en dos técnicas publicadas por el autor: destilación on-policy contextual (arXiv:2608.07935) y "adaptive entropy-sparing" (arXiv:2611.11901). La idea central es identificar tokens de alta entropía vinculados a sobrepensamiento patológico y penalizarlos, sin recompensar directamente una longitud de razonamiento más corta.

La innovación específica de esta versión es una destilación on-policy con módulos desacoplados adaptada a la arquitectura MoE de atención híbrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y se buscan ganancias en matemáticas y código, mientras que las capas de atención se anclan con la KL del modelo base para preservar y elevar la precisión en tareas agénticas de largo horizonte. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Generación y razonamiento sobre código, con mejoras declaradas en LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp).
- Razonamiento matemático, con +1,3 pp en AIME 2026.
- Uso agéntico y de terminal, con +7,0 pp en Terminal-Bench 2.1.
- Seguimiento de instrucciones (mencionado como área de mejora frente al base).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo está evaluado en Terminal-Bench 2.1 y mejora al base en tareas de línea de comandos; encaja en pipelines donde un agente ejecuta comandos, interpreta salidas y corrige errores en varios pasos.
- Asistentes de código en producción: la mejora en LiveCodeBench y DeepSWE v1.1 lo hace adecuado para revisión de parches, generación de tests y resolución de issues dentro de un flujo CI/CD con verificación automática.
- Razonamiento matemático asistido: útil en herramientas de tutoría o validación de cálculos donde AIME 2026 es representativo, con menor coste de tokens por consulta que el modelo base.
- Agentes de largo horizonte con presupuesto de tokens ajustado: la reducción de tokens de pensamiento abarata cada iteración de un bucle agéntico, lo que permite más pasos dentro del mismo límite de contexto y coste.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinados con instrucciones textuales.
- Despliegue en local o en el borde con cuantización: los repos GGUF, GSQ-RCO GGUF y MLX permiten servir el modelo con llama.cpp u Ollama en hardware más modesto que el necesario para los pesos completos.
- Evaluación comparativa de eficiencia de razonamiento: útil como referencia para estudiar el equilibrio entre longitud de cadena de pensamiento y precisión en entornos de investigación.

## Benchmarks y rendimiento

Resultados declarados en la model card (media de cinco semillas, protocolos de evaluación del autor; comparación base frente a Swift):

| Benchmark | Base | Swift | Cambio |
|---|---|---|---|
| Terminal-Bench 2.1 | no disponible | no disponible | +7,0 pp |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |

Reducción de tokens de pensamiento declarada: 54,2 % en mediana y 48,2 % en media sobre Terminal-Bench 2.1. Los valores absolutos de cada benchmark no aparecen en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- Pesos completos en safetensors: 113,7 GB de repositorio, por lo que la inferencia en precisión nativa requiere varios aceleradores (por ejemplo, 2× A100 80 GB o 2× H100 80 GB) o cuantización.
- Cuantizaciones GGUF y MLX: permiten reducir la huella; los niveles concretos (Q4, Q5, Q8, etc.) no están disponibles en la información.
- GPU consumer: no se confirma que quepa en una RTX 4090 (24 GB) sin cuantización agresiva; con GGUF de baja precisión es plausible, pero no hay datos publicados.
- Despliegue: transformers de forma nativa; llama.cpp u Ollama con los GGUF; MLX en Apple Silicon. Compatibilidad con vLLM o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B | 56,8B (MoE) | no disponible | Apache 2.0 | Finetune eficiente en tokens de razonamiento |
| Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Modelo de partida; Swift declara mejoras de +1,2 a +7,1 pp |
| Alternativas de razonamiento eficiente | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

No se han identificado en la información proporcionada otros modelos de la misma categoría con datos verificables para una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la model card.
- Alucinación: no se publican tasas de alucinación ni evaluaciones de veracidad; el modelo hereda los riesgos del base.
- Idiomas: no se especifica la cobertura lingüística, lo que impide garantizar calidad fuera del inglés sin pruebas propias.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio está marcado como gated y la model card enlaza una licencia alojada en otro repositorio (ukisai/Swift-Qwen4-35B-A3B); conviene verificar el texto exacto antes de producción.
- Contexto: la longitud máxima no está publicada, un dato crítico para planificar agentes de largo horizonte.
- Reproducibilidad: los benchmarks provienen de protocolos propios del autor y no se ofrecen valores absolutos, solo deltas; la validación independiente está pendiente.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha y fue creado en diciembre de 2026; úsese con cautela en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SempaiGG/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Licencia referenciada: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
