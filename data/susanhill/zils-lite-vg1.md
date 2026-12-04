# SusanHill/zils-lite-vg1

## Resumen

zils-lite-vg1 es un ajuste fino mediante LoRA del modelo Valen-Team/Valen-Decision-1.5-0.8B, que a su vez deriva de Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario SusanHill y está orientado a tareas de decisión: clasificación, razonamiento breve, análisis de sentimiento y matices del lenguaje, y tool calling. Con 852.985.920 parámetros, es un modelo compacto pensado para ejecutarse en hardware modesto y para integrarse en pipelines donde la latencia y el coste importan más que la profundidad de razonamiento.

El modelo se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su modificación. Su propuesta de valor es cubrir un conjunto amplio de tareas de decisión de dominio público (razonamiento sobre SIQA, PIQA, CSQA, GSM8K, BIG-bench; análisis de emoción, ironía, sarcasmo y sentimiento; inferencia textual con MNLI, ANLI, RTE y STS-B; y clasificación/retrieval con 20 Newsgroups, Banking77, QNLI y CLINC) en un único checkpoint de menos de mil millones de parámetros.

La relevancia actual reside en la tendencia hacia modelos pequeños especializados que sustituyen a modelos grandes en tareas acotadas de clasificación y enrutamiento dentro de sistemas agénticos. Al estar construido sobre Qwen3.5, hereda la tokenización y el formato de chat de esa familia, lo que simplifica su integración con herramientas ya existentes para Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se asume compatibilidad con GGUF/AWQ vía herramientas estándar, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con 852.985.920 parámetros. Sobre ese modelo base (Valen-Team/Valen-Decision-1.5-0.8B, ya un fine-tune de Qwen3.5-0.8B) se aplicó un ajuste fino con LoRA, técnica de bajo rango que congela los pesos originales y entrena matrices de adaptación, reduciendo el coste de entrenamiento y el riesgo de olvido catastrófico.

El entrenamiento se realizó sobre ítems de decisión del split de entrenamiento público, abarcando cinco bloques: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes del lenguaje (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y retrieval (20 Newsgroups, Banking77, QNLI, CLINC). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de LoRA (rango, alpha, capas objetivo) ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto y razonamiento breve sobre preguntas de sentido común y matemáticas sencillas (GSM8K, SIQA, PIQA, CSQA, BIG-bench).
- Tool calling / function calling, entrenado con datos de Glaive.
- Clasificación de sentimiento, emoción, ironía y sarcasmo.
- Inferencia textual y similitud semántica (MNLI, ANLI, RTE, STS-B).
- Clasificación de intenciones y retrieval (Banking77, CLINC, QNLI, 20 Newsgroups).
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Modo thinking, visión o audio: no disponible (no se mencionan en la model card).

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo puede clasificar la consulta del usuario en categorías predefinidas (estilo Banking77/CLINC) para dirigirla al subagente o herramienta adecuada, aprovechando su entrenamiento específico en clasificación de intenciones.
- Tool calling en pipelines de agentes: al estar ajustado con Glaive, puede emitir llamadas a funciones en formato estructurado, integrándose como primer salto de decisión antes de invocar modelos mayores.
- Moderación y análisis de sentimiento en producción: clasificación de reseñas, tickets o mensajes con detección de emoción, ironía y sarcasmo, tarea para la que fue entrenado explícitamente.
- Detección de contradicciones y similitud semántica: uso en sistemas de deduplicación, control de calidad de respuestas o verificación de coherencia entre documentos (MNLI, ANLI, STS-B).
- Clasificación temática de documentos: categorización de noticias o correos (20 Newsgroups) para indexación y enrutamiento en sistemas de gestión documental.
- Razonamiento ligero en el borde: al tener menos de mil millones de parámetros, puede desplegarse en entornos con recursos limitados para responder preguntas de sentido común o matemáticas simples sin depender de la nube.
- Filtro previo en sistemas RAG: decidir si una consulta requiere recuperación (QNLI) antes de lanzar el pipeline completo, ahorrando coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16 (tamaño del repo); en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB, aunque estas cifras son estimaciones a partir del número de parámetros y no están confirmadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660) es suficiente en fp16; para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables al tratarse de un transformer estándar, aunque el tag `custom_code` en el repo puede requerir cargar código remoto con `trust_remote_code=True` en Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-vg1 | 853 M | no disponible | Apache-2.0 | Fine-tune LoRA de Valen-Decision-1.5-0.8B, orientado a decisión |
| Valen-Team/Valen-Decision-1.5-0.8B | ~0,8 B | no disponible | Apache-2.0 | Modelo base directo del que deriva |
| Qwen3.5-0.8B | ~0,8 B | no disponible | Apache-2.0 | Modelo original de la familia, uso general |
| Qwen2.5-0.5B / 1.5B | 0,5 / 1,5 B | 32 K (típico en la familia) | Apache-2.0 | Alternativas de tamaño comparable para clasificación y generación breve |

La comparación con modelos de la misma categoría (menos de mil millones de parámetros) muestra que zils-lite-vg1 se diferencia por su especialización en tareas de decisión y tool calling, mientras que los Qwen base priorizan cobertura general. No se dispone de datos de rendimiento comparativo para cuantificar la ventaja.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets públicos (Glaive, BIG-bench, MNLI, etc.) puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente, especialmente en generación libre; el modelo está optimizado para tareas de decisión acotadas, no para respuestas factuales abiertas.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que dificulta planificar su uso multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (algunos como BIG-bench o Glaive tienen condiciones propias).
- Caveat de producción: el tag `custom_code` implica que la carga requiere `trust_remote_code=True`, lo que supone ejecutar código del autor; auditar antes de desplegar. El modelo tiene solo 21 descargas y 0 likes, por lo que carece de validación comunitaria.
- Al ser un fine-tune LoRA sobre un modelo base poco conocido (Valen-Decision-1.5-0.8B), la calidad final depende de la del base y de la del ajuste, sin benchmarks que la respalden.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-vg1
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.5-0.8B
