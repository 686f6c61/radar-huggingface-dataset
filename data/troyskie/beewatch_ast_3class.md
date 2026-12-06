# troyskie/beewatch_ast_3class

## Resumen

beewatch_ast_3class es un modelo de clasificacion de audio obtenido mediante fine-tuning del checkpoint MIT/ast-finetuned-audioset-10-10-0.4593, un Audio Spectrogram Transformer (AST) preentrenado sobre AudioSet. Lo publica el usuario troyskie en Hugging Face y su nombre sugiere un clasificador de tres clases orientado a la monitorizacion de colmenas (deteccion de estados o eventos acusticos de abejas), aunque la model card no explicita las etiquetas ni la composicion del dataset.

El modelo resuelve una tarea acotada de clasificacion de clips de audio: recibe un espectrograma de entrada y devuelve una de tres categorias. Con 86,19 millones de parametros y un repositorio de 2,4 GB, es un modelo ligero que puede ejecutarse en hardware modesto, lo que lo hace adecuado para despliegues en el borde o en entornos con recursos limitados.

Su relevancia es practica y de nicho: demuestra como un transformer de audio preentrenado en un corpus generalista (AudioSet) puede adaptarse con pocos epochs a un dominio muy especifico (bioacustica de abejas). No obstante, la documentacion es minima: el autor no describe el dataset, las clases ni los usos previstos, y los resultados de evaluacion muestran sobreajuste a partir del primer epoch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), basado en ViT con atencion sobre parches de espectrograma |
| Parametros totales | 86.191.107 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrada de audio segmentada en ventanas tipo AudioSet, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Audio Spectrogram Transformer: un transformer tipo ViT que opera sobre parches de un espectrograma Mel en lugar de sobre parches de imagen. El checkpoint base, MIT/ast-finetuned-audioset-10-10-0.4593, fue preentrenado en AudioSet con 527 clases de eventos sonoros, lo que le confiere representaciones genericas de audio. El fine-tuning se realizo con la libreria Transformers (version 5.16.1) y PyTorch 2.11.0, generado automaticamente desde el Trainer.

Los hiperparametros documentados son: learning rate 1e-5, batch de entrenamiento y evaluacion de 16, 4 epochs, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler lineal con 10 pasos de warmup, semilla 42 y AMP nativo. El conjunto de entrenamiento tenia 208 pasos totales (52 por epoch), lo que implica un dataset muy pequeno, del orden de unos 800 ejemplos con batch 16. No se documenta la composicion del dataset, el numero de tokens de audio ni si hubo aumento de datos. No se menciona RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificacion de audio en tres clases (las etiquetas concretas no estan documentadas en la model card).
- Extraccion de caracteristicas acusticas mediante un backbone AST preentrenado en AudioSet.
- Inferencia sobre clips de audio cortos, tipicamente ventanas de unos 10 segundos en la configuracion estandar de AST.
- Integracion con el pipeline `audio-classification` de Transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni razonamiento multi-paso: es un clasificador discriminativo puro.
- Capacidades multilingues: no aplica.

## Casos de uso

- Monitorizacion acustica de colmenas: el modelo puede clasificar sonidos captados por microfonos en las colmenas para detectar estados como enjambrazon, estres o presencia de reina, integrandose en un sistema de alertas para apicultores.
- Investigacion en bioacustica: servir como clasificador base para etiquetar grandes volumenes de grabaciones de campo y reducir el trabajo manual de anotacion.
- Despliegue en el borde: con 86 millones de parametros, puede ejecutarse en dispositivos como Raspberry Pi o mini-PC con aceleracion basica, permitiendo monitorizacion continua sin conexion a la nube.
- Prototipado rapido de clasificadores de audio especificos: el flujo de fine-tuning sobre AST documentado aqui es replicable para otros dominios acusticos con pocos datos.
- Filtrado previo en pipelines de analisis: usar el modelo como primera etapa para descartar segmentos de audio irrelevantes antes de un analisis mas costoso.
- Educacion y demostraciones: ejemplo didactico de fine-tuning de un transformer de audio con el Trainer de Transformers y evaluacion con metricas macro.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss | 0,7238 |
| Accuracy | 0,7473 |
| Macro Precision | 0,7277 |
| Macro Recall | 0,7249 |
| Macro F1 | 0,7245 |

Evolucion por epoch segun la model card:

| Epoch | Training loss | Validation loss | Accuracy | Macro F1 |
|---|---|---|---|---|
| 1 | 0,2769 | 0,4908 | 0,7903 | 0,7707 |
| 2 | 0,0770 | 0,5907 | 0,7527 | 0,7177 |
| 3 | 0,0212 | 0,6870 | 0,7419 | 0,7223 |
| 4 | 0,0075 | 0,7265 | 0,7473 | 0,7245 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos; en fp16 unos 0,17 GB, mas activaciones y buffers de audio.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion: T4, L4 o A10G para throughput alto; A100/H100 no son necesarios.
- Despliegue posible con el pipeline de Transformers, TorchServe, ONNX Runtime o exportacion a TensorRT; no hay soporte nativo documentado para vLLM o llama.cpp (no aplica a clasificacion de audio).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la longitud de los clips.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beewatch_ast_3class | 86,2 M | Clasificacion de audio (3 clases) | no disponible | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~87 M | Clasificacion de audio (527 clases) | ventanas AudioSet | BSD-3-Clause | Hugging Face |
| BEATs (Microsoft) | ~90 M | Clasificacion de audio general | ventanas AudioSet | MIT | GitHub / Hugging Face |

La comparacion directa con alternativas especificas de monitorizacion de colmenas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste evidente: la loss de validacion aumenta de 0,49 en el epoch 1 a 0,73 en el epoch 4 mientras la de entrenamiento cae a 0,0075; el mejor checkpoint es probablemente el del primer epoch.
- Dataset de entrenamiento no documentado: se desconoce el numero de ejemplos, la procedencia del audio, las etiquetas y si hay desbalance de clases.
- Riesgo de alucinacion: en un clasificador se traduce en falsos positivos y negativos; con un F1 macro de 0,72, aproximadamente un 25-28 % de los casos se clasifican mal.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no puede evaluarse el sesgo hacia determinadas condiciones acusticas, especies o entornos de grabacion.
- Limitaciones de idioma: no aplica, pero si de dominio: el modelo solo es valido para el tipo de audio con el que se entreno.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion y sin endoso; no obstante, el modelo base MIT/ast-finetuned-audioset-10-10-0.4593 debe verificarse por separado.
- Documentacion insuficiente para produccion: la model card indica "More information needed" en descripcion, usos previstos y datos de entrenamiento.
- Sin garantias de robustez ante ruido de fondo, cambios de microfono o condiciones de grabacion distintas a las del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/troyskie/beewatch_ast_3class
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Paper del Audio Spectrogram Transformer: https://arxiv.org/abs/2104.01778
- Repositorio oficial de AST: https://github.com/YuanGongND/ast
- AudioSet: https://research.google.com/audioset/
