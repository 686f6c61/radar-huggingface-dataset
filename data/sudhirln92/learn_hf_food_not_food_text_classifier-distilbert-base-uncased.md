# sudhirln92/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`sudhirln92/learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario sudhirln92 en Hugging Face. La tarea inferida del nombre del repositorio es distinguir entre textos que tratan sobre comida ("food") y textos que no ("not food"), aunque la model card no documenta el conjunto de datos ni la definicion formal de las etiquetas.

Se trata de un modelo pequeno (66.955.010 parametros, unos 0,5 GB de repositorio) pensado para inferencia rapida y de bajo coste en CPU o GPU modestas. La model card es la generada automaticamente por el `Trainer` de Transformers y no incluye descripcion, datos de entrenamiento ni usos previstos, por lo que la mayor parte de la informacion operativa debe considerarse no disponible.

Su relevancia es limitada y de caracter didactico: es un ejemplo de pipeline de fine-tuning de clasificacion con DistilBERT, con licencia Apache 2.0 y compatible con Text Embeddings Inference y endpoints de Hugging Face. No debe confundirse con un modelo generativo ni con un modelo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite 512 tokens de entrada como maximo arquitectonico) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado en ingles, `uncased`; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert/distilbert-base-uncased`, un encoder Transformer de 6 capas y 66 millones de parametros obtenido por destilacion de BERT base. La cabeza de clasificacion es la estandar de `DistilBertForSequenceClassification` con dos etiquetas, segun la tarea de clasificacion binaria que sugiere el nombre del repositorio.

Los hiperparametros declarados en la model card son: learning rate 1e-4, batch de entrenamiento y evaluacion de 32, 10 epocas, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. El entrenamiento se ejecuto con Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. El numero de pasos registrado es de 70 en total (7 pasos por epoca), lo que implica un conjunto de entrenamiento muy pequeno, del orden de 224 ejemplos con batch 32. No se documenta la composicion del dataset, el numero de tokens vistos ni si hubo validacion cruzada o aumento de datos. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion de texto binaria (dos clases) sobre secuencias cortas, presumiblemente "food" frente a "not food".
- Inferencia de embeddings contextuales de DistilBERT, reutilizables para otras tareas de clasificacion o similitud si se trunca la cabeza.
- Ejecucion rapida en CPU: 66 millones de parametros permiten latencias de milisegundos por muestra en hardware convencional.
- Compatibilidad con `transformers`, `text-embeddings-inference` y endpoints compatibles de Hugging Face.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue no declarada; el modelo base es en ingles y el vocabulario `uncased` esta orientado a ese idioma.

## Casos de uso

- Filtrado de contenidos en un foro o red social: clasificar titulos o comentarios cortos para enrutar los que hablan de comida a una seccion de recetas y el resto a otras categorias, aprovechando el bajo coste por inferencia.
- Moderacion de resenas de productos alimentarios: separar resenas que describen el producto de las que tratan temas ajenos (envio, atencion al cliente) antes de pasarlas a un analizador de sentimiento especifico.
- Etiquetado previo en un pipeline de datos: usar el modelo como pre-etiquetador de un corpus no anotado y reservar la revision humana para los casos de baja confianza, dado que el modelo es barato de ejecutar en lote.
- Enrutado en un sistema RAG: clasificar la consulta del usuario para decidir si debe recuperarse documentacion de un indice de recetas o de otro indice tematico, como paso previo a un modelo generativo mayor.
- Prototipado academico y docencia: ejemplo reproducible de fine-tuning de DistilBERT con `Trainer`, util para ensenar el flujo completo de entrenamiento, evaluacion y publicacion en Hugging Face.
- Deteccion de spam tematico en formularios: descartar envios que no corresponden al dominio de un sitio web de gastronomia antes de almacenarlos en base de datos.
- Servicio de inferencia ligero: desplegar en contenedores pequenos o funciones serverless con `text-embeddings-inference`, donde el limite de memoria es restrictivo y un modelo de 0,5 GB encaja sin GPU.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion. El `model-index` no contiene resultados formales (lista vacia), por lo que estos datos proceden unicamente de la tabla de entrenamiento del autor.

| Metrica | Valor declarado |
|---|---|
| Loss de evaluacion (epoca 10) | 0,0005 |
| Accuracy de evaluacion (epoca 10) | 1,0 |
| Loss de entrenamiento (epoca 10) | 0,0007 |
| Loss de evaluacion (epoca 1) | 0,0677 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, HumanEval, GSM8K u otros) en la informacion disponible. El accuracy de 1,0 desde la primera epoca, junto con 70 pasos totales de entrenamiento, es consistente con un conjunto de evaluacion muy pequeno y probablemente no representativo; no debe interpretarse como una estimacion fiable de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos, en torno a 0,5-1 GB contando activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,14 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Funciona en CPU sin problemas; es el escenario recomendado para este tamano de modelo.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference`, endpoints de Hugging Face. No hay pesos GGUF publicados, por lo que `llama.cpp` y `Ollama` requeririan conversion manual y no estan soportados oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en lote sobre CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | no disponible (512 max. arquitectonico) | Clasificacion binaria food/not food | apache-2.0 | Hugging Face, 27 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base, enmascarado y embeddings | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Modelo base | apache-2.0 | Hugging Face |
| Modelos de clasificacion zero-shot (p. ej. basados en NLI) | variable | variable | Clasificacion sin entrenamiento especifico | variable | Hugging Face |

La comparacion de rendimiento con alternativas no esta disponible: no hay benchmarks publicados ni resultados del `model-index` que permitan situar este fine-tuning frente a otros clasificadores. Frente a un clasificador zero-shot, la ventaja es el coste de inferencia; la desventaja es la ausencia de documentacion sobre el dataset y la imposibilidad de saber si generaliza fuera de la distribucion de entrenamiento.

## Limitaciones y advertencias

- La model card no documenta el dataset, las etiquetas exactas ni los usos previstos; la semantica de "food" y "not food" es una inferencia a partir del nombre del repositorio.
- El accuracy de 1,0 con 70 pasos de entrenamiento sugiere un conjunto de evaluacion minimo y posible fuga de datos o solapamiento entre entrenamiento y evaluacion; no es evidencia de calidad.
- Riesgo alto de sobreajuste y de mala generalizacion fuera del dominio de entrenamiento.
- No hay informacion sobre sesgos; al derivar de BERT entrenado en textos web en ingles, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Capacidad multilingue no declarada; el rendimiento en castellano es desconocido y probablemente pobre con un tokenizador `uncased` en ingles.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Solo 27 descargas y 0 likes: no hay validacion por parte de la comunidad ni informes de uso en produccion.
- No hay pesos GGUF ni quantizaciones publicadas; el despliegue en herramientas tipo Ollama requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhirln92/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentacion de Transformers para clasificacion de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
