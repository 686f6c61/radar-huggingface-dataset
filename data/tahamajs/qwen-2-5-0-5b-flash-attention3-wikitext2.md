# tahamajs/qwen-2.5-0.5b-flash-attention3-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-flash-attention3-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `flash_attention3` de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. El modelo pertenece al "Attention Surgery Zoo" de NeuralOps, un proyecto centrado en trasplantes quirurgicos de operadores de atencion subcuadraticos en modelos causales pequenos.

El modelo base Qwen2.5-0.5B tiene 494 millones de parametros (535.364.224 segun los metadatos del Hub), 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 cabezas KV con GQA. El checkpoint resultante conserva la arquitectura Qwen2 con RoPE (theta = 1.000.000) y mantiene 6 capas ancla (indices 3, 7, 11, 15, 19 y 23) con atencion softmax GQA original para preservar el enrutamiento contextual global.

Su relevancia es metodologica mas que de rendimiento: documenta de forma reproducible el coste de sustituir atencion exacta por un operador alternativo (la perplejidad salta de 15,38 a 779.190,64 tras el trasplante) y hasta donde puede recuperarse mediante destilacion de representaciones ocultas (hasta 669,12). Es un caso de estudio sobre cirugia de atencion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `flash_attention3` y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M segun la model card para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluacion se hizo a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | ingles (segun la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 bloques de decoder con dimension 896, 14 cabezas de consulta, 2 cabezas KV (GQA), dimension de cabeza 64 y RoPE con theta = 1.000.000. Sobre esa base se aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `flash_attention3` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada como anclas de recuperacion. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

El entrenamiento consiste en una destilacion de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 121 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr = 2,0e-4, weight decay 0,01, grad clipping 1,0) y AMP FP16, minimizando MSE por capa mas 0,25 veces (1 - coseno). La etapa 2 (70% del presupuesto, 279 pasos) hace destilacion extremo a extremo sobre los 24 flujos residuales con lr = 6,0e-5 y peso de coseno 0,50, omitiendo `lm_head` para maximizar el rendimiento. La evaluacion se realizo con longitud de secuencia 512, batch size 8 y acumulacion de gradiente 4.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atencion con GQA y RoPE, con despacho de kernel en tres niveles (CUDA nativo / Triton) para el operador `flash_attention3`.
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- El modelo base Qwen2.5-0.5B soporta multilingue, pero la model card de este checkpoint solo declara ingles.

## Casos de uso

- Investigacion sobre cirugia de atencion: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion exacta por operadores subcuadraticos en modelos pequenos, comparando la perplejidad pre y post destilacion (779.190,64 frente a 669,12).
- Estudio de destilacion de representaciones ocultas: el protocolo de dos etapas con congelacion selectiva y cache offline de representaciones del profesor es replicable en una sola RTX 3090 de 24 GB, util para disenar experimentos de recuperacion tras modificaciones arquitectonicas.
- Banco de pruebas de kernels: las 18 capas con `flash_attention3` y el adaptador `QwenAttentionAdapter` permiten validar el despacho CUDA/Triton y la expansion GQA (2 a 14 cabezas KV) en un modelo de 0,5B con coste de ejecucion bajo.
- Docencia y formacion: ejemplo practico de como un trasplante de operador sin reentrenamiento completo degrada severamente la perplejidad y de como la destilacion recupera solo una fraccion, ilustrando la sensibilidad de los modelos compactos a cambios en la atencion.
- Evaluacion comparativa de operadores de atencion: punto de partida para contrastar `flash_attention3` con otras variantes del Attention Zoo de NeuralOps bajo el mismo protocolo de evaluacion en WikiText-2.
- Analisis de telemetria de entrenamiento: los datos de ejecucion (121 + 279 pasos, presupuestos 30/70, hiperparametros) permiten reproducir y auditar el coste computacional de la destilacion en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados), evaluados en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad del estudiante tras el trasplante (zero-shot) | 779.190,64 | Inmediatamente despues de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 669,12 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -778.521,52 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,91% | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1,02 GB (1021,18 MB segun la model card); con cache KV y overhead de ejecucion, el modelo cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion, aunque la inferencia no requiere esa capacidad.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: la libreria declarada es `neuralops` (requerida para el operador `flash_attention3` y el adaptador `QwenAttentionAdapter`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. El despacho de kernel es CUDA/Triton.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| qwen-2.5-0.5b-flash-attention3-wikitext2 (este) | 535M | no disponible | 669,12 (post-KD) | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (modelo base) | Hugging Face, transformers |
| Qwen/Qwen2.5-1.5B | ~1.500M | 32.768 tokens | no disponible en esta informacion | Apache 2.0 | Hugging Face, transformers |

La comparativa relevante es frente al propio modelo base: el checkpoint destilado presenta una perplejidad 43 veces superior (669,12 frente a 15,38), lo que refleja que la sustitucion de 18/24 capas por `flash_attention3` no se recupera completamente con el presupuesto de destilacion aplicado.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad post-destilacion (669,12) es muy superior a la del modelo base (15,38); no es apto para uso en produccion ni para tareas de generacion de texto de calidad.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base, pero no se documentan analisis especificos.
- Riesgo de alucinacion: elevado, dado el deterioro de la modelizacion del lenguaje evidenciado por la perplejidad.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto efectiva no esta documentada y la evaluacion se realizo a 512 tokens.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0; conviene verificar la compatibilidad en usos comerciales.
- Dependencia de la libreria `neuralops`: el operador `flash_attention3` y el adaptador `QwenAttentionAdapter` no forman parte de transformers, por lo que la carga requiere esa libreria y kernels CUDA/Triton.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`; el autor no ha publicado benchmarks estandar adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-flash-attention3-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `flash_attention3`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3.py
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
