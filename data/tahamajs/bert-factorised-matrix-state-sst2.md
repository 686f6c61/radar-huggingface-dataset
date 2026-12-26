# tahamajs/bert-factorised-matrix-state-sst2

## Resumen

`tahamajs/bert-factorised-matrix-state-sst2` es un checkpoint de clasificación de sentimiento (tarea SST-2 del benchmark GLUE) que parte de `google-bert/bert-base-uncased` (110 millones de parámetros) y sustituye los bloques de atención softmax cuadrática de sus 12 capas por el mecanismo `factorised_matrix_state`, con complejidad subcuadrática efectiva O(N) u O(N log N). Lo publica el autor tahamajs (Taha Majlesi, asociado a Hoosha AI) dentro de la librería y ecosistema NeuralOps, como parte de un "attention zoo" de variantes de atención preentrenadas y destiladas sobre GLUE.

El problema que aborda es la eficiencia de la atención en transformers: sustituir la atención cuadrática por una alternativa más barata sin reentrenar desde cero el modelo base. Para ello aplica un protocolo de destilación de representaciones en caché (sin asignar VRAM al modelo profesor) en dos etapas y publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos congelados de BERT en tiempo de carga mediante código remoto.

Es relevante ahora por dos motivos: demuestra un flujo de serialización modular muy ligero (55 MB frente a los ~450 MB del BERT base) y documenta una mejora de +26,95 puntos porcentuales en SST-2 tras la destilación (de 52,87 % a 79,82 %), aunque el resultado final queda todavía lejos del 91,63 % del profesor BERT-base. El modelo está orientado exclusivamente a inglés y a clasificación binaria de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `factorised_matrix_state` (subcuadrática) en las 12 capas |
| Parametros totales | 110 millones (BERT-base) de los cuales se publican solo los parámetros de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base; sin dato explícito en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16, `attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo es un BERT-base de 12 capas cuya atención multi-cabeza estándar ha sido reemplazada por el mecanismo `factorised_matrix_state`, que reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N). Los pesos congelados del BERT original no se republican: el repositorio almacena solo `attention_weights.safetensors` (~55 MB, FP16) y un shim de código remoto que inicializa `bert-base-uncased` y aplica encima los parámetros de atención destilados. El tamaño total del repositorio en el Hub es de 0,5 GB.

El entrenamiento consistió en un proceso de destilación en dos etapas (alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea), ejecutado en una NVIDIA GeForce RTX 3090 de 24 GB: 118 pasos de optimización, 49,0 segundos de entrenamiento, 19.739,7 tokens por segundo de throughput efectivo y un pico de VRAM de 13.512 MB. Se usó el protocolo de destilación con representaciones en caché offline, que evita reservar VRAM para el profesor. El conjunto de evaluación y entrenamiento es la tarea SST-2 de GLUE (872 muestras de validación para clasificación binaria).

## Capacidades

- Clasificación binaria de sentimiento en inglés (salida 0 = negativo, 1 = positivo) sobre texto corto o de longitud media.
- Atención subcuadrática que reduce el coste de secuencias largas respecto a la atención softmax estándar.
- Carga modular con reconstrucción automática del modelo base BERT mediante `trust_remote_code=True`.
- Integración con la API propia de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta, según la información disponible, generación de texto libre, tool calling, function calling, razonamiento multi-paso, visión, audio ni transcripción.
- Soporte multilingüe limitado: únicamente inglés.

## Casos de uso

- Análisis de opiniones y reseñas en inglés: el modelo clasifica frases de productos o servicios en positivas/negativas, y su atención subcuadrática permite procesar lotes grandes con menor coste que un BERT-base estándar.
- Moderación básica de contenido: detección de comentarios negativos en foros o redes sociales, usando la salida de clasificación binaria como señal de priorización.
- Investigación sobre atención subcuadrática: comparar empíricamente `factorised_matrix_state` frente a atención softmax en la misma tarea y base, sirviendo para estudios de ablación sobre mecanismos de atención eficiente.
- Distilación y modelos reutilizables: el formato modular de 55 MB permite distribuir checkpoints de atención sin duplicar el BERT base de 450 MB, útil en entornos con ancho de banda o almacenamiento limitados.
- Servicios de inferencia de bajo coste: el modelo cabe holgadamente en una GPU consumer y se puede desplegar con Transformers o como API ligera para tareas de clasificación corta.
- Monitorización de señales de mercado o marca: clasificar titulares o tweets en inglés para obtener un indicador agregado de sentimiento por ventanas de tiempo.
- Pipeline de filtrado previo en entrenamiento de modelos mayores: usar esta clasificación como etapa de preetiquetado o limpieza de datos en corpus en inglés.

## Benchmarks y rendimiento

Evaluación en la partición de validación de SST-2 de GLUE (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante sin destilar (`factorised_matrix_state`) | Modelo destilado |
|---|---:|---:|---:|
| Precisión (Accuracy) | 91,63 % | 52,87 % | 79,82 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,4853 |
| Delta de precisión respecto al estudiante | — | — | +26,95 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~450 MB para los pesos FP32 del BERT-base reconstruido, o ~220 MB en FP16, más ~55 MB de los pesos de atención; con batch pequeño cabe en cualquier GPU con más de 2 GB de VRAM, e incluso en CPU con latencia mayor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 2060, RTX 3050, RTX 4090). No requiere A100, H100 ni GPU de centro de datos.
- Entrenamiento/destilación documentado en una NVIDIA GeForce RTX 3090 (24 GB) con 13.512 MB de pico de VRAM.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API modular de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documentan conversiones a GGUF, ONNX, vLLM, TGI ni Ollama.
- Latencia y throughput de inferencia: no disponible (sí se reporta throughput de entrenamiento de 19.739,7 tokens/s en el entrenamiento de 49 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-factorised-matrix-state-sst2` | 110 M (55 MB publicados) | No disponible | 79,82 % (destilado) | MIT | HF Hub, código remoto |
| `google-bert/bert-base-uncased` (profesor, sin fine-tuning en SST-2) | 110 M | 512 tokens (estándar de BERT) | 91,63 % como profesor fine-tuneado en la comparativa | Apache 2.0 | HF Hub |
| Almacenaje del checkpoint completo BERT-base | 110 M | 512 tokens (estándar de BERT) | — | — | ~450 MB |

No se dispone de datos de otros modelos subcuadráticos comparables en la información proporcionada (no disponible).

## Limitaciones y advertencias

- Rendimiento inferior al profesor: 79,82 % frente al 91,63 % de `bert-base-uncased` en SST-2, por lo que no es adecuado si se necesita la máxima precisión en clasificación de sentimiento.
- Solo inglés: cualquier texto en otros idiomas debe considerarse fuera de dominio.
- Clasificación binaria limitada a SST-2: el modelo no está entrenado para otras tareas GLUE ni para generación, por lo que usar la cabeza de clasificación fuera de sentimiento no es fiable.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de calibración: la entropía cruzada de validación es 0,4853, frente a 0,2428 del profesor.
- Uso de código remoto: requiere `trust_remote_code=True` y ejecuta `modeling_neuralops_bert.py`, lo que implica revisar el código antes de desplegarlo en producción.
- Dependencia del modelo base: los pesos publicados no son autosuficientes; necesitan descargar `bert-base-uncased` para reconstruir la red.
- Licencia MIT: permite uso comercial con atribución; conviene citar el software y el modelo tal como indica la model card.
- Cargas de trabajo: el repositorio tiene 0,5 GB por el código y otros artefactos, aunque los pesos de atención pesan ~55 MB.
- Resultado con pocos pasos de entrenamiento (118 pasos, 49 s): la validación es limitada y no hay evaluaciones independientes ni reproducibilidad documentada de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-factorised-matrix-state-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio de la librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hoosh (enlace incompleto en la model card; no disponible la URL completa)
- Repositorio citado en la model card: https://huggingface.co/Hooshaai/bert-factorised-matrix-state-sst2
