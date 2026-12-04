# Shadow895/bert-base-paraphrase-qqp

## Resumen

Shadow895/bert-base-paraphrase-qqp es un ajuste fino de google-bert/bert-base-uncased para la tarea de identificacion de parafrasis (paraphrase identification), entrenado sobre el dataset QQP (Quora Question Pairs). Lo desarrolla el usuario Shadow895 como proyecto de curso (CS6120, NLP) de la Northeastern University, edicion de otono de 2026. El modelo resuelve un problema de clasificacion binaria: determinar si dos preguntas son equivalentes semanticamente (etiqueta 1) o no (etiqueta 0).

Arquitectonicamente es un transformer encoder BERT-base (aproximadamente 110 millones de parametros) con una cabeza de clasificacion de secuencia sobre el token [CLS]. El repositorio contiene cinco ejecuciones independientes de ajuste fino con semillas 42 a 46, cada una en su propia subcarpeta, lo que permite evaluar la variabilidad entre semillas. El peso del repositorio es de 2,2 GB, coherente con cinco copias de los pesos en safetensors.

Es relevante como ejemplo de ajuste fino reutilizable para tareas de similitud semantica de pares de frases, con la salvedad de que se trata de un artefacto academico sin publicacion de metricas, licencia declarada ni documentacion de idiomas. Su utilidad practica queda condicionada a una evaluacion propia por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-uncased) con cabeza de clasificacion de secuencia |
| Parametros totales | no disponible (modelo base bert-base-uncased: aproximadamente 110 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (BERT-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible (heredados de bert-base-uncased, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado con objetivos de masked language modeling y next sentence prediction. Sobre esa base se anade una cabeza de clasificacion (AutoModelForSequenceClassification) con dos etiquetas de salida. El ajuste fino se realiza sobre QQP, un corpus de pares de preguntas de Quora etiquetados como duplicadas o no duplicadas.

El autor reporta cinco ejecuciones independientes de ajuste fino con semillas 42, 43, 44, 45 y 46, cada una almacenada en una subcarpeta (por ejemplo, seed42). No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si se aplicaron tecnicas de regularizacion o early stopping. Tampoco se menciona RLHF, DPO ni innovaciones arquitectonicas adicionales. La existencia de multiples semillas sugiere un interes en medir la estabilidad del ajuste fino, pero no se aportan resultados numericos.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos textos son parafrasis (1) o no (0).
- Deteccion de duplicados semanticos en pares de preguntas.
- Similitud semantica de oraciones cortas derivada del encoder BERT.
- Extraccion de representaciones contextuales de tokens y de la oracion completa (via [CLS] o pooling).
- Ajuste fino adicional sobre el modelo para otras tareas de clasificacion de pares.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Deduplicacion de preguntas en foros o plataformas de Q&A: el modelo compara pares de preguntas y asigna la etiqueta de parafrasis para agrupar consultas equivalentes, reduciendo la redundancia en el corpus.
- Deteccion de tickets duplicados en mesas de ayuda: dado un par de incidencias, el clasificador indica si describen el mismo problema, lo que permite fusionar casos antes de asignarlos a un agente.
- Construccion de un motor de busqueda de preguntas frecuentes: se compara la consulta del usuario con cada entrada de la FAQ y se devuelve la coincidencia semantica mas probable.
- Agrupacion semantica de consultas en analitica de producto: se clasifican pares de consultas de busqueda interna para construir clusters de intencion y medir la diversidad real de las busquedas.
- Filtrado de pares de entrenamiento en pipelines de datos: se usa como verificador para eliminar pares casi duplicados antes de entrenar otros modelos, evitando fuga de informacion.
- Evaluacion de parafrasis en tareas educativas: comparar respuestas de estudiantes con una respuesta de referencia reformulada, siempre que el dominio y el idioma coincidan con los del corpus de entrenamiento.
- Base para experimentos academicos de reproducibilidad: las cinco semillas permiten estudiar la varianza del ajuste fino en una tarea de clasificacion binaria concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, precision ni recall sobre el conjunto de validacion o test de QQP, ni comparaciones con otros ajustes finos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para una sola copia de los pesos (110 M de parametros), mas el overhead del runtime; en fp16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece margen amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante), asi como en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI), ONNX Runtime, o exportacion a GGUF para llama.cpp si se convierte el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un encoder de 110 M procesa lotes de decenas de pares en milisegundos en GPU moderna.
- Nota: el repositorio completo ocupa 2,2 GB por contener cinco semillas; para despliegue conviene descargar solo la subcarpeta de la semilla elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shadow895/bert-base-paraphrase-qqp | aprox. 110 M | no disponible (hasta 512 tokens) | Clasificacion de parafrasis (QQP) | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | aprox. 110 M | 512 tokens | Modelo base, sin ajuste de tarea | Apache 2.0 | Hugging Face, ampliamente usado |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | aprox. 22 M | 256 tokens | Similitud semantica via embeddings | Apache 2.0 | Hugging Face, muy usado |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | aprox. 22 M | 512 tokens | Reordenacion de pares | Apache 2.0 | Hugging Face, muy usado |

La comparativa se limita a alternativas conocidas de la misma familia y tarea; no se dispone de metricas del modelo evaluado para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se declara licencia, lo que impide asumir permisos de uso comercial; debe contactarse con el autor o tratarse como uso estrictamente academico.
- No se documentan los idiomas de entrenamiento; al derivar de bert-base-uncased, el comportamiento fuera del ingles es incierto.
- No se publican metricas de evaluacion, por lo que el rendimiento real en QQP es desconocido.
- Es un artefacto de proyecto de curso sin mantenimiento declarado ni versionado semantico.
- Riesgo de sobreajuste al dominio de Quora: pares de preguntas de otros dominios pueden clasificarse con sesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- El modelo solo emite una etiqueta binaria; no proporciona puntuaciones de similitud calibradas ni explicaciones.
- La ventana de entrada esta limitada por BERT-base (512 tokens); pares mas largos requieren truncamiento.
- No se han documentado sesgos especificos, pero el corpus QQP puede introducir sesgos de dominio y de estilo de redaccion.
- El repositorio incluye cinco semillas; usar la subcarpeta correcta es imprescindible para cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow895/bert-base-paraphrase-qqp
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset QQP (referencia GLUE): https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
