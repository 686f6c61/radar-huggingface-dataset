# SusanHill/zils-lite-kpg1

## Resumen

zils-lite-kpg1 es un ajuste fino mediante LoRA del modelo MachinePulseAI/karpo-decision-0.8B, que a su vez es un fine-tune de Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario SusanHill y está publicado bajo licencia Apache-2.0. Se trata de un modelo orientado a tareas de decisión: clasificación, razonamiento de opción múltiple, análisis de sentimiento y emoción, inferencia de lenguaje natural, recuperación de información y tool calling. Con 852.985.920 parámetros (aproximadamente 0,85 mil millones), es un modelo compacto pensado para despliegue ligero.

El modelo se presenta como un "soup body" de la serie d3-lite de Zils, construido sobre datos públicos de train-split de conjuntos de decisión. La información disponible no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni la configuración del ajuste LoRA (rango, alpha, épocas). Tampoco se especifican la longitud de contexto efectiva, los idiomas soportados ni los formatos de cuantización publicados.

Su relevancia radica en el tamaño reducido y la licencia permisiva, que permiten ejecutarlo en hardware de consumo y adaptarlo a pipelines de clasificación y decisión con requisitos de latencia bajos. No obstante, la información pública es escasa y no se han publicado benchmarks ni una model card detallada, por lo que su evaluación en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B, tag qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only heredado de Qwen3.5-0.8B, según los tags del repositorio (qwen3_5). Sobre esa base, MachinePulseAI/karpo-decision-0.8B aplica un primer ajuste orientado a decisión, y zils-lite-kpg1 añade un segundo ajuste fino mediante LoRA. El repositorio requiere código personalizado (custom_code), lo que implica que la carga del modelo depende de módulos definidos por el autor y no de una configuración estándar de transformers.

Los datos de entrenamiento declarados en la model card son elementos públicos de train-split de tareas de decisión: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se especifican el número de tokens, la mezcla exacta por tarea, la configuración de LoRA ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión: ajustado sobre tareas de inferencia de lenguaje natural (MNLI, ANLI, RTE, STS-B) y clasificación de intenciones (Banking77, CLINC).
- Razonamiento de opción múltiple: entrenado con SIQA, PIQA, CSQA, GSM8K y BIG-bench, orientado a seleccionar respuestas correctas en formato de decisión.
- Tool calling / function calling: incluye datos de Glaive, lo que sugiere capacidad para emitir llamadas a herramientas, aunque no se documenta el formato exacto.
- Análisis de sentimiento, emoción, ironía y sarcasmo: cubierto por los conjuntos de la categoría "arts".
- Recuperación y clasificación de documentos: entrenado con 20 Newsgroups y QNLI.
- Generación de texto: capacidad heredada del modelo base Qwen3.5-0.8B, no evaluada de forma específica en esta ficha.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el ajuste sobre Banking77 y CLINC permite etiquetar consultas de usuario en categorías predefinidas con un modelo de menos de mil millones de parámetros, adecuado para enrutado de bajo coste.
- Enrutado de tool calling en agentes: los datos de Glaive permiten usar el modelo como primer nivel que decide qué herramienta invocar antes de delegar en un modelo mayor, reduciendo latencia y coste.
- Análisis de sentimiento y detección de sarcasmo en redes sociales: el entrenamiento en tareas de emoción, ironía y sarcasmo lo hace apropiado para moderación y monitorización de opinión, siempre con validación sobre el dominio objetivo.
- Respuesta a preguntas de opción múltiple en evaluación educativa: el ajuste sobre SIQA, PIQA, CSQA y BIG-bench permite construir sistemas de corrección automática de cuestionarios.
- Clasificación de documentos y tickets de soporte: el entrenamiento con 20 Newsgroups y QNLI facilita el triaje de documentos entrantes en categorías temáticas.
- Filtrado de candidatos en pipelines RAG: puede puntuar la relevancia de pares pregunta-pasaje (estilo QNLI/STS-B) antes de enviar el contexto a un modelo generador mayor.
- Prototipado en hardware de consumo: al tener 0,85 mil millones de parámetros, cabe en GPU de gama media y permite iterar rápidamente en tareas de decisión sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB. No obstante, el repositorio no publica variantes GGUF ni cuantizadas, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente para fp16; para mayor throughput, A10G, L4 o RTX 4090.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas.
- Opciones de despliegue: al requerir custom_code, la carga estándar en vLLM, llama.cpp u Ollama no está garantizada sin adaptación. La vía más directa es transformers con trust_remote_code, o bien convertir los pesos a un formato estándar antes de usar vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-kpg1 | 0,85 B | No disponible | Apache-2.0 | Fine-tune LoRA sobre karpo-decision-0.8B; requiere custom_code |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible en esta ficha | Apache-2.0 | Modelo base de la cadena; capacidades generales |
| MachinePulseAI/karpo-decision-0.8B | 0,8 B | No disponible | Apache-2.0 | Primer fine-tune orientado a decisión |
| Modelos de decisión de 1 B o menos | Variable | Variable | Variable | No se dispone de comparativas publicadas con benchmarks para este modelo |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar su calidad frente al modelo base ni frente a alternativas.
- Sesgos desconocidos: no se documenta la composición demográfica ni lingüística de los datos de entrenamiento, por lo que no es posible evaluar sesgos de género, raza o idioma.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de decisión puede producir etiquetas plausibles pero incorrectas, especialmente fuera de las distribuciones de entrenamiento.
- Idiomas no declarados: la model card no especifica idiomas soportados; el rendimiento fuera del inglés es incierto.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que limita el diseño de pipelines con entradas largas.
- Dependencia de custom_code: la carga requiere trust_remote_code, lo que introduce riesgo de seguridad y complica el despliegue en servidores de inferencia estándar.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene verificar las licencias de los datasets de entrenamiento (Glaive, BIG-bench, etc.) y del modelo base antes de distribuirlo en producción.
- Madurez: el repositorio tiene 25 descargas y ningún "like", con fecha de creación reciente; no hay evidencia de validación por la comunidad.
- Uso previsto acotado: está ajustado para tareas de decisión; no debe asumirse un rendimiento generativo general comparable al de Qwen3.5-0.8B sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-kpg1
- Modelo base intermedio: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
