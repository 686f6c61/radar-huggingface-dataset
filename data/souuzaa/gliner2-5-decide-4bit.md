# souuzaa/GLiNER2.5-Decide-4bit

## Resumen

GLiNER2.5-Decide-4bit es una conversión a 4 bits para MLX del modelo fastino/GLiNER2.5-Decide, un clasificador guiado por esquema (schema-driven) construido sobre un encoder DeBERTa-v3-large con las cabezas de GLiNER2. No es un modelo generativo: recibe un conjunto de etiquetas en tiempo de llamada y devuelve una decisión en un único forward pass, sin generar tokens. Lo publica el usuario souuzaa como port a Apple Silicon, pensado para ejecutarse nativamente en la GPU del Mac con memoria unificada mediante el framework MLX de Apple.

El modelo resuelve tareas de clasificación zero-shot, clasificación multietiqueta y extracción de entidades nombradas (NER) definiendo las etiquetas en la propia llamada, lo que evita reentrenar un clasificador para cada esquema nuevo. Su relevancia práctica está en el rendimiento en hardware de consumo: según la model card, en un Apple M4 la variante 4 bits tarda unos 99 ms de latencia mediana por llamada con batch 1 y consume 0,63 GB de RAM pico, frente a 215 ms y 4,39 GB del gliner2 original en PyTorch sobre MPS.

El repositorio ocupa 0,4 GB y declara 486.444.053 parámetros en los safetensors, aunque la model card describe el modelo base como un clasificador de 340M parámetros; la discrepancia probablemente se debe a que el recuento incluye las cabezas y embeddings de posición relativa además del encoder. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con cabezas GLiNER2 (clasificador, count y span) |
| Parametros totales | 486.444.053 (safetensors); la model card describe el base como 340M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín con group size 64 en capas lineales y embeddings de palabra; cabezas y embeddings de posición relativa en bfloat16 sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con código Python propio (`gliner2_mlx.py`) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-large al que se añaden las cabezas de GLiNER2: una cabeza de clasificación por tarea, una cabeza de conteo y una cabeza de span para extracción de entidades. El flujo es de una sola pasada: el texto y el esquema de etiquetas se procesan conjuntamente y se obtiene una distribución de probabilidad por cada tarea definida, sin decodificación autoregresiva. La conversión a MLX cuantiza a 4 bits las capas lineales y los embeddings de palabra del encoder, mientras que las cabezas y los embeddings de posición relativa se mantienen en bfloat16 para preservar precisión.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; la model card del port no los detalla. La innovación destacable es la propia conversión: el autor reporta paridad numérica con el modelo PyTorch fp32 de aproximadamente 1e-6 y una coincidencia del 97,2% de respuestas idénticas en la variante 4 bits, con una desviación media absoluta de probabilidad de 0,0265 y máxima de 0,364 sobre el split de desarrollo de fast-decisions.

## Capacidades

- Clasificación zero-shot: acepta listas de etiquetas, diccionarios `{etiqueta: descripción}` o configuraciones con `labels`, `multi_label`, `cls_threshold`, `prompt`, `examples` y `class_act`.
- Clasificación multietiqueta por aspecto: permite definir aspectos independientes (por ejemplo, batería, teclado, pantalla) con umbral propio.
- Extracción de entidades nombradas mediante la cabeza de span de GLiNER2.
- Salida de confianza por tarea con `include_confidence=True` y distribución completa de probabilidades con `model.predict(text, tasks)`.
- Procesamiento por lotes con `batch_classify_text(texts, tasks, batch_size=8)`.
- Ejecución nativa en MLX sobre GPU de Apple Silicon con memoria unificada, sin dependencia de PyTorch.
- No soporta generación de texto, tool calling, agentes, visión ni audio: no es un modelo de lenguaje y `mlx_lm` / `mlx_vlm` no pueden cargarlo.

## Casos de uso

- Moderación y triaje de reseñas de producto: clasificar sentimiento global y por aspecto (batería, pantalla, precio) en una sola llamada, aprovechando la clasificación multietiqueta con umbral configurable.
- Enrutado de tickets de soporte: asignar categorías predefinidas a cada mensaje entrante en local, sin enviar datos a la nube, gracias a que el modelo corre en un Mac con 0,63 GB de RAM pico.
- Extracción de entidades en documentos: detectar personas, productos y ubicaciones en textos cortos con `extract_entities`, útil para poblar índices de búsqueda o bases de datos.
- Anotación asistida de datasets: preetiquetar corpus con esquemas definidos en el momento y revisión humana posterior, dado que el modelo no requiere reentrenamiento por cada esquema.
- Clasificación de correo y documentos internos: aplicar etiquetas de departamento o sensibilidad sobre lotes de textos con `batch_classify_text`, manteniendo el procesamiento en el dispositivo.
- Prototipado rápido de clasificadores en Mac: validar un esquema de etiquetas antes de invertir en un modelo entrenado específicamente, con latencias de aproximadamente 100 ms por llamada en un M4.
- Filtrado previo en pipelines de datos: descartar o marcar registros por categoría antes de pasarlos a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

Datos de la model card sobre el split de desarrollo de `fastino/fast-decisions` (1700 filas, 2900 cabezas, 17 dominios; precisión como exact match por cabeza, umbral 0,5 en multietiqueta). El autor advierte que no son comparables con el benchmark publicado, que usa un split de test reservado.

| Variante | Tamano | Precision (dev) | Misma respuesta que fp32 | Delta p medio / maximo | Latencia mediana | Memoria pico |
|---|---|---|---|---|---|---|
| fp32 referencia | 1,9 GB | 63,7% | — | — | 140 ms | 3,01 GB |
| bf16 | 973 MB | 63,7% | 99,5% | 0,0025 / 0,038 | 110 ms | 1,67 GB |
| 8 bits | 567 MB | 63,8% | 99,6% | 0,0037 / 0,056 | 118 ms | 1,37 GB |
| 4 bits | 350 MB | 63,7% | 97,2% | 0,0265 / 0,364 | 117 ms | 1,19 GB |

Comparativa de la model card frente a PyTorch `gliner2` en Apple M4, batch 1:

| Implementacion | Latencia mediana | RAM pico del proceso |
|---|---|---|
| PyTorch `gliner2` (MPS) | 215 ms | 4,39 GB |
| MLX bf16 | 105 ms | 1,23 GB |
| MLX 4 bits | 99 ms | 0,63 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM: 0,63 GB de RAM pico del proceso en la variante 4 bits según la model card; el repo pesa 0,4 GB en disco.
- Hardware objetivo: Macs con Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada; no se documenta soporte para GPU NVIDIA ni CPU x86.
- Cabe en cualquier Mac Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: exclusivamente mediante MLX con el script incluido `gliner2_mlx.py`; requiere `mlx`, `numpy` y `tokenizers`, sin PyTorch. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 99 ms de mediana por llamada en Apple M4 con batch 1 (frente a 215 ms de PyTorch en MPS); el throughput con lotes no se detalla más allá de la existencia de `batch_classify_text` con `batch_size=8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-Decide-4bit (este) | 486M (safetensors) | No disponible | Clasificación zero-shot y NER | Apache-2.0 | Hugging Face, solo MLX |
| fastino/GLiNER2.5-Decide (base) | 340M según model card | No disponible | Clasificación zero-shot y NER | Apache-2.0 | Hugging Face, PyTorch |
| GLiNER2.5-Decide-8bit (misma familia) | No disponible | No disponible | Clasificación zero-shot y NER | Apache-2.0 | Hugging Face, MLX |

Frente al base en PyTorch, este port ofrece menor latencia y memoria en Apple Silicon a cambio de una ligera pérdida de fidelidad numérica (97,2% de respuestas idénticas). Frente a la variante 8 bits, la 4 bits ocupa menos memoria (1,19 GB frente a 1,37 GB de pico en la medición de la model card) con precisión equivalente en el split de desarrollo, aunque con mayor desviación de probabilidad. No se dispone de datos de otros clasificadores zero-shot comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta chat ni tool calling, y no puede cargarse con `mlx_lm` o `mlx_vlm`.
- Solo funciona con el código incluido `gliner2_mlx.py`; no hay integración con frameworks de serving estándar.
- No están portadas la extracción de relaciones (`extract_relations`), la extracción de JSON estructurado (`extract_json`) ni los helpers de chunking `*_long` del gliner2 original.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- La cuantización a 4 bits reduce la fidelidad: 97,2% de respuestas idénticas al fp32 y desviación máxima de probabilidad de 0,364, lo que puede alterar decisiones cercanas al umbral.
- Riesgo de alucinación de entidades o etiquetas en textos ambiguos o fuera de dominio; no se documentan sesgos específicos.
- El repositorio incluye código Python de ejecución propio; conviene revisarlo antes de usarlo en entornos con requisitos de seguridad.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y el código del port deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/souuzaa/GLiNER2.5-Decide-4bit
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Repositorio del conversor, paridad y benchmarks: https://github.com/souuzaa/gliner2-mlx
- Framework MLX: https://github.com/ml-explore/mlx
