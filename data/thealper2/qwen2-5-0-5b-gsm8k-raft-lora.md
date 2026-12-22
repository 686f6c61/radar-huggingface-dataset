# thealper2/qwen2.5-0.5b-gsm8k-raft-lora

## Resumen
`thealper2/qwen2.5-0.5b-gsm8k-raft-lora` es un adaptador LoRA para el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, entrenado con la técnica RAFT (Retrieval Augmented Fine-Tuning) sobre el conjunto de datos GSM8K de problemas matemáticos de primaria. Lo desarrolla el usuario de Hugging Face `thealper2` como experimento de investigación para evaluar si el ajuste fino con documentos de referencia mejora la capacidad de razonamiento aritmético de un modelo de 0,5 mil millones de parámetros.

El adaptador espera un formato de prompt en texto plano que incluye una lista numerada de documentos (`[DOC 1]`, `[DOC 2]`, etc.), algunos relevantes y otros distractores, seguida de una pregunta matemática. El modelo debe identificar los documentos relevantes y resolver el problema paso a paso. El propio autor advierte de que la precisión no mejora de forma estadísticamente significativa respecto al modelo base y de que las citas son posicionales, por lo que no deben interpretarse como evidencia de relevancia real.

Es relevante como caso de estudio metodológico sobre RAFT aplicado a modelos pequeños, y por su documentación transparente de resultados negativos y de las limitaciones del ajuste fino con distractores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B: ~0,5 mil millones; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA cargable con PEFT) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros. El ajuste fino se realizó con LoRA mediante las herramientas AlignTune y Unsloth, siguiendo el paradigma RAFT: cada ejemplo de entrenamiento combina una pregunta de GSM8K con una lista numerada de documentos de referencia, donde algunos son relevantes y otros son distractores.

Los datos de entrenamiento proceden del split `train` de GSM8K, dividido mediante un hash con semilla en 5.874 ejemplos de entrenamiento, 733 de validación y 741 de test. Se excluyeron 125 preguntas porque las reglas no podían asignar documentos relevantes con confianza. Los documentos son 38 textos breves sobre habilidades matemáticas generales, escritos específicamente para el experimento y sin preguntas ni respuestas de GSM8K. Las etiquetas de relevancia se generaron con reglas de palabras clave que solo leen la pregunta y no fueron verificadas por anotadores humanos. En el entrenamiento, los documentos relevantes siempre aparecían primero en la lista, lo que explica el comportamiento posicional de las citas.

## Capacidades
- Generación de texto en inglés con formato conversacional (pipeline `text-generation`).
- Resolución de problemas matemáticos de primaria al estilo GSM8K, con razonamiento paso a paso y marcas de calculadora `<<...>>`.
- Identificación de documentos relevantes dentro de una lista numerada de contexto, aunque de forma posicional y no semántica.
- Generación de citas en formato `[DOC N]` (y títulos cuando hay ocho o más documentos).
- Salida estructurada con la respuesta final tras el marcador `####`.
- No soporta tool calling, visión, audio ni modo de razonamiento extendido (etiquetas think) según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Investigación sobre RAFT y ajuste fino con recuperación: el adaptador sirve como referencia reproducible para estudiar cómo los distractores afectan al razonamiento de modelos pequeños, con métricas y código de evaluación publicados.
- Evaluación de sesgos posicionales en citas: útil para diseñar experimentos que midan si un modelo cita documentos por contenido o por posición, dado que el autor documenta que el modelo cita siempre desde `[DOC 1]`.
- Prototipado educativo de resolución de problemas aritméticos: puede integrarse en demos que muestren razonamiento paso a paso con marcas de calculadora, siempre que se acepte una precisión cercana al 45 %.
- Benchmark de adaptadores LoRA en modelos de 0,5B: permite comparar el coste y beneficio de LoRA frente a ajuste completo en tareas de matemáticas con contexto documental.
- Estudio de degradación por distractores: el conjunto de condiciones de evaluación (solo relevantes, muchos distractores, orden aleatorio) sirve para analizar robustez de modelos pequeños ante ruido en el contexto.
- Docencia sobre evaluación estadística: los tests de McNemar y los intervalos de confianza publicados permiten ilustrar cómo interpretar mejoras no significativas en experimentos de NLP.

## Benchmarks y rendimiento
Evaluación sobre 741 preguntas retenidas del split `train` de GSM8K, con decodificación greedy y prompt en texto plano sin plantilla de chat. No es comparable con puntuaciones oficiales del split `test`.

| Condición | Documentos en el prompt | Base | Fine-tuned | Diferencia | p-valor |
|---|---|---|---|---|---|
| Sin contexto | ninguno | 0,444 | 0,441 | -0,003 | 0,947 |
| Solo relevantes | hasta 3 relevantes | 0,401 | 0,470 | +0,069 | 0,001 |
| Relevantes + distractores (como en entrenamiento) | hasta 3 relevantes, 5 irrelevantes | 0,418 | 0,455 | +0,036 | 0,081 |
| Muchos distractores | hasta 3 relevantes, 10 irrelevantes | 0,409 | 0,441 | +0,032 | 0,121 |
| Mayoría distractores | 1 relevante, 12 irrelevantes | 0,428 | 0,444 | +0,016 | 0,470 |
| Orden aleatorio | hasta 3 relevantes, 5 irrelevantes, mezclados | 0,408 | 0,460 | +0,053 | 0,009 |

Métricas de citas del modelo ajustado (comparan solo números de documento, no si el documento respalda el razonamiento):

| Condición | Formato correcto | Precisión | Recall | F1 |
|---|---|---|---|---|
| Solo relevantes | 0,193 | 0,996 | 0,381 | 0,551 |
| Relevantes + distractores | 0,999 | 0,982 | 0,982 | 0,982 |
| Muchos distractores | 0,995 | 0,849 | 0,998 | 0,918 |
| Mayoría distractores | 0,970 | 0,256 | 1,000 | 0,408 |
| Orden aleatorio | 1,000 | 0,335 | 0,350 | 0,342 |

El F1 de 0,982 en la condición de entrenamiento es engañoso: con documentos mezclados cae a 0,342, cercano al azar (0,35). En las 741 preguntas con orden aleatorio, el modelo citó siempre un tramo continuo empezando en `[DOC 1]`. Ninguna condición del modelo ajustado supera significativamente al modelo base sin documentos (todos los p > 0,2).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1-2 GB en bfloat16 para el modelo base de 0,5B más el adaptador LoRA; menos de 1 GB con cuantización de 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas puntuales.
- Cabe holgadamente en GPU consumer de gama baja y en portátiles con GPU integrada de gama alta.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; con 0,5B de parámetros se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thealper2/qwen2.5-0.5b-gsm8k-raft-lora | ~0,5B + LoRA | No disponible (heredado del base) | RAFT sobre GSM8K con documentos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en la información | Instrucción general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | No disponible en la información | Instrucción general, mayor capacidad | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios para GSM8K sobre Qwen2.5-0.5B | ~0,5B + LoRA | No disponible | Ajuste supervisado estándar sin documentos | Variable | Hugging Face |

No se dispone de comparativas publicadas con métricas homogéneas en la información proporcionada.

## Limitaciones y advertencias
- La precisión no mejora de forma estadísticamente significativa frente al modelo base sin documentos (p = 0,63 en la comparación principal).
- Las citas son posicionales: el modelo cita los primeros documentos de la lista independientemente de su contenido. No deben usarse como evidencia de relevancia.
- El formato de prompt es estricto: texto plano sin plantilla de chat y sin espacio tras `Answer:`. Aplicar la plantilla de chat puede degradar el rendimiento.
- Entrenado y evaluado solo en inglés; no hay soporte multilingüe documentado.
- Evaluación realizada sobre el split `train` de GSM8K, no sobre el `test` oficial, por lo que los números no son comparables con puntuaciones publicadas de GSM8K.
- Las etiquetas de relevancia se generaron con reglas de palabras clave sin verificación humana, lo que introduce ruido en el entrenamiento.
- Sesgo posicional fuerte hacia los primeros documentos, aprendido por el orden de los datos de entrenamiento.
- Riesgo de alucinación en el razonamiento intermedio: las marcas `<<...>>` pueden contener cálculos incorrectos aunque la respuesta final sea correcta o viceversa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un experimento de investigación sin garantías de robustez en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- Tamaño de 0,5B limita la capacidad de razonamiento matemático complejo más allá de problemas de primaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thealper2/qwen2.5-0.5b-gsm8k-raft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper RAFT (arxiv:2403.10131): https://arxiv.org/abs/2403.10131
- Paper GSM8K (arxiv:2110.14168): https://arxiv.org/abs/2110.14168
- Paper Qwen2.5 (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
