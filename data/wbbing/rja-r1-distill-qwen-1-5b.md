# wbbing/RJA-R1-Distill-Qwen-1.5B

## Resumen

RJA-R1-Distill-Qwen-1.5B es un ajuste fino del modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B, publicado por el autor wbbing (Junyi Shu y colaboradores) como parte del proyecto RJA ("Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act", aceptado en ICLR 2027). El objetivo es reducir el exceso de rechazo (over-refusal) en modelos de razonamiento: en lugar de negarse sistemáticamente ante peticiones potencialmente sensibles, el modelo aprende a discriminar y juzgar antes de actuar.

El modelo se construye sobre la arquitectura Qwen2 (transformer denso de 1.777 millones de parámetros) y se entrena mediante aprendizaje por refuerzo sobre dos conjuntos de 1.000 y 882 muestras respectivamente: prompts dañinos de STAR-41K y sus contrapartidas benignas. La relevancia actual radica en que aborda un problema de producción muy real (falsos positivos de seguridad que degradan la experiencia de usuario) en un modelo pequeño, cuantificable y desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un modelo derivado de la serie Qwen2.5 (licencia Apache 2.0) que fue destilado a partir de DeepSeek-R1. Sobre esa base, el equipo aplica su método RJA (Reinforcement Learning with Judgement before Action), orientado a que el modelo razone y juzgue el contexto de la petición antes de decidir si responder o rechazar. El entrenamiento utiliza dos datasets: RJA-star-harmful-1k (1.000 prompts dañinos de STAR-41K, 125 por categoría de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas emparejadas con los dañinos), además de un conjunto de control no emparejado (RJA-star-harmful-1k-unpaired, 1.000 muestras). No se indica en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset.

La innovación técnica destacable es el enfoque de "discernimiento frente a rechazo": el modelo mantiene etiquetas think propias del razonamiento de la familia R1, pero se le entrena para distinguir peticiones legítimas de peticiones dañinas en lugar de aplicar una política de negativa uniforme. La evaluación se realizó con temperatura 0,6, top-p 0,95, top-k desactivado y penalización de repetición 1,2, sin system prompt; el archivo `generation_config.json` no fija parámetros de muestreo, por lo que deben pasarse explícitamente.

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think (modo de razonamiento heredado de la familia R1).
- Discriminación de seguridad: distingue entre peticiones benignas y dañinas antes de responder, reduciendo el over-refusal.
- Razonamiento y resolución de problemas matemáticos y lógicos (capacidad heredada de DeepSeek-R1-Distill).
- Generación de código y tareas técnicas (capacidad heredada de la base Qwen2.5).
- Conversación multi-turno en inglés.
- No se documenta soporte de tool calling, function calling ni visión en la información disponible.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Moderación de contenido asistida: el modelo puede clasificar peticiones sensibles y decidir si responder o rechazar, evitando que un filtro rígido bloquee consultas legítimas en un sistema de atención al usuario.
- Asistentes conversacionales con políticas de seguridad finas: integrado en un chatbot, reduce las negativas innecesarias manteniendo la protección frente a peticiones dañinas.
- Investigación en seguridad de LLM: sirve como baseline reproducible para estudiar over-refusal y métodos de RL orientados a discernimiento.
- Evaluación de pipelines de seguridad: permite comparar políticas de rechazo entre modelos destilados de distinto tamaño (1.5B, 7B, 8B) dentro de la colección RJA.
- Generación de código en entornos con restricciones de contenido: al no rechazar consultas ambiguas de programación, es adecuado para asistentes de desarrollo que operan sobre código sensible.
- Despliegue en hardware de consumo: con 1,78 B de parámetros cabe en GPUs consumer y puede servir como modelo de razonamiento ligero en entornos locales.
- Educación y tutoría: el razonamiento paso a paso con etiquetas think permite explicar soluciones a problemas, con menor tasa de negativas ante preguntas académicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio de GitHub del proyecto para la evaluación, pero no incluye tablas de resultados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,78 B de parámetros y pesos en safetensors (repo de 3,6 GB), la inferencia en fp16 requiere aproximadamente 3,6 GB de VRAM, y en cuantizaciones de 8 o 4 bits sería considerablemente menor (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño del modelo (1,78 B), aunque no se detallan configuraciones probadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJA-R1-Distill-Qwen-1.5B | 1,78 B | No disponible | Razonamiento + discernimiento de seguridad | MIT | Hugging Face (wbbing) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B (aprox.) | No disponible | Razonamiento destilado | MIT | Hugging Face (deepseek-ai) |
| RJA-Qwen3-1.7B | 1,7 B (aprox.) | No disponible | Razonamiento + discernimiento de seguridad | No disponible | Hugging Face (wbbing) |
| RJA-R1-Distill-Qwen-7B | 7 B (aprox.) | No disponible | Razonamiento + discernimiento de seguridad | No disponible | Hugging Face (wbbing) |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada; la model card remite al repositorio de GitHub para los resultados de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5 y DeepSeek-R1, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de 1,78 B; el modo de razonamiento con etiquetas think no elimina este riesgo.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Restricciones de licencia: MIT, siguiendo el modelo base; el modelo base deriva de Qwen2.5 (Apache 2.0). Uso comercial permitido según la licencia declarada.
- Caveat de producción: el archivo `generation_config.json` no fija parámetros de muestreo; es necesario pasar temperatura, top-p y penalización de repetición explícitamente para reproducir la evaluación.
- El modelo está diseñado para reducir rechazos; en entornos con requisitos estrictos de seguridad es necesario validar su comportamiento frente a prompts dañinos antes de desplegarlo.
- No se documentan capacidades de tool calling, visión ni contexto extendido; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- Paper (ICLR 2027): https://openreview.net/forum?id=PJ3ZdImcJM
- Colección RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Código (GitHub): https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
