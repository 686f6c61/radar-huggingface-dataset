# tysirai/Qwen3-VL-8B-MedVQA

## Resumen

tysirai/Qwen3-VL-8B-MedVQA es un modelo "hosted" publicado por TysirAI que aplica el modelo de visión-lenguaje Qwen3-VL-8B-Instruct de Alibaba, en modo zero-shot, a la tarea de respuesta visual a preguntas médicas (medical VQA). No se trata de un ajuste fino con pesos propios: el grafo carga los pesos originales de Qwen/Qwen3-VL-8B-Instruct desde su repositorio (commit `0c351dd01ed8`) y aplica un prompt específico (`medvqa_short_v1`) con decodificación greedy y un máximo de 32 tokens nuevos.

El modelo resuelve la evaluación reproducible de VQA médica sobre radiografías e imágenes clínicas, con una interfaz de dos entradas (imagen y pregunta) y dos salidas (respuestas de texto y una máscara booleana `text.clean`). Es relevante porque permite comparar el rendimiento zero-shot de un VLM generalista de 8B en dominios clínicos con métricas estandarizadas (exact match y token recall, separando preguntas abiertas y cerradas) sobre VQA-RAD y SLAKE.

La arquitectura subyacente es la de Qwen3-VL-8B-Instruct (VLM transformer con codificador visual y modelo de lenguaje de 8B parámetros); el contexto, la cuantización y los idiomas no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (transformer multimodal) heredada de Qwen3-VL-8B-Instruct |
| Parametros totales | 8B (según el nombre del modelo base; no detallado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la ficha indica bfloat16 para la inferencia de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (pesos externos cargados desde Qwen/Qwen3-VL-8B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia ("hosted") sobre Qwen3-VL-8B-Instruct, un VLM de 8B parámetros descrito en el informe técnico de Bai et al. (arXiv:2511.21631, 2025). La ficha no aporta detalles propios de arquitectura interna: no se especifica el número de capas, la dimensión del codificador visual ni la longitud de contexto. Los pesos no se copian en el repositorio (tamaño del repo: 0.0 GB); se referencian desde el repositorio original en el commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`.

No hubo entrenamiento ni ajuste fino por parte de TysirAI: se trata de uso zero-shot del modelo base. El pipeline aplica el prompt `medvqa_short_v1`, que formula cada pregunta sobre la imagen seguida de la instrucción "Answer with one word or a short phrase.", con decodificación greedy, bfloat16 y un límite de 32 tokens nuevos; la respuesta se extrae como la primera línea no vacía mediante `medvqa.AnswerParser@1`. Los datos de entrenamiento del modelo base están marcados como no divulgados (undisclosed).

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imágenes médicas, en particular radiografías y estudios de imagen clínica.
- Manejo de preguntas cerradas (respuestas de una palabra o categoría) y abiertas (frases cortas), evaluadas por separado en la model card.
- Generación de texto corto controlada (máximo 32 tokens nuevos, decodificación greedy) para respuestas concisas y reproducibles.
- Salida adicional `text.clean` (tensor booleano por lote) para filtrar respuestas vacías o no válidas.
- Interfaz programática vía la librería `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-8B-MedVQA@v1")`) con entradas `images` (image) y `questions` (text).
- Capacidades heredadas de Qwen3-VL-8B-Instruct (razonamiento multimodal general, tool calling, agentes) no están documentadas en esta ficha; no disponible.

## Casos de uso

- Evaluación reproducible de VLM en VQA médica: el modelo permite ejecutar cero-shot Qwen3-VL-8B-Instruct sobre VQA-RAD y SLAKE con un prompt fijo y métricas estandarizadas, útil para comparar variantes o modelos base en un leaderboard.
- Investigación en radiología asistida por IA: responder preguntas binarias o categóricas sobre radiografías de tórax (por ejemplo, presencia de derrame pleural) como paso previo a estudios más profundos.
- Filtrado de respuestas en pipelines clínicos: el campo `text.clean` permite descartar salidas vacías o mal formadas antes de agregar resultados en un sistema de evaluación automática.
- Benchmarking interno de modelos médicos: servir como línea base zero-shot frente a modelos ajustados en dominios como VQA-RAD y SLAKE, midiendo exact match y token recall por tipo de pregunta.
- Prototipado de asistentes de segunda opinión sobre imágenes: integrar el modelo en demos de investigación que aceptan una imagen y una pregunta y devuelven una respuesta corta, siempre con supervisión humana.
- Análisis de brechas abierto/cerrado: comparar el rendimiento en preguntas abiertas (21,0 exact match en VQA-RAD) frente a cerradas (73,71) para decidir qué tipo de preguntas delegar al modelo en un producto.
- Docencia y formación en IA médica: usar la interfaz sencilla (imagen + pregunta) para ilustrar limitaciones de los VLM generalistas en tareas clínicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el model-index de la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test) | exact_match | 50,33 |
| VQA-RAD (test) | exact_match_closed | 73,71 |
| VQA-RAD (test) | exact_match_open | 21,00 |
| VQA-RAD (test) | token_recall | 55,06 |
| VQA-RAD (test) | token_recall_closed | 73,71 |
| VQA-RAD (test) | token_recall_open | 31,67 |
| SLAKE (test) | exact_match | 54,95 |
| SLAKE (test) | exact_match_closed | 76,20 |
| SLAKE (test) | exact_match_open | 41,24 |
| SLAKE (test) | token_recall | 60,83 |
| SLAKE (test) | token_recall_closed | 76,92 |
| SLAKE (test) | token_recall_open | 50,45 |

Fuente declarada: TysirAI medvqa-vqa-rad board 2026.1 (run `f2952bc652b62c8e`) y TysirAI medvqa-slake board 2026.1 (run `2cc736e9728c21f9`). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un VLM de 8B en bfloat16 se requieren aproximadamente 16-18 GB de VRAM (estimación basada en el tamaño de parámetros, no aportada por el autor).
- GPU recomendadas: no disponible en la ficha; para un 8B en bfloat16 se necesitan GPU con al menos 16 GB (por ejemplo, A100, H100, L40S o RTX 4090) según estimación estándar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 según la estimación anterior; en GPUs de 8-12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: la ficha solo documenta la librería `tysirai` con carga desde `hf://tysirai/Qwen3-VL-8B-MedVQA@v1`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este envoltorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VQA-RAD (exact match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-MedVQA | 8B (base Qwen3-VL-8B-Instruct) | no disponible | 50,33 (closed 73,71 / open 21,00) | Apache-2.0 | Hugging Face, hosted |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible en la ficha | Apache-2.0 | Hugging Face |
| Otros modelos médicos VQA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas en la información proporcionada más allá de la referencia al modelo base Qwen/Qwen3-VL-8B-Instruct, del que este envoltorio depende directamente.

## Limitaciones y advertencias

- No es un modelo entrenado específicamente para uso clínico: es un uso zero-shot de Qwen3-VL-8B-Instruct y no constituye un diagnóstico médico; la propia ficha advierte que el ejemplo de software no es un diagnóstico.
- Rendimiento bajo en preguntas abiertas: 21,00 de exact match y 31,67 de token recall en VQA-RAD abierto, frente a 73,71 en cerrado, lo que limita su uso en preguntas descriptivas.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false` y provienen del autor; deben interpretarse con cautela.
- Datos de entrenamiento no divulgados (undisclosed): se desconoce si el modelo base vio datos médicos, lo que impide evaluar contaminación o sesgos específicos.
- Sesgos conocidos: no documentados en la ficha; al ser un modelo generalista aplicado a dominio médico, se esperan sesgos de los datos de preentrenamiento.
- Riesgo de alucinación: presente en VLM generalistas y no cuantificado en esta ficha.
- Idiomas soportados no documentados.
- Restricciones de licencia: Apache-2.0 para código y pesos; los pesos externos se cargan de Qwen/Qwen3-VL-8B-Instruct en un commit concreto, por lo que la reproducibilidad depende de ese repositorio.
- Repo de pesos vacío (0.0 GB): el despliegue requiere acceso a red para cargar los pesos externos; no es autocontenido.
- Longitud de contexto, cuantizaciones y requisitos de hardware no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-MedVQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Informe técnico de Qwen3-VL (Bai et al., 2025): https://arxiv.org/abs/2511.21631
- Resultados de VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados de SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
- Ejemplo de imagen de prueba: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Repositorio de ejemplos: https://github.com/tysirai/examples
