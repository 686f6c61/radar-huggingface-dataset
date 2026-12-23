# tahamajs/bert-kda-attention-sst2

## Resumen

`tahamajs/bert-kda-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `kda_attention` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) o O(N log N)) frente a la O(N^2) de la multi-head attention estandar. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion por representaciones en cache, sin asignar VRAM al modelo profesor.

Lo relevante de este checkpoint es su formato de serializacion modular: no se redistribuye el modelo base completo, sino unicamente los pesos de atencion destilados y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), que se aplican sobre los pesos congelados de BERT-Base (110 M de parametros) mediante codigo remoto (`trust_remote_code=True`). El autor reporta una precision del 78,56 % en la particion de validacion de SST-2 tras la destilacion, frente al 91,63 % del profesor BERT-Base y el 52,98 % del estudiante antes de destilar.

Se trata de un artefacto de investigacion (37 descargas, 0 likes, publicacion en 2026) orientado a validar la viabilidad de mecanismos de atencion subcuadraticos sobre arquitecturas BERT existentes, no a un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `kda_attention` subcuadratica en sustitucion de la MHA softmax |
| Parametros totales | 110 M (BERT-Base completo); el repo solo almacena ~55 MB de pesos de atencion y cabeza de tarea en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, 512 tokens segun la arquitectura base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion modular solo de atencion); requiere `trust_remote_code=True` o la API de NeuralOps |
| Libreria | `neuralops` (compatible con `transformers` via codigo remoto) |
| Pipeline | `text-classification` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas el bloque de atencion softmax cuadratico por `kda_attention`, un mecanismo de atencion subcuadratica con coste efectivo O(N) o O(N log N). La model card no detalla la formulacion interna del mecanismo (kernel, descomposicion o aproximacion concreta), por lo que no se puede describir su implementacion mas alla de la complejidad declarada.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": alineacion de representaciones ocultas en subespacios (etapa 1) seguida de KL sobre logits y entropia cruzada de la tarea (etapa 2), con las representaciones del profesor cacheadas de forma offline para evitar reservar VRAM del modelo profesor. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 de 24 GB (Ampere, Tensor Cores activos), con 138 pasos de optimizacion, 50,1 s de duracion total, throughput efectivo de 22.582,4 tokens/s y un pico de VRAM de 14.485 MB. La destilacion se marca como "calibrated" con entropia cruzada de validacion de 0,6813.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (salida de 2 clases: 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Encoder de representaciones de texto en ingles derivado de BERT-Base, potencialmente reutilizable para otras tareas de comprension de lenguaje si se reentrena la cabeza.
- Atencion subcuadratica: reduce el coste asintotico frente a MHA en secuencias largas, aunque no se han publicado mediciones de latencia o memoria en contextos largos.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- No se declara soporte multilingue: solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas y redes sociales en ingles: el modelo clasifica frases cortas en positivo/negativo con un pipeline estandar de `text-classification`; su tamano reducido (55 MB de pesos descargables) facilita el despliegue en entornos con poco almacenamiento.
- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para comparar `kda_attention` frente a MHA softmax en tareas de clasificacion, reutilizando el protocolo de destilacion descrito en la model card.
- Experimentos de destilacion modular: el formato de solo pesos de atencion permite probar distintas combinaciones de mecanismo de atencion sobre el mismo BERT-Base congelado sin duplicar los 450 MB del modelo base.
- Prototipado academico de eficiencia computacional: con 138 pasos y 50 s de entrenamiento en una RTX 3090, es viable reproducir el experimento en un laboratorio con una unica GPU consumer.
- Filtrado de sentimiento en pipelines de datos en ingles: puede integrarse como clasificador preliminar para etiquetar corpus antes de un modelo mayor, siempre que se acepte la perdida de precision frente a BERT-Base (78,56 % frente a 91,63 %).
- Docencia y benchmarking de tecnicas de atencion: el checkpoint ilustra el compromiso entre complejidad asintotica y precision empirica en un caso controlado sobre GLUE SST-2.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor `bert-base-uncased` | Estudiante `kda_attention` pre-KD | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 52,98 % | 78,56 % |
| Delta frente a pre-KD | — | — | +25,57 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,6813 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo completo en FP16 ocupa aproximadamente 220 MB de pesos (110 M de parametros), mas activaciones; el repo solo descarga ~55 MB de pesos de atencion y cabeza.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente por tamano; el autor uso una RTX 3090 de 24 GB para el entrenamiento (pico de 14.485 MB).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API `neuralops.hub.bert_zoo.load_pretrained_bert` / `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia. En entrenamiento se reportan 22.582,4 tokens/s y 50,1 s para 138 pasos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-kda-attention-sst2` | 110 M (BERT-Base) con atencion `kda_attention` | No disponible | 78,56 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor, fine-tuned en SST-2) | 110 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |

La comparativa se limita a alternativas de la misma familia (BERT en SST-2); no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que solo se compara el resultado reportado por el autor para el profesor.

## Limitaciones y advertencias

- Perdida de precision significativa: 78,56 % frente al 91,63 % del profesor BERT-Base, una caida de 13,07 puntos porcentuales en SST-2. No es adecuado para produccion sin validacion adicional.
- El estudiante pre-destilacion obtiene 52,98 %, cerca del azar en una tarea binaria, lo que indica que el mecanismo `kda_attention` no aprende bien sin destilacion.
- Requiere `trust_remote_code=True` o la libreria `neuralops`, lo que implica ejecutar codigo de terceros no auditado; riesgo de seguridad en entornos de produccion.
- El checkpoint no incluye los pesos completos de BERT-Base: depende de la descarga de `bert-base-uncased` en tiempo de carga, con lo que el repositorio de 0,5 GB no es autosuficiente.
- Solo ingles y solo clasificacion binaria de sentimiento; no hay soporte multilingue ni de otras tareas sin reentrenamiento.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en dominios distintos de SST-2; al ser un modelo de investigacion con 37 descargas y 0 likes, no hay validacion comunitaria.
- La model card incluye dos bloques de citacion con URLs y organizaciones distintas (`tahamajs/NeuralOps` y `Hooshaai/bert-kda-attention-sst2`), lo que genera ambiguedad sobre la procedencia y el mantenimiento del artefacto.
- No se especifica la formulacion interna de `kda_attention` ni se aportan mediciones de escalado real en secuencias largas; la ventaja subcuadratica es una afirmacion teorica no verificada en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-kda-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmark: https://huggingface.co/Hooshaai/neuralops-res (URL truncada en la model card)
