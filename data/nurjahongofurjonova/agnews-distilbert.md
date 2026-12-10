# nurjahongofurjonova/agnews-distilbert

## Resumen

`nurjahongofurjonova/agnews-distilbert` es un checkpoint de clasificación de texto publicado en Hugging Face por el usuario nurjahongofurjonova. Por el identificador y los tags del repositorio, se trata de un ajuste fino de DistilBERT (la variante destilada de BERT, descrita en el paper arXiv:1910.09700) sobre la tarea AG News, un corpus clasico de clasificacion de noticias en cuatro categorias: World, Sports, Business y Sci/Tech. El modelo devuelve una etiqueta por secuencia de entrada, no genera texto.

El repositorio contiene 66.956.548 parametros en formato safetensors y ocupa aproximadamente 0,3 GB, lo que concuerda con la arquitectura DistilBERT base (6 capas, 768 dimensiones ocultas, 12 cabezas de atencion) mas una cabeza de clasificacion. Es un modelo pequeno, pensado para inferencia rapida y despliegue en CPU o GPU de consumo, no para razonamiento general ni generacion.

La relevancia de esta ficha es limitada: la model card esta practicamente vacia (generada automaticamente, con todos los campos como "More Information Needed"), no hay descargas ni likes, y no se documentan datos de entrenamiento, hiperparametros ni resultados de evaluacion. Cualquier uso en produccion exigiria validar el modelo de forma independiente antes de confiar en sus predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilado de BERT), con cabeza de clasificacion de secuencia |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT admite como maximo 512 tokens de entrada, aunque el autor no lo documenta) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; no se publican pesos GGUF ni ONNX) |
| Idiomas soportados | no disponible (AG News es un corpus en ingles, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilacion de conocimiento a partir de BERT-base, con 66 millones de parametros, 768 dimensiones ocultas y 12 cabezas de atencion. Sobre el encoder se anade una cabeza lineal de clasificacion que, en este caso, se espera que produzca cuatro etiquetas (World, Sports, Business, Sci/Tech), aunque el autor no lo confirma en la model card.

No hay informacion sobre el procedimiento de entrenamiento: ni el numero de tokens, ni la composicion del dataset, ni si se aplico RLHF, DPO o simplemente ajuste fino supervisado con entropia cruzada. Tampoco se documentan hiperparametros, epocas, tasa de aprendizaje ni estrategia de preprocesado. El unico dato tecnico verificable es el recuento de parametros en safetensors y el tamano del repositorio.

## Capacidades

- Clasificacion de texto en una unica etiqueta por secuencia (presumiblemente cuatro clases de AG News, no confirmado por el autor).
- No genera texto: es un modelo encoder-only, por lo que no sirve para chat, resumen ni traduccion generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el corpus AG News es en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de titulares de noticias en categorias (World, Sports, Business, Sci/Tech): el modelo puede recibir un titular o un parrafo corto y devolver la etiqueta dominante, siempre que se valide previamente que las cuatro clases coinciden con las del ajuste.
- Enrutamiento de articulos en un agregador de noticias: usar la prediccion como primer filtro para enviar contenido a la seccion correspondiente, con revision humana en los casos de baja confianza.
- Etiquetado de datasets para experimentos de NLP: el modelo puede servir como baseline rapido para anotar un corpus de noticias antes de entrenar un clasificador mas especifico.
- Moderacion de contenido en un foro o CMS: clasificar entradas por tematica para aplicar reglas de publicacion o etiquetado automatico, asumiendo que las clases se limitan a las cuatro de AG News.
- Filtrado de noticias en un pipeline de monitorizacion de medios: separar noticias de tecnologia y negocios del resto para alimentar boletines o alertas internas.
- Demostracion educativa de ajuste fino de DistilBERT: el checkpoint sirve como ejemplo de como se publica un modelo de clasificacion en Hugging Face y como se carga con la libreria transformers para tareas docentes.
- Clasificacion en entornos con recursos limitados: al tener 67 millones de parametros y 0,3 GB, puede ejecutarse en CPU o en GPUs de gama baja para procesar lotes de textos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, precision ni recall, ni comparaciones con otros clasificadores sobre AG News.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (67 M de parametros x 4 bytes); en fp16, unos 0,13 GB. El overhead de activaciones es minimo para secuencias cortas.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura, aunque para este tamano la CPU suele ser suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el repo incluye el tag text-embeddings-inference), endpoints compatibles de Hugging Face, y exportacion manual a ONNX si se necesita optimizar. No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nurjahongofurjonova/agnews-distilbert | 66,9 M | no disponible (max. 512 por arquitectura) | Clasificacion AG News | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base, ajustable | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base, ajustable | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-ag-news | 110 M | 512 tokens | Clasificacion AG News | Apache 2.0 | Hugging Face |

La comparacion se limita a arquitecturas y tamanos; no hay datos de rendimiento del modelo evaluado que permitan contrastar exactitud frente a alternativas. La ventaja principal frente a BERT-base es el menor tamano y la mayor velocidad de inferencia; la desventaja es la falta de documentacion y de licencia clara.

## Limitaciones y advertencias

- La model card esta vacia: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide verificar la calidad del ajuste.
- La licencia no esta declarada, por lo que el uso comercial es incierto y requiere contactar con el autor o asumir el riesgo legal.
- No se confirma el numero ni el nombre de las clases de salida; hay que inspeccionar `config.json` antes de usarlo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas sin calibracion conocida.
- Sesgos: al derivar de BERT entrenado con corpus web en ingles, puede heredar sesgos de genero, raza o nacionalidad presentes en los datos originales; no se han documentado mitigaciones.
- Limitacion de contexto: como DistilBERT, no procesa mas de 512 tokens; textos mas largos deben truncarse o dividirse.
- Idioma: no se declara soporte multilingue; el uso en castellano no esta validado.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Para produccion, se recomienda evaluar el modelo en un conjunto de validacion propio antes de sustituir un clasificador existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nurjahongofurjonova/agnews-distilbert
- Paper de DistilBERT: https://arxiv.org/abs/1910.09700
- Documentacion de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Dataset AG News: https://huggingface.co/datasets/ag_news
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact
