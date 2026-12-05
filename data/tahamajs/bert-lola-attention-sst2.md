# tahamajs/bert-lola-attention-sst2

## Resumen

bert-lola-attention-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased, publicado por el autor independiente Taha Majlesi bajo el paraguas del proyecto NeuralOps. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer BERT por el mecanismo lola_attention, que el autor describe como de complejidad subcuadrática O(N) u O(N log N). El checkpoint resultante se ha destilado y ajustado sobre la tarea SST-2 del benchmark GLUE para clasificación binaria de sentimiento en inglés.

La relevancia del artefacto no está en el rendimiento absoluto (82,68 % de accuracy frente al 91,63 % del profesor BERT-base original), sino en su formato de serialización: el repositorio contiene únicamente los pesos de atención y la cabeza de clasificación en FP16 (attention_weights.safetensors, unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga mediante un shim de código remoto. Es, por tanto, una prueba de concepto de destilación con atención subcuadrática y de empaquetado modular de pesos, no un modelo listo para producción.

El modelo es de tipo encoder-only, con aproximadamente 110 millones de parámetros heredados de BERT-base, entrenado y evaluado exclusivamente en inglés y distribuido con licencia MIT. Su tamaño de repositorio es de 0,4 GB y acumula 107 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención lola_attention subcuadrática en las 12 capas |
| Parametros totales | ~110 M (heredados de bert-base-uncased; el repo solo serializa atención y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base soporta hasta 512 tokens; la model card no lo declara explícitamente) |
| Tipos de cuantizacion | Pesos en FP16 (attention_only_fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors), con código remoto modeling_neuralops_bert.py |
| Pipeline | text-classification |
| Libreria | neuralops (con compatibilidad vía trust_remote_code en transformers) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) y reemplaza la atención multi-cabeza softmax cuadrática por lola_attention, un mecanismo que el autor clasifica como subcuadrático con complejidad efectiva O(N) u O(N log N). No se detallan en la información disponible las ecuaciones ni la implementación interna de lola_attention más allá de esa clasificación de complejidad.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, un esquema de destilación en dos etapas: una primera fase de alineamiento de subespacio oculto (Stage 1 Subspace Hidden Alignment) y una segunda de KL sobre logits más entropía cruzada de la tarea (Stage 2 Logit KL + Task CE). El protocolo evita asignar VRAM al profesor mediante caché offline de representaciones. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con una duración de 51,9 segundos, 218 pasos de optimización y un throughput efectivo de 34.430,5 tokens por segundo, con un pico de VRAM de 8.360 MB. El conjunto de datos es la partición de validación de SST-2 del benchmark GLUE (872 muestras de clasificación binaria). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto de entrada.
- Sustitución de atención cuadrática por lola_attention, lo que en teoría reduce el coste computacional en secuencias largas, aunque no se aportan mediciones de latencia o memoria frente al BERT original.
- Carga modular: los pesos de atención y la cabeza de clasificación se aplican sobre los pesos congelados de bert-base-uncased en tiempo de ejecución.
- Integración con la API load_pretrained_bert del zoo NeuralOps y con load_surgeried_model del hub universal.
- Compatibilidad con AutoModelForSequenceClassification y AutoTokenizer de transformers mediante trust_remote_code=True.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Cobertura multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en positivo o negativo; su tamaño reducido y su naturaleza encoder-only lo hacen adecuado para procesar lotes grandes de reseñas en pipelines de análisis de opinión, siempre que se acepte la pérdida de accuracy frente a BERT-base.
- Moderación de comentarios en foros y redes: clasificación binaria rápida de mensajes para señalar contenido negativo o tóxico en una primera pasada, con revisión humana posterior.
- Investigación sobre atención subcuadrática: sirve como referencia reproducible para comparar lola_attention frente a atención softmax estándar en una tarea controlada (SST-2) con métricas publicadas (82,68 % de accuracy, entropía cruzada 0,3921).
- Docencia y experimentación con destilación: el protocolo de dos etapas y el bajo coste de entrenamiento (51,9 s en una RTX 3090) lo convierten en un caso de estudio accesible para cursos de compresión de modelos.
- Pruebas de empaquetado modular de pesos: útil para validar flujos de carga que reconstruyen un modelo base congelado y aplican adaptadores de atención, útil en equipos que diseñan infraestructura de despliegue de modelos.
- Evaluación comparativa de frameworks: permite probar la integración de la librería neuralops con transformers y con el hub universal en entornos de CI, verificando que el shim de código remoto carga correctamente.
- Clasificación de sentimiento en dominios acotados (por ejemplo, tuits o titulares) donde el vocabulario y el registro se parezcan a SST-2 y el requisito de latencia o tamaño de artefacto prime sobre la precisión máxima.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (lola_attention) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 53,67 % | 82,68 % | +29,01 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,3921 | convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se aportan mediciones de latencia, throughput en inferencia ni comparación de memoria frente a BERT-base con atención estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 requiere aproximadamente 220 MB para los 110 M de parámetros, más overhead de activaciones; el repositorio solo descarga ~55 MB de pesos de atención, pero la carga reconstruye el BERT base completo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento documentado se realizó en una RTX 3090 de 24 GB con un pico de 8.360 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida para inferencia en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True, la API load_pretrained_bert del zoo NeuralOps y load_surgeried_model del hub universal. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificación no es el objetivo habitual de esos servidores.
- Latencia y throughput: no se publican mediciones de inferencia. El único dato de throughput es de entrenamiento (34.430,5 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-lola-attention-sst2 | ~110 M (atención serializada ~55 MB) | no disponible (base BERT: 512) | 82,68 % | MIT | Hugging Face, código remoto |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 | ~91 % en SST-2 según literatura pública | Apache 2.0 | Hugging Face, transformers |
| RoBERTa-base fine-tuned en SST-2 | 125 M | 512 | ~94-95 % en SST-2 según literatura pública | MIT | Hugging Face, transformers |

La comparación con DistilBERT y RoBERTa se basa en cifras de referencia habituales de la literatura, no en mediciones realizadas en esta ficha; la model card solo aporta el dato del profesor. El modelo aquí descrito queda por debajo de las alternativas consolidadas en accuracy, y su interés es principalmente arquitectónico y de formato de pesos, no de rendimiento.

## Limitaciones y advertencias

- Rendimiento inferior al profesor: 82,68 % frente a 91,63 % de accuracy en SST-2, una caída de casi 9 puntos porcentuales que lo sitúa por debajo de alternativas destiladas estándar como DistilBERT.
- El estudiante pre-destilación obtiene solo 53,67 % de accuracy, lo que indica que el mecanismo lola_attention por sí solo no aprende bien la tarea sin la destilación; la calidad del checkpoint depende fuertemente del protocolo de destilación.
- Entropía cruzada de validación de 0,3921 frente a 0,2428 del profesor: las probabilidades están peor calibradas, lo que desaconseja su uso directo para umbrales de decisión sensibles.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo generativo ni multilingüe.
- Requiere trust_remote_code=True y la librería neuralops, lo que implica ejecutar código de un autor independiente con pocas descargas (107) y sin validación externa; riesgo de seguridad y de mantenimiento a tener en cuenta en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez o toxicidad; al entrenarse en SST-2, hereda los sesgos de ese corpus (reseñas de películas en inglés).
- Licencia MIT permite uso comercial, pero la ausencia de garantías y de auditoría del código remoto traslada al integrador la responsabilidad de validación.
- El repositorio no incluye los pesos completos del BERT base; la reconstrucción depende de que google-bert/bert-base-uncased siga disponible y de que el shim de código remoto funcione con la versión de transformers instalada.
- No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, lo que limita las opciones de despliegue a transformers o a la API propia de NeuralOps.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-lola-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base BERT: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
