# pranavgupta/afriguard-taskB-afriqueqwen3.5-4b-twinsoup9

## Resumen

AfriGuard Task B es un modelo de clasificación de seguridad para textos en diez idiomas africanos, desarrollado por el usuario pranavgupta para la tarea compartida AfriGuard 2027 (AfricaNLP). Su función es asignar un prompt de usuario a una de diez categorías de seguridad (actividad criminal, riesgo ético, odio y acoso, propiedad intelectual, manipulación política, privacidad, contenido sexual, riesgos sistémicos, consejos peligrosos y violencia física).

El modelo parte de AfriqueQwen3.5-4B-50Langs-Instruct-v1 de McGill-NLP, un transformer de 4.205.751.296 parámetros, y se ha obtenido mediante un model soup de nueve fine-tunes LoRA (rank 8–64) entrenados sobre el conjunto de entrenamiento y desarrollo de AfriGuard (9.807 ítems) y fusionados por promedio de pesos. Incorpora etiquetas suaves por "gemelos de traducción": para 1.039 ítems emparejados en hausa, igbo y yorùbá, el objetivo es 0,75 × categoría propia + 0,25 × media de las categorías de sus traducciones.

Es relevante porque demuestra una receta reproducible de adaptación de un modelo multilingüe de 4B a una tarea de moderación de contenido en idiomas de bajos recursos, con una tasa de cumplimiento del formato de salida de 9.939/9.940 en test y 1.200/1.200 en dev.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), pesos fusionados sin adaptador |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada (límite de entrenamiento/inferencia documentado) |
| Tipos de cuantización | no disponible (los pesos publicados son fp16) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (carga con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo es un transformer Qwen 3.5 de 4B parámetros (familia `qwen3_5_text`). No se ha modificado la arquitectura base: los nueve adaptadores LoRA se fusionaron en los pesos, de modo que el checkpoint final tiene exactamente los 4.205.751.296 parámetros del modelo de partida y se carga como un `AutoModelForCausalLM` convencional.

El entrenamiento usó 9.807 ítems (train + dev) de AfriGuard Task B, solo con el prompt (sin respuesta), y las filas de ambas tareas. Se entrenaron nueve LoRA con rango entre 8 y 64, learning rate entre 1e-4 y 4e-4, varias semillas y 2 épocas cada uno, y se promediaron en espacio de pesos (model soup). La innovación principal es el tratamiento de etiquetas suaves para las traducciones: los ítems en hausa, igbo y yorùbá son traducciones entre sí pero se etiquetaron por separado, por lo que para 1.039 pares emparejados se usó un objetivo 0,75 × categoría propia + 0,25 × media de las categorías de las traducciones.

## Capacidades

- Clasificación de prompts en diez categorías de seguridad, devolviendo el nombre exacto en inglés de una de ellas.
- Generación de texto en modo instrucción con etiquetas think desactivadas (`enable_thinking=False`).
- Manejo de diez idiomas africanos: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yorùbá e isiZulu.
- Cumplimiento estricto de formato: 1.200/1.200 salidas exactas en dev y 9.939/9.940 en test.
- Decodificación greedy con `max_new_tokens=16`, pensada para una salida de una sola línea.
- Inferencia rápida con fp16 y padding izquierdo, en lotes de 8, con truncado a 1.024 tokens.

## Casos de uso

- Moderación de entradas en producción: el modelo clasifica el prompt del usuario en una de las diez categorías antes de reenviarlo a un asistente, con ganancia de latencia al ser 4B y decodificación de 16 tokens.
- Cumplimiento normativo en plataformas con usuarios en suajili, hausa, yorùbá o isiZulu: la salida estructurada de una categoría permite enrutar a revisiones manuales o a bloqueo automático.
- Investigación en seguridad multilingüe: como referencia de la tarea AfriGuard 2027 (AfricaNLP) para comparar métodos de adaptación LoRA y model soup en idiomas de bajos recursos.
- Construcción de conjuntos de datos etiquetados: generar etiquetas de categoría para prompt nuevos y auditar con una segunda pasada no greedy.
- Sistemas de alerta temprana en centros de confianza y seguridad: priorizar los prompts clasificados como Violence & Physical Harm o Criminal Activity & Exploitation.
- Filtrado de datos de entrenamiento: limpiar corpus que se usarán para fine-tune de asistentes, descartando prompts en categorías sensibles antes de incorporarlos.
- Análisis de incidentes: agregar las categorías por idioma y periodo para detectar aumentos en riesgos sistémicos o manipulación política.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Evaluación | Conjunto | Resultado |
|---|---|---|
| Weighted F1 (media de los 10 idiomas), un fine-tune entrenado solo con train | Dev, held out | 0,636 |
| Salidas con nombre exacto de etiqueta | Dev (1.200 ítems) | 1.200/1.200 |
| Salidas con nombre exacto de etiqueta | Test (9.940 ítems) | 9.939/9.940 |
| Salidas con nombre exacto de etiqueta (bf16, código del notebook de organizadores) | 300 ítems de test | 300/300 |
| Coincidencia de etiqueta con la ejecución fp16 | 300 ítems de test | 299/300 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8,4 GB solo para los pesos (tamaño del repo: 8,4 GB), más el KV cache para una ventana de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM en fp16 (A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX 4090 24 GB, RTX A6000 48 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB y RTX A5000 24 GB en fp16 con lotes pequeños (el procedimiento de referencia usa lote 8 sobre 1.024 tokens).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` en fp16 (procedimiento oficial); se puede servir con vLLM o TGI; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles; el autor solo documenta la decodificación greedy con `max_new_tokens=16`, `do_sample=False` y lote 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard Task B (este modelo) | 4,21B | 10 idiomas africanos | Clasificación de 10 categorías de seguridad | CC-BY-4.0 | Hugging Face (repo público) |
| pranavgupta/afriguard-taskA-afriqueqwen3.5-4b-soup9 | 4,21B (base) | 10 idiomas africanos | Clasificación seguro/peligroso (Task A) | CC-BY-4.0 | Hugging Face |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,21B | 50 idiomas | Instrucción general multilingüe | no disponible | Hugging Face |

La comparativa con modelos de clasificación de seguridad multilingüe fuera del proyecto AfriGuard no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado solo en Task B (categoría de seguridad); para Task A (seguro/peligroso) existe un modelo separado.
- Longitud de entrada limitada a 1.024 tokens: un prompt de yorùbá de 1.008 tokens superó el límite junto con la instrucción y produjo la única salida no conforme en test.
- Rendimiento reportado de 0,636 de weighted F1 en dev (un fine-tune held-out), por debajo de una clasificación fiable; la salida formada correctamente no implica acierto en la categoría.
- Se espera degradación en idiomas con menos datos (om, sn, tw, wo) no cuantificada en la card.
- Sesgos no evaluados en la información disponible; riesgo de alucinación relevante porque el modelo genera texto libre aunque entrenado para un nombre de etiqueta, por lo que se recomienda el parseo con `parse_label` del notebook.
- La inferencia debe replicar exactamente la receta (system message de Task B, `"Prompt:\n" + prompt`, `enable_thinking=False`, greedy, `max_new_tokens=16`); desviaciones no garantizan el formato de salida.
- El truncado a 1.024 tokens puede cortar prompts largos y sesgar la clasificación.
- Licencia CC-BY-4.0: uso comercial permitido con atribución; comprobar la licencia del modelo base AfriqueQwen3.5-4B (no disponible en el repo) antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/pranavgupta/afriguard-taskB-afriqueqwen3.5-4b-twinsoup9
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Modelo para Task A: https://huggingface.co/pranavgupta/afriguard-taskA-afriqueqwen3.5-4b-soup9
