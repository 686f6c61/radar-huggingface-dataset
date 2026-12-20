# tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por el operador `cluster_attention` de la libreria NeuralOps, un mecanismo de atencion dispersa basado en agrupamiento de tokens (ClusterFormer). Tras la cirugia, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar parte del rendimiento perdido.

El modelo pertenece a la categoria de experimentos de "attention surgery" y "attention zoo": no busca ser un asistente listo para produccion, sino demostrar que es posible reemplazar atencion softmax GQA por atencion subcuadratica agrupada en un LLM causal compacto y reentrenarlo mediante destilacion. La relevancia actual radica en el interes por arquitecturas de atencion subcuadratica para reducir el coste cuadratico del contexto largo en modelos pequenos.

El resultado empirico es modesto: la perplejidad en WikiText-2 tras la destilacion es 1.045,39, frente a 15,38 del profesor original, lo que indica una degradacion muy significativa pese a la recuperacion del 99,76 % respecto al estado post-cirugia (440.626,27). Es, por tanto, un artefacto de investigacion reproducible, no un modelo competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal Qwen2 con atencion hibrida: 18/24 capas con `cluster_attention` (dispersa) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M segun la model card para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1.021,18 MB, mas adaptador) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension oculta 896, 14 cabezas de consulta, 2 cabezas KV, dimension de cabeza 64, RoPE con theta 1.000.000). Sobre esa base se aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, 75 %) usan `cluster_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atencion GQA softmax original como "anclas" de enrutamiento global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `cluster_attention` soporta enmascarado causal, GQA y RoPE, y ofrece despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), realizada con la arquitectura de cacheado offline de representaciones de NeuralOps en una RTX 3090 de 24 GB y 0 MB de VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 114 pasos) congela el backbone y entrena solo modulos de atencion y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 con AMP FP16 y objetivo MSE capa a capa mas 0,25 por (1 menos coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 262 pasos) realiza destilacion de representaciones de extremo a extremo con un alineamiento capa a capa mas estricto.

## Capacidades

- Generacion de texto causal en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Atencion dispersa subcuadratica en 18 de 24 capas, con soporte de enmascarado causal, GQA y RoPE.
- Capacidad de continuacion de texto y modelado de lenguaje a nivel de token, evaluada en WikiText-2.
- Soporte de conversacion y `text-generation` segun el pipeline declarado en el Hub.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `cluster_attention` frente a GQA softmax en un LLM causal de 0,5B, con la perplejidad de WikiText-2 como metrica controlada.
- Estudio de "attention surgery": permite analizar el impacto de sustituir capas de atencion por operadores dispersos y medir la recuperacion mediante destilacion de representaciones.
- Validacion de pipelines de destilacion offline: el protocolo de cacheado de representaciones con 0 MB de VRAM del profesor es directamente reutilizable para entrenar estudiantes en GPUs de consumo.
- Benchmarking de kernels CUDA/Triton/PyTorch: el despacho en tres niveles del operador permite medir latencia y throughput de cada backend en la misma topologia hibrida.
- Docencia y prototipado de arquitecturas hibridas: util para explicar el compromiso entre complejidad lineal y recuperacion de cabezas de induccion en modelos compactos.
- Base para experimentos de ajuste fino: al ser un modelo de 0,5B con licencia MIT, puede usarse como punto de partida en entornos academicos con recursos limitados.
- No se recomienda para atencion al cliente, generacion de codigo en produccion ni tareas que requieran calidad de generacion, dado el nivel de perplejidad observado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras cirugia | 440.626,27 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion | 1.045,39 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -439.580,89 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,76 % | Recuperacion respecto al pico post-cirugia |

Dataset: WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB y los pesos FP16 completos 1.021,18 MB, mas un adaptador; en FP16 cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor uso una RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas con cuantizacion si se convierte a GGUF (no publicada).
- Opciones de despliegue: la libreria declarada es `neuralops`, necesaria para cargar el operador `cluster_attention`; no hay evidencia en la informacion disponible de soporte en vLLM, llama.cpp, Ollama o TGI, ya que estos no implementan el operador personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2` | 535M | no disponible | 1.045,39 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (segun documentacion publica de Qwen2.5) | 15,38 (medido por el autor) | Apache 2.0 | Hugging Face, transformers |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens (segun documentacion publica de Qwen2.5) | no disponible | Apache 2.0 | Hugging Face, transformers |

La comparativa muestra que el checkpoint quirurgico esta muy por detras del modelo base en calidad de modelado de lenguaje, pese a la mejora respecto al estado post-cirugia. No se dispone de datos de otros modelos con atencion dispersa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion muy degradada: perplejidad de 1.045,39 frente a 15,38 del profesor, lo que implica texto poco coherente en uso generativo real.
- Requiere la libreria `neuralops` y el operador `cluster_attention` para cargarse; no es compatible con `transformers` estandar ni con runtimes habituales sin portar el operador.
- Solo ingles declarado; no hay evaluacion multilingue.
- Riesgo elevado de alucinacion y de incoherencia por el nivel de perplejidad.
- La longitud de contexto efectiva no esta documentada; la evaluacion se hizo a 512 tokens, muy por debajo de los 32.768 del modelo base.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados.
- Licencia MIT en el repositorio NeuralOps; conviene revisar el enlace de licencia del proyecto para confirmar terminos de uso comercial.
- Es un artefacto de investigacion: no se recomienda su uso en produccion ni en aplicaciones orientadas a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `cluster_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
