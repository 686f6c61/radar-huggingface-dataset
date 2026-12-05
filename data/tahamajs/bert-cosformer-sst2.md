# tahamajs/bert-cosformer-sst2

## Resumen

bert-cosformer-sst2 es un checkpoint de BERT-Base (110M parametros) publicado por Taha Majlesi (tahamajs) en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo cosformer, una atencion subcuadratica de complejidad efectiva O(N) u O(N log N). El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo NeuralOps Cached Representation Distillation, ejecutado en una unica NVIDIA RTX 3090 de 24 GB.

La relevancia practica del checkpoint es doble: por un lado, demuestra que es posible reemplazar la atencion cuadratica de un BERT preentrenado por una alternativa lineal manteniendo una precision de 91,51 % en SST-2 (solo 0,11 puntos por debajo del profesor bert-base-uncased, que obtiene 91,63 %); por otro, introduce un formato de serializacion modular que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto de pesos congelados de bert-base-uncased en tiempo de carga.

El modelo esta pensado como pieza de investigacion y referencia dentro del ecosistema NeuralOps (attention zoo) mas que como un clasificador de produccion generalista: su licencia MIT y su reducido peso lo hacen facil de integrar en experimentos de eficiencia, pero su alcance funcional se limita a la clasificacion de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion cosformer (subcuadratica, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110M (base BERT-Base); el repo almacena solo pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base bert-base-uncased soporta 512 tokens, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, ~55 MB) con codigo remoto (modeling_neuralops_bert.py) y carga via trust_remote_code |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased y reemplaza el mecanismo de multi-head attention estandar por cosformer en todas las capas. Cosformer es una atencion lineal que aproxima el softmax mediante una funcion de reweighting basada en coseno, lo que reduce la complejidad de O(N^2) a O(N) u O(N log N) en funcion de la implementacion. El entrenamiento se realizo en dos etapas: una primera de alineamiento de subespacio oculto (Stage 1 Subspace Hidden Alignment) y una segunda de destilacion por KL sobre logits combinada con entropia cruzada de la tarea (Stage 2 Logit KL + Task CE).

La destilacion se ejecuto con el protocolo NeuralOps Cached Representation Distillation, que cachea offline las representaciones del profesor para no asignar VRAM al modelo docente durante el entrenamiento. El resultado fueron 144 pasos de optimizacion en 47,9 segundos sobre una RTX 3090, con un throughput efectivo de 24.617,9 tokens por segundo y un pico de VRAM de 13.512 MB. El dataset de evaluacion y ajuste es la particion de validacion de SST-2 (872 muestras de clasificacion binaria), aunque la model card no detalla el volumen exacto de tokens de entrenamiento ni la composicion completa del corpus mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos de una sola frase o parrafo.
- Inferencia con atencion subcuadratica, lo que en teoria permite manejar secuencias mas largas con menor coste computacional que un BERT estandar.
- Carga modular: solo se descargan los pesos de atencion y la cabeza de clasificacion, reconstruyendo el resto desde bert-base-uncased.
- Integracion con la API NeuralOps (load_pretrained_bert, load_surgeried_model) y con transformers via AutoModelForSequenceClassification con trust_remote_code.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de resenas de producto o opiniones en ingles: el modelo devuelve una etiqueta binaria de sentimiento con una precision de 91,51 % en SST-2, adecuada para filtrado y analisis de opinion a gran escala.
- Moderacion de comentarios y deteccion de toxicidad polarizada: al ser un clasificador binario rapido, puede prefiltrar grandes volumenes de texto antes de pasar a modelos mas costosos.
- Analisis de sentimiento en pipelines de monitorizacion de marca: la atencion subcuadratica reduce el coste por token en secuencias largas, lo que facilita procesar lotes grandes en una sola GPU.
- Investigacion en eficiencia de transformers: sirve como referencia reproducible para comparar cosformer frente a softmax en tareas GLUE con un protocolo de destilacion documentado.
- Prototipado de clasificadores con requisitos de almacenamiento minimos: los ~55 MB de pesos permiten desplegar el modelo en entornos con poco espacio o en contenedores ligeros.
- Docencia y experimentacion con atencion lineal: el codigo remoto y la API NeuralOps permiten sustituir el mecanismo de atencion y observar el impacto en accuracy y latencia.
- Base para fine-tuning en dominios especificos en ingles: al partir de un BERT-Base congelado mas atencion destilada, se puede adaptar la cabeza de clasificacion a nuevas tareas binarias.

## Benchmarks y rendimiento

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (cosformer) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 91,63 % | 91,51 % | -0,11 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,3044 | Convergido |

Telemetria de entrenamiento: 144 pasos de optimizacion, 47,9 s de duracion, 24.617,9 tokens/s de throughput efectivo, 13.512 MB de VRAM pico en una RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint modular en FP16 (~55 MB de pesos de atencion mas la base BERT congelada de ~450 MB en FP32 o ~220 MB en FP16); el pico de entrenamiento documentado fue de 13.512 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con trust_remote_code, API NeuralOps (load_pretrained_bert, load_surgeried_model); no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia de inferencia; solo se documenta el throughput de entrenamiento (24.617,9 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-cosformer-sst2 | 110M (55 MB serializados) | No disponible | 91,51 % | MIT | Hugging Face |
| bert-base-uncased (profesor) | 110M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66M | 512 tokens | ~91,3 % (referencia GLUE) | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125M | 512 tokens | ~94,8 % (referencia GLUE) | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo solo realiza clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni un asistente conversacional.
- La precision se ha medido unicamente en la particion de validacion de SST-2 (872 muestras); no hay evaluacion en otros dominios ni en otras tareas GLUE.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos fuera de dominio o con ironia y sarcasmo.
- La model card no detalla sesgos demograficos, culturales o linguisticos del corpus de entrenamiento; se heredan los de bert-base-uncased y SST-2.
- La longitud de contexto efectiva no esta documentada para el checkpoint destilado; conviene asumir el limite de 512 tokens heredado del BERT base.
- Requiere trust_remote_code=True y la libreria neuralops para la carga modular; el codigo remoto debe auditarse antes de usarlo en produccion.
- El checkpoint no incluye los pesos completos de BERT: depende de la descarga de bert-base-uncased desde Hugging Face en tiempo de carga.
- La licencia MIT permite uso comercial, pero el modelo base bert-base-uncased se distribuye bajo Apache 2.0 y SST-2 tiene sus propias condiciones de uso.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-cosformer-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
