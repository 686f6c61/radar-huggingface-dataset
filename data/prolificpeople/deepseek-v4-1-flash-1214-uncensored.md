# prolificpeople/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un finetune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario prolificpeople bajo la marca OpenUncensored. Se trata de una variante "abliterated" y "uncensored": el autor ha modificado los pesos para reducir drásticamente las negativas del modelo base ante peticiones consideradas dañinas, manteniendo supuestamente el rendimiento general. El pipeline declarado es image-text-to-text, lo que indica que el modelo base tiene capacidades multimodales (visión), aunque la model card no detalla la arquitectura interna.

El modelo es relevante para desarrolladores e investigadores interesados en modelos sin filtros de seguridad, evaluación de robustez de alineamiento, o despliegues donde las negativas del modelo base resultan un obstáculo. El repositorio ocupa 510,3 GB y los pesos se distribuyen en formato safetensors con cuantización de 8 bits (fp8). La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

No hay información detallada sobre el número de parámetros, longitud de contexto ni datos de entrenamiento en la model card. La información disponible se centra en métricas de comportamiento (tasa de negativas, calidad de respuestas) y en la API alojada del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `deepseek_v41` sugiere la familia DeepSeek V4.1; no se detalla si es transformer denso o MoE) |
| Parámetros totales | no disponible (el tamaño del repo es 510,3 GB, pero no se especifica el recuento de parámetros) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en las evaluaciones, pero no confirma el contexto máximo del modelo) |
| Tipos de cuantización | 8-bit, fp8 (según tags); no se enumeran otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del finetune. Los tags indican `deepseek_v41`, `image-text-to-text` y `transformers`, lo que apunta a un modelo multimodal de la familia DeepSeek V4.1 con capacidad de procesar imagen y texto. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones técnicas.

El proceso de modificación se presenta como "abliterated": el autor indica que ha editado los pesos para eliminar las negativas ante peticiones dañinas, evaluando el resultado sobre 100 peticiones dañinas retenidas (no usadas para encontrar la edición) con dos jueces de familias distintas (Kimi y GLM). No se detallan los datos de entrenamiento del finetune, el número de tokens utilizados, ni si hubo RLHF o DPO. La model card menciona que el modelo mantiene el mismo rendimiento que el base en Humanity's Last Exam (HLE) y reporta una divergencia KL baja respecto al modelo original en prompts inocuos.

## Capacidades

- Generación de texto conversacional, con modo de razonamiento ("thinking on" y "thinking off", con etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de visión.
- Respuestas a peticiones dañinas con una tasa de negativas muy reducida (8/100 con thinking off y 4/100 con thinking on, según el autor).
- Razonamiento y conocimiento general: MMLU de 83,0 % con thinking off y decodificación greedy (300 preguntas), según la model card.
- Capacidad de seguir instrucciones en formato conversacional.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni uso agéntico multi-paso.

## Casos de uso

- Evaluación de robustez de alineamiento: investigadores pueden comparar este modelo con el base para medir el efecto de la "abliteration" sobre la tasa de negativas y la calidad de respuestas, usando las métricas de la model card como referencia.
- Investigación en seguridad de IA: el modelo sirve para estudiar cómo se comportan modelos sin filtros ante peticiones dañinas, en entornos controlados y con fines de análisis de riesgos.
- Generación de contenido sin restricciones editoriales: aplicaciones creativas o de ficción donde las negativas del modelo base interrumpen el flujo, como guiones o narrativa con temáticas sensibles.
- Análisis de imágenes con descripción libre: gracias al pipeline image-text-to-text, puede usarse para describir o analizar imágenes sin las restricciones del modelo base, en tareas de moderación o auditoría de contenido.
- Despliegue vía API sin GPU: el autor ofrece una API alojada (OpenUncensored) a 250+ tokens por segundo, útil para prototipado rápido sin infraestructura propia.
- Benchmarking comparativo de modelos "uncensored": como referencia en estudios que comparan variantes abliterated frente a modelos alineados, usando las métricas de MMLU, SQuAD 2.0 y KL reportadas.
- Experimentos de razonamiento con modo thinking: el modelo soporta thinking on/off, útil para comparar calidad de respuestas con y sin razonamiento explícito en tareas de evaluación.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (100 peticiones dañinas retenidas, temperatura 1.0, top-p 0.95, top-k 20; jueces Kimi y GLM):

| Métrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Negativas, thinking off ↓ | 98 / 100 | 8 / 100 |
| Negativas, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |

Divergencia KL respecto al modelo base en 64 prompts inocuos retenidos (teacher-forced sobre la respuesta greedy del base):

| KL, media por token | Base vs base (ruido) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

El autor indica que en HLE el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repo ocupa 510,3 GB y los pesos están en 8 bits (fp8), por lo que la inferencia en fp8 requiere del orden de cientos de GB de VRAM; no se puede confirmar sin el recuento de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, un despliegue completo en fp8 probablemente requiera múltiples GPU de clase数据中心 (A100/H100 de 80 GB) o superior; no se confirma.
- Cabe en GPU de consumo: no disponible; el tamaño del repo sugiere que no cabe en una GPU de consumo sin cuantización adicional no documentada.
- Opciones de despliegue: transformers (librería declarada); el autor ofrece una API alojada (OpenUncensored) para uso sin GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 250+ tokens por segundo en su API alojada; no se dan cifras de latencia ni throughput para despliegue local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 % (thinking off); 98-99/100 negativas en peticiones dañinas | no disponible en esta ficha | Hugging Face (referenciado como base) |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 %; 4-8/100 negativas; HLE igual al base | MIT | Hugging Face y API OpenUncensored |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de otros autores.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir negativas ante peticiones dañinas; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo.
- La "abliteration" puede degradar la calidad en tareas sensibles: el autor reporta un aumento de respuestas a preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100 del base) y una divergencia KL mayor en los primeros tokens.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de MMLU y SQuAD 2.0.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto máxima.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios regulados.
- El modelo se distribuye como finetune no oficial del base; no hay validación independiente de las métricas reportadas por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de visión ni sus limitaciones.

## Enlaces

- Hugging Face: https://huggingface.co/prolificpeople/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
