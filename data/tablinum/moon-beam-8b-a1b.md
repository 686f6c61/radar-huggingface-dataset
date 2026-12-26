# tablinum/Moon-Beam-8B-A1B

## Resumen
Moon-Beam 1 (8B-A1B) es un modelo de mezcla de expertos (MoE) de 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token, desarrollado por tablinum a partir de ajuste fino del modelo base inclusionAI/Ling-3.0-tiny. Su característica diferencial es que está entrenado para responder a partir de pasajes suministrados por una biblioteca indexada ("engram") consultada mediante una herramienta, lo que convierte al modelo en un generador aumentado por recuperación de primera clase en lugar de un LM puro. Con esa biblioteca abierta, el modelo respondió 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada.

El modelo exporta pesos completos en BF16 y una ventana de contexto de 131.072 tokens, con modo de razonamiento ("thinking") activado por defecto y soporte de tool calling y conversación multi-turno. Está pensado para servir con vLLM, SGLang o Transformers, o para ser desplegado con la herramienta terrabeam, que inyecta automáticamente los pasajes de la biblioteca en cada petición. Su licencia MIT y su tamaño activo de ~1B lo hacen atractivo para despliegues con presupuesto de VRAM moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) bailing_hybrid, con código propio en el repo (`custom_code`) |
| Parametros totales | 8.000 millones (según la model card) |
| Parametros activos | ~1.000 millones por token (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 en este repo; build GGUF publicado en tablinum/Moon-Beam-8B-A1B-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 16,4 GB), más GGUF en el repo hermano |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos con una arquitectura híbrida propia (`bailing_hybrid`, definida en el código que acompaña a los pesos y que requiere `trust_remote_code=True`). El repositorio corresponde a los pesos completos en BF16 derivados de inclusionAI/Ling-3.0-tiny. La model card no detalla numérico de tokens de entrenamiento, composición exacta del dataset de SFT/RLHF ni proceso de alineamiento más allá del ajuste fino sobre el modelo base.

La innovación central es el componente "engram": un mecanismo de búsqueda sobre una biblioteca de tablas y pasajes (datasets tablinum/tablinum-3, 6,6 GB por defecto y 33,6 GB si se añade el paquete de Wikipedia) que se suma al modelo base. La model card indica que el modelo sube en los 11 tests de razonamiento evaluados respecto a Ling-3.0-tiny sin la biblioteca, y con la biblioteca va de 12,1 % a 86,5 % en EngramBench y de 10,5 % a 28,0 % en AA-Omniscience.

## Capacidades
- Generación de texto conversacional multirrondo con soporte de chat template.
- Razonamiento paso a paso con modo "thinking" activado por defecto y desactivable mediante `enable_thinking=False` o `chat_template_kwargs`.
- Capacidad de cálculo matemático avanzado: GSM8K, MATH-500, AIME y HMMT.
- Tool calling / function calling: el modelo está entrenado para invocar herramientas, en particular la búsqueda sobre la biblioteca engram.
- Respuesta anclada a evidencia: responde mejor cuando el proxy le inyecta pasajes de la biblioteca, lo que habilita un flujo de tipo RAG estricto.
- Contexto de 131.072 tokens, adecuado para incluir muchos pasajes recuperados en el prompt.
- Integración con vLLM, SGLang y Transformers (se requiere Transformers 4.57).
- Soporte de despliegue simplificado vía terrabeam en macOS, Linux y Windows.

## Casos de uso
- Atención al cliente con base de conocimiento: con la biblioteca cargada y el proxy terrabeam delante, cada conversación recupera los fragmentos relevantes y el modelo responde a partir de ellos, reduciendo alucinaciones en preguntas factuales.
- Sistemas de FAQ sobre documentación interna: indexar manuales o wikis en la biblioteca engram y servir respuestas multi-turno con el modelo trabajando sobre los 131K tokens de contexto disponible.
- Asistentes de investigación tipo buscador: añadir el paquete de Wikipedia (33,6 GB) y usar el modelo como respuesta extractiva sobre los pasajes recuperados, útil en consultas de dominio general.
- Resolución de problemas matemáticos y técnicos en un asistente interno: el modelo mantiene buen desempeño en GSM8K, MATH-500 y AIME con el modo thinking activo.
- Automatización de agentes con llamadas a herramientas: al soportar tool calling y multi-step reasoning, puede encadenar búsquedas en la biblioteca antes de emitir la respuesta.
- Evaluación offline de RAG: servir el modelo con vLLM y el proxy en `--library-tool` para correr scripts de evaluación como `engram_eval.py` sobre conjuntos propios.
- Despliegue en entornos de recursos limitados: los pesos GGUF permiten ejecución local en estaciones de trabajo con instalación en un solo comando mediante terrabeam.
- Ajuste fino adicional: el repo contiene pesos completos en BF16, aptos para fine-tuning con el resto del ecosistema transformers.

## Benchmarks y rendimiento
Resultados reportados en la model card (sin biblioteca, comparando con Ling-3.0-tiny):

| Test | Preguntas | Ling-3.0-tiny | Moon-Beam 1 |
|---|---:|---:|---:|
| GSM8K-Platinum | 1.209 | 97,77 % | 98,10 % |
| GSM8K | 1.319 | 94,92 % | 95,53 % |
| MATH-500 | 500 | 84,40 % | 86,00 % |
| AIME 2024 | 30 × 8 intentos | 65,00 % | 72,08 % |
| AIME 2025 | 30 × 8 intentos | 53,33 % | 55,00 % |
| AIME 2026 | 30 × 8 intentos | 51,67 % | 60,83 % |
| GPQA Diamond | 198 × 4 intentos | 50,51 % | 54,17 % |
| HMMT Feb 2025 | 30 × 8 intentos | 42,92 % | 52,92 % |
| HMMT Feb 2026 | 33 × 8 intentos | 28,03 % | 31,82 % |
| IMO-AnswerBench | 400 | 15,25 % | 18,75 % |

Con biblioteca abierta, la model card informa de estos resultados:
- SimpleQA: 601 de 1.000 respuestas correctas (frente a 30 con la biblioteca cerrada).
- EngramBench: 86,5 % (frente a 12,1 %).
- AA-Omniscience: 28,0 % (frente a 10,5 %).

## Requisitos de hardware
- El repo contiene 16,4 GB de pesos BF16; la VRAM mínima para inferencia en BF16 se sitúa en torno a ese orden, sin cifra oficial publicada.
- La build GGUF publicada (tablinum/Moon-Beam-8B-A1B-GGUF) permite cuantizaciones que reducen el consumo, aunque la model card no detalla los niveles concretos.
- Despliegue recomendado en GPU con vLLM o SGLang (por ejemplo, A100, H100 o GPUs de 24 GB o más en función de la cuantización elegida).
- Con GGUF es viable correr el modelo en GPUs de consumo tipo RTX 4090 o en Apple Silicon, según el nivel de cuantización.
- La biblioteca predeterminada pesa 6,6 GB y opcionalmente 33,6 GB añadiendo Wikipedia; hay que contar con ese espacio en disco además de los pesos.
- Latencia y throughput no están publicados en la información disponible.
- Proxy terrabeam disponible para macOS, Linux y Windows; la versión 0.7.5 estaba vigente el 25 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-Beam 1 (8B-A1B) | 8B totales / ~1B activos | 131.072 | MIT | MoE afinado sobre Ling-3.0-tiny, con búsqueda en biblioteca engram |
| Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | Modelo base; la model card muestra que rinde por debajo de Moon-Beam 1 en los 11 tests de razonamiento |
| Moon-Beam 1 GGUF | Equivalentes al modelo | 131.072 | MIT | Variante cuantizada con instalación mediante terrabeam |

No se dispone en la información proporcionada de comparativas con otros modelos MoE de tamaño equivalente (por ejemplo, familias de ~7-8B activos ~1B de otros proveedores).

## Limitaciones y advertencias
- El modelo está entrenado prioritariamente para responder apoyándose en la biblioteca engram; sin la biblioteca, el rendimiento en preguntas factuales cae drásticamente (30 vs. 601 en SimpleQA).
- Soporte exclusivo de inglés según la model card.
- Riesgo de alucinación cuando no hay pasajes relevantes recuperados o cuando la búsqueda devuelve resultados pobres.
- Requiere `trust_remote_code=True` para cargar pesos con el código propio del repo; conviene revisar el código antes de ejecutarlo en producción.
- Depende de Transformers 4.57; versiones anteriores pueden no cargar el modelo.
- El modelo activa "thinking" por defecto; en escenarios sensibles a la latencia hay que desactivarlo explícitamente.
- La biblioteca predeterminada (6,6 GB) no incluye Wikipedia; añadirla amplía el almacenamiento necesario a 33,6 GB.
- Otros sesgos ideológicos o de dominio no están documentados en la información disponible.
- No hay datos publicados de throughput ni latencia en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados por pregunta (granulados): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluación: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/0.7.5
