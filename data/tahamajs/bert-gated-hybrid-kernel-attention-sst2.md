# tahamajs/bert-gated-hybrid-kernel-attention-sst2

## Resumen

`tahamajs/bert-gated-hybrid-kernel-attention-sst2` es un checkpoint experimental derivado de `google-bert/bert-base-uncased` en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `gated_hybrid_kernel_attention` de la libreria NeuralOps. Lo publica Taha Majlesi (Hoosha AI) dentro de un "Attention Zoo" orientado a estudiar mecanismos de atencion subcuadraticos ($O(N)$ u $O(N \log N)$) sobre arquitecturas BERT preentrenadas.

El modelo esta ajustado y destilado para clasificacion binaria de sentimiento sobre GLUE SST-2, con un protocolo de destilacion de representaciones en cache que no requiere asignar VRAM al modelo profesor durante el entrenamiento. El repositorio publica unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), de modo que el shim de codigo remoto (`modeling_neuralops_bert.py`) reconstruye los pesos congelados de `bert-base-uncased` al cargar.

Su relevancia es metodologica mas que de rendimiento: demuestra un flujo reproducible para intercambiar mecanismos de atencion en BERT y evaluarlos en GLUE, aunque la precision reportada en SST-2 (51,38 %, equivalente a azar en un problema binario) indica que el ajuste no ha convergido a un clasificador utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `gated_hybrid_kernel_attention` en las 12 capas (sustituye la MHA softmax cuadratica) |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena atencion + cabeza de clasificacion en ~55 MB FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base; sin dato explicito en la model card) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 (`attention_only_fp16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion modular solo de atencion + cabeza), carga con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza en todas las capas el bloque de multi-head attention estandar de complejidad $O(N^2)$ por `gated_hybrid_kernel_attention`, una variante con escalado subcuadratico efectivo $O(N)$ u $O(N \log N)$ que combina un kernel de atencion con compuertas. Los pesos base de BERT permanecen congelados; solo se entrenan los pesos de atencion y el adaptador de tarea.

El entrenamiento se realizo con el "NeuralOps Cached Representation Distillation Protocol": las representaciones del profesor (`bert-base-uncased`) se cachean offline para no reservar memoria del profesor en GPU. El proceso consta de Stage 1 (alineamiento de subespacio de estados ocultos) y Stage 2 (KL sobre logits + entropia cruzada de la tarea), con 132 pasos de optimizacion, 53,9 s de duracion total, throughput de 20 065,3 tokens/s y un pico de VRAM de 23 021 MB sobre una NVIDIA GeForce RTX 3090 de 24 GB. No se informa del numero de tokens usados ni de la composicion del dataset de destilacion mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) via `AutoModelForSequenceClassification`.
- Evaluada sobre GLUE SST-2 (split de validacion, 872 ejemplos).
- Carga modular: pesos de atencion en `safetensors` con reconstruccion en tiempo de ejecucion de la base BERT congelada.
- Mecanismo de atencion subcuadratico: el objetivo de diseno es reducir el coste asintotico respecto a la atencion cuadratica.
- Sin capacidades de generacion de texto, tool calling, agentes, vision ni audio.
- No se reportan capacidades multilingues (solo ingles).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en mecanismos de atencion subcuadraticos: el checkpoint sirve como elemento del Attention Zoo para comparar `gated_hybrid_kernel_attention` frente a MHA en una linea base BERT, intercambiando pesos de atencion sin reinstanciar toda la arquitectura.
- Validacion de pipelines de destilacion con representaciones cacheadas: el protocolo permite reproducir la alineacion profesor-estudiante en una unica RTX 3090, lo que resulta util para reproducibilidad de experimentos academicos.
- Pruebas de integracion con la libreria NeuralOps: sirve para verificar la API `load_pretrained_bert` / `load_surgeried_model` y el shim `trust_remote_code` en un entorno de desarrollo antes de trasladar el flujo a otros checkpoints.
- Benchmarking de complejidad asintotica: instrumentar la implementacion en secuencias largas para medir el escalado real de latencia y memoria frente a $O(N^2)$ en BERT estandar.
- Docencia y estudio del efecto de la destilacion sobre tareas GLUE: el checkpoint documenta un caso de estudio con delta de precision de 0,00 puntos tras KD respecto al estudiante previo al ajuste, util como ejemplo de no convergencia.
- Base para experimentos de ajuste posterior: al cargar solo los pesos de atencion sobre la base congelada, se puede partir de este estado y reentrenar con mas pasos o mas datos si se busca converger a un clasificador de sentimiento util.
- No se recomienda su uso en atencion al cliente, moderacion de contenido ni clasificacion de sentimiento en produccion: la precision de 51,38 % en SST-2 es equivalente a azar.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`gated_hybrid_kernel_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 51,38 % | 51,38 % | +0,00 % |
| Cross-entropy de validacion | 0,2428 | sin calibrar | 0,7238 | no disponible |

Telemetria de entrenamiento: 132 pasos, 53,9 s, 20 065,3 tokens/s, pico de 23 021 MB de VRAM en RTX 3090 (24 GB), entrenamiento ejecutado en el cluster Sharif HPC.

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni Swag/GoldP/CoLA en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 110 M de parametros en FP16 el modelo completo requiere del orden de unos pocos cientos de MB, pero el dato no esta confirmado en la documentacion.
- El repositorio descarga ~55 MB de pesos FP16 (atencion + cabeza); la base BERT congelada se inicializa al cargar.
- GPU empleada en entrenamiento: NVIDIA GeForce RTX 3090 (24 GB, Ampere), con pico de 23 021 MB de VRAM.
- Cabe en GPU de consumo (la propia RTX 3090 se uso para el entrenamiento completo), siempre que se cargue la base BERT completa en memoria.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, ni ficheros GGUF.
- Latencia y throughput estimados: no disponibles para inferencia; el throughput de entrenamiento reportado es 20 065,3 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-gated-hybrid-kernel-attention-sst2` | 110 M (base; ~55 MB publicados) | no disponible | 51,38 % | MIT | Hugging Face, `neuralops` + `trust_remote_code` |
| `google-bert/bert-base-uncased` (linea base, zero-shot sin fine-tuning de tarea) | 110 M | 512 tokens | no disponible (referencia del profesor para su propia evaluacion: 91,63 % tras ajuste en SST-2) | Apache 2.0 | Hugging Face, transformers |
| Alternativas BERT ajustadas en SST-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada mas alla del profesor `bert-base-uncased` citado por el autor.

## Limitaciones y advertencias

- Precision en SST-2 de 51,38 %, practicamente equivalente a una prediccion aleatoria en una tarea binaria; el clasificador no es utilizable en aplicaciones reales.
- El delta tras destilacion es de 0,00 %, es decir, la KD no mejora al estudiante; la entropia cruzada de validacion (0,7238) es muy superior a la del profesor (0,2428).
- Solo ingles; no hay soporte multilingue.
- Requiere `trust_remote_code=True` y la libreria `neuralops` (no es un modelo autocontenido en `transformers` estandar), lo que implica ejecutar codigo remoto y añade una dependencia externa.
- Los pesos publicados no incluyen la base BERT completa: la carga depende de que `bert-base-uncased` este accesible y compatible con el shim.
- Licencia MIT en este repo, pero el uso comercial y la redistribucion deben considerar por separado la licencia (Apache 2.0) de la base `bert-base-uncased`.
- No hay informacion sobre sesgos del modelo, datos de destilacion, ni evaluaciones fuera de SST-2; el riesgo de alucinacion no aplica a una tarea de clasificacion, pero si el riesgo de predicciones poco fiables por el bajo rendimiento.
- Entrenamiento muy corto (132 pasos) y sin detalle del dataset de destilacion: no hay garantias de generalizacion a dominios distintos de SST-2.
- El articulo cita la model card con una URL de organizacion (`Hooshaai/...`) distinta del ID actual (`tahamajs/...`), lo que puede generar confusion al localizar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-gated-hybrid-kernel-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion citada en la model card: https://huggingface.co/Hooshaai/bert-gated-hybrid-kernel-attention-sst2
- DOI/paper: no disponible
- Demo: no disponible
