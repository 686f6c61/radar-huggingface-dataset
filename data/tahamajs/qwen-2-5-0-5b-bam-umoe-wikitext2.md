# tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

`qwen-2.5-0.5b-bam-umoe-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` (494 millones de parametros) publicado por el usuario `tahamajs` dentro del proyecto NeuralOps. El modelo aplica una "cirugia de atencion" sobre el transformer original: sustituye 18 de las 24 capas de atencion por el operador `bam_umoe` (`BAMUMoEBlock`, un bloque de atencion con mezcla de expertos y mecanicas de atencion dispersa/subcuadratica), manteniendo 6 capas con la atencion GQA original de Qwen2 como anclas. Despues se somete a una destilacion de conocimiento en dos etapas sobre el conjunto WikiText-2.

El interes no reside en su calidad final, sino en su valor como prueba de concepto: demuestra que es posible reemplazar el 75% de las capas de atencion de un modelo causal pequeno y recuperar la funcionalidad mediante destilacion de representaciones ocultas, todo ello con hardware de consumo (una RTX 3090 de 24 GB) y sin mantener al profesor en VRAM. El resultado es un modelo de investigacion con una perplejidad en WikiText-2 de 80,85 frente a los 15,38 del modelo base, es decir, una degradacion sustancial pero controlada respecto al colapso inicial tras la cirugia.

Es relevante ahora porque explora una via practica hacia arquitecturas hibridas de atencion (subcuadratica + softmax clasica) en modelos compactos, un area activa de investigacion para reducir el coste cuadratico de la atencion sin perder capacidades de recuperacion de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 18/24 capas con `bam_umoe` (`BAMUMoEBlock`, familia `sparse`) envuelto en `QwenAttentionAdapter` + 6/24 capas con GQA softmax nativa de Qwen2 (ratio `hybrid_3_1`) |
| Parametros totales | 494.085.760 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero no se declara para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 942,46 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas de decoder, dimension oculta D=896, 14 cabezas de query, 2 cabezas KV (GQA), dimension por cabeza de 64 y RoPE con theta=1.000.000. Sobre esa base se aplica una sustitucion determinista: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `bam_umoe`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax original para mantener cabezas de induccion y enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una unica `o_proj` (sin proyecciones de salida duplicadas) y expansion de cabezas KV de 2 a 14. El operador `bam_umoe` soporta mascara causal autoregresiva, gestion de GQA y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas, ejecutada con la arquitectura de cache offline de NeuralOps sobre una RTX 3090 de 24 GB sin ocupar VRAM con el profesor. La etapa 1 (30% del presupuesto, 121 pasos) congela el backbone y entrena solo los modulos de atencion y las layer norms, con pesos maestros en FP32, AMP FP16 con GradScaler, AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0) y una perdida por capa de MSE mas 0.25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 284 pasos) realiza destilacion end-to-end con una perdida de alineacion mas estricta: MSE mas 0.50 veces (1 - coseno).

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (el pipeline declarado es `text-generation` y el tag `conversational` esta presente).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base Qwen2.5 lo soporta, pero este checkpoint no lo declara).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: atencion hibrida con operador disperso/subcuadratico `bam_umoe` y despacho de kernels CUDA/Triton/PyTorch.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion en arquitecturas de atencion hibrida: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir capas softmax por operadores dispersos en modelos de 0,5B, comparando la perplejidad post-cirugia (338.496,47) con la post-destilacion (80,85).
- Validacion de tecnicas de destilacion de representaciones: permite reproducir el protocolo de dos etapas (alineacion de subespacio con backbone congelado y destilacion end-to-end) y medir la recuperacion de perplejidad en WikiText-2.
- Pruebas de integracion de la libreria NeuralOps: el modelo ejercita el registro `ATTENTION_REGISTRY`, el adaptador `QwenAttentionAdapter` y el despacho de kernels en tres niveles, por lo que es util como caso de prueba de la libreria.
- Experimentos de eficiencia en GPU de consumo: al caber en una RTX 3090 y publicarse en FP16 (942,46 MB), permite medir latencia y throughput de `bam_umoe` frente a GQA nativa en hardware asequible.
- Docencia y formacion: ilustra de forma concreta el efecto de una cirugia de atencion y su recuperacion mediante destilacion, con metricas antes y despues publicadas.
- Generacion de texto en ingles de baja exigencia: para tareas de completado o conversacion simple donde la degradacion de perplejidad (80,85 frente a 15,38) sea aceptable y se priorice el estudio de la arquitectura.
- Base para fine-tuning posterior: al mantener la licencia MIT y los pesos en safetensors, puede servir como punto de partida para experimentos de adaptacion en dominios concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante pre-destilacion | 338.496,47 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad post-destilacion del estudiante | 80,85 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -338.415,61 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,98% | Recuperacion respecto al pico post-cirugia |

Evaluacion realizada sobre el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan 942,46 MB; con overhead de activaciones y cache KV, el modelo cabe holgadamente en GPUs de 4-6 GB. En cuantizacion de 8 bits o 4 bits (no publicada, pero realizable con herramientas estandar sobre safetensors) el consumo bajaría a aproximadamente 0,5-0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor uso una RTX 3090 de 24 GB para la destilacion, pero la inferencia es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 30/40 series, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: los pesos estan en safetensors con arquitectura Qwen2 modificada; el despliegue requiere la libreria NeuralOps (no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin portar el operador `bam_umoe`). El despacho de kernels CUDA/Triton/PyTorch de NeuralOps es la via soportada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2` | 494M | No disponible (evaluado a 512) | 80,85 (post-KD) | MIT | Hugging Face, requiere NeuralOps |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | 32.768 tokens | 15,38 | Apache 2.0 | Hugging Face, ecosistema estandar |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face, ecosistema estandar |
| Otros modelos de ~0,5B (p. ej. SmolLM2-360M, Llama-3.2-1B) | 360M-1,2B | Variable | No disponible | Variable | Hugging Face |

La comparativa muestra que el checkpoint es un experimento de arquitectura, no un sustituto del modelo base: la perplejidad es aproximadamente 5,3 veces peor que la del profesor, y el ecosistema de despliegue es mucho mas restringido al depender de NeuralOps.

## Limitaciones y advertencias

- Degradacion de calidad: la perplejidad en WikiText-2 es de 80,85 frente a 15,38 del modelo base, una diferencia sustancial que se traducira en generaciones menos coherentes y mayor tasa de error en tareas complejas.
- Riesgo de alucinacion: al ser un modelo de 0,5B ya propenso a alucinar y estar ademas degradado por la destilacion, no es adecuado para tareas que requieran precision factual.
- Idioma: solo ingles declarado; no hay soporte multilingue verificado.
- Contexto: no se declara la longitud de contexto soportada tras la cirugia; la evaluacion se hizo a 512 tokens y no hay datos sobre comportamiento en ventanas largas.
- Dependencia de la libreria NeuralOps: el operador `bam_umoe` no es estandar en transformers, vLLM, llama.cpp ni Ollama, lo que limita el despliegue en produccion sin trabajo de portabilidad.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, por lo que conviene revisar la compatibilidad de obligaciones de atribucion al redistribuir.
- Resultados no verificados: el autor marca la metrica de perplejidad como `verified: false`; no hay evaluacion independiente.
- Modelo de investigacion: no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K), ni de latencia, throughput o estabilidad en produccion.
- Sesgos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-0.5B y entrenarse en WikiText-2, es esperable que herede sesgos del corpus y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
