# SaroeaSaab/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un clasificador de texto binario obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`, publicado por el usuario SaroeaSaab en Hugging Face. El nombre indica que el modelo esta entrenado para distinguir entre texto relacionado con comida y texto no relacionado con comida, aunque la model card no documenta el dataset ni las etiquetas de forma explicita.

Se trata de un modelo encoder pequeno (unos 67 millones de parametros) orientado a clasificacion de secuencias cortas, con una ventana de contexto de 512 tokens heredada de DistilBERT. Su relevancia es practica mas que de investigacion: sirve como ejemplo reproducible de ajuste fino con `Trainer` y como componente ligero para filtrado o enrutado de contenido en pipelines de datos.

Los resultados declarados en la model card son Loss 0.0004 y Accuracy 1.0 en el conjunto de evaluacion, pero con solo 70 pasos de entrenamiento y un dataset de tamano desconocido, por lo que deben interpretarse con cautela y no como rendimiento generalizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; 512 tokens en DistilBERT base |
| Tipos de cuantizacion | no disponible (safetensors en fp32; cuantizacion int8 via dinamica de PyTorch, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de DistilBERT, un transformer encoder destilado de BERT que reduce el numero de capas de 12 a 6 y elimina la prediccion de siguiente frase y el entrenamiento posicional, manteniendo una cabecera de clasificacion de secuencias. No utiliza mecanismos MoE, atencion lineal ni decodificacion especulativa.

El entrenamiento se realizo con la libreria `Trainer` de Transformers, con los siguientes hiperparametros: learning rate 1e-4, batch size de entrenamiento y evaluacion de 32, semilla 42, optimizador AdamW con betas (0.9, 0.999), scheduler lineal y 10 epocas. El registro de entrenamiento muestra 70 pasos totales (7 por epoca), lo que implica un conjunto de entrenamiento muy pequeno. La loss de entrenamiento desciende de 0.3974 a 0.0005 y la validation loss de 0.0655 a 0.0004. No se documenta si hubo RLHF, DPO, entrenamiento contrastivo ni composicion del dataset.

## Capacidades

- Clasificacion de texto binaria (etiquetas food / not food segun el nombre del modelo).
- Clasificacion de secuencias cortas en ingles, dado que la base es `distilbert-base-uncased`.
- Inferencia ligera compatible con la pipeline `text-classification` de Transformers.
- Compatible con Text Embeddings Inference y endpoints_compatible, lo que permite despliegue como servicio.
- Soporte de `tool calling`: no disponible.
- Razonamiento multi-paso y comportamiento de agente: no disponible (el modelo no genera texto libre de forma fiable para planeamiento).
- Capacidades multilingues: no documentadas.
- Vision, audio, modo thinking: no disponible.

## Casos de uso

- Filtrado de menus y catalogos: el modelo puede clasificar entradas de texto como pertenecientes o no a categorias gastronomicas, util para normalizar datos de restaurantes o agregadores.
- Moderacion de contenido: como clasificador binario rapido, puede enrutar publicaciones o titulares a una cola de revision cuando el contenido trata sobre comida.
- Deteccion de tematica en feeds sociales: al ser un encoder pequeno, es adecuado para clasificar grandes volumenes de tweets o titulares en tiempo casi real sin GPU de gran tamano.
- Enrutado de consultas en un chatbot: actua como filtro previo que decide si una pregunta del usuario debe enviarse al modulo de recetas o al modulo general.
- Etiquetado de datasets debiles: permite preetiquetar textos para construir un corpus mayor que luego se revise manualmente.
- Componente en pipelines de busqueda: como clasificador de reranking sobre candidatos obtenidos de un motor de busqueda, porque la inferencia en CPU es muy rapida.
- Monitorizacion de menciones de marca en redes: detecta menciones relacionadas con alimentacion para activar alertas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del autor, provenientes del proceso de entrenamiento con `Trainer`:

| Metrica | Valor |
|---|---|
| Validation loss | 0.0004 |
| Accuracy | 1.0 |
| Pasos totales | 70 (7 por epoca, 10 epocas) |
| Train loss final | 0.0005 |
| Train loss inicial | 0.3974 |

El model-index del autor no incluye resultados de benchmarks publicos (MMLU, GLUE, SST-2, etc.). No se reportan resultados en datasets estandar, y la accuracy de 1.0 es practicamente con seguridad debida a un conjunto de evaluacion muy pequeno o demasiado simple.

## Requisitos de hardware

- VRAM estimada: en precision completa fp32, el modelo de 67 millones de parametros ocupa aproximadamente 260 MB de memoria, mas el overhead de activaciones; con secuencias de 512 tokens el pico ronda 0.5-0.8 GB.
- En int8 con cuantizacion dinamica (PyTorch), se puede bajar a unos 150-200 MB de huella.
- GPU recomendada: RTX 3060, RTX 4090, A10, T4; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluso en integradas si se usa CPU; no es necesario un equipo dedicado.
- Opciones de despliegue: Transformers con pipeline, vLLM (no, es encoder), llama.cpp (no es formato GGUF), Ollama (no es estandar en Ollama), Text Embeddings Inference (compatible segun tags), inferencia en CPU con PyTorch u ONNX.
- Latencia y throughput: no disponibles en la ficha. En CPU con batch pequeno, es habitual del orden de decenas de milisegundos por ejemplo; no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (finetune DistilBERT food) | 67 M | 512 (base) | Clasificacion food/not food | apache-2.0 | Hugging Face |
| distilbert-base-uncased | 67 M | 512 | LM enmascarado / base | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | LM enmascarado / base | apache-2.0 | Hugging Face |
| RoBERTa-base | 125 M | 514 | LM enmascarado / base | MIT | Hugging Face |

No se dispone de resultados comparativos de benchmarks para este modelo frente a esas alternativas; las cifras de parametros y contexto son las conocidas de las arquitecturas base. Los modelos comparables estan orientados a tareas de clasificacion general, mientras que este modelo solo es especifico para la tarea food/not food.

## Limitaciones y advertencias

- Sesgos: no se documenta el origen del dataset, por lo que no se puede evaluar el sesgo de etiquetas ni la distribucion de clases.
- Riesgo de alucinacion: al ser un clasificador discriminatorio, no genera texto y no alucina articulos completos, pero puede confundir categorias con clases ambiguas (por ejemplo, "bebida", "receta") y producir falsos positivos o negativos.
- Limitaciones de contexto: la ventana de 512 tokens trunca textos largos; no sirve para analisis de documentos extensos.
- Limitaciones de idioma: la base es inglesa no-case-sensitive; el rendimiento en castellano no esta demostrado y no se garantiza.
- Accuracy de 1.0 con loss 0.0004 en un entrenamiento de 70 pasos sugiere un conjunto de evaluacion pequeno o trivial; no debe generalizarse a produccion sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso y se atribuya.
- La model card esta generada automaticamente y carece de descripcion de dataset, etiquetas y limitaciones; el modelo no deberia usarse en produccion critica sin auditoria.
- No se declara que haya sido validado frente a ataques de adversarios o textos ofensivos.

## Enlaces

- Hugging Face: https://huggingface.co/SaroeaSaab/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Papel original de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de Transformers para clasificacion de secuencias: https://huggingface.co/docs/transformers/tasks/sequence_classification
