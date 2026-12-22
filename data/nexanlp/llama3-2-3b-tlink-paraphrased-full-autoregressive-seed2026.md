# NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed2026

## Resumen

`NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed2026` es un ajuste fino completo (full-parameter fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por NexaNLP bajo licencia Llama 3.2. El modelo está especializado en clasificación de relaciones temporales (temporal relation classification): recibe texto con instrucciones del corpus TLINK y devuelve una de cuatro etiquetas —BEFORE, AFTER, OTHER o NONE— como salida autoregresiva.

El ajuste se realizó sobre dos conjuntos de datos derivados de TLINK con paráfrasis (`fahmidiqbal/tlink_paraphrased_training` y `fahmidiqbal/tlink_paraphrased_gen_datasets`) y emplea la semilla 2026, lo que sugiere un experimento reproducible dentro de una serie de variantes del mismo autor. El modelo cuenta con 3.212.749.824 parámetros y un repositorio de 6,4 GB en formato safetensors.

Su relevancia es limitada pero concreta: sirve como referencia para tareas de extracción de relaciones temporales en texto clínico o de dominio, y como ejemplo de especialización mediante fine-tuning completo de un modelo instruct de 3B. No se han publicado datos de benchmarks ni de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), inferencia autoregresiva |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Llama-3.2-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline | text-generation |
| Tamano del repositorio | 6,4 GB |
| Semilla de entrenamiento | 2026 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,2 mil millones de parámetros con atención causal estándar y entrenamiento instructivo previo. Sobre esa base se aplicó un fine-tuning completo de todos los parámetros (no LoRA ni adaptadores), según indica la model card.

El entrenamiento se orientó a clasificación de relaciones temporales: la entrada es el texto del conjunto con instrucciones y el objetivo es una de las cuatro etiquetas BEFORE, AFTER, OTHER o NONE, generada de forma autoregresiva. Los datos provienen de dos datasets con paráfrasis de TLINK (`fahmidiqbal/tlink_paraphrased_training` y `fahmidiqbal/tlink_paraphrased_gen_datasets`). La model card menciona un `training_summary.json` y un directorio `evaluation/` con siete condiciones de test separadas, pero esos artefactos no están incluidos en la información proporcionada. No se documentan detalles de hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Clasificación de relaciones temporales entre eventos o expresiones: devuelve etiquetas BEFORE, AFTER, OTHER o NONE a partir de texto con instrucciones.
- Generación de texto autoregresiva heredada del modelo base Llama-3.2-3B-Instruct (capacidad instructiva general, aunque el ajuste la especializa hacia la tarea de clasificación).
- Procesamiento de texto con instrucciones (prompt instructivo), no de clasificación con cabeza separada.
- Capacidades conversacionales heredadas del base, según el tag `conversational`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de líneas temporales en informes clínicos: dado un par de eventos mencionados en una nota clínica, el modelo clasifica la relación temporal (BEFORE, AFTER, OTHER, NONE) para construir cronologías normalizadas de episodios asistenciales.
- Anotación asistida de corpus TLINK: uso como preanotador en pipelines de etiquetado de relaciones temporales, reduciendo el trabajo manual de revisión humana en proyectos de lingüística computacional.
- Análisis de narrativas y textos históricos: clasificación de la secuencia temporal entre eventos en documentos largos, útil para sistemas de resumen cronológico.
- Evaluación de robustez ante paráfrasis: al haberse entrenado sobre datos parafraseados, sirve para estudiar la sensibilidad de modelos 3B a variaciones lingüísticas en tareas de clasificación relacional.
- Línea base en investigación de extracción de eventos: modelo de referencia para comparar enfoques de fine-tuning completo frente a LoRA o clasificadores dedicados en tareas de relación temporal.
- Filtrado de documentos por orden temporal: integrado en un pipeline de preprocesado, permite descartar o reordenar fragmentos según la relación temporal detectada entre entidades.
- Experimentación reproducible: la semilla 2026 y los datasets públicos permiten reproducir el ajuste y comparar variantes del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un directorio `evaluation/` con siete condiciones de test, pero los valores numéricos no se han incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en la práctica).
- VRAM estimada en cuantización de 8 bits: ~3,5-4 GB; en 4 bits: ~2-2,5 GB (estimaciones basadas en el tamaño de parámetros; el autor no publica versiones cuantizadas).
- GPU recomendadas para FP16: NVIDIA A100 40GB, H100, L40S, RTX A6000; para cuantización 4/8 bits: RTX 3060 12GB, RTX 4070, RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB o superiores con cuantización; en FP16 requiere al menos 10-12 GB de VRAM.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF, no publicada), Ollama (previa conversión), Transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed2026 | 3,21B | No disponible | Clasificacion de relaciones temporales (TLINK) | llama3.2 | Hugging Face, 11 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (según ficha oficial del base) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3,1B | 32K | Instrucciones generales | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3,8B | 128K | Instrucciones generales | MIT | Hugging Face |

La comparativa es aproximada: no hay benchmarks publicados del modelo ajustado, por lo que no se puede afirmar superioridad frente a alternativas en la tarea de clasificación temporal. La ventaja diferencial es la especialización en TLINK; la desventaja, su escasa documentación y su licencia restrictiva frente a Qwen o Phi.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación en la información disponible; el rendimiento real en la tarea es desconocido.
- La model card advierte de que los datos originales y el texto clínico crudo no se redistribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación: al ser un modelo generativo autoregresivo, puede producir etiquetas fuera del conjunto {BEFORE, AFTER, OTHER, NONE} si no se restringe la decodificación.
- Idiomas soportados no documentados; el ajuste se realizó sobre un dataset concreto y puede degradar el comportamiento instructivo general del base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de desplegarlo en producción.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los del base Llama-3.2-3B-Instruct.
- Longitud de contexto no confirmada en la ficha; debe verificarse en la configuración del modelo antes de usarlo con textos largos.
- Solo 11 descargas y 0 likes: modelo de investigación con poca validación comunitaria.
- La fecha de creación indicada (2026-12-22) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed2026
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_training
- Dataset de generación: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_gen_datasets
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
