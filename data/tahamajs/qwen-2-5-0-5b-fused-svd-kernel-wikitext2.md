# tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `FusedSVDKernelAttention` de la libreria NeuralOps, un modulo de atencion lineal basado en SVD y kernel con complejidad subcuadratica. Tras la cirugia de atencion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre representaciones ocultas usando WikiText-2 (`wikitext-2-raw-v1`).

El objetivo del experimento es evaluar si es viable reemplazar atencion softmax GQA por atencion lineal subcuadratica en un modelo causal compacto de 0,5B manteniendo la funcionalidad de generacion de texto. Los resultados publicados por el autor muestran una perplejidad de 364,46 en WikiText-2 tras la destilacion, frente a 15,38 del modelo profesor original y 821.427,41 inmediatamente despues de la cirugia, lo que indica una recuperacion del 99,96% respecto al pico post-quirurgico pero una degradacion sustancial respecto al modelo base.

Es relevante como referencia tecnica para investigacion en atencion subcuadratica, destilacion de representaciones y cirugia de arquitecturas, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 hibrido: 18/24 capas con `FusedSVDKernelAttention` (atencion lineal SVD-kernel) y 6/24 capas con atencion GQA softmax nativa |
| Parametros totales | 533.299.840 (pesos completos segun metadatos del Hub); el modelo base declara 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32K, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en FP16 completos, 1017,23 MB, mas adaptador) |
| Idiomas soportados | ingles (tag `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos FP16 + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimension de cabeza 64) y aplica una cirugia de atencion determinista con ratio `hybrid_3_1`: las capas en indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `FusedSVDKernelAttention` envuelto en un `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atencion GQA softmax preentrenada como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta causalidad autoregresiva, RoPE (theta=1.000.000) mediante adaptador y despacho de kernel en tres niveles (CUDA, Triton, PyTorch).

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2, ejecutada en una RTX 3090 de 24 GB con arquitectura de cache offline de representaciones (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 129 pasos) congelo embeddings, MLPs y `lm_head`, entrenando solo modulos de atencion y layernorm con AdamW (lr=2,0e-4, weight decay 0,01, clipping 1,0) y una perdida de alineacion MSE + 0,25*(1 - coseno). La etapa 2 (70% del presupuesto, 296 pasos) aplico destilacion end-to-end de representaciones en los 24 flujos residuales con MSE + 0,50*(1 - coseno) y lr=6,0e-5, con pesos maestros FP32 y AMP FP16.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno basica (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la cirugia y la destilacion.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los tags.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para estudiar el impacto de sustituir atencion softmax por operadores SVD-kernel en modelos causales pequenos, comparando perplejidad antes y despues de la destilacion.
- Experimentos de cirugia de arquitectura: permite evaluar tecnicas de transplant de pesos y herencia de proyecciones (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en modelos Qwen2 con GQA.
- Destilacion de representaciones ocultas: el protocolo de dos etapas y la cache offline de representaciones son reutilizables como receta para destilar otros modelos en GPUs de consumo (24 GB).
- Benchmarking de eficiencia de atencion lineal: util para medir latencia y memoria de `FusedSVDKernelAttention` frente a atencion GQA en secuencias largas, aunque el modelo no esta pensado para produccion.
- Prototipado de pipelines de generacion de texto en ingles con modelos pequenos: puede usarse en entornos de desarrollo para validar integraciones con librerias de inferencia antes de pasar a un modelo base completo.
- Docencia y divulgacion tecnica: ejemplo practico de hibridacion 3:1 entre atencion lineal y softmax, con telemetria completa de perplejidad pre y post-destilacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), medidos sobre WikiText-2 (`wikitext-2-raw-v1`, split validation) con longitud de secuencia 512, batch_size=8 y grad_accum=4 en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor |
|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 |
| Perplejidad del estudiante zero-shot tras la cirugia (pre-KD) | 821.427,41 |
| Perplejidad del estudiante tras destilacion (post-KD) | 364,46 |
| Delta absoluto de perplejidad | -821.062,95 |
| Reduccion relativa de perplejidad | 99,96% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB en FP16 (pesos completos de 1017,23 MB mas adaptador y overhead de activaciones); en cuantizacion de 8 bits o 4 bits no hay datos publicados, pero por tamano cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para FP16; el entrenamiento de destilacion se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la libreria declarada es `neuralops`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `FusedSVDKernelAttention` requiere el codigo de NeuralOps.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2` | 533M | no disponible | 364,46 (post-KD) | MIT | Hugging Face, libreria neuralops |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | hasta 32K segun documentacion del base | 15,38 (profesor) | Apache 2.0 (segun el modelo base; no confirmado en la informacion) | Hugging Face, amplio soporte de librerias |
| Alternativas de 0,5B con atencion lineal: no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra una degradacion de perplejidad de mas de 23 veces (364,46 frente a 15,38), coherente con un experimento de investigacion y no con un modelo optimizado para uso general.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad post-destilacion (364,46) es muy superior a la del modelo base (15,38), por lo que la generacion de texto sera de baja calidad y propensa a incoherencias.
- Riesgo alto de alucinacion y salidas incoherentes derivado de la cirugia de atencion y de la destilacion limitada (425 pasos totales sobre WikiText-2).
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen2.5-0.5B.
- Limitaciones de idioma: solo ingles segun los tags; no se garantiza soporte multilingue.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial.
- Dependencia de la libreria NeuralOps: el operador `FusedSVDKernelAttention` no es estandar en transformers, por lo que la inferencia requiere el codigo de NeuralOps o una reimplementacion del adaptador.
- No apto para produccion: el checkpoint es un artefacto de investigacion con 173 descargas y 0 likes; no hay evidencia de validacion en tareas downstream distintas de WikiText-2.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
