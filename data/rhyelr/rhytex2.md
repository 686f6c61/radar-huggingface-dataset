# Rhyelr/rhytex2

## Resumen

Rhytex2 es una familia de modelos de lenguaje conversacionales de escala microscópica (entre 4,8 y 50,1 millones de parámetros) desarrollada por el autor de Hugging Face Rhyelr. Se distribuye exclusivamente en formato GGUF para su uso con Ollama y está pensada como una experimentación abierta sobre entrenamiento de LLMs de tamaños extremadamente reducidos, no como un modelo de producción.

El problema que aborda no es la competitividad frente a modelos de miles de millones de parámetros, sino explorar hasta dónde puede llevarse un modelo conversacional mínimo mediante un pipeline propio ("Rhy-train") que combina preentrenamiento sobre datasets públicos, ajuste fino, aprendizaje por refuerzo y edición directa de pesos ("weight-space programming"). La ventana de contexto es de 512 tokens en los modelos de 5M y 10M, y de 1.024 tokens desde el modelo de 15M en adelante.

Su relevancia ahora es principalmente educativa y de investigación: permite estudiar dinámicas de escalado, olvido catastrófico, crecimiento de capas entre rondas de entrenamiento y efectos del RL en modelos que caben en unos pocos cientos de megabytes. La licencia Apache 2.0 facilita su reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia con variantes de 5M a 50M; el modelo de 25M escala a 32 capas y el de 50M a 65 capas) |
| Parametros totales | 4,8M (5M) / 10M (10M) / 15,4M (15M) / 20,7M (20M) / 25,2M (25M) / 50,1M (50M). El metadato de pesos del Hub reporta 10.098.944 parametros para la variante por defecto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (5M y 10M); 1.024 tokens (15M, 20M, 25M y 50M) |
| Tipos de cuantizacion | GGUF; las variantes de 15M, 20M, 25M y 50M se publican en F16 |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

La familia Rhytex2 está formada por modelos transformer de escala microscópica entrenados de forma iterativa: cada variante "crece" a partir de la anterior incrementando el número de capas (el modelo de 25M pasa a 32 capas y el de 50M a 65 capas) y continúa el entrenamiento. El pipeline combina preentrenamiento sobre datasets públicos, ajuste fino supervisado, aprendizaje por refuerzo, mezclas de pesos con rondas anteriores y edición directa de pesos. Los volúmenes de entrenamiento son igualmente reducidos: aproximadamente 4M tokens para el modelo de 5M, 6M para el de 10M, 37M para el de 15M, 400M para el de 20M, 500M para el de 25M y en torno a 1.000M (1B) tokens para el de 50M.

Los datos de entrenamiento incluyen FineWeb y FineWeb-Edu (ODC-By), SmolTalk y everyday-conversations (Apache 2.0), SODA y Synthetic-Persona-Chat (CC BY 4.0), OpenAssistant OASST2 (Apache 2.0), Simple English Wikipedia (CC BY-SA 3.0 y GFDL), databricks-dolly-15k (CC BY-SA 3.0), Tested-143k-Python-Alpaca (Apache 2.0), ejemplos de chat escritos específicamente para el proyecto, algunas conversaciones generadas con Qwen3.5-4B y respuestas de chat escritas y evaluadas por Claude. El formato de chat es `<|user|>pregunta<|end|><|bot|>`, con `<|end|>` como token de fin de turno.

## Capacidades

- Generación de texto y conversación básica en inglés: saludos, agradecimientos y despedidas con resultados variables según la variante (de 5/12 en el modelo de 5M a 12/12 en los modelos de 25M y 50M).
- Mantenimiento del hilo conversacional en mensajes 3 a 6: de 5/44 en el modelo de 5M hasta 42/44 en el de 50M.
- Recuerdo de mensajes anteriores de la conversación: hasta 5/6 en el modelo de 50M, frente a 0/6 en las variantes de 5M, 10M y 15M.
- Seguimiento de instrucciones muy limitado: 3/6 en el modelo de 50M y 0/6 en las variantes de hasta 15M.
- Conocimiento factual elemental: 5/10 en el modelo de 50M.
- Aritmética muy básica: 59/100 sumas simples en los modelos de 20M y 25M en un conjunto fuera de entrenamiento; 0/10 en la prueba interna para todas las variantes.
- Código: 3/6 tareas Python muy pequeñas en el modelo de 20M y 2/6 en el de 25M.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no soportado; solo inglés.

## Casos de uso

- Investigación sobre dinámicas de escalado en LLMs: permite reproducir y comparar rondas de entrenamiento con presupuestos de token de entre 4M y 1B para estudiar cómo evolucionan la pérdida de texto, la coherencia conversacional y el olvido al crecer de 4,8M a 50,1M parámetros.
- Experimentos con edición de pesos ("weight-space programming"): el modelo de 5M fue editado directamente en los pesos, lo que lo convierte en un banco de pruebas adecuado para validar técnicas de edición y su efecto sobre la fluidez.
- Estudio de aprendizaje por refuerzo en modelos diminutos: las variantes de 15M a 50M incorporan fases de RL, útiles para analizar la relación entre RL, longitud de contexto (512 frente a 1.024 tokens) y adherencia conversacional.
- Docencia y demostraciones sobre inferencia local: con menos de 1 GB de repositorio y ejecución en CPU mediante Ollama, sirve para ilustrar el ciclo completo de formato GGUF, plantilla de chat y parámetros de muestreo sin infraestructura GPU.
- Evaluación de técnicas de penalización por repetición: el autor indica que sin repeat penalty de 1,3 estos modelos pueden entrar en bucles, por lo que resultan un caso práctico para medir el impacto del muestreo en modelos de muy baja capacidad.
- Análisis de sesgos y fallos de modelos generativos a escala mínima: los resultados de las pruebas internas (por ejemplo, 0/10 en aritmética y respuestas fuera de tema frecuentes) sirven para documentar modos de fallo antes de escalarlos.

## Benchmarks y rendimiento

Pruebas publicadas por el autor (conjuntos internos, preguntas cortas; las preguntas tienen formulaciones cercanas a los ejemplos de entrenamiento):

| Prueba | 5M | 10M | 15M | 20M | 25M | 50M |
|---|---|---|---|---|---|---|
| Conversacion (saludos, gracias, despedidas) | 5 de 12 | 6 de 12 | 10 de 12 | 10 de 12 | 12 de 12 | 12 de 12 |
| Coherencia en mensajes 3 a 6 | 5 de 44 | 24 de 44 | 37 de 44 | 36 de 44 | 40 de 44 | 42 de 44 |
| Eleccion de la palabra correcta | 8 de 15 | 8 de 15 | 14 de 15 | 13 de 15 | 13 de 15 | 13 de 15 |
| Perdida de texto (menor es mejor) | 5,47 | 5,02 | 4,32 | 3,55 | 3,58 | 3,47 |
| Respuestas atascadas repitiendo (menor es mejor) | 0 de 16 | 0 de 16 | 0 de 16 | 1 de 16 | 3 de 16 | 0 de 16 |
| Instrucciones | 0 de 6 | 0 de 6 | 0 de 6 | 1 de 6 | 1 de 6 | 3 de 6 |
| Recuerdo de un mensaje anterior | 0 de 6 | 0 de 6 | 0 de 6 | 3 de 6 | 3 de 6 | 5 de 6 |
| Aritmetica | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 |
| Datos factuales | 1 de 10 | 0 de 10 | 0 de 10 | 4 de 10 | 4 de 10 | 5 de 10 |

Pruebas adicionales fuera de entrenamiento: en 100 sumas simples, los modelos de 20M y 25M aciertan 59 cada uno (el de 15M acierta 28 y un modelo previo de 13M acierta 38); en 6 tareas Python muy pequeñas, el de 20M acierta 3 y el de 25M acierta 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB en configuración F16 para la variante de 50M; el repositorio completo ocupa 0,6 GB. Cualquier GPU con más de 0,5 GB de memoria es suficiente para una instancia individual.
- GPU recomendadas: no se requiere GPU; la ejecución es viable en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3050 o superior) excede ampliamente los requisitos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y también en Raspberry Pi o entornos sin aceleración.
- Opciones de despliegue: Ollama (`ollama run rhyel/rhytex2:50M`, y también 5M, 10M, 15M, 20M, 25M). Otras herramientas compatibles con GGUF (llama.cpp) no están documentadas por el autor.
- Latencia y throughput: no disponibles. Los Modelfiles del autor fijan repeat penalty de 1,3; los ajustes recomendados manualmente son repeat penalty 1,3, temperature 0,7, top_p 0,9 y top_k 40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rhytex2 (esta ficha) | 4,8M a 50,1M | 512 / 1.024 | Conversacional experimental, GGUF/Ollama | Apache 2.0 | Hugging Face y Ollama |
| Rhytex2 13M (version previa citada por el autor) | ~13M | no disponible | Predecesor del 15M | Apache 2.0 (segun la familia) | Citado en la model card |
| Qwen3.5-4B | ~4B | no disponible | LLM conversacional generalista | Apache 2.0 (segun la model card) | Usado por el autor para generar datos de chat |
| SmolLM y similares de escala "tiny" | no disponible | no disponible | LLM pequeño generalista | no disponible | no disponible |

No se dispone de resultados comparativos de benchmarks frente a modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que ninguna variante es fiable para datos factuales, matemáticas, código ni para recordar lo que se ha dicho.
- Las pruebas internas usan preguntas cortas con formulaciones próximas a los ejemplos de entrenamiento, por lo que la calidad en conversación libre es peor que la reflejada en la tabla.
- Todas las variantes responden fuera de tema con frecuencia.
- Solo inglés; no hay soporte multilingüe y el contexto está limitado a 512 o 1.024 tokens.
- Sin repeat penalty de 1,3 los modelos pueden entrar en bucles de repetición; las aplicaciones no leen la configuración de muestreo del archivo GGUF y hay que fijarla manualmente.
- La aritmética es de 0/10 en todas las variantes en la prueba interna, y el seguimiento de instrucciones alcanza como máximo 3/6 en el modelo de 50M.
- Algunos datos de entrenamiento tienen licencias CC BY-SA 3.0, CC BY 4.0, CC BY-SA 3.0/GFDL y ODC-By, por lo que la redistribución de pesos derivados debe revisarse aunque el modelo se publique como Apache 2.0.
- La model card señala que parte de las respuestas de chat fueron escritas y evaluadas por Claude, lo que puede introducir sesgos del modelo generador.
- Los datos de la ficha proceden de la model card y de los metadatos del Hub; no hay evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rhyelr/rhytex2
- Ejecución con Ollama: `ollama run rhyel/rhytex2:50M` (también 5M, 10M, 15M, 20M, 25M)
- FineWeb y FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb y https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- SODA: https://huggingface.co/datasets/allenai/soda
- Synthetic-Persona-Chat: https://huggingface.co/datasets/google/Synthetic-Persona-Chat
- OpenAssistant OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Tested-143k-Python-Alpaca: https://huggingface.co/datasets/Vezora/Tested-143k-Python-Alpaca
- EveryDay Conversations: https://github.com/google/BIG-bench/tree/main/bigbench/benchmark_tasks/everyday_conversations
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
