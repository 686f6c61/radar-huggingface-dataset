# vikasghodke/MiniLMv2-toxic-jigsaw-onnx

## Resumen

MiniLMv2-toxic-jigsaw-onnx es un modelo de clasificación de texto especializado en detectar toxicidad, discurso de odio y lenguaje ofensivo en inglés. Se trata de una destilación de `unitary/toxic-bert` (110M parámetros) sobre el conjunto de datos de la competición Jigsaw Toxic Comment Classification de Kaggle, usando como arquitectura base MiniLMv2-L6-H384 (23M parámetros). El resultado es un clasificador multietiqueta ligero que conserva casi todo el rendimiento del profesor con una quinta parte de los parámetros.

El repositorio que nos ocupa es un espejo sin modificar de `minuva/MiniLMv2-toxic-jigsaw-onnx` en el commit `c035f27`, mantenido por vikasghodke para que las herramientas en navegador de quietchip.com sigan funcionando. La licencia y la autoría corresponden al autor original. El modelo se distribuye en formato ONNX cuantizado a int8, lo que permite ejecución en CPU con ONNXRuntime o mediante Optimum.

Su relevancia práctica radica en la combinación de tamano reducido (23M parámetros), cuantización int8 y formato ONNX, que lo hacen apto para moderación de contenido en tiempo real en entornos con recursos limitados, incluidos despliegues en navegador o servidores sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6-H384, 6 capas, 384 dimensiones ocultas) |
| Parametros totales | 23M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncamiento configurado en tokenizer) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_optimized_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas y 384 dimensiones ocultas, derivado de MiniLMv2-L6-H384, que a su vez es una destilación de BERT-Large. Sobre esta base se realizó un fine-tuning supervisado usando como profesor el modelo `unitary/toxic-bert` (110M parámetros) y como datos el conjunto de la competición Jigsaw Toxic Comment Classification de Kaggle. Se trata, por tanto, de una destilación de conocimiento (knowledge distillation) desde un BERT base hacia un modelo más pequeno.

Los hiperparámetros de entrenamiento documentados son: learning rate 6e-05, batch size 48 (entrenamiento y evaluación), optimizador Adam con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, 10 épocas y warmup ratio 0.1. El modelo resultante se exportó a ONNX y se cuantizó a int8 para reducir el coste computacional. La tarea es de clasificación multietiqueta (multi-label), con varias categorías de toxicidad disponibles en `config.json` a través del mapeo `id2label`.

## Capacidades

- Clasificación de texto en inglés para detectar toxicidad, discurso de odio y lenguaje ofensivo.
- Clasificación multietiqueta: puede asignar varias etiquetas de toxicidad a un mismo texto.
- Clasificación multiclase: selecciona la etiqueta con mayor puntuación cuando se requiere una única decisión.
- Inferencia en CPU mediante ONNXRuntime, sin necesidad de GPU.
- Ejecución en navegador (el espejo existe precisamente para herramientas in-browser).
- Integración con Optimum y con el pipeline de `transformers` para clasificación de secuencias.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada comentario en una o varias categorías de toxicidad con una ventana de 256 tokens, suficiente para comentarios típicos, y puede ejecutarse en CPU a bajo coste para filtrar en tiempo real.
- Filtrado previo en pipelines de contenido generado por usuarios: se usa como primera etapa de un sistema de moderación, derivando solo los casos dudosos a modelos más grandes o a revisión humana, gracias a su bajo coste por inferencia.
- Herramientas en navegador: al distribuirse en ONNX int8, puede cargarse en el cliente y clasificar texto localmente sin enviar datos a un servidor, lo que encaja con requisitos de privacidad.
- Detección de abuso en atención al cliente: clasificación automática de mensajes entrantes para enrutar casos tóxicos a equipos especializados o activar protocolos de protección del personal.
- Investigación en ciencias sociales y NLP: etiquetado a gran escala de corpus en inglés para estudios de incivilidad o discurso de odio, con un coste computacional muy inferior al de modelos BERT completos.
- Servicio FastAPI en CPU: el autor original publica el repositorio `fast-nlp-text-toxicity` con un servidor FastAPI listo para desplegar el modelo en dispositivos sin GPU.
- Preprocesado en pipelines de moderación multilingüe: como clasificador rápido en inglés dentro de un sistema más amplio que derive otros idiomas a modelos específicos.

## Benchmarks y rendimiento

| Profesor (parámetros) | Estudiante (parámetros) | Conjunto (métrica) | Puntuación profesor | Puntuación estudiante |
|---|---|---|---|---|
| unitary/toxic-bert (110M) | MiniLMv2-toxic-jigsaw-onnx (23M) | Test (ROC_AUC) | 0.98636 | 0.98130 |

El estudiante conserva aproximadamente el 99,5 % del ROC_AUC del profesor con cerca de una quinta parte de los parámetros. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a un clasificador de toxicidad.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en int8; el modelo de 23M parámetros ocupa del orden de decenas de MB en pesos cuantizados.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta con soporte CUDA (por ejemplo, RTX 3060 o superior) es más que suficiente, aunque el beneficio frente a CPU es limitado por el tamano del modelo.
- Cabe holgadamente en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNXRuntime (CPUExecutionProvider o CUDAExecutionProvider), Optimum con `ORTModelForSequenceClassification`, pipeline de `transformers`, y servidor FastAPI del repositorio `fast-nlp-text-toxicity`.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamano y la cuantización int8, se espera un throughput alto en CPU con batch size 16, pero no se aportan números verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROC_AUC (test) | Licencia | Formato |
|---|---|---|---|---|---|
| MiniLMv2-toxic-jigsaw-onnx (este) | 23M | 256 tokens | 0.98130 | apache-2.0 | ONNX int8 |
| unitary/toxic-bert (profesor) | 110M | 512 tokens (BERT base) | 0.98636 | apache-2.0 | safetensors/PyTorch |
| minuva/MiniLMv2-toxic-jigsaw (original sin cuantizar) | 23M | 256 tokens | no disponible en esta ficha | apache-2.0 | PyTorch |

La comparativa se limita a los modelos documentados en la información proporcionada. No se dispone de datos de otros clasificadores de toxicidad comparables en este contexto.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado ni documentado.
- Ventana de contexto de 256 tokens: textos más largos se truncan, lo que puede perder señal de toxicidad en documentos extensos.
- Riesgo de falsos positivos y falsos negativos inherente a los clasificadores de toxicidad; las puntuaciones son probabilísticas y requieren umbrales calibrados según el caso de uso.
- Sesgos potenciales heredados del dataset Jigsaw y del profesor `unitary/toxic-bert`, incluyendo sesgos hacia determinadas variedades dialectales o grupos demográficos; no se documenta una evaluación de sesgos en la información disponible.
- Es un espejo no oficial: el mantenimiento, las actualizaciones y el soporte dependen del autor original; el espejo puede quedar desactualizado.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o agentes.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo original y del dataset Jigsaw antes de un despliegue en producción.
- El campo `inference: false` en la model card indica que no está configurado para inferencia automática en el Hub; requiere carga manual mediante ONNXRuntime u Optimum.

## Enlaces

- Repositorio espejo: https://huggingface.co/vikasghodke/MiniLMv2-toxic-jigsaw-onnx
- Modelo original ONNX: https://huggingface.co/minuva/MiniLMv2-toxic-jigsaw-onnx
- Modelo original sin cuantizar: https://huggingface.co/minuva/MiniLMv2-toxic-jigsaw
- Modelo base: https://huggingface.co/nreimers/MiniLMv2-L6-H384-distilled-from-BERT-Large
- Modelo profesor: https://huggingface.co/unitary/toxic-bert
- Dataset: https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge
- Repositorio de despliegue FastAPI: https://github.com/minuva/fast-nlp-text-toxicity
- Optimum: https://github.com/huggingface/optimum
