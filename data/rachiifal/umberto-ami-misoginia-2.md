# Rachiifal/umberto-AMI-misoginia-2

## Resumen

Umberto-AMI-misoginia-2 es un modelo de clasificacion de texto en castellano obtenido mediante fine-tuning de Musixmatch/umberto-commoncrawl-cased-v1, un encoder tipo RoBERTa entrenado sobre Common Crawl en espanol. Lo publica el usuario Rachiifal en Hugging Face como modelo derivado de la libreria `transformers` y orientado a la deteccion de misoginia en textos.

El modelo cuenta con 110.623.490 parametros y se distribuye en formato safetensors, con un tamano de repositorio de 2,7 GB. Su relevancia actual es limitada: se trata de un experimento de fine-tuning reciente (creado y actualizado el 29 de diciembre de 2026) con cero descargas y cero likes, sin licencia declarada, sin idiomas declarados y con una model card generada automaticamente por el Trainer que deja sin documentar la descripcion, los usos previstos y el conjunto de datos de entrenamiento.

A pesar de esa falta de documentacion, el autor reporta metricas de evaluacion concretas: accuracy de 0,9112 y F1 de 0,9016 sobre un conjunto de evaluacion cuyo origen no se especifica. Es importante tratar esas cifras con cautela, ya que no se detalla la composicion del dataset ni el procedimiento de particion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (familia UmBERTo, `camembert` en los tags del Hub) |
| Parametros totales | 110.623.490 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base UmBERTo suele usar 512 tokens, pero no se declara en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | No disponibles (el modelo base esta entrenado sobre corpus en espanol, pero la model card no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Musixmatch/umberto-commoncrawl-cased-v1 |
| Tamano del repositorio | 2,7 GB |
| Libreria | transformers |
| Tags adicionales | text-embeddings-inference, endpoints_compatible, generated_from_trainer |

## Arquitectura y entrenamiento

El modelo parte de Musixmatch/umberto-commoncrawl-cased-v1, un encoder de la familia RoBERTa entrenado sobre textos en espanol extraidos de Common Crawl y con distincion de mayusculas y minusculas (`cased`). Sobre esa base se ha aplicado un fine-tuning supervisado para clasificacion de texto, con una cabeza de clasificacion binaria o multiclase cuyo numero de etiquetas no se detalla en la informacion disponible.

Los hiperparametros reportados en la model card son: learning rate de 2e-05, batch de entrenamiento de 16, batch de evaluacion de 32, semilla 42, optimizador AdamW (`ADAMW_TORCH_FUSED`) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 74 pasos de warmup y 3 epocas. El entrenamiento alcanzo el paso 744. No se documenta el conjunto de datos empleado (la model card indica "None dataset"), ni el numero de tokens, ni si hubo tecnicas de RLHF o DPO (poco habituales en modelos encoder de clasificacion). Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto en un unico paso: el pipeline declarado es `text-classification`, sin generacion de texto.
- Deteccion de contenido etiquetado como misoginia, segun el nombre del modelo; las clases exactas y su definicion no estan documentadas.
- Procesamiento de texto en espanol con distincion de mayusculas y minusculas, heredada del modelo base.
- Compatibilidad con `text-embeddings-inference` y con endpoints del Hub, segun los tags.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Moderacion de comentarios en plataformas: el modelo puede puntuar automaticamente publicaciones y comentarios para marcar posibles casos de misoginia antes de la revision humana, aprovechando que es un clasificador compacto de 110 millones de parametros.
- Filtrado previo en foros y comunidades: integrar el modelo como primer nivel de triaje en un pipeline de moderacion, derivando solo los casos dudosos a revision manual.
- Investigacion en ciencias sociales y NLP: etiquetar corpus de texto en espanol para estudios sobre discurso de odio y sesgos de genero, siempre que se valide el etiquetado contra un conjunto anotado propio.
- Analisis de redes sociales: procesar lotes de publicaciones para cuantificar la prevalencia de mensajes misoginos en un periodo o comunidad concretos.
- Deteccion de toxicidad en sistemas de atencion al cliente: clasificar transcripciones o mensajes entrantes para activar protocolos de escalado.
- Servicio de inferencia ligero: desplegar el modelo con `text-embeddings-inference` o endpoints del Hub para clasificacion en linea de baja latencia en un servicio interno.

## Benchmarks y rendimiento

La model card declara metricas de evaluacion y resultados por epoca durante el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

| Epoca | Paso | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 248 | 0.2753 | 0.8854 | 0.8738 |
| 2.0 | 496 | 0.2595 | 0.9054 | 0.8929 |
| 3.0 | 744 | 0.2919 | 0.9112 | 0.9016 |

Resultados finales declarados en la model card: Loss 0.2919, Accuracy 0.9112, F1 0.9016. El `model-index` del autor aparece vacio (`results: []`). No se compara con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos (110,6 M de parametros x 4 bytes), mas activaciones y overhead; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16: unos 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) es suficiente; tambien A100/H100 si se despliega a gran escala, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y tambien en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` y endpoints del Hub, segun los tags; no se declaran pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rachiifal/umberto-AMI-misoginia-2 | 110,6 M | No disponible | Clasificacion de texto (misoginia) | No disponible | Hugging Face, 0 descargas |
| Musixmatch/umberto-commoncrawl-cased-v1 | ~110 M | No disponible en esta ficha | Modelo base encoder en espanol | No disponible en esta ficha | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens (referencia habitual) | Modelo base encoder en espanol | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el conjunto de datos de entrenamiento, las clases del clasificador ni los usos previstos.
- No se declara licencia, lo que impide usar el modelo en produccion comercial sin aclaracion previa del autor.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente en un dominio sensible como la deteccion de misoginia.
- Las metricas reportadas (accuracy 0,9112, F1 0,9016) provienen de un conjunto de evaluacion no descrito; su representatividad es desconocida.
- El modelo se ha entrenado con 3 epocas y un batch pequeno; la validation loss empeora en la tercera epoca (0,2919 frente a 0,2595 en la segunda) pese a mejorar accuracy y F1, lo que sugiere posible sobreajuste.
- Sin garantias de robustez ante variantes ortograficas, argot o contextos ironicos.
- El repositorio tiene 2,7 GB para un modelo de 110 millones de parametros, lo que indica artefactos de entrenamiento adicionales (checkpoints, optimizador) que conviene revisar antes de descargar.
- El modelo no tiene descargas ni validacion de la comunidad (0 descargas, 0 likes); debe considerarse un experimento no contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/Rachiifal/umberto-AMI-misoginia-2
- Modelo base: https://huggingface.co/Musixmatch/umberto-commoncrawl-cased-v1
