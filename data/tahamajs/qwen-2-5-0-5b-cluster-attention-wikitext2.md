# tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `ClusterAttention` de la libreria NeuralOps, un mecanismo de atencion dispersa basado en agrupamiento de tokens (ClusterFormer). Tras la cirugia de atencion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo original.

El interes del modelo es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar operadores de atencion subcuadratica en modelos causales pequenos, comparando el coste y la degradacion frente a la atencion GQA estandar de Qwen2. No es un modelo pensado para produccion: la perplejidad final en WikiText-2 (1045,39) sigue siendo dos ordenes de magnitud superior a la del profesor (15,38), lo que refleja que la recuperacion tras la sustitucion de capas es solo parcial.

El modelo tiene 535.364.224 parametros en pesos completos, un tamano de repositorio de 1,3 GB, licencia MIT y se distribuye en formato safetensors bajo la libreria `neuralops`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `ClusterAttention` (dispersa, agrupamiento de tokens) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la evaluacion se realizo a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos completos en FP16, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (segun metadatos de la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (494M parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta, 2 cabezas KV, dimension de cabeza 64, RoPE con theta 1.000.000). Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `cluster_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax original como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` para evitar proyecciones sin inicializar. El operador `ClusterAttention` soporta enmascarado causal, GQA y RoPE, y tiene despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones y 0 MB de VRAM del profesor en GPU. La etapa 1 (30% del presupuesto, 114 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr 2.0e-4, weight decay 0.01, gradient clipping 1.0) y AMP FP16, minimizando un MSE por capa mas 0,25 veces (1 menos similitud coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 262 pasos) realiza destilacion de representaciones extremo a extremo con un objetivo de alineamiento por capa mas estricto. El resultado es una reduccion de perplejidad del 99,76% respecto al estado inmediatamente posterior a la cirugia, pero aun muy lejos del profesor.

## Capacidades

- Generacion de texto causal en ingles, heredada del base Qwen2.5-0.5B.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento basico y generacion de codigo a nivel de modelo de 0,5B, aunque degradados por la sustitucion de atencion.
- Soporte de tool calling y function calling: no disponible de forma verificada en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: limitadas al ingles segun la model card; no disponible para otros idiomas.
- Capacidad especial: atencion dispersa por agrupamiento de tokens (`cluster_attention`) en 18 de 24 capas, con enmascarado causal y GQA.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite medir el impacto de sustituir atencion softmax por un operador disperso en un transformer causal pequeno, comparando perplejidad antes y despues de la destilacion en WikiText-2.
- Reproducibilidad de experimentos de "attention surgery": sirve como referencia para validar la tuberia de NeuralOps (transplante de capas, herencia de pesos `q/k/v/o_proj` y expansion GQA) en un modelo de 0,5B asequible en una sola GPU de consumo.
- Desarrollo de kernels CUDA/Triton: el despacho en tres niveles de `ClusterAttention` permite probar implementaciones de atencion dispersa frente a la atencion GQA nativa en las capas ancla.
- Educacion y docencia: modelo pequeno (1,3 GB) que cabe en una RTX 3090 o inferior y permite ilustrar tecnicas de destilacion de representaciones y cirugia de arquitectura en clase.
- Linea base para destilacion: los datos de telemetria (PPL 440.626 pre-KD y 1.045,39 post-KD frente a 15,38 del profesor) sirven como referencia para calibrar presupuestos de destilacion en modelos compactos.
- Prototipado de inferencia con `neuralops`: permite integrar el operador en pipelines de generacion de texto en ingles con secuencias de hasta 512 tokens, el regimen evaluado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad estudiante pre-KD (zero-shot tras cirugia) | 440.626,27 | Inmediatamente tras sustituir 18/24 capas |
| Perplejidad estudiante post-KD (WikiText-2, validacion) | 1.045,39 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -439.580,89 | Cambio logrado por destilacion |
| Reduccion relativa de perplejidad | 99,76% | Recuperacion desde el pico post-cirugia |

Evaluacion realizada en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (1021,18 MB de pesos completos mas adaptador); en cuantizacion de 8 bits o 4 bits no hay datos publicados, pero por tamano cabria en torno a 0,6-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card solo documenta la libreria `neuralops`; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, y la atencion `ClusterAttention` requeriria kernels especificos, por lo que la compatibilidad con esos motores es no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2` | 535.364.224 | No disponible (evaluado a 512) | 1.045,39 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (no confirmado en la informacion) | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | No disponible | Apache 2.0 (no confirmado en la informacion) | Hugging Face, amplio soporte |

La comparativa se limita al modelo base y su variante instruct por ser los unicos modelos directamente relacionados en la informacion disponible; no hay datos de otros modelos con atencion dispersa comparables.

## Limitaciones y advertencias

- La perplejidad post-destilacion (1.045,39) es unas 68 veces mayor que la del profesor (15,38), por lo que la calidad de generacion es muy inferior a la del Qwen2.5-0.5B original.
- El checkpoint es experimental y de investigacion; no hay evidencia de uso en produccion ni de estabilidad en generacion larga.
- El modelo solo declara soporte de ingles; el comportamiento en otros idiomas es no disponible y previsiblemente deficiente.
- Riesgo de alucinacion elevado por la degradacion de la atencion y el tamano reducido del modelo.
- La atencion `ClusterAttention` requiere la libreria `neuralops` y kernels CUDA/Triton especificos; no se ha verificado compatibilidad con motores de inferencia estandar, lo que limita su despliegue.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (no confirmada en la informacion) que podria imponer condiciones adicionales.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- El contexto efectivo evaluado es de 512 tokens; no hay datos sobre el rendimiento con secuencias mas largas pese a que el base soporta hasta 32.768.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `ClusterAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
