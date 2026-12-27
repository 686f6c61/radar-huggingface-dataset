# TreyPrograms/Oscar-Flash-v2-GGUF

## Resumen
Oscar Flash v2 es un ajuste fino (fine-tune) del modelo MiniCPM4-0.5B de OpenBMB, desarrollado por TreyPrograms y distribuido en formato GGUF para su uso en llama.cpp. El modelo está optimizado para respuestas directas sin trazas de razonamiento intermedio, con el objetivo declarado de maximizar la velocidad de inferencia en dispositivos móviles. Se presenta como la variante "rápida" de la familia Oscar v2, que incluye también Oscar Thinking v2 (razonamiento y código) y Oscar Pro v2 (razonamiento y programación más potentes).

El modelo cuenta con 434 millones de parámetros y está entrenado mediante LoRA (r=16) sobre el propio Oscar Flash v1, con 383 filas de datos de entrenamiento repartidas entre código, hechos, conocimiento general, identidad, multimodal y razonamiento. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial y redistribución.

Su relevancia radica en la combinación de un modelo muy pequeño (0,4B) con cuantizaciones GGUF desde F32 hasta Q1_0, lo que lo hace desplegable en smartphones y entornos con recursos muy limitados. No obstante, el repositorio no presenta benchmarks públicos ni información sobre idiomas soportados, y tiene un historial de uso nulo en el momento de la consulta.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de MiniCPM4-0.5B; detalles internos no disponibles) |
| Parámetros totales | 434M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el comando de ejemplo con `-c 2048`; no se especifica contexto máximo) |
| Tipos de cuantización | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Oscar Flash v2 hereda la arquitectura de MiniCPM4-0.5B de OpenBMB, un transformer de 0,5B parámetros (434M en esta variante). El fine-tune se realizó mediante LoRA con r=16 sobre 383 filas de datos, con 6 épocas, empleando un entrenador propio escrito en PyTorch puro (sin transformers ni peft) ejecutado en Google Colab. Los datos de entrenamiento se componen de 40 filas de código, 50 de hechos, 20 de conocimiento general, 83 de identidad, 60 de multimodal y 130 de razonamiento.

Un aspecto destacable es que el ajuste se realizó directamente sobre el modelo Oscar Flash v1 (cuyo GGUF en F32 se convirtió de vuelta a safetensors para el entrenamiento). El formato de chat es ChatML con respuestas directas sin modo de razonamiento. Aunque el modelo fue entrenado para "razonar acerca de" imágenes, tablas, diagramas y capturas descritas en texto, se trata de un modelo puramente textual que no procesa imágenes de forma nativa.

## Capacidades
- Generación de texto conversacional con respuestas directas en formato ChatML (sin trazas de razonamiento intermedias).
- Razonamiento básico y resolución de preguntas factuales, derivado de las 130 filas de razonamiento y 50 de hechos del fine-tune.
- Generación y comprensión de código (40 filas de código en el dataset de ajuste).
- Capacidad multimodal "descrita": puede razonar sobre imágenes, tablas, diagramas y capturas si se le proporciona una descripción textual, pero no procesa imágenes directamente.
- Conciencia de identidad: el modelo conoce su tier dentro de la familia Oscar v2 y el autor (TreyPrograms).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructuras de inferencia estándar.
- Soporte multilingüe: no disponible (no se documenta en la model card).
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento explícito o thinking mode: no disponible (la variante Flash está definida por la ausencia de trazas de razonamiento).

## Casos de uso
- Asistente conversacional en dispositivos móviles: el modelo está diseñado explícitamente para ejecutarse en teléfonos con llama.cpp (`llama-cli -hf TreyPrograms/Oscar-Flash-v2-GGUF:Q6_K -c 2048 -t 4 --jinja`). Su tamaño de 434M y las cuantizaciones Q4_K_M y Q3_K_S permiten despliegue local con requisitos mínimos de memoria, respondiendo sin trazas de razonamiento que penalicen la latencia.
- Chatbot de respuestas rápidas y concisas: al no emitir cadenas de razonamiento intermedias, el modelo produce respuestas directas en el menor número de tokens posible, idóneo para integraciones donde la latencia importa más que la profundidad del razonamiento.
- Atención al cliente de baja complejidad: con un contexto de 2048 tokens, puede gestionar conversaciones multi-turno cortas para consultas factuales simples (los 50 ejemplos de hechos y 20 de conocimiento general del dataset de ajuste apuntan a este uso).
- Asistencia para generación de código básico: aunque el dataset de código es limitado (40 filas), el modelo puede emplearse como autocompletado o generación de fragmentos cortos en entornos donde no encaja un modelo de mayor tamaño.
- Definición de la identidad del asistente en aplicaciones personalizadas: el modelo tiene integrados 83 ejemplos de identidad y conoce su pertenencia a la familia Oscar v2, lo que facilita su uso como chatbot con personalidad propia definida por el autor.
- Respuestas sobre descripciones de pantallas o diagramas: en aplicaciones donde un módulo de OCR o un capturador de pantalla genera una descripción textual, Oscar Flash v2 puede razonar sobre esa descripción para responder preguntas sobre la interfaz, tablas o diagramas mostrados.
- Educación y prototipado experimental: las cuantizaciones Q2_0 y Q1_0 permiten explorar el modelo en entornos extremadamente limitados y estudiar el efecto de la cuantización agresiva en el comportamiento del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,4 GB en total porque contiene todas las cuantizaciones (F32, F16, BF16, etc.). Un modelo de 434M parámetros en Q6_K (cuantización recomendada) se estima en el entorno de los 350-400 MB, y en Q4_K_M en torno a 250-300 MB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no hay recomendación explícita; por el tamaño, el modelo es ejecutable en CPU, GPU de consumo básica (GTX 1650, RTX 3050, integradas modernas) e incluso en móviles. El autor lo orienta a teléfonos con `-t 4` hilos.
- Cabe en GPU de consumo: sí, con cualquier GPU con al menos 1 GB de VRAM libre en cuantizaciones Q4/Q5/Q6.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli -hf ... --jinja`); también es compatible con `endpoints_compatible` para servidores HTTP de inferencia. vLLM, TGI y Ollama no se mencionan explícitamente, aunque el formato GGUF es habitual en Ollama y llama.cpp.
- Latencia y throughput estimados: no disponibles. El autor prescribe `-c 2048 -t 4` hilos para uso en móvil, pero no publica mediciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oscar Flash v2 (GGUF) | 434M | 2048 (según ejemplo) | Apache 2.0 | Hugging Face, GGUF en llama.cpp |
| MiniCPM4-0.5B (modelo base) | ~0,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Oscar Flash v1 (predecesor) | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Oscar Thinking v2 (familia) | No disponible | No disponible | Apache 2.0 | Hugging Face (referencia en la model card) |

No se dispone de benchmarks ni de otros modelos comparables en la misma categoría fuera de la propia familia Oscar y el base MiniCPM4-0.5B. No es posible comparar rendimiento sin datos publicados.

## Limitaciones y advertencias
- Riesgo de alucinación alto inherente a un modelo de 434M parámetros sin benchmarks publicados que validen su precisión factual.
- El contexto está limitado a 2048 tokens según el ejemplo del autor; no se documenta un contexto máximo mayor.
- Idiomas soportados no documentados: no hay garantía de un rendimiento multilingüe adecuado.
- El modelo no tiene visión nativa: el etiquetado de "multimodal" se refiere a razonamiento sobre descripciones textuales de imágenes, no a procesamiento de imágenes reales.
- Fecha de creación y actualización muy recientes (mismo día), sin descargas ni likes: el modelo no tiene validación comunitaria ni uso probado en producción.
- El recuento de parámetros "434M" está tomado de la model card sin verificación independiente.
- El entrenamiento se realizó con un número muy reducido de filas (383) y 6 épocas: riesgo de sobreajuste a los datos de identidad y estilos muy concretos, y baja generalización fuera del dominio del dataset.
- La familia Oscar v2 se presenta como un conjunto de tres variantes; la elección de la variante Flash implica renunciar a trazas de razonamiento, lo que puede reducir la calidad en tareas complejas.
- Uso comercial permitido por la licencia Apache 2.0, pero el crédito al modelo base (OpenBMB/MiniCPM4-0.5B) debe mantenerse.
- La cuantización Q2_0 y Q1_0 está explícitamente indicada por el autor como de calidad deteriorada ("for science"); no son recomendables para producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Flash-v2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM4-0.5B
- Predecesor: https://huggingface.co/TreyPrograms/Oscar-Flash-v1-GGUF
