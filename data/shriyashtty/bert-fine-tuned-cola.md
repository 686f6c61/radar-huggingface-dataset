# shriyashtty/bert-fine-tuned-cola

## Resumen

`bert-fine-tuned-cola` es un modelo de clasificación de texto obtenido mediante ajuste fino de `google-bert/bert-base-cased` sobre la tarea CoLA (Corpus of Linguistic Acceptability), que consiste en determinar si una oración en inglés es gramaticalmente aceptable. Lo desarrolla el usuario de Hugging Face `shriyashtty` y se publica bajo licencia Apache 2.0. Se trata de un modelo de investigación de nicho, con cero descargas y cero likes en el momento de redactar esta ficha, generado automáticamente por la librería `Trainer` de Transformers.

Arquitectura BERT encoder-only con 108.311.810 parámetros totales (aproximadamente 108M), pesos en formato safetensors y un tamaño de repositorio de 1,3 GB. La longitud de contexto no está declarada explícitamente en la model card, pero al derivar de `bert-base-cased` hereda la ventana estándar de 512 tokens de BERT.

Su relevancia es limitada: no es un modelo generativo, no soporta tool calling ni razonamiento multi-paso, y su único artefacto medible es una Matthews Correlation de 0,5836 sobre el conjunto de evaluación. Resulta útil como referencia para experimentos de aceptabilidad gramatical o como punto de partida para ajustes posteriores, no como componente de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT) |
| Parametros totales | 108.311.810 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-cased; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados; cuantizacion INT8/FP16 posible via herramientas externas) |
| Idiomas soportados | no disponible (el corpus CoLA es en ingles, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base (encoder-only, 12 capas, atencion bidireccional completa, embeddings de 768 dimensiones) inicializado desde `google-bert/bert-base-cased` y ajustado para clasificacion binaria de aceptabilidad gramatical. La cabeza de clasificacion sustituye la salida MLM original por una capa lineal sobre el token `[CLS]`.

Los hiperparametros declarados en la model card son: learning rate 2e-5, batch size 8 (entrenamiento y evaluacion), 3 epocas, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal. El conjunto de entrenamiento no se especifica ("unknown dataset" en la model card), aunque por el nombre y la metrica (Matthews Correlation) se infiere que se uso CoLA. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de clasificacion). No se declara ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion binaria de aceptabilidad gramatical de oraciones en ingles (etiqueta aceptable / no aceptable).
- Extraccion de representaciones contextuales de tokens y frases (utilizable como encoder para otras tareas via fine-tuning).
- No genera texto: es un modelo encoder-only, sin cabeza generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no declaradas; el ajuste se realiza sobre un corpus en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado de calidad en corpus de texto: usar el modelo como clasificador para descartar oraciones gramaticalmente malformadas antes de entrenar modelos generativos, aprovechando su salida binaria de aceptabilidad.
- Deteccion de errores gramaticales en pipelines de correccion: integrar la puntuacion del modelo como señal auxiliar para resaltar oraciones sospechosas en herramientas de edicion.
- Evaluacion de salidas de modelos generativos: comparar la proporcion de oraciones aceptables generadas por distintos LLM como metrica complementaria de fluidez.
- Baseline en investigacion linguistica: punto de partida para experimentos de aceptabilidad gramatical o para comparar con otros ajustes de BERT sobre CoLA.
- Etiquetado asistido de datasets CoLA-like: pre-anotar oraciones para revision humana, reduciendo el coste de anotacion manual.
- Extraccion de embeddings para clasificacion downstream: reutilizar las representaciones del encoder en tareas de similitud semantica o clasificacion de texto tras un nuevo ajuste fino.
- Demo educativa de fine-tuning con Transformers: ejemplo reproducible de un pipeline `Trainer` con metricas de Matthews Correlation para docencia.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card (resultados declarados por el autor, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Matthews Correlation (evaluacion final) | 0,5836 |
| Loss de evaluacion final | 0,7837 |
| Matthews Correlation (epoca 1) | 0,5075 |
| Matthews Correlation (epoca 2) | 0,5823 |
| Matthews Correlation (epoca 3) | 0,5836 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 450 MB (108M parametros x 4 bytes, mas overhead de activaciones y tokenizer).
- VRAM estimada en FP16: aproximadamente 220 MB.
- VRAM estimada en INT8: aproximadamente 110 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia con lotes grandes. En A100 o H100 el modelo queda infrautilizado pero funciona sin problema.
- Cabe holgadamente en GPU consumer (incluso en GPUs integradas o CPU para inferencia por lotes pequenos).
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (el tag `text-embeddings-inference` aparece en el repo), `endpoints_compatible` para despliegue gestionado en Hugging Face, y exportacion a ONNX o cuantizacion con herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto (miles de oraciones por segundo en GPU consumer con batch adecuado), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shriyashtty/bert-fine-tuned-cola | 108M | 512 | Clasificacion CoLA | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | 108M | 512 | MLM base (sin ajuste CoLA) | Apache 2.0 | Hugging Face |
| Modelos BERT ajustados a CoLA de referencia (p. ej. variantes de la comunidad) | ~108M | 512 | Clasificacion CoLA | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa de Matthews Correlation queda como "no disponible".

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no ha sido validado por la comunidad, lo que reduce la confianza en su robustez fuera del conjunto de evaluacion.
- La model card esta generada automaticamente y contiene secciones "More information needed": no se documenta el dataset de entrenamiento, los idiomas ni los usos previstos.
- Riesgo de sobreajuste: la loss de validacion aumenta de 0,4904 (epoca 1) a 0,7837 (epoca 3) mientras la Matthews Correlation apenas mejora, lo que sugiere que la tercera epoca no aporta y podria degradar la calibracion.
- Sesgos conocidos: no declarados; al entrenar sobre CoLA (corpus academico en ingles) puede reflejar sesgos del corpus original.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en oraciones ambiguas o fuera de dominio.
- Limitacion de contexto: 512 tokens; oraciones mas largas deben truncarse o dividirse.
- Limitacion de idioma: el ajuste es sobre CoLA en ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: no usar como unico filtro de calidad sin validacion en el dominio objetivo; conviene calibrar el umbral sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shriyashtty/bert-fine-tuned-cola
- Modelo base: https://huggingface.co/bert-base-cased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Corpus CoLA: https://nyu-mll.github.io/CoLA/
