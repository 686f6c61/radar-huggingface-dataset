# ukisai/Swift-Qwen4-35B-A3B

## Resumen

Swift-Qwen4-35B-A3B es un ajuste fino (post-training) del modelo Qwen4-35B-A3B de Qwen, desarrollado por UkisAI. Su propuesta central es reducir de forma agresiva el número de tokens de razonamiento (thinking tokens) manteniendo o mejorando la precisión en tareas de código, matemáticas, seguimiento de instrucciones y agentes. Según la model card, reduce los tokens de razonamiento un 54,2 % en mediana (48,2 % de media) en Terminal-Bench 2.1, mientras mejora el rendimiento respecto al modelo base.

El modelo es un MoE (Mixture of Experts) de 35 000 millones de parámetros totales con 3 000 millones activos, y mantiene la arquitectura de atención híbrida de Qwen4. Se distribuye con licencia Apache 2.0, en formato safetensors para transformers, y con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto).

Su relevancia actual radica en el coste de inferencia de los modelos de razonamiento: reducir drásticamente los tokens de pensamiento sin perder precisión abarata la inferencia en producción y mejora la latencia en flujos agénticos de múltiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, GSQ-RCO GGUF, MLX (variantes publicadas por el autor); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con atención híbrida. Sobre esa base, UkisAI aplica un pipeline de post-training que combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. La innovación declarada consiste en identificar tokens de alta entropía asociados a sobrepensamiento patológico y penalizarlos, sin recompensar directamente la brevedad del razonamiento.

Además, se introduce destilación on-policy con módulos desacoplados adaptada a la arquitectura MoE de atención híbrida: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y ganancias en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al modelo base para preservar la precisión en tareas agénticas de horizonte largo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (menos tokens de razonamiento que el modelo base).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Programación y resolución de problemas de código, con mejoras declaradas en LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp).
- Matemáticas, con mejora declarada en AIME 2026 (+1,3 pp).
- Tareas agénticas y de terminal, con mejora declarada en Terminal-Bench 2.1 (+7,0 pp).
- Seguimiento de instrucciones.
- Soporte de tool calling y flujos multi-paso: los tags incluyen "agentic" y "terminal-bench", aunque no se detalla la interfaz exacta.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está evaluado específicamente en Terminal-Bench 2.1 y reduce los tokens de razonamiento un 54,2 % en mediana, lo que abarata bucles agénticos largos donde cada paso genera pensamiento.
- Asistentes de programación en IDE y CI/CD: con mejoras en LiveCodeBench y DeepSWE, es adecuado para generación y revisión de código en pipelines, donde la reducción de tokens de pensamiento disminuye latencia y coste por petición.
- Resolución de problemas matemáticos en producción: la mejora en AIME 2026 y el modo de razonamiento eficiente permiten servir consultas matemáticas con menor coste por respuesta.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones con capturas de pantalla o documentos escaneados; la longitud de contexto no está publicada, por lo que habría que validarla antes de desplegar.
- Automatización de tareas de oficina con entrada visual: extracción y razonamiento sobre imágenes y texto en flujos de back-office.
- Evaluación comparativa de eficiencia de razonamiento: útil como referencia para investigar técnicas de reducción de tokens de pensamiento (destilación on-policy, penalización de entropía).
- Despliegue en hardware limitado mediante cuantización: el autor publica variantes GGUF y MLX, lo que facilita ejecución en GPU de consumo y Apple Silicon.

## Benchmarks y rendimiento

Resultados declarados en la model card comparando el modelo base Qwen4-35B-A3B con Swift Qwen4-35B-A3B (medias de cinco semillas en evaluaciones de un turno):

| Benchmark | Cambio respecto al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |

Eficiencia de razonamiento en Terminal-Bench 2.1: 54,2 % menos tokens de pensamiento en mediana y 48,2 % menos de media. Los valores absolutos de cada benchmark no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Con 35B parámetros totales y 3B activos, la inferencia en precisión completa requeriría del orden de 70 GB o más (estimación orientativa, no confirmada); las variantes GGUF y MLX permiten reducirla sustancialmente.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar despliegue en A100/H100 para precisión completa y en GPU de consumo de gama alta con cuantización, pero no hay datos confirmados.
- Ejecución en GPU de consumo: viable previsiblemente mediante las variantes GGUF/MLX publicadas por el autor; no se especifican modelos concretos.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama vía GGUF, MLX en Apple Silicon. vLLM y TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Ajuste eficiente en tokens de razonamiento |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Referencia de comparación; Swift mejora +1,2 a +7,1 pp según benchmark |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | No hay datos suficientes en la información proporcionada |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño del repositorio (236,7 GB) no debe usarse para inferir VRAM.
- No se publican la longitud de contexto ni los idiomas soportados.
- El modelo está marcado como "gated" en Hugging Face: requiere aceptar condiciones de acceso.
- Riesgo de alucinación: no se documenta; como modelo de razonamiento con modo de pensamiento reducido, conviene validar en tareas críticas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen4-35B-A3B.
- Los benchmarks declarados son del autor y con protocolos propios; no hay evaluación independiente disponible.
- El modo de razonamiento eficiente puede degradar tareas que requieran cadenas de pensamiento muy largas; no se documentan umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
