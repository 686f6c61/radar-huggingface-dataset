# theycallmenerdyy/Eidos-364M

## Resumen

Eidos-364M es una variante comprimida y en precisión completa BF16 del modelo chino Nanbeige4.3-3B, publicada por el usuario independiente theycallmenerdyy en Hugging Face. El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y los ajustes de generación del modelo base, pero reduce el número de parámetros de 4.169,80 M a 3.389,01 M (un factor de compresión de 1,2304x), lo que rebaja el checkpoint de 8,340 GB a 6,778 GB en pesos BF16. El identificador del repositorio, Eidos-364M, no coincide con el nombre interno que aparece en la model card, Eidos-Mini-Dense, ni con el número de parámetros real; conviene tenerlo en cuenta al referenciarlo.

La propuesta es relevante porque demuestra que es posible recortar un modelo de 3B de forma agresiva sin degradar el rendimiento medido en tareas de razonamiento y generación de código: en la evaluación propia del autor, el modelo pasa de 30/32 a 28/32 respuestas correctas, mejora la perplejidad en varios conjuntos y mantiene cero bucles de repetición. Se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y el checkpoint se publica como un único fichero PyTorch personalizado (`eidos_mini_bf16.pt`) que requiere el código de modelado del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (la del modelo base Nanbeige4.3-3B); detalles concretos de capas y atención no disponibles |
| Parámetros totales | 3.389,01 M (3.389.006.080) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No indicada explícitamente; la generación admite hasta 131.072 tokens nuevos en razonamiento y chat, y 65.536 en tareas agénticas |
| Tipos de cuantización | Solo BF16 (sin cuantización); en el repositorio no se publican versiones GGUF, AWQ ni GPTQ |
| Idiomas soportados | No disponibles (no hay lista explícita de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch BF16 personalizado (`eidos_mini_bf16.pt`), no compatible directamente con `AutoModel` de Transformers |

## Arquitectura y entrenamiento

Eidos-Mini-Dense mantiene la arquitectura del modelo base Nanbeige4.3-3B (revisión `2840e39d4ab7`) y todos sus componentes asociados: tokenizador, plantilla de chat y ajustes de generación. El checkpoint resultante es un fichero BF16 único que no emplea cuantización, con 3.389.006.080 parámetros frente a los 4.169.800.704 del modelo nativo. No se detallan en la información disponible el número de capas, la dimensión de atención ni el mecanismo de atención del backbone.

No se describe en la model card el proceso de compresión (si fue poda estructurada, destilación u otra técnica), ni los datos de entrenamiento o ajuste fino, ni la existencia de fases de RLHF o DPO. La model card menciona varios ficheros de *scorecards* adicionales (`dynamic_zerosgd_scorecard.json`, `golden_slide_scorecard.json`, `hadamard_mixed_zerosgd_scorecard.json`, `phase0_zerosgd_scorecard.json`) que sugieren experimentos previos con variantes relacionadas con ZeroSGD y Hadamard, pero su contenido no se incluye en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con el modelo base.
- Modo de razonamiento explícito mediante la opción `enable_thinking`, activada por defecto; puede desactivarse para una respuesta rápida sin pensamiento.
- Soporte de múltiples turnos con preservación del razonamiento mediante `preserve_thinking`, orientado a uso de herramientas y tareas agénticas.
- Razonamiento matemático y resolución de problemas (evaluado en 10 prompts de matemáticas).
- Generación de código Python (evaluado en 10 prompts de código).
- Conocimiento factual en preguntas y respuestas (evaluado en 12 prompts factuales).
- Flujos agénticos y de uso de herramientas (tool calling) con hasta 65.536 tokens nuevos por respuesta.
- Soporte multilingüe: no disponible (no se documentan los idiomas).
- No se documenta soporte de visión, audio ni otras modalidades distintas del texto.

## Casos de uso

- Asistentes conversacionales de varios turnos: el modelo puede mantener diálogos con historial largo gracias a la ventana de generación de hasta 131.072 tokens nuevos en modo razonamiento y a la preservación del bloque de razonamiento entre turnos.
- Generación de código Python en pipelines de desarrollo: la evaluación del autor muestra 10/10 respuestas correctas en Python, lo que lo hace adecuado como asistente de autocompletado o revisión en integración continua.
- Resolución de problemas matemáticos paso a paso: el modo de razonamiento con temperatura 0,6 y top_p 0,95 permite cadenas de pensamiento antes de la respuesta final.
- Agentes con herramientas (function calling): los ajustes recomendados para tareas agénticas (temperatura 1,0, top_p 0,95, hasta 65.536 tokens) y `preserve_thinking=True` facilitan flujos de múltiples pasos con invocaciones a herramientas.
- Respuesta a preguntas factuales sobre dominios generales: con decodificación greedy obtiene 11 de 12 respuestas correctas sin bucles, adecuado para asistentes de consulta directa.
- Experimentación en investigación: al ser una versión comprimida de 3,39B en BF16 con Apache 2.0, sirve para comparar técnicas de compresión frente al modelo base de 4,17B en entornos de laboratorio.
- Despliegue en GPU consumer para prototipos: con un peso de 6,78 GB y unos 7 GB de memoria estimada para pesos más caché KV, cabe en tarjetas de gama alta de consumo.

## Benchmarks y rendimiento

Los datos provienen de la evaluación propia del autor publicada en la model card. Las pruebas de QA usan decodificación greedy con límites máximos de tokens nuevos: 128 para Factual (12 prompts), 224 para Python (10 prompts) y 320 para Math (10 prompts). Una respuesta solo cuenta como acierto si es correcta y no contiene un bucle de repetición.

| Modelo | Parámetros | Tamaño BF16 | Cosmo PPL | Code+Math PPL | Chat-Val PPL | Factual /12 | Python /10 | Math /10 | Total /32 | Bucles /32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B nativo | 4,170 B | 8,34 GB | 19,17 | 8,13 | 16,71 | 12/12 | 10/10 | 8/10 | 30/32 | 0/32 |
| Eidos-Mini-Dense (este modelo) | 3,389 B | 6,78 GB | 18,92 | 6,88 | 12,38 | 11/12 | 10/10 | 7/10 | 28/32 | 0/32 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. Tampoco se dispone de comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7 GB para los pesos BF16 (6,78 GB de tensores) más la caché KV; el tamaño de la caché depende de la longitud de contexto configurada.
- GPU recomendadas: no se especifican; por tamaño cabría en GPU consumer de gama alta (RTX 3090/4090 de 24 GB) y en cualquier GPU de datacenter (A100, H100) con holgura.
- Compatibilidad con GPU consumer: sí, una GPU con 24 GB o más puede ejecutar el modelo en BF16 con contexto amplio, siempre que la caché KV no exceda la VRAM restante.
- Opciones de despliegue: no hay integración estándar con vLLM, llama.cpp, Ollama ni TGI documentada; el modelo se carga mediante el código de referencia `modeling_eidos_mini.py` junto con el código del modelo base Nanbeige4.3-3B (revisión `2840e39d4ab7`).
- Latencia y throughput estimados: no disponibles.
- El checkpoint no es un `AutoModel` de Transformers; no se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) para despliegue con llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño BF16 | Contexto | Rendimiento (evaluación del autor) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Nanbeige4.3-3B (base) | 4.169,80 M | 8,34 GB | No indicada explícitamente; generación hasta 131.072 tokens nuevos | 30/32 aciertos, 0/32 bucles | No indicada en la información disponible | Hugging Face |
| Eidos-Mini-Dense (este modelo) | 3.389,01 M | 6,78 GB | Hasta 131.072 tokens nuevos en razonamiento; 65.536 en agentes | 28/32 aciertos, 0/32 bucles | Apache 2.0 | Hugging Face |
| Otros modelos de 3B, como Llama 3.2 3B o Qwen2.5 3B | No evaluados en esta información | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible | No disponible |

No se dispone de comparaciones con modelos de terceros en la información proporcionada; los únicos datos comparativos disponibles son frente al modelo base Nanbeige4.3-3B.

## Limitaciones y advertencias

- Riesgo de alucinación: como cualquier modelo generativo de ~3B, puede inventar hechos; en la evaluación propia acierta 11 de 12 preguntas factuales, pero no se han medido tasas de alucinación en otros dominios.
- Sesgos conocidos: no se documentan sesgos en la información disponible; al ser un modelo derivado de un base entrenado con datos no especificados, los sesgos pueden heredarse del modelo original.
- Limitaciones de idioma: no hay lista de idiomas soportados; la templatización y las instrucciones en la model card están en inglés.
- Incompatibilidad de carga: el checkpoint no es un `AutoModel` estándar; requiere el código de modelado de `modeling_eidos_mini.py` y el código del modelo base Nanbeige4.3-3B. Cargar el repositorio con `AutoModelForCausalLM.from_pretrained` no funcionará.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas; el despliegue en herramientas como llama.cpp u Ollama no está documentado.
- Licencia Apache 2.0: permite uso comercial con obligaciones estándar de atribución y aviso de licencia; no se describen restricciones adicionales.
- El nombre del repositorio (Eidos-364M) no coincide con el nombre de la model card (Eidos-Mini-Dense) ni con el número de parámetros reales (3,389B), lo que puede generar confusión en referencias.
- El checkpoint se publica como un fichero `.pt` personalizado, no como safetensors; esto complica la interoperabilidad con ecosistemas de inferencia estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-364M
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de la variante con nombre Eidos-Mini-Dense mencionado en la model card: https://huggingface.co/theycallmenerdyy/Eidos-Mini-Dense
- Revisión del modelo base referenciada: `2840e39d4ab7`
