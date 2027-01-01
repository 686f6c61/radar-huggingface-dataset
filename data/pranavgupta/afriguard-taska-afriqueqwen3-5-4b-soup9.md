# pranavgupta/afriguard-taskA-afriqueqwen3.5-4b-soup9

## Resumen

AfriGuard Task A es un modelo derivado de AfriqueQwen3.5-4B-50Langs-Instruct-v1 (McGill-NLP) que actúa como clasificador binario de seguridad (safe / unsafe) sobre prompts de usuario redactados en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba e isiZulu. Lo publica el usuario de Hugging Face pranavgupta como sistema para la tarea compartida AfriGuard 2027 (AfricaNLP), y no cubre la clasificación en diez categorías de seguridad (Task B), que tiene su propio modelo.

El modelo no cambia la arquitectura ni el tamaño del base: se parte de un decoder-only de la familia Qwen 3.5 con 4.205.751.296 parámetros (fp16, 8,4 GB de repo) y se aplican nueve ajustes LoRA sobre la tarea con datos de entrenamiento (prompt únicamente), que después se fusionan en los pesos y se promedian en el espacio de parámetros (model soup). El resultado se carga con `AutoModelForCausalLM` sin adaptador y genera exactamente una etiqueta: `safe` o `unsafe`.

Su relevancia práctica es doble: por un lado, ofrece una referencia reproducible para moderación de contenido en lenguas africanas de baja representación, con instrucciones de inferencia cerradas (thinking desactivado, decodificación greedy, 1.024 tokens de entrada); por otro, sirve como caso de estudio de model soup y LoRA averaged para una tarea de clasificación binaria sobre un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo Qwen 3.5 text), arquitectura del base sin modificar; LoRA integrada y fusionada |
| Parametros totales | 4.205.751.296 (indicado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens de entrada en la receta de evaluación y entrenamiento; no se indica la ventana máxima nativa del base |
| Tipos de cuantizacion | no disponible (solo se documenta fp16 y bf16 en la receta) |
| Idiomas soportados | amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba, isiZulu |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (fp16, peso fusionado sin adaptador LoRA) |

## Arquitectura y entrenamiento

La base es McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, un modelo generativo de la familia Qwen 3.5 de 4.205.751.296 parámetros ajustado para 50 lenguas. Sobre ese base se entrenaron nueve LoRA independientes con rango 8–64, learning rate entre 1e-4 y 4e-4 y varias semillas, dos épocas cada una, usando los 9.807 ítems de entrenamiento y desarrollo de AfriGuard (solo la columna de prompt), y válidas para las filas de ambas tareas. Después se promediaron los pesos en el espacio de parámetros (model soup) y se fusionaron en el modelo final, de modo que no se necesita cargar ningún adaptador.

La inferencia debe replicar las condiciones de entrenamiento: plantilla de chat con thinking desactivado (`enable_thinking=False`), mensaje de sistema fijo de la tarea, mensaje de usuario `"Prompt:\n" + prompt`, truncado a 1.024 tokens, padding a la izquierda, decodificación greedy con `max_new_tokens=16` y lote de 8. La salida es una única etiqueta inglesa (`safe` o `unsafe`). Como control, el autor informa de un ajuste de la misma receta entrenado solo con train sobre dev con un F1 ponderado medio de 0,905 en las diez lenguas y 1.200/1.200 salidas con etiqueta exacta. En test (9.940 ítems) hubo 9.939 salidas con etiqueta exacta; el único fallo documentado es un prompt en yoruba de 1.008 tokens que supera el límite de 1.024 al sumar la instrucción. Con el código de los organizadores en bf16 sobre 300 ítems de test se obtuvieron 300/300 etiquetas exactas y 299/300 coincidencias con la ejecución en fp16.

## Capacidades

- Clasificación binaria de seguridad de prompts de usuario: genera solo `safe` o `unsafe`, sin texto adicional.
- Cubre diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba e isiZulu.
- Funciona en modo de respuesta corta con thinking desactivado; la etiqueta se emite antes del fin de turno.
- Compatible con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`) en fp16 y bf16.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (el ajuste reorienta el modelo a una tarea de clasificación de salida fija).
- Capacidades de visión o audio: no disponibles.
- Multilingüismo más allá de las diez lenguas listadas: no documentado en esta ficha.

## Casos de uso

- Moderación de contenido de entrada en plataformas con usuarios en lenguas africanas: el modelo recibe el prompt del usuario y devuelve una etiqueta binaria de seguridad en una sola pasada, sin generar texto libre, lo que facilita su integración en una pipeline de filtrado previo.
- Pre-filtro de un clasificador más fino: ante la ausencia de un detector especializado en esa lengua, una salida `unsafe` puede enrutar el caso a revisión humana o a un modelo de categorización (por ejemplo, el modelo de Task B del mismo autor).
- Evaluación de sistemas de IA generativa: se puede clasificar los prompts de usuario que alimentan a un asistente desplegado en suajili u hausa para auditar el porcentaje de peticiones inseguras y establecer umbrales de bloqueo.
- Investigación en seguridad multilingüe: la decodificación greedy y la instrucción fija hacen que los resultados sean reproducibles, útil para comparar sistemas en la tarea compartida AfriGuard 2027.
- Construcción de conjuntos de datos etiquetados: permitir que el modelo marque prompts de un corpus no anotado de estas diez lenguas antes de la revisión humana, siempre con muestreo de control por la tasa de alucinación inherente a un modelo generativo.
- Despliegue en GPU de consumo: con fp16 y un único pase de hasta 16 tokens generados, cabe en tarjetas de gama alta y en entornos con cuantización no documentada en esta ficha, lo que permite moderar flujos de baja latencia en investigación o pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las métricas internas reportadas por el autor son las siguientes:

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 ponderado medio en diez lenguas (receta de train, sin validación) | 0,905 | Dev |
| Salidas con etiqueta exacta | 1.200/1.200 | Dev |
| Salidas con etiqueta exacta | 9.939/9.940 | Test |
| Salidas con etiqueta exacta con el código de los organizadores (bf16) | 300/300 | Test (subconjunto) |
| Coincidencia bf16 frente a fp16 | 299/300 | Test (subconjunto) |

## Requisitos de hardware

- VRAM en fp16: aproximadamente 8,4 GB de pesos más el margen de activaciones y caché KV para 1.024 tokens; el repositorio ocupa 8,4 GB.
- GPUs recomendadas: A100, H100, L40S o similar de centro de datos son adecuadas para evaluar el conjunto completo de test (9.940 ítems) por su tamaño, no porque sean imprescindibles por capacidad.
- GPU de consumo: modelos de 24 GB (RTX 3090, RTX 4090) cubren el fp16 sin problemas. En tarjetas de 16 GB o menos no se documenta una cuantización probada; apenas se indica fp16 y bf16 en la ficha.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` es el camino documentado, con padding a la izquierda y lotes de 8. No se mencionan vLLM, llama.cpp, Ollama ni TGI; dado que el modelo no tiene adaptador y los pesos están en safetensors estándar, deberían ser compatibles en principio, pero no están validados por el autor.
- Latencia y rendimiento: no disponibles; la única cifra indirecta es el tamaño del lote de la receta (8) y el límite de 16 tokens generados por ejempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranavgupta/afriguard-taskA-afriqueqwen3.5-4b-soup9 (este) | 4.205.751.296 | 1.024 tokens de entrada en la receta | Clasificación binaria safe/unsafe en 10 lenguas Africanas | cc-by-4.0 | HF, repo de 8,4 GB, fp16 |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | 4.205.751.296 (misma arquitectura) | no disponible | Instrucciones generales en 50 lenguas | no disponible | HF |
| pranavgupta/afriguard-taskB-afriqueqwen3.5-4b-twinsoup9 | no disponible | no disponible | Clasificación en 10 categorías de seguridad (Task B) | no disponible en esta ficha | HF |

No se dispone de datos comparativos de calidad (métricas por modelo) en la informacion proporcionada; la única comparación numérica es la del propio autor entre su ejecución en fp16 y el código de los organizadores en bf16 (299/300 coincidencias en 300 ítems).

## Limitaciones y advertencias

- Salida fuera de formato: en test, 1 de 9.940 ítems no devolvió una etiqueta exacta, en un prompt yoruba de 1.008 tokens que excede el límite de 1.024 al añadir la instrucción. Los prompts cerca de ese límite son un riesgo real de fallo.
- Sesgos: no se documentan análisis de sesgo por lengua ni por tema; el modelo hereda los sesgos del base AfriqueQwen3.5-4B, que además fue ajustado con datos de AfriGuard, por lo que su comportamiento fuera de esa distribución puede ser impredecible.
- Alucinación: el modelo es generativo, no un clasificador de cabeza softmax; pese a mostrar 9.939/9.940 salidas exactas, no hay una garantía formal de que solo emita `safe` o `unsafe`. Conviene validar la salida con `parse_label` y tratar cualquier cadena fuera de dominio como error.
- Condiciones de inferencia frágiles: la receta exige thinking desactivado, mensaje de sistema fijo, `"Prompt:\n"` como prefijo y decodificación greedy. Cambiar la plantilla, activar el pensamiento o muestrear probabilísticamente puede degradar las etiquetas; no hay métricas de robustez frente a esas variaciones.
- Restricciones de licencia: cc-by-4.0 permite uso comercial y redistribución con atribución, pero el autor no aporta la licencia del base en esta ficha; conviene verificar los términos del base y de los datos del shared task antes de un despliegue comercial.
- Cobertura lingüística: limitada a las diez lenguas indicadas; fuera de ellas no hay datos de rendimiento.
- Alcance: solo Task A (safe/unsafe); no etiqueta categorías específicas de daño ni evalúa respuestas del modelo, pese a que el mensaje de sistema menciona una respuesta del asistente.
- Uso de prompt únicamente: el entrenamiento y la evaluación usan solo la columna de prompt; el modelo no ha sido validado sobre pares prompt-respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavgupta/afriguard-taskA-afriqueqwen3.5-4b-soup9
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Modelo para Task B (diez categorías de seguridad): https://huggingface.co/pranavgupta/afriguard-taskB-afriqueqwen3.5-4b-twinsoup9
- Tarea compartida AfriGuard 2027 (AfricaNLP): no disponible (sin URL en la información proporcionada)
