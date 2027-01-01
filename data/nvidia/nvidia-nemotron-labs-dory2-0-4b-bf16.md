# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16

## Resumen
NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un modelo de lenguaje de 4.000 millones de parámetros (4.116.202.816 según los metadatos del Hub) desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su rasgo diferencial es una arquitectura híbrida de tipo "looped": combina un bloque de producto delta con compuerta (Gated Delta Product, GDP) con atención y aplica repetidamente un bloque compartido de capas, de modo que el coste de cómputo por token puede ajustarse en inferencia sin cambiar de checkpoint.

El modelo se entrenó con Elastic Latent Recurrence y soporta hasta 256.000 tokens de contexto, con pesos en BF16. La idea central es que el número de bucles (k, entre 1 y 4) se elige por petición: más bucles elevan la precisión en razonamiento a cambio de más cómputo por token, y además reducen el número de tokens generados porque el "pensamiento" ocurre en espacio latente. Según la model card, con cuatro bucles AIME25 pasa de 74,8 a 94,6 y SWE-bench Verified de 47,1 a 65,5.

Es relevante ahora porque ofrece una vía poco habitual para escalar la capacidad efectiva de un modelo pequeño en producción: un único checkpoint sirve para distintos presupuestos de cómputo, incluye decodificación autoespeculativa (un bucle genera borradores y varios bucles los verifican) y caché KV del último bucle, que mantiene la memoria de atención en el tamaño de un solo bucle. La licencia es OpenMDW 1.1 y la model card indica que está listo para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje híbrido "looped" con Gated Delta Product (GDP) y atención |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | no disponible (no es MoE; el bloque compartido se ejecuta k veces) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (este checkpoint), NVFP4 y GGUF según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (librería transformers); también GGUF y NVFP4 en otros repositorios |

## Arquitectura y entrenamiento
La arquitectura combina un bloque de entrada de 14 capas, un bloque compartido recurrente de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por petición) y un bloque de salida de 14 capas, seguido de la cabeza LM. En cada bucle, la salida del bloque de entrada h^in se suma de nuevo y se inyecta una condición de bucle c_i que codifica su posición y el presupuesto de bucles. La base es un híbrido GDP más atención, entrenado con Elastic Latent Recurrence para que el modelo sea estable y útil en distintos valores de k.

Los datos de entrenamiento proceden de los datasets del Hub nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. La model card no detalla el número de tokens de preentrenamiento ni la composición del dataset, y las fechas de corte aparecen sin completar ("TODO"), por lo que no está disponible esa información. No se especifica en la información proporcionada si se aplicó RLHF o DPO. Sí se documentan dos optimizaciones de inferencia: la caché KV del último bucle (una sola caché por capa de atención recurrente, de modo que la memoria de atención no crece con k) y la decodificación autoespeculativa con el mismo checkpoint.

## Capacidades
- Generación de texto conversacional en inglés y razonamiento general de propósito múltiple en un peso pequeño.
- Razonamiento matemático y competitivo (AIME25, AIME26, IMO-AnswerBench según los benchmarks citados).
- Razonamiento de tipo agente y trabajo de conocimiento (GDPval, tau-cubed Banking).
- Resolución de tareas de ingeniería de software (SWE-bench Verified).
- Presupuesto de cómputo ajustable en inferencia por número de bucles (k = 1 a 4), sin cambiar de modelo.
- Razonamiento en espacio latente: más bucles reducen los tokens generados.
- Decodificación autoespeculativa sin modelo borrador independiente.
- Caché KV de un solo bucle para limitar el consumo de memoria.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso
- Atención al cliente automatizada en inglés: la ventana de hasta 256K tokens permite mantener conversaciones multi-turno con historial largo y documentos adjuntos, y el ajuste de k permite reducir cómputo en peticiones simples.
- Generación y revisión de código en pipelines: con SWE-bench Verified entre 47,1 (k=1) y 65,5 (k=4), puede usarse como revisador o parcheador en integración continua, subiendo el número de bucles en los casos difíciles y bajándolo en los triviales.
- Servicios de razonamiento con coste por tarea controlado: la model card indica que con dos bucles baja el coste por tarea resuelta en la mayoría de benchmarks frente a un bucle, lo que encaja en backends con presupuesto estricto.
- Despliegue en GPU de consumo o en el borde: con 4B de parámetros y soporte de GGUF, cabe en tarjetas únicas para prototipado y aplicaciones locales en inglés.
- Evaluación de agentes y flujos de trabajo de conocimiento: los resultados en GDPval (Elo 943 con k=4) y tau-cubed Banking lo sitúan como candidato para agentes de gestión de tareas simples.
- Aceleración de inferencia sin modelo borrador: la decodificación autoespeculativa permite servir el modelo con verificador multibucle y borrador de un bucle, simplificando la infraestructura frente a pipelines con draft model separado.
- Investigación sobre arquitecturas recurrentes: es una referencia práctica para estudiar modelos "looped" con presupuesto de cómputo elástico y comparar frente a transformers convencionales.

## Benchmarks y rendimiento
La información proporcionada incluye parte de la tabla de benchmarks de la model card. Los resultados completos están en la imagen del README, que no está disponible como texto; los valores disponibles se muestran a continuación.

| Categoría | Benchmark | Dory2.0-4B K=1 | K=2 | K=3 | K=4 | Qwen3.5 4B | Qwen3.5 9B | Gemma4 12B | Gemma4 26B-A4B | Qwen3.6 35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|
| Agentic | GDPval (knowledge work, Elo) | 651 | 878 | 941 | 943 | 424 | no disponible | no disponible | no disponible | no disponible |

Además, los highlights de la model card indican: AIME25 de 74,8 (k=1) a 94,6 (k=4) y SWE-bench Verified de 47,1 (k=1) a 65,5 (k=4). Asimismo, afirma que con cuatro bucles obtiene la mejor puntuación entre los modelos comparados en tau-cubed Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con más parámetros. El resto de la tabla no está disponible en el texto extraído.

## Requisitos de hardware
- VRAM estimada con BF16: en torno a 8,3 GB solo de pesos (tamaño del repositorio 8,3 GB), más la caché y activaciones; con caché KV de un solo bucle, el uso de atención no crece con k.
- Con NVFP4 o GGUF se reduce el pie de memoria frente a BF16, aunque la información disponible no detalla los tamaños exactos por cuantización.
- GPU recomendadas: no se indican modelos concretos en la información proporcionada; por tamaño, el BF16 cabe en tarjetas con 16-24 GB o más (por ejemplo, una RTX 4090 o una A100/H100).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB para BF16 y presumiblemente en configuraciones menores con GGUF o NVFP4 (tamaños concretos no disponibles).
- Opciones de despliegue: se menciona compatibilidad con transformers y endpoints; la model card cita los formatos BF16, NVFP4 y GGUF, por lo que vLLM, llama.cpp u Ollama son opciones plausibles con GGUF/cuantizado, aunque la información disponible no las confirma explícitamente.
- Latencia y throughput: no disponibles. La model card sí indica que el número de bucles añade cómputo por token y que la decodificación autoespeculativa acelera el decoding.

## Comparativa con modelos similares
La información proporcionada incluye una comparación de la model card con modelos de referencia, pero no sus especificaciones completas. La tabla rescata los datos disponibles.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento comparado | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | 4B | 256K tokens | OpenMDW 1.1 | GDPval Elo 943 (k=4); AIME25 94,6 (k=4) | Hugging Face, BF16/NVFP4/GGUF |
| Qwen3.5 4B | no disponible | no disponible | no disponible | GDPval Elo 424 | no disponible |
| Qwen3.5 9B | 9B (según nombre) | no disponible | no disponible | no disponible | no disponible |
| Gemma4 12B | 12B (según nombre) | no disponible | no disponible | no disponible | no disponible |
| Gemma4 26B-A4B | 26B totales, 4B activos (según nombre) | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B totales, 3B activos (según nombre) | no disponible | no disponible | no disponible | no disponible |

La model card afirma que Dory2.0-4B con k=4 supera a estos modelos en tau-cubed Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, pero los números concretos de esa tabla no están disponibles en el texto extraído.

## Limitaciones y advertencias
- Idioma: el modelo está entrenado solo en inglés; no se documenta soporte multilingüe.
- Fechas de corte: las fechas de los datos de preentrenamiento y postentrenamiento aparecen como "TODO" en la model card, por lo que se desconoce la frescura del conocimiento.
- Razonamiento confiable: el rendimiento en tareas de agente y matemáticas depende fuertemente de k; con k=1, AIME25 baja a 74,8 y SWE-bench Verified a 47,1 frente a 94,6 y 65,5 con k=4.
- Riesgo de alucinación: no hay información específica en la documentación proporcionada; como modelo generativo de 4B, debe validarse en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia: OpenMDW 1.1; la model card indica que es apta para uso comercial y no comercial, aunque deben revisarse los términos de la licencia OpenMDW.
- Tool calling y function calling: no se documentan capacidades explícitas; los casos de uso de agentes deberían validarse con pruebas propias.
- Cómputo por token: cada bucle adicional multiplica el coste de inferencia; la reducción de tokens generados y el menor coste por tarea solo están cuantificados de forma resumida en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe técnico (arXiv 2612.47240): https://arxiv.org/abs/2612.47240
- Referencia arXiv 2610.12582: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Research sobre Dory2.0: https://research.nvidia.com/labs/nemotron/dory2.0/
- Página de desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Servidor de Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
