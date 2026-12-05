# tahamajs/bert-projection-factorized-attn-sst2

## Resumen

`tahamajs/bert-projection-factorized-attn-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que el autor (Taha Majlesi, bajo el proyecto NeuralOps) ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `projection_factorized_attn`, con complejidad efectiva subcuadratica (O(N) u O(N log N)). El modelo resultante se ha destilado y ajustado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El interes tecnico del checkpoint no reside en su tamano (los pesos publicados ocupan unos 55 MB en FP16 y contienen unicamente las matrices de atencion y la cabeza de clasificacion, no el cuerpo completo del modelo base), sino en que demuestra un protocolo de destilacion con representaciones cacheadas offline que evita asignar VRAM al modelo profesor durante el entrenamiento. Segun la model card, el ajuste completo se ejecuto en 230 pasos sobre una unica RTX 3090 en 52,6 segundos.

Se trata de un artefacto de investigacion mas que de un modelo listo para produccion: la libreria `neuralops` es necesaria para cargarlo, el codigo remoto se ejecuta con `trust_remote_code=True` y el rendimiento en SST-2 (88,65 % de accuracy) queda por debajo del profesor BERT-base (91,63 %). Resulta relevante para quienes investigan mecanismos de atencion eficiente, destilacion de representaciones y evaluacion de arquitecturas alternativas sobre GLUE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atencion `projection_factorized_attn` subcuadratica |
| Parametros totales | 110 M (BERT-base); los pesos publicados en el repo son solo de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (transformer encoder de 12 capas, 110 M de parametros) y reemplaza en todas las capas la atencion multi-cabeza softmax estandar por `projection_factorized_attn`, un mecanismo que el autor describe como de complejidad efectiva O(N) u O(N log N) frente a la O(N^2) de MHA. La model card no detalla la formulacion matematica interna del mecanismo ni el numero de cabezas o dimensiones tras la factorizacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": primero se alinean las representaciones ocultas del estudiante con las del profesor mediante representaciones precalculadas offline (sin cargar el profesor en VRAM), y despues se optimiza una combinacion de divergencia KL sobre logits y entropia cruzada sobre la tarea. El proceso completo consta de 230 pasos, se ejecuto en una RTX 3090 de 24 GB con un pico de 7.744 MB y una duracion de 52,6 segundos, alcanzando un throughput efectivo de 35.820 tokens por segundo. El dataset de evaluacion es el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, sobre textos tipo resena.
- Clasificacion de secuencias cortas en general, siempre que se ajuste la cabeza de clasificacion.
- Inferencia con atencion subcuadratica, lo que en teoria permite escalar a secuencias mas largas que BERT-base sin el coste cuadratico de MHA (aunque no se documenta el limite practico).
- Carga modular: solo se descargan los pesos de atencion y la cabeza; el cuerpo base se inicializa desde `bert-base-uncased`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no, unicamente ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de producto o opiniones de usuarios en ingles: el modelo clasifica cada texto como positivo o negativo con una accuracy de 88,65 % en SST-2, suficiente para tareas de triaje o monitorizacion a gran escala donde no se requiere precision maxima.
- Filtrado previo en pipelines de moderacion de contenido: se puede usar como primera etapa barata (55 MB de pesos, inferencia rapida) para descartar textos claramente positivos o negativos antes de pasar a un modelo mayor.
- Investigacion en atencion eficiente: sirve como punto de partida reproducible para comparar `projection_factorized_attn` con MHA estandar en tareas GLUE, ya que el autor publica el protocolo de destilacion y las metricas de referencia.
- Experimentos de destilacion con recursos limitados: el protocolo de representaciones cacheadas offline permite reproducir el ajuste en una unica GPU consumer (RTX 3090) en menos de un minuto, lo que lo hace util para docencia o prototipado rapido.
- Benchmark de infraestructura: al tener un tiempo de entrenamiento y un throughput documentados (230 pasos, 35.820 tokens/s), puede emplearse como carga de prueba para validar clusters o entornos de experimentation.
- Clasificacion de sentimiento en streaming o entornos de baja latencia: el reducido tamano de los pesos descargados y la atencion subcuadratica lo hacen adecuado para despliegues con restricciones de memoria, siempre que se acepte la dependencia de `neuralops`.
- Base para fine-tuning en dominios especificos (finanzas, soporte tecnico) en ingles: se puede recargar la cabeza de clasificacion y ajustar sobre un dataset propio, partiendo de un checkpoint ya destilado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 88,65 % |
| Entropia cruzada de validacion | 0,2428 | no calibrado | 0,3792 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo completo en FP16 (BERT-base + atencion factorizada) ronda los 220-250 MB, y en FP32 alrededor de 450 MB. Los pesos descargados son solo ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor uso una RTX 3090 (24 GB) para el entrenamiento, con un pico de 7.744 MB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1060 en adelante), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron 35.820 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-projection-factorized-attn-sst2` | 110 M (atencion factorizada) | no disponible | 88,65 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia publica) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 tokens | ~94-95 % (referencia publica) | MIT | Hugging Face, `transformers` estandar |

Las cifras de los modelos alternativos son referencias publicas habituales y no se han verificado en la informacion proporcionada; se incluyen solo como orientacion. El modelo de este ficha no supera a BERT-base en SST-2 y su principal ventaja es la complejidad subcuadratica de la atencion, no la precision.

## Limitaciones y advertencias

- La accuracy en SST-2 (88,65 %) es inferior a la del profesor BERT-base (91,63 %), por lo que en tareas de produccion con requisitos de precision altos no es la opcion preferente.
- Solo soporta ingles; no se ha evaluado en otros idiomas.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`) y depende de la libreria `neuralops`, lo que anade superficie de ataque y riesgo de mantenimiento si el repositorio deja de actualizarse.
- El repositorio solo contiene los pesos de atencion y la cabeza de clasificacion; es imprescindible descargar `bert-base-uncased` por separado, lo que puede fallar en entornos sin acceso a Hugging Face Hub.
- No se documentan sesgos especificos, pero al heredar el cuerpo de BERT-base es probable que arrastre sesgos de genero, raza y dominio presentes en los datos de preentrenamiento originales.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si puede producir clasificaciones erroneas con alta confianza en textos fuera de dominio o con ironia y sarcasmo.
- El limite de contexto no esta documentado; se asume el de BERT-base (512 tokens), pero no se confirma en la model card.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, cuyas condiciones tambien deben respetarse.
- No hay garantias de soporte ni mantenimiento por parte del autor; el proyecto NeuralOps parece de caracter academico.
- No se han publicado evaluaciones fuera de SST-2, por lo que el comportamiento en otras tareas GLUE es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-projection-factorized-attn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
