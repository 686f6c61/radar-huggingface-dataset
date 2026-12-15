# tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de los 24 bloques de atencion del decodificador (disposicion hibrida 3:1) por el operador `LoRAAttention` de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario `tahamajs` como parte de la "Attention Surgery Zoo" de NeuralOps, un proyecto de investigacion sobre cirugia de mecanismos de atencion y operadores subcuadraticos.

El modelo no busca ser un asistente de produccion, sino una pieza experimental: mide cuanto se degrada un transformer pequeno cuando se reemplazan la mayoria de sus capas de atencion por un operador LoRA y cuanto se recupera mediante destilacion de representaciones ocultas. Con 535 millones de parametros totales y un repo de 1,3 GB, es relevante para quien investiga tecnicas de compresion, sustitucion de atencion y destilacion en modelos compactos, no para despliegues conversacionales generales.

La licencia es MIT y el formato de pesos es safetensors, pero la libreria declarada (`neuralops`) no es estandar, por lo que la carga requiere codigo del proyecto NeuralOps en lugar de `transformers` convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo (Qwen2) con 18/24 capas de atencion sustituidas por `LoRAAttention` (hibrido 3:1) |
| Parametros totales | 535.364.224 (segun metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion se hizo a secuencia 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, 1021,18 MB, mas adaptador) |

Datos adicionales de la model card: `D=896`, 24 capas, `H_q=14`, `H_kv=2`, `d_h=64`, RoPE con theta = 1.000.000, soporte GQA y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" determinista `hybrid_3_1`: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, el 75%) usan `LoRAAttention` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` (6 de 24, el 25%) conservan la atencion softmax GQA original como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj`. El propio autor advierte que `LoRAAttention` es un envoltorio PEFT y no un compresor: `compression_rate` ~1.0 y `num_compressed_layers` = 0.

El entrenamiento consiste en una destilacion de conocimiento de dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheado offline de representaciones de NeuralOps. La etapa 1 (30% del presupuesto, 115 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping de gradiente 1.0), minimizando una perdida por capa de MSE mas 0.25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 263 pasos) realiza destilacion de representaciones extremo a extremo con el termino coseno ponderado a 0.50. El profesor de referencia obtiene una perplejidad de 15,38 en WikiText-2; tras el transplante la perplejidad sin destilar se dispara a 126.790,99 y tras la destilacion baja a 207,14.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atencion con GQA y RoPE, con despacho de kernels CUDA, Triton y PyTorch.
- Capacidad conversacional nominal (`pipeline_tag: text-generation`, etiqueta `conversational`), aunque la destilacion se hizo exclusivamente sobre texto de WikiText-2.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla del ingles declarado.

## Casos de uso

- Investigacion en sustitucion de atencion: sirve como punto de partida reproducible para medir el impacto de reemplazar capas softmax por operadores LoRA en un transformer de 0,5B, comparando la perplejidad pre y post destilacion (126.790,99 frente a 207,14).
- Estudio de destilacion de representaciones ocultas: el protocolo de dos etapas con perdida MSE mas coseno sobre estados ocultos por capa se puede replicar o modificar sobre otros datasets para analizar curvas de recuperacion.
- Banco de pruebas de operadores subcuadraticos: la topologia hibrida 3:1 permite evaluar el equilibrio entre eficiencia de atencion y recuperacion de cabezas de induccion en modelos compactos.
- Validacion de infraestructura NeuralOps: el checkpoint se puede usar para verificar la carga de pesos safetensors, el despacho de kernels CUDA/Triton/PyTorch y el serializado determinista de pesos en un entorno de desarrollo.
- Experimentos academicos de perplejidad en lenguaje: al estar evaluado en WikiText-2 a longitud 512, sirve como referencia para comparar tecnicas de cirugia de atencion bajo una metrica comun.
- Docencia y divulgacion tecnica: ilustra de forma cuantitativa por que un transplante de atencion sin reentrenamiento colapsa el modelo y cuanto se recupera con destilacion, con cifras concretas y reproducibles en una GPU de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), secuencia 512, `batch_size=8`, `grad_accum=4`, sobre una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax |
| Perplejidad del estudiante sin destilar (zero-shot tras cirugia) | 126.790,99 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante destilado | 207,14 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -126.583,85 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,84% | Recuperacion desde el pico post-cirugia |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB y los pesos FP16 completos 1021,18 MB, mas el adaptador; en FP16 cabe holgadamente en cualquier GPU con 2-3 GB libres, aunque no se han publicado cifras de consumo real.
- GPU recomendadas: el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion; para inferencia basta una GPU de consumo moderna (RTX 3060 o superior) siempre que se disponga de la libreria NeuralOps.
- Cabe en GPU de consumo: si, segun el tamano de pesos (aproximadamente 1 GB en FP16) y el requisito de kernels CUDA/Triton.
- Opciones de despliegue: la model card declara `library_name: neuralops`, con despacho de kernels CUDA, Triton y PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni `transformers` estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2` | 535.364.224 | No disponible | 207,14 (destilado) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | No disponible en esta ficha | 15,38 (profesor, segun el autor) | No disponible en esta ficha | Hugging Face |
| Alternativas de 0,5B de la familia Qwen2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de 0,5B no esta documentada en la informacion proporcionada; el unico punto de referencia directo es el modelo base, cuya perplejidad de 15,38 frente a 207,14 del estudiante indica una degradacion sustancial pese a la recuperacion del 99,84% respecto al pico post-cirugia.

## Limitaciones y advertencias

- La perplejidad final (207,14) sigue siendo mas de trece veces superior a la del modelo base (15,38); el modelo no es apto para generacion de texto de calidad en produccion.
- La destilacion se realizo exclusivamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otras tareas, dominios o idiomas.
- La model card solo declara ingles; no se documenta soporte multilingue.
- Requiere la libreria NeuralOps y su capa `QwenAttentionAdapter`; no es un checkpoint cargable directamente con `transformers`, lo que limita su portabilidad.
- El operador `LoRAAttention` no comprime (`compression_rate` ~1.0, `num_compressed_layers` = 0), por lo que el checkpoint no ofrece ahorro de memoria ni de computo respecto al modelo base.
- Las metricas de benchmarks estan marcadas como no verificadas (`verified: false`) y proceden unicamente del autor.
- No se han publicado datos de sesgos, alucinacion, longitud de contexto efectiva ni latencia; cualquier uso en produccion exigiria evaluacion propia.
- La licencia MIT permite uso comercial, pero el codigo de NeuralOps y las dependencias asociadas deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `LoRAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
