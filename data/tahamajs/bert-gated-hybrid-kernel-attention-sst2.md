# tahamajs/bert-gated-hybrid-kernel-attention-sst2

## Resumen

bert-gated-hybrid-kernel-attention-sst2 es un checkpoint de clasificacion de sentimiento binaria publicado por Taha Majlesi (usuario tahamajs) dentro del proyecto NeuralOps, una libreria que experimenta con mecanismos de atencion subcuadraticos sobre arquitecturas transformer estandar. El modelo parte de google-bert/bert-base-uncased (110M parametros) y sustituye los bloques de atencion softmax cuadraticos de las 12 capas por el mecanismo gated_hybrid_kernel_attention, con complejidad efectiva O(N) u O(N log N). Se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE.

El interes del modelo es fundamentalmente metodologico: demuestra un flujo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol) que no requiere mantener el profesor en VRAM, ejecutado en una unica RTX 3090 en menos de un minuto de entrenamiento. El repositorio almacena solo los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB), no el modelo completo, y el codigo remoto reconstruye la base congelada desde bert-base-uncased.

Conviene subrayar que el rendimiento reportado es muy bajo: 51,38 % de accuracy en SST-2, practicamente equivalente a la clase mayoritaria y muy lejos del 91,63 % del profesor BERT-base. El autor lo etiqueta explicitamente como "subquadratic probe", es decir, una sonda de viabilidad arquitectonica, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con atencion gated_hybrid_kernel_attention (subcuadratica, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110M (base BERT-base congelada) mas pesos de atencion y cabeza de clasificacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, 512 tokens por defecto, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en FP16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, ~55 MB) mas codigo remoto modeling_neuralops_bert.py |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de BERT-base (12 capas, 768 dimensiones ocultas, 110M parametros) pero reemplaza la atencion multi-cabeza softmax cuadratica por gated_hybrid_kernel_attention, un mecanismo hibrido con compuertas que busca escalado subcuadratico. La base BERT permanece congelada; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan aparte en FP16. La carga se realiza con trust_remote_code=True o mediante la API load_pretrained_bert de NeuralOps.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 53,9 segundos, con 132 pasos de optimizacion y un throughput efectivo de 20.065,3 tokens por segundo, alcanzando un pico de 23.021 MB de VRAM. El protocolo evita asignar VRAM al profesor cacheando offline las representaciones, lo que explica el bajo coste de computo. No se documenta el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos cortos, formato SST-2.
- Inferencia con la API estandar de Hugging Face Transformers mediante AutoModelForSequenceClassification y trust_remote_code=True.
- Carga modular a traves de la NeuralOps Zoo API (load_pretrained_bert y load_surgeried_model).
- Reconstruccion sobre la base BERT congelada, lo que permite reutilizar el tokenizador original de bert-base-uncased.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni de capacidades de agente o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No incorpora modo de pensamiento ni etiquetas think.

## Casos de uso

- Prueba de concepto de atencion subcuadratica: sirve para validar en un pipeline real que un mecanismo gated_hybrid_kernel_attention puede cargarse y ejecutarse sobre BERT-base, antes de invertir en entrenamientos a mayor escala.
- Investigacion en destilacion sin VRAM de profesor: el flujo de cache offline de representaciones puede replicarse como plantilla para experimentos de knowledge distillation en GPUs de consumo.
- Benchmark de infraestructura: con 55 MB de pesos y carga sobre base congelada, es util para medir latencia de carga y throughput en entornos con recursos limitados.
- Docencia y divulgacion: ejemplo minimo y reproducible de sustitucion modular de atencion en un transformer conocido, con codigo de una linea.
- Evaluacion comparativa de mecanismos de atencion: al compartir base y tarea con otros checkpoints del Attention Zoo, permite comparar variantes de atencion bajo el mismo protocolo.
- Integracion en pipelines de investigacion de PLN: como nodo de clasificacion de sentimiento en experimentos controlados donde la precision no es el criterio, sino la eficiencia computacional.
- No se recomienda su uso en atencion al cliente, moderacion de contenido ni analisis de sentimiento en produccion, dado su nivel de accuracy proximo al azar.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,38 % | 51,38 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,7238 | convergido |

Telemetria de entrenamiento (RTX 3090, 24 GB): 53,9 s de duracion, 132 pasos, 20.065,3 tokens/s, pico de 23.021 MB de VRAM. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint de atencion ocupa unos 55 MB en FP16, pero la reconstruccion carga la base BERT-base completa (aproximadamente 440 MB en FP32), por lo que se necesita alrededor de 1-2 GB de VRAM en total segun el lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor uso una RTX 3090 para el entrenamiento, pero la inferencia cabe en tarjetas mucho menores.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, GTX 1660 y similares.
- Opciones de despliegue: Hugging Face Transformers con trust_remote_code=True y la libreria neuralops. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (20.065,3 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-gated-hybrid-kernel-attention-sst2 | 110M (base) + atencion | no disponible | 51,38 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 110M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | 66M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned SST-2 | 125M | 512 | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a la arquitectura y al dato de accuracy aportado por el autor; no se dispone de resultados homogeneos para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 51,38 % de accuracy en SST-2, practicamente equivalente a predecir siempre la clase mayoritaria; no es apto para uso real en clasificacion de sentimiento.
- El propio autor lo etiqueta como "subquadratic probe", una prueba de viabilidad y no un modelo final.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar modeling_neuralops_bert.py antes de desplegarlo.
- Dependencia de la base congelada bert-base-uncased: si esa base cambia o no esta disponible, la reconstruccion falla.
- Solo ingles; sin soporte multilingue.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificaciones erroneas sistematicas por el bajo rendimiento.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar la base BERT-base, puede arrastrar sesgos del corpus original.
- Licencia MIT permite uso comercial, pero el rendimiento hace inviable ese escenario en la practica.
- No hay garantia de mantenimiento del codigo remoto ni de la libreria neuralops.
- No se documentan limites de contexto especificos ni comportamiento con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gated-hybrid-kernel-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
