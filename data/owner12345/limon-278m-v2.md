# owner12345/Limon-278M-v2

## Resumen

Limon-278M-v2 es un modelo de clasificacion binaria de secuencias disenado para detectar texto generado por IA en ingles, ruso y kazajo. Lo publica el usuario owner12345 en Hugging Face como un fine-tuning de XLM-RoBERTa-base, con 278.045.186 parametros y una ventana maxima de 128 tokens. La tarea es concreta: la salida es una etiqueta `0 = HUMAN` o `1 = AI` acompanada de una probabilidad.

El modelo se apoya en tres corpus de entrenamiento especificos por idioma: HC3 para ingles, CoAT para ruso y AINA-KK junto con un corpus de noticias kazajas. Su relevancia practica esta en que cubre un hueco poco atendido en deteccion de IA: el multilinguismo, y en particular el kazajo, un idioma con muy pocos detectores publicados. Se distribuye con licencia Apache 2.0, lo que facilita su integracion en productos y pipelines propios.

Es un modelo pequeno (278M de parametros) orientado a inferencia de bajo coste, no a generacion. Su uso previsto es como componente de moderacion, control de calidad editorial o analitica de contenidos, siempre como estimacion estadistica y no como prueba de autoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), clasificacion de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru, kk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingue preentrenado con enmascarado de tokens sobre 100 idiomas. Sobre esa base se anadio una cabeza de clasificacion binaria para la tarea de deteccion de texto de IA. La entrada se trunca a 128 tokens, por lo que el modelo solo ve el inicio del documento o los primeros 128 tokens tras la tokenizacion.

El fine-tuning empleo tres conjuntos de datos: Hello-SimpleAI/HC3 para ingles, RussianNLP/coat para ruso y ajnasiou/aina-kk junto con un corpus de noticias kazajas para kazajo. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset, la duracion, los hiperparametros, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio fine-tuning supervisado sobre la base XLM-RoBERTa. Las metricas declaradas son accuracy, macro-F1 y ROC-AUC sobre el split de test.

## Capacidades

- Clasificacion binaria de texto como HUMano o generado por IA, con probabilidad asociada via softmax.
- Deteccion multilingue en ingles, ruso y kazajo.
- Clasificacion de fragmentos de hasta 128 tokens; textos mas largos se truncan.
- Integracion directa con el pipeline `text-classification` de transformers y con AutoModelForSequenceClassification.
- Compatible con text-embeddings-inference y endpoints de Hugging Face segun las etiquetas del repositorio.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, function calling, soporte de agentes ni modo de razonamiento extendido.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Moderacion de contenidos en plataformas multilingues: el modelo puede puntuar articulos y comentarios en ingles, ruso y kazajo para marcar automaticamente candidatos a revision humana, usando la probabilidad de IA como senal de priorizacion.
- Control de calidad editorial en medios de comunicacion: los editores pueden pasar articulos o resumenes generados por herramientas de IA antes de publicacion y obtener un porcentaje de probabilidad que oriente la revision.
- Analitica de contenidos para estudios de corpus: investigadores que analizan la prevalencia de texto generado en foros, respuestas a preguntas o noticias pueden procesar grandes volumenes con un encoder de 278M, barato y rapido.
- Deteccion en foros y secciones de comentarios: al ser un modelo pequeno, se puede desplegar en tiempo real sobre cada comentario entrante, aunque con la cautela de la tasa de falsos positivos en textos cortos.
- Filtrado previo en pipelines de recoleccion de datos: antes de incorporar articulos o respuestas de QA a un dataset de entrenamiento, se puede usar como filtro automatico para retirar contenido sospechoso de ser generado.
- Evaluacion de herramientas de generacion en escenarios controlados: equipos que comparan salidas de distintos modelos de lenguaje pueden usar este detector como una de las metricas de "humanidad" del texto, siempre en conjuncion con revision humana.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el split de test:

| Idioma | Accuracy | Macro-F1 | ROC-AUC |
|---|---|---|---|
| EN | 0.990 | 0.990 | 0.998 |
| RU | 0.835 | 0.835 | 0.923 |
| KK | 0.927 | 0.835 | 0.992 |
| Overall | 0.890 | 0.883 | 0.965 |

No se han publicado resultados de benchmarks comparativos frente a otros detectores en la informacion disponible. Las cifras anteriores son autoinformadas por el autor y no incluyen evaluacion frente a evasivas adversariales ni tested con datasets fuera de los corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,6 GB solo de pesos, mas overhead de activaciones; en la practica, entre 1 y 2 GB es suficiente.
- En cuantizacion de 8 bits o 4 bits, el modelo puede ejecutarse en CPU o en GPUs integradas sin problema, aunque no se documentan ficheros GGUF especificos en el repositorio.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso GPUs de portatil con 4-6 GB) es mas que suficiente; en A100 o H100 la latencia por muestra sera minima.
- Se puede ejecutar en CPU para procesamiento por lotes; el throughput sera notablemente menor que en GPU pero viable dado el tamano.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference segun tags, endpoints de Hugging Face, y probablemente ONNX o exportacion a motores de inferencia, aunque no se documentan ficheros especificos.
- Latencia y throughput: no disponibles en la model card. Por el tamano, en GPU se esperan decenas de miles de predicciones por minuto a 128 tokens, pero es una estimacion no publicada.

## Comparativa con modelos similares

Dado que la informacion proporcionada no incluye datos de otros detectores de IA publicados en el mismo contexto, la comparativa detallada no esta disponible. Como referencia estructural, el propio modelo se compara implicitamente frente a su base, XLM-RoBERTa-base sin fine-tuning, que no realiza deteccion de IA, y frente a detectores monolingues (solo ingles) que no cubren ruso ni kazajo. No se dispone de metricas de esos sistemas en el material consultado.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Limon-278M-v2 | 278M | 128 tokens | en, ru, kk | Apache 2.0 | Hugging Face |
| XLM-RoBERTa-base (base sin fine-tuning) | 278M | 512 tokens | 100 idiomas | MIT | Hugging Face |
| Detectores monolingues en ing. | no disponible | no disponible | en | varias | no disponible |

## Limitaciones y advertencias

- Salida meramente estadistica: el modelo devuelve una probabilidad, no una prueba de autoria. No debe usarse como evidencia definitiva para acusaciones ni sanciones.
- Rendimiento inferior en ruso conversacional (macro-F1 0,835) respecto al ingles; advertencia explicita del autor.
- La calibracion en kazajo puede estar desplazada: con umbral 0,5 se pueden clasificar mal casos limite.
- Evasion adversarial: textos generados por IA y despues parafraseados o "humanizados" pueden saltarse la deteccion.
- Domain shift: entrenado en dominios academicos, noticias y QA; puede degradarse en otros estilos (chat informal, redes sociales, ficcion, etc.).
- Sesgo de texto corto: la model card reporta una tasa de falsos positivos de aproximadamente 11,8% en textos humanos de unas 50 palabras. No lo usa como filtro unico sobre textos breves.
- Ventana de 128 tokens: los documentos largos se truncan y el modelo solo evalua el inicio; textos con mezcla de generado y humano pueden dar puntuaciones engañosas.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento de terceros (HC3, CoAT, AINA-KK, corpus de noticias) tienen sus propias condiciones que el usuario debe revisar.
- No se documentan sesgos conocidos por genero, origen ni otros atributos en la model card; sin embargo, el desequilibrio de idiomas y dominios sugiere sesgo hacia esos entornos.
- Repositorio con 0 descargas y 1 me gusta a la fecha de creacion; madurez y mantenimiento del proyecto no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owner12345/Limon-278M-v2
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Dataset CoAT: https://huggingface.co/datasets/RussianNLP/coat
- Dataset AINA-KK: https://huggingface.co/datasets/ajnasiou/aina-kk
