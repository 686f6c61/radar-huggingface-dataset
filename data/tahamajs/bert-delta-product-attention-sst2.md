# tahamajs/bert-delta-product-attention-sst2

## Resumen

BERT-delta-product-attention-sst2 es una variante experimental del modelo bert-base-uncased en la que el autor (Taha Majlesi, bajo el identificador tahamajs) ha sustituido los 12 bloques de atencion multi-cabeza estandar por el mecanismo delta_product_attention, una atencion subcuadratica implementada en la libreria NeuralOps. El modelo se ha afinado sobre la tarea de clasificacion de sentimiento SST-2 del benchmark GLUE mediante un protocolo de destilacion de conocimiento en dos etapas con cacheado offline de representaciones del profesor, ejecutado en una unica GPU RTX 3090.

El interes del modelo es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar si un mecanismo de atencion subcuadratico puede sustituir a la atencion estandar manteniendo la funcionalidad. Los resultados publicados en la model card son, sin embargo, muy limitados: la precision en validacion se mantiene en el 49,08 % tras la destilacion (identica al estudiante previo al proceso), frente al 91,63 % del profesor, lo que indica que el proceso de destilacion no ha convergido en la practica.

Se trata de un modelo pequeno (arquitectura BERT-base, aproximadamente 110 millones de parametros en su forma original), con contexto estandar de 512 tokens, licencia MIT y pesos distribuidos en formato PyTorch con codigo remoto personalizado. No es un modelo apto para produccion, sino una pieza de un zoo de atenciones experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion delta_product_attention sustituyendo las 12 capas de atencion multi-cabeza |
| Parametros totales | Aproximadamente 110 M (heredados de bert-base-uncased; no se especifica el recuento exacto tras la sustitucion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (safetensors/bin via transformers con trust_remote_code); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased, un encoder transformer de 12 capas y 768 dimensiones ocultas, y reemplaza el mecanismo de atencion multi-cabeza de cada capa por delta_product_attention, una atencion de complejidad subcuadratica de la familia implementada en NeuralOps. El resto de la arquitectura (embeddings, capas feed-forward, normalizacion y cabeza de clasificacion) se mantiene segun el esquema original. La libreria neuralops es necesaria para cargar el modelo, ya que requiere codigo remoto personalizado.

El entrenamiento consistio en una destilacion de conocimiento sobre GLUE SST-2 siguiendo el protocolo de dos etapas de NeuralOps: la primera etapa alinea representaciones ocultas (coseno de alineamiento y MSE de subespacio) y la segunda aplica KL sobre logits de secuencia junto con entropia cruzada de la tarea. El proceso se ejecuto en una RTX 3090 de 24 GB con pico de 13.512 MB de VRAM, durante 69,5 segundos, en 10 pasos, con un throughput de 1.178,4 tokens por segundo. El dataset de entrenamiento es SST-2 y la evaluacion se realizo sobre el split de validacion de GLUE (872 muestras).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles.
- Extraccion de representaciones contextuales de frases cortas (hasta 512 tokens).
- Carga mediante transformers con trust_remote_code y mediante la API de NeuralOps (load_pretrained_bert y load_surgeried_model).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No soporta vision, audio ni modo thinking.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Investigacion sobre mecanismos de atencion subcuadratica: el modelo permite comparar directamente delta_product_attention frente a la atencion estandar de BERT en una tarea controlada como SST-2, sirviendo de linea base reproducible en experimentos academicos.
- Docencia y divulgacion de destilacion de conocimiento: el protocolo de dos etapas con cacheado offline de representaciones (cero VRAM del profesor) es un ejemplo didactico de destilacion eficiente en memoria, replicable en una unica GPU de consumo.
- Pruebas de integracion de la libreria NeuralOps: util para desarrolladores que quieran validar la carga de modelos del zoo de atenciones mediante load_pretrained_bert o load_surgeried_model antes de adoptar la libreria en proyectos mayores.
- Benchmarking de pipelines de codigo remoto: permite verificar el funcionamiento de trust_remote_code en transformers con arquitecturas modificadas, como caso de prueba de compatibilidad.
- Analisis de sentimiento a pequena escala en entornos de investigacion: con la advertencia de que su precision del 49,08 % es practicamente equivalente al azar en una tarea binaria, solo resultaria util como referencia negativa o para estudiar modos de fallo.
- Reproduccion de experimentos de destilacion: el modelo documenta tiempos, VRAM y throughput concretos, lo que facilita replicar y comparar configuraciones de hardware en estudios de eficiencia.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (BERT-base) | Estudiante previo a KD | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 49,08 % | 49,08 % |
| Perdida de validacion | 0,2428 | No disponible | 0,7012 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La ausencia de mejora tras la destilacion (delta de +0,00 %) y la perdida de validacion de 0,7012 indican que el proceso no logro transferir el rendimiento del profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (modelo de aproximadamente 110 M de parametros); en la practica, unos 0,5-1 GB incluyendo tokenizador y overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una RTX 3090 con 13.512 MB de pico.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con trust_remote_code (obligatorio por el codigo personalizado); la API NeuralOps; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF.
- Latencia y throughput: el autor reporta 1.178,4 tokens por segundo durante la destilacion en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-delta-product-attention-sst2 | ~110 M | 512 | 49,08 % | MIT | Hugging Face (codigo remoto) |
| google-bert/bert-base-uncased (profesor) | ~110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | ~66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye resultados de otros modelos en SST-2. La diferencia de rendimiento frente al profesor es de 42,55 puntos porcentuales.

## Limitaciones y advertencias

- Rendimiento practicamente aleatorio en la tarea objetivo: 49,08 % de precision en una clasificacion binaria equivale a adivinar; el modelo no es util para produccion.
- La destilacion no convergio: la perdida de validacion (0,7012) y el delta nulo frente al estudiante previo sugieren un fallo del protocolo o un numero de pasos insuficiente (10 pasos).
- Requiere codigo remoto personalizado (trust_remote_code=True) y la libreria neuralops; esto implica riesgos de seguridad y de mantenimiento a largo plazo.
- Solo ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens, insuficiente para documentos largos.
- Riesgo de alucinacion no aplicable directamente (no genera texto), pero si de clasificaciones erroneas sistematicas por el bajo rendimiento.
- Sesgos: no se documentan analisis de sesgo; al derivar de bert-base-uncased, hereda los sesgos de sus datos de preentrenamiento (BooksCorpus y Wikipedia en ingles).
- Licencia MIT permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue real.
- Sin soporte documentado para cuantizacion ni para motores de inferencia optimizados (vLLM, TGI, llama.cpp).
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos; verificar la compatibilidad con versiones actuales de transformers y neuralops.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-delta-product-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada.
