# tahamajs/bert-flash-attention3-fp8-sst2

## Resumen
`tahamajs/bert-flash-attention3-fp8-sst2` es una variante destilada de `bert-base-uncased` (110 millones de parametros) publicada por Taha Majlesi (Hoosha AI) en la que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `flash_attention3_fp8` de la libreria NeuralOps, con complejidad efectiva subcuadratica $O(N)$ o $O(N \log N)$. El modelo esta ajustado especificamente para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE en ingles.

Su relevancia practica no reside en la tarea, sino en el formato de publicacion: el repositorio almacena unicamente los pesos de atencion destilados y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y un shim de codigo remoto reconstruye los pesos base congelados de `bert-base-uncased` en tiempo de carga. Esto reduce la huella de descarga frente a los ~450 MB del checkpoint completo y permite intercambiar mecanismos de atencion sin redistribuir el modelo entero.

Los resultados reportados por el autor son 92,78 % de exactitud en la particion de validacion de SST-2 (872 ejemplos), frente al 91,63 % del profesor `bert-base-uncased`, una mejora de +1,15 puntos conseguida con destilacion de representaciones cacheada en una unica RTX 3090 (24 GB). El modelo tiene apenas 41 descargas y 0 "likes" en el momento de la consulta, por lo que debe considerarse un artefacto experimental de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `flash_attention3_fp8` subcuadratica en lugar de MHA softmax cuadratico |
| Parametros totales | 110 M (base `bert-base-uncased`); pesos de atencion y cabeza de clasificacion en el repo: no disponible en numero exacto, fichero de ~55 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo hereda la de BERT-Base, 512 tokens, pero la model card no lo declara explicitamente) |
| Tipos de cuantizacion | FP16 para los pesos de atencion (`attention_only_fp16`); base en precision original de `bert-base-uncased`; no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, solo atencion y cabeza de clasificacion, ~55 MB) mas codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased`, un encoder transformer de 12 capas con 110 millones de parametros y atencion softmax multicabezal de coste cuadratico. En esta version, los bloques de atencion se reemplazan por el mecanismo `flash_attention3_fp8`, que segun el autor ofrece una complejidad operativa efectiva subcuadratica ($O(N)$ o $O(N \log N)$). El resto de la pila BERT permanece congelado y se inicializa al vuelo desde el checkpoint original; solo se almacenan y aplican los parametros de atencion destilados y la cabeza de clasificacion.

El entrenamiento utiliza el protocolo "NeuralOps Cached Representation Distillation": destilacion de representaciones con cacheado offline de las activaciones del profesor, lo que evita asignar VRAM al modelo profesor durante el ajuste. Segun la model card, la ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 de 24 GB en un nodo del cluster HPC de Sharif, con 226 pasos de optimizacion repartidos en dos fases (alineamiento de subespacio de estados ocultos en la fase 1, y KL de logits mas entropia cruzada de tarea en la fase 2), una duracion total de 47,4 s, un throughput efectivo de 39.076,1 tokens/s y un pico de VRAM de 13.512 MB. No se especifica el numero exacto de tokens de entrenamiento, la composicion completa del dataset mas alla de SST-2/GLUE, ni si se emplearon tecnicas de RLHF o DPO (irrelevantes en un encoder de clasificacion, pero no documentadas).

## Capacidades
- Clasificacion de secuencias de texto en ingles: tarea binaria de analisis de sentimiento (SST-2, etiquetas 0 = negativo, 1 = positivo).
- Encoder bidireccional de proposito general heredado de `bert-base-uncased`, reutilizable para extraccion de representaciones y fine-tuning en otras tareas de comprension de lenguaje.
- Carga modular mediante `trust_remote_code=True` en `transformers` (`AutoModelForSequenceClassification`) y mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Integracion con la API universal `neuralops.hub.load_surgeried_model` para carga en una linea.
- No dispone de generacion de texto, razonamiento generativo, tool calling, function calling, capacidades de agente, vision, audio ni modo "thinking".
- Capacidad multilingue limitada al ingles (heredada del vocabulario y los datos de `bert-base-uncased`).

## Casos de uso
- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve probabilidad binaria de sentimiento directamente con la cabeza de clasificacion; su tamano (110 M) permite ejecutarlo por CPU a bajo coste en pipelines de batch.
- Filtrado previo de datos para entrenamiento de modelos generativos: clasificar grandes corpus en ingles por polaridad antes de seleccionar subconjuntos positivos o negativos, aprovechando que el checkpoint completo son ~55 MB mas la base.
- Moderacion ligera de comentarios en foros en ingles: detectar tono negativo como senal auxiliar de un clasificador combinado, con latencia baja en GPU de consumo.
- Investigacion en mecanismos de atencion subcuadraticos: comparar el comportamiento de `flash_attention3_fp8` frente a MHA estandar reutilizando exactamente los mismos pesos base congelados, gracias al formato "attention-only" del repositorio.
- Docencia y prototipado: ejemplo reproducible de destilacion con cacheado offline de representaciones, cuyo coste computacional documentado (47,4 s y 13,5 GB de VRAM en una RTX 3090) es asequible en un laboratorio pequeno.
- Benchmark interno de cuantizacion y serializacion modular: servir de referencia para evaluar si el esquema de pesos solo-atencion reduce tiempo de descarga y despliegue frente a un checkpoint BERT completo en un entorno con ancho de banda limitado.

## Benchmarks y rendimiento

Evaluacion declarada en la particion de validacion de GLUE SST-2 (872 ejemplos binarios):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`flash_attention3_fp8`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 91,63 % | 92,78 % | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2560 | convergido |

No se han publicado resultados de benchmark adicionales (MMLU, HumanEval, GSM8K o equivalentes) en la informacion disponible; el modelo es un encoder de clasificacion, por lo que muchas de esas pruebas no son aplicables.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint descargado ocupa ~55 MB, pero la carga completa requiere instanciar `bert-base-uncased` (110 M de parametros, ~440 MB en FP32 o ~220 MB en FP16), por lo que la huella en memoria ronda 0,5-1 GB incluyendo activaciones de batch pequeno.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; el autor valida en una NVIDIA GeForce RTX 3090 (24 GB), pero ese hardware se refiere al entrenamiento, no a la inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida) y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (modulo `bert_zoo` o `load_surgeried_model`). No se documenta soporte para vLLM, TGI, llama.cpp, Ollama ni ONNX, y al tratarse de un encoder de clasificacion con la capa de atencion reemplazada por codigo remoto, la compatibilidad con esos runtimes es dudosa.
- Latencia y throughput: no se reportan mediciones de inferencia. El unico dato de rendimiento publicado es el del entrenamiento: 39.076,1 tokens/s y 47,4 s totales en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| `tahamajs/bert-flash-attention3-fp8-sst2` | 110 M (base BERT-Base) | 512 (heredado, no declarado) | 92,78 % (validacion, 872 ejemplos) | MIT | Hugging Face, requiere `trust_remote_code` y la libreria `neuralops`; 41 descargas |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % segun la model card | Apache 2.0 | Referencia oficial de Google; sin cabeza de SST-2, necesita fine-tuning |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 (heredada de BERT) | Checkpoint clasico de la comunidad para SST-2 |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Modelo compacto ampliamente usado para sentimiento en ingles |

La comparacion con los dos ultimos modelos no se puede cerrar con datos de rendimiento porque la informacion disponible no incluye sus metricas; las cifras de SST-2 del modelo analizado proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias
- Sesgos: hereda los sesgos del corpus de preentrenamiento de `bert-base-uncased` (texto web en ingles, mayoritariamente estadounidense); la model card no documenta evaluaciones de sesgo ni de toxicidad.
- Alucinacion: al ser un clasificador, el riesgo se traslada a falsos positivos y negativos; no se reportan metricas por clase, matriz de confusion ni calibracion prospectiva mas alla de la entropia cruzada de validacion (0,2560, superior a la del profesor, lo que sugiere menor confianza calibrada pese a la mayor exactitud).
- Limitaciones de contexto e idioma: solo ingles y, previsiblemente, 512 tokens de longitud maxima; las secuencias mas largas se truncan.
- Dato de evaluacion debil: 92,78 % se mide sobre la particion de validacion de SST-2 (872 ejemplos), no sobre el test set oficial de GLUE, por lo que no es directamente comparable con cifras publicadas de test.
- Restricciones de licencia: MIT, permisiva y apta para uso comercial; no obstante, la model card indica que el codigo remoto se carga desde el repositorio, ejecutado con `trust_remote_code=True`, con el riesgo de seguridad que implica auditar y fijar una revision concreta del commit.
- Dependencia externa: la carga depende de la libreria `neuralops` y de `bert-base-uncased` descargado por separado; sin esa libreria o sin acceso al hub, el shim no funciona. El tamaño real del despliegue no es de 55 MB, sino 55 MB mas la base BERT completa.
- Madurez: 41 descargas y 0 "likes", creado en noviembre de 2026, sin otros usuarios que hayan validado resultados; los datos de entrenamiento y benchmark son autocertificados por el autor.
- Ambiguedad tecnica: la model card describe la atencion como subcuadratica $O(N)$ o $O(N \log N)$ pero no publica mediciones de latencia o memoria frente a MHA para verificar esa ganancia, y el nombre `fp8` no se corresponde con el formato real de los pesos publicados (FP16).

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/bert-flash-attention3-fp8-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
