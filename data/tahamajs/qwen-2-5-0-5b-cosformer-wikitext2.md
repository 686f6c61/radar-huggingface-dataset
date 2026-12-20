# tahamajs/qwen-2.5-0.5b-cosformer-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-cosformer-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador de atencion lineal `CosformerAttention` de la libreria NeuralOps. Tras la cirugia de atencion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) para recuperar la calidad del modelo profesor.

El interes de esta ficha es fundamentalmente metodologico: documenta el coste real de reemplazar atencion softmax GQA por atencion lineal subcuadratica en un modelo causal pequeno (494M parametros, 24 capas, D=896, 14 cabezas de query y 2 de KV) y hasta que punto la destilacion de representaciones ocultas puede compensar la perdida de perplexity. El resultado medido por el autor es una perplexity de 498,61 en validacion de WikiText-2, frente a 15,38 del profesor original, lo que indica que la recuperacion es parcial y que el modelo no es apto para uso en produccion.

Se distribuye con licencia MIT, en formato safetensors, con un repositorio de 1,3 GB y 550.347.154 parametros declarados en los metadatos del Hub. La libreria de referencia es `neuralops`, no `transformers`, lo que condiciona el proceso de carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 hibrido: 18/24 capas con `CosformerAttention` (atencion lineal) y 6/24 capas con atencion softmax GQA nativa |
| Parametros totales | 550.347.154 (metadatos del Hub); la model card cita 494M para el base Qwen2.5-0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realizo con secuencia de 512 tokens y RoPE con theta = 1.000.000 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1049,77 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un decoder de 24 capas con D=896, 14 cabezas de query, 2 cabezas KV (GQA) y dimension de cabeza 64. Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `cosformer` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion softmax GQA original como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador Cosformer soporta causalidad autoregresiva, GQA, RoPE (gestionado por adaptador) y despacho de kernels en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM de profesor). La etapa 1 (30% del presupuesto, 57 pasos) congela backbone, embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa mas 0,25 por (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 159 pasos) realiza destilacion end-to-end de representaciones con un peso de 0,50 en el termino coseno.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Soporte de atencion causal con RoPE y GQA en las capas ancla, y atencion lineal subcuadratica en las capas transplantadas.
- Capacidad teorica de manejar secuencias mas largas con coste subcuadratico en el 75% de las capas, aunque no hay evaluacion publicada mas alla de 512 tokens.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta vision, audio ni multimodalidad.
- Multilingue: no disponible; la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre atencion lineal en modelos causales: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir softmax GQA por Cosformer en un decoder de 0,5B, con cifras de perplexity antes y despues de la destilacion.
- Estudio de destilacion de representaciones ocultas: la telemetria publicada (PPL 345.903,37 zero-shot tras la cirugia y 498,61 tras la KD) permite comparar protocolos de alineacion de estados ocultos con MSE y perdida coseno.
- Benchmarking de kernels de atencion: al despachar en CUDA, Triton y PyTorch, el modelo es util para validar la correccion numerica y el rendimiento de implementaciones lineales frente a la atencion nativa de Qwen2.
- Pruebas de carga de modelos fuera de `transformers`: el uso de la libreria `neuralops` lo convierte en un caso de prueba para pipelines de serializacion determinista de pesos y adaptadores.
- Docencia y divulgacion tecnica: ilustra de forma cuantitativa por que la atencion lineal requiere entrenamiento desde cero o destilacion intensiva en modelos pequenos, con una caida de calidad medible.
- Analisis de coste-eficiencia en edge: con 550M parametros y pesos FP16 de aproximadamente 1 GB, permite estudiar el equilibrio entre complejidad subcuadratica y calidad en dispositivos con VRAM limitada, siempre que se acepte la perdida de perplexity.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplexity zero-shot del estudiante tras la cirugia | 345.903,37 | Inmediatamente despues del transplante de 18/24 capas |
| Perplexity tras destilacion (post-KD) | 498,61 | WikiText-2 validacion, secuencia 512, batch 8, grad accum 4 |
| Delta absoluto de perplexity | -345.404,77 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplexity | 99,86% | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (pesos de 1049,77 MB mas adaptador y overhead de activaciones); en cuantizacion de 8 bits o 4 bits no hay artefactos publicados, pero el peso base rondaria 0,55 GB y 0,28 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para FP16 en secuencias cortas; el autor uso una RTX 3090 de 24 GB para el entrenamiento por destilacion.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: la libreria nativa es `neuralops`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados limita el despliegue en esos runners.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-cosformer-wikitext2` | 550M | No disponible (evaluado a 512) | 498,61 | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | 15,38 | Apache 2.0 | Hugging Face, `transformers` |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |

La comparativa muestra que el modelo base de Qwen obtiene una perplexity dos ordenes de magnitud inferior en la misma metrica, a cambio de una complejidad cuadratica en atencion. No se dispone de comparativas con otros modelos de atencion lineal del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La perplexity post-destilacion (498,61) sigue siendo muy superior a la del profesor (15,38), lo que indica una degradacion sustancial de la calidad del lenguaje; no es recomendable para generacion en produccion.
- El modelo solo se ha evaluado en WikiText-2 en ingles y con secuencias de 512 tokens; no hay datos sobre generalizacion a otros dominios ni sobre comportamiento en contextos largos.
- Riesgo elevado de alucinacion y de texto incoherente derivado de la perdida de calidad, especialmente fuera del dominio de WikiText-2.
- La carga requiere la libreria `neuralops` y adaptadores especificos (`QwenAttentionAdapter`); no es un checkpoint estandar de `transformers`, lo que puede romper pipelines existentes.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B hereda los sesgos del corpus de entrenamiento original, no documentados en esta ficha.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones.
- El checkpoint se publica con un adaptador adicional y pesos FP16 completos; no hay versiones cuantizadas oficiales, lo que limita el despliegue en entornos con restricciones de memoria.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-cosformer-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de Cosformer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/cosformer.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
