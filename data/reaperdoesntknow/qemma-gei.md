# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo híbrido de generación de texto desarrollado por reaperdoesntknow (Convergent Intelligence LLC, división de investigación) que combina, a nivel de pesos y sin adaptadores, el cuerpo de Gemma-3 (1B) con la atención de Qwen-3 (0.6B). La propuesta no es un fine-tuning convencional: es una fusión estructural en la que la MLP y el backbone provienen de Gemma-3 mientras que los módulos de atención y la cabeza se proyectan y alinean al tamaño oculto de Gemma. El resultado se somete después a un proceso de SFT para razonamiento paso a paso.

El modelo tiene aproximadamente 1.000 millones de parámetros (999.891.712 según los metadatos del Hub), un tamaño de repositorio de 8,0 GB y está disponible en formato safetensors para la librería transformers. Su interés práctico radica en que documenta una técnica poco habitual de fusión de arquitecturas cruzadas (Gemma + Qwen) y en que incorpora escalado de contexto mediante YaRN con proporción 1:1 sobre la longitud máxima de posición original.

La variante GEI (Gap Envelope Integral) se enmarca en el marco teórico Discrepancy Calculus (DISC) del autor, orientado al estudio de discontinuidades en el entrenamiento. El modelo está pensado para investigación, seguimiento de instrucciones y análisis, y no para aplicaciones críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (transformer) con atención estilo Qwen-3 |
| Parámetros totales | 999.891.712 (~1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (usa YaRN con proporción 1:1 desde max_position_embeddings) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors (librería transformers) |

Detalles arquitectónicos adicionales: 26 capas, dimensión oculta de 1152 y MLP de 6912, con atención Qwen reagrupada a 4 cabezas de 256. Tokenizador y plantilla de chat de Gemma-3 (`chat_template.jinja`).

## Arquitectura y entrenamiento

El modelo fusiona Gemma-3 (1B) y Qwen-3 (0.6B) a nivel de pesos, sin adaptadores: conserva el cuerpo y la MLP de Gemma-3 y sustituye la atención por la de Qwen-3, proyectada y alineada a la dimensión oculta de Gemma. Sobre esa base se aplicó una segunda fusión entre Qemma-redux y Qwen-3-0.6B, añadiendo además YaRN con proporción 1:1 respecto de la longitud máxima de posición. La lógica de fusión se actualizó para permitir fusión capa por capa y alineación de embeddings posterior a la fusión.

El entrenamiento consta de aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda breve de 8 pasos para reencaminar la realineación de embeddings, y posteriormente unos 256 pasos de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. Las versiones de framework empleadas fueron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con instrucciones y conversación multi-turno.
- Razonamiento paso a paso mediante etiquetas think y formato `reasoning_step` en la plantilla de chat.
- Razonamiento matemático básico, fruto del ajuste con MathInstruct.
- Seguimiento de instrucciones tras el SFT.
- No se documenta soporte de tool calling o function calling.
- No se documenta modo agente ni razonamiento multi-paso controlado fuera de la cadena de pensamiento.
- Sin capacidades de visión, audio u otras modalidades.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Investigación sobre fusión de modelos: el modelo permite reproducir y estudiar la técnica de combinar backbone de Gemma-3 con atención de Qwen-3, útil para quienes investigan métodos de weight merging sin adaptadores.
- Experimentación con escalado de contexto: la incorporación de YaRN con proporción 1:1 permite estudiar el comportamiento de la atención fusionada al extender la longitud de contexto sobre `max_position_embeddings`.
- Análisis de marcos teóricos: encaja en estudios sobre Discrepancy Calculus, sirviendo como punto de partida para analizar cómo las discontinuidades del entrenamiento se reflejan en la geometría de los pesos.
- Prototipos de chat y ayuda general: con un tokenizador y plantilla de chat de Gemma-3, puede servir como base para prototipos de asistente conversacional en inglés en entornos de bajo presupuesto de cómputo.
- Resolución de problemas matemáticos básicos: el ajuste con MathInstruct lo hace útil para pruebas de razonamiento guiado paso a paso en contextos educativos o de validación.
- SFT/RLHF posterior: es un punto de partida ligero para investigadores que quieran continuar el ajuste con sus propios datasets, dado que ya emplea el formato de chat de Gemma-3 y la librería TRL.
- Base para comparativas de fusión: el prefijo Qemma lo señala como candidato a comparar con Qemma-redux y con los modelos originales Gemma-3 y Qwen-3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB en bfloat16 para los ~1.000 millones de parámetros, más activaciones (no se detalla).
- GPU recomendadas: no se especifican en la información disponible; por tamaño cabe en GPU de consumo, incluidas RTX 3070/3080/3090/4070/4080/4090 y similares.
- Cabe en GPU de consumo: sí, de forma holgada en bfloat16 y con margen para contextos prolongados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según tags del Hub. No se mencionan GGUF, vLLM, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1B | no disponible (YaRN 1:1) | osl-3.0 | Hugging Face | Híbrido Gemma-3 + Qwen-3 |
| Gemma-3 (1B) | ~1B | no disponible | Gemma | Hugging Face | Backbone original del modelo |
| Qwen-3 (0.6B) | ~0.6B | no disponible | Apache 2.0 | Hugging Face | Atención original del modelo |
| Qemma-redux | no disponible | no disponible | no disponible | Hugging Face | Modelo base declarado |

Los datos de contexto y rendimiento de los modelos comparados no están disponibles en la información proporcionada; no se aportan comparaciones cuantitativas.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no debe usarse en decisiones críticas de seguridad, médicas, legales o financieras.
- Sesgos no documentados.
- Soporte de idiomas limitado a inglés.
- El modelo es una fusión experimental de dos arquitecturas; no se han publicado benchmarks que acrediten rendimiento frente a los modelos originales.
- Licencia osl-3.0: conviene revisar sus restricciones antes de uso comercial.
- El SFT es muy corto (~256 pasos más 512 de warm-start), lo que limita la calidad de seguimiento de instrucciones frente a modelos ajustados a mayor escala.
- El ajuste con MathInstruct no garantiza capacidad matemática avanzada.
- Los tags mencionan `disc` y `convergentintel`; el marco teorico DISC es descrito por el autor y no cuenta con validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Datasets: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k y https://huggingface.co/datasets/TIGER-Lab/MathInstruct
