# omarhatem33/TravelModel-Gemma4-E4B-GGUF

## Resumen

TravelModel es un ajuste fino mediante QLoRA de google/gemma-4-E4B-it, desarrollado por el usuario omarhatem33 para el proyecto cheaptrip.guru. El modelo está especializado en asistir a padres con preguntas sobre atracciones infantiles a partir de fichas de lugares recuperadas mediante RAG, y en responder consultas prácticas de salud de viaje (dosis, qué hacer en el momento, cuándo acudir al médico) sin rechazos automáticos de tipo "soy una IA y no puedo dar consejos médicos".

El modelo se distribuye en formato GGUF para su uso con llama.cpp, con un archivo completo cuantizado Q4_K_M (5,3 GB), un adaptador LoRA PEFT de rango 32 (140 MB) y un LoRA en formato GGUF f16 (209 MB) para la versión v3, que añade respuestas multilingües (ruso, árabe, alemán, español, francés) y seguimiento de preguntas sobre medicación para adultos. Está pensado para despliegue on-device y escenarios de bajo consumo de recursos.

La relevancia del modelo radica en su enfoque vertical: demuestra que un ajuste fino pequeño sobre un modelo base de 4B puede reducir drásticamente las alucinaciones (0% de hechos inventados frente al 7% del base) en un dominio acotado con recuperación de contexto, y eliminar rechazos innecesarios en consultas de salud práctica manteniendo respuestas útiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E4B-it; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); LoRA f16 (GGUF) |
| Idiomas soportados | Inglés (datos de entrenamiento); v3 responde en ruso, árabe, alemán, español y francés |
| Licencia | Gemma |
| Formato de pesos | GGUF, safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante QLoRA. La versión v2 se entrenó sobre los mismos datos que el modelo Qwen3.5-0.8B del mismo autor, a los que se añadieron 30 ejemplos de aclaración ("no he entendido, ¿puedes precisar?") y 101 respuestas prácticas de salud de viaje (dosis, actuación inmediata, criterios para acudir al médico) sin rechazos. La versión v3 introduce un adaptador LoRA de rango 32 orientado a respuestas multilingües y seguimiento de preguntas sobre medicación para adultos.

La inferencia se realiza con llama.cpp (probado con la build b10448) usando una plantilla de chat con `enable_thinking=False` y temperatura 0. El mensaje de usuario sigue el formato `Context:\n<fichas de lugares>\n\nQuestion: <pregunta>`, lo que integra la recuperación RAG directamente en el prompt. Los datos de lugares de la fase 1 cubren cinco ciudades (Colombo, Kaunas, Pafos, Sarajevo y Pristina) y están en inglés; v3 responde en el idioma de la pregunta.

## Capacidades

- Generación de texto en inglés y, en v3, en ruso, árabe, alemán, español y francés.
- Respuesta a preguntas sobre atracciones infantiles a partir de fichas de lugares recuperadas (RAG).
- Reconocimiento explícito de cuándo la información solicitada no está en los datos proporcionados.
- Respuestas prácticas de salud de viaje: dosis, actuación inmediata y criterios de derivación médica.
- Seguimiento de preguntas de continuación ("¿y qué me sugieres?") sin rechazos.
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`).
- Capacidad de adaptador LoRA sobre el modelo base para llama.cpp (`--lora`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistente de atracciones infantiles para padres: el modelo recibe fichas de lugares (horarios, precios, edades recomendadas) como contexto y responde preguntas concretas en el idioma del usuario, indicando explícitamente cuándo un dato no está disponible.
- Consultas de salud de viaje en familia: responde sobre dosis de medicamentos comunes, qué hacer ante un síntoma leve y cuándo acudir a un médico, sin rechazos genéricos, lo que resulta útil en un asistente de viaje en producción.
- Despliegue on-device en dispositivos con recursos limitados: al estar cuantizado en Q4_K_M (5,3 GB) y ejecutarse con llama.cpp, puede integrarse en portátiles o equipos sin GPU dedicada para uso offline.
- Integración RAG en pipelines de búsqueda de atracciones: el formato de prompt con `Context:` y `Question:` permite conectar el modelo a un recuperador de fichas de lugares sin reentrenar.
- Atención al cliente multilingüe en el sector turístico: la versión v3 responde en el idioma de la consulta (ruso, árabe, alemán, español, francés), adecuada para usuarios internacionales.
- Evaluación de calidad de ajustes finos: el autor publica métricas de precisión y alucinación sobre 192 preguntas, lo que permite usar el modelo como referencia para comparar técnicas de QLoRA en dominios verticales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 192 preguntas informales en inglés acerca de lugares no vistos, con recuperación:

| Modelo | Correctas | Hechos inventados |
|---|---|---|
| Qwen3.5-0.8B ajustado | 90% | 2% |
| Gemma 4 E4B base | 84% | 7% |
| Este modelo | 94% | 0% |

Comparativa v2 frente a v3:

| Métrica | v2 | v3 |
|---|---|---|
| 192 preguntas de viaje: correctas / inventadas | 94% / 1% | 94% / 1% |
| 30 preguntas médicas en 6 idiomas: rechazos en primera respuesta | 1 | 1 |
| Mismas preguntas, seguimiento "¿y qué me sugieres?": rechazos | 11 | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con la cuantización Q4_K_M (archivo de 5,3 GB) más overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo con al menos 8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (probado con b10448) con `--lora` para el adaptador v3; el adaptador PEFT (safetensors) permite servir con frameworks compatibles con LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E4B QLoRA) | No disponible | No disponible | 94% correctas, 0% inventadas | Gemma | GGUF + LoRA en HF |
| Qwen3.5-0.8B ajustado | 0,8B | No disponible | 90% correctas, 2% inventadas | No disponible | No disponible |
| Gemma 4 E4B base | No disponible | No disponible | 84% correctas, 7% inventadas | Gemma | HF (google/gemma-4-E4B-it) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: reducido en el dominio evaluado (0-1% en el test del autor), pero no eliminado fuera de ese dominio.
- Limitaciones de contexto o idioma: los datos de lugares de la fase 1 están en inglés y cubren solo cinco ciudades; el modelo base está orientado a inglés y v3 añade cinco idiomas, sin garantía de calidad fuera de ellos.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas que deben revisarse antes de uso comercial.
- Caveats para producción: el modelo ofrece respuestas de salud práctica sin rechazos, lo que exige supervisión y avisos legales claros; el autor no publica benchmarks estándar ni datos de latencia; el recuento de parámetros del repo no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omarhatem33/TravelModel-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto: cheaptrip.guru (no se proporciona URL directa en la información disponible)
