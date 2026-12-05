# tahamajs/bert-flash-attention3-fp8-sst2

## Resumen

`bert-flash-attention3-fp8-sst2` es un checkpoint derivado de `bert-base-uncased` (110 M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `flash_attention3_fp8`, perteneciente a su libreria NeuralOps. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), y se distribuye como pesos modulares de solo atencion y cabeza de clasificacion en FP16 (~55 MB), no como un checkpoint completo.

La relevancia del artefacto es fundamentalmente metodologica: demuestra un flujo de sustitucion de atencion con escalado subcuadratico (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) y un protocolo de destilacion con cache offline de representaciones del profesor (sin VRAM adicional para el teacher), ejecutado en una unica RTX 3090 de 24 GB durante 47,4 s y 226 pasos de optimizacion. El resultado reportado es una exactitud del 92,78 % en el split de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased`.

No es un modelo generativo ni un LLM: es un clasificador de secuencias de proposito especifico, en ingles, con licencia MIT y dependiente de codigo remoto (`trust_remote_code=True`) para reconstruir la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion sustituida por `flash_attention3_fp8` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); los pesos distribuidos son solo atencion + cabeza de tarea (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de BERT-base, 512 tokens, sin confirmacion explicita) |
| Tipos de cuantizacion | pesos en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), serializacion modular de solo atencion; requiere `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (con compatibilidad via `transformers` y `trust_remote_code=True`) |
| Tarea | `text-classification` (SST-2, binaria: 0 = negativo, 1 = positivo) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE / SST-2 |
| Tamano del repo | 0,5 GB |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB (Ampere) |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-base (12 capas, 768 de hidden size, 12 cabezas de atencion, 110 M parametros) y reemplaza en todas las capas el bloque de multi-head attention softmax por el operador `flash_attention3_fp8` de NeuralOps, que el autor describe como de complejidad efectiva O(N) u O(N log N) frente a la O(N^2) estandar. Los pesos del encoder base permanecen congelados; el repositorio solo publica los parametros de atencion especializados y la cabeza de clasificacion, y el codigo remoto inicializa el resto desde `bert-base-uncased` en tiempo de carga.

El entrenamiento sigue el protocolo "Cached Representation Distillation" de NeuralOps en dos etapas: primero una alineacion de subespacio oculto (Stage 1) y despues una combinacion de KL sobre logits del profesor y entropia cruzada de la tarea (Stage 2). El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante la destilacion. La ejecucion completa son 226 pasos en 47,4 s, con un throughput efectivo de 39.076,1 tokens/s y un pico de VRAM de 13.512 MB. No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto de una sola secuencia.
- Inferencia de representaciones contextuales con atencion subcuadratica, lo que en teoria reduce el coste computacional en secuencias largas.
- Integracion con el ecosistema Hugging Face `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Carga modular a traves de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documentan capacidades en otros idiomas.
- No es un modelo de agentes ni de conversacion multi-turno.

## Casos de uso

- Analisis de sentimiento en resenas de producto o encuestas: el modelo clasifica directamente cada texto en positivo o negativo con una exactitud reportada del 92,78 % en SST-2, adecuado para pipelines de moderacion o analitica de opinion en ingles.
- Filtrado de comentarios en plataformas: al ser un clasificador ligero (~55 MB de pesos descargables), puede desplegarse en servicios de bajo coste para prefiltrar contenido negativo antes de revision humana.
- Etiquetado a gran escala de corpus en ingles: su bajo coste de inferencia y su naturaleza de tarea unica lo hacen apropiado para anotar millones de frases en lotes offline.
- Investigacion sobre atencion subcuadratica: sirve como referencia reproducible para comparar mecanismos de atencion alternativos frente a BERT-base en una tarea estandar de GLUE.
- Base para experimentos de destilacion: el protocolo de cache offline de representaciones puede reutilizarse para destilar otros profesores sobre arquitecturas con atencion eficiente.
- Prototipado rapido en entornos con una sola GPU consumer: el entrenamiento completo cabe en una RTX 3090 con 13,5 GB de pico, lo que permite reproducir el flujo en hardware asequible.
- Componente en pipelines de CI para validacion de modelos: al ser un checkpoint pequeno y con licencia MIT, puede integrarse en tests automatizados de regresion de calidad de clasificacion.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`flash_attention3_fp8`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 92,78 % | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2560 | convergido |

Telemetria de entrenamiento (cluster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 47,4 s |
| Pasos de optimizacion | 226 |
| Throughput efectivo | 39.076,1 tokens/s |
| Pico de VRAM | 13.512 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no es generativo y esas evaluaciones no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos distribuidos son ~55 MB en FP16 y el encoder base congelado (~110 M parametros) ocupa del orden de 220 MB en FP16, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una RTX 3090 de 24 GB con un pico de 13,5 GB, pero ese consumo corresponde al proceso de destilacion, no a la inferencia.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores; tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo esas herramientas no son aplicables.
- Latencia y throughput: no se publican mediciones de inferencia; el unico dato de throughput (39.076,1 tokens/s) corresponde al entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-flash-attention3-fp8-sst2` | 110 M (solo atencion + cabeza distribuidas) | no disponible | 92,78 % (reportado por el autor) | MIT | Hugging Face, requiere codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en esta informacion | Apache 2.0 | Hugging Face, `transformers` estandar |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | no disponible en esta informacion | MIT | Hugging Face |

La comparacion directa con alternativas de atencion eficiente (Longformer, BigBird, Performer) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: solo clasifica sentimiento binario en ingles; no genera texto ni responde preguntas.
- Dependencia de codigo remoto: la carga requiere `trust_remote_code=True` y el modulo `modeling_neuralops_bert.py`, lo que implica ejecutar codigo de terceros y revisar su contenido antes de usarlo en produccion.
- Pesos incompletos: el repositorio no incluye el encoder base completo; la reconstruccion depende de que `bert-base-uncased` siga disponible en el Hub.
- Sesgos: no se documenta ninguna evaluacion de sesgo, toxicidad o equidad; al heredar el corpus de BERT-base y SST-2, es probable que arrastre sesgos de dominio (resenas de cine) y de genero o raza presentes en los datos originales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de SST-2 (por ejemplo, texto tecnico, ironia o sentimiento mixto), ya que el modelo solo se ha evaluado en resenas de cine.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Limitacion de contexto: no se confirma la longitud maxima soportada; se asume la de BERT-base (512 tokens), sin validacion experimental por parte del autor.
- Resultados no replicados de forma independiente: la exactitud del 92,78 % procede unicamente de la model card del autor; no hay evaluaciones de terceros ni comparaciones en otros splits.
- Licencia MIT: permite uso comercial, pero el aviso de copyright y la atribucion deben mantenerse; conviene verificar la licencia del codigo remoto de NeuralOps, que puede tener terminos distintos.
- Madurez: el repositorio tiene 143 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-flash-attention3-fp8-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
