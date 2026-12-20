# tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `compressed_attention` (`CompressedAttentionLayer`) de la librería NeuralOps, basado en atención multi-cabeza comprimida mediante descomposición en valores singulares truncada (SVD). Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre representaciones ocultas usando WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El modelo resuelve un problema de eficiencia: reducir el coste de la atención cuadrática en un modelo causal compacto de 0,5B manteniendo, al mismo tiempo, capacidad de recuperación contextual mediante capas ancla de atención GQA nativa. Es relevante como banco de pruebas reproducible de "attention surgery": el autor publica telemetría completa del proceso, incluida la perplejidad antes y después de la destilación.

El resultado es un modelo de generación de texto en inglés, con licencia MIT, que conserva la arquitectura base Qwen2.5-0.5B (24 capas, dimensión 896, GQA con 14 cabezas de consulta y 2 de clave/valor) pero con un 75% de sus bloques de atención reemplazados por el operador subcuadrático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atención híbrida: 18/24 capas `compressed_attention` (SVD truncada) y 6/24 capas GQA softmax nativas |
| Parametros totales | 501.827.200 (según metadatos del Hub); la model card cita 494M para la base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación se realizó a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 957,20 MB) |
| Idiomas soportados | Inglés (`language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo) más adaptador |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repo | 1,1 GB |
| Descargas / likes | 341 / 2 |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B`: 24 bloques de decoder, dimensión de modelo D=896, 14 cabezas de consulta y 2 cabezas de clave/valor (GQA), dimensión por cabeza d_h=64 y RoPE con theta=1.000.000. La intervención aplica una proporción determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `compressed_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única `o_proj` (sin proyecciones de salida duplicadas) y expansión de cabezas KV de 2 a 14. El operador soporta máscara causal autorregresiva, GQA y RoPE, y ofrece despacho de kernels en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre representaciones ocultas, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM de profesor en GPU. La etapa 1 (30% del presupuesto, 76 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 y GradScaler, minimizando un MSE por capas más 0,25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto) realiza destilación de representaciones extremo a extremo; la model card no detalla el resto de hiperparámetros en la información disponible. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con pipeline `text-generation`.
- Razonamiento y comprensión de lenguaje heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilación (perplejidad 95,76 frente a 15,38 del profesor).
- Soporte de atención causal con GQA y RoPE, lo que permite integrarlo en flujos de generación estándar de la familia Qwen2.
- Despacho de kernels en CUDA, Triton y PyTorch, útil para experimentación en distintos backends.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como referencia reproducible para medir el impacto de sustituir bloques de atención por operadores SVD en modelos causales pequeños, comparando perplejidad antes y después de la destilación.
- Experimentación con proporciones híbridas: permite evaluar la relación 3:1 entre capas comprimidas y capas ancla GQA, y sirve de base para probar otras proporciones (2:1, 4:1) en el mismo backbone.
- Validación de pipelines de destilación: la telemetría publicada (PPL 340.984,77 tras la cirugía y 95,76 tras la destilación) permite calibrar protocolos de destilación de representaciones en dos etapas sobre hardware de consumo (RTX 3090).
- Docencia y formación técnica: modelo pequeño (0,5B) con licencia MIT que cabe en GPUs de consumo y permite ilustrar conceptos de GQA, RoPE, SVD y destilación sin grandes requisitos de infraestructura.
- Prototipado de generación de texto en inglés con restricciones de memoria: al ocupar 957,20 MB en FP16, puede desplegarse en entornos con VRAM limitada para pruebas de generación y evaluación de perplejidad sobre WikiText-2.
- Benchmarking de kernels: el despacho CUDA/Triton/PyTorch permite comparar rendimiento de implementaciones del mismo operador en tareas de language modeling.
- No se recomienda su uso en producción de atención al cliente, generación de código o agentes: la degradación de perplejidad frente al profesor (95,76 frente a 15,38) y la ausencia de documentación sobre tool calling lo desaconsejan para esos escenarios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad zero-shot del estudiante tras la cirugía (pre-KD) | 340.984,77 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras la destilación (post-KD) | 95,76 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −340.889,02 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,97% | Recuperación desde el pico post-cirugía |

Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (pesos de 957,20 MB) más la memoria de activaciones y caché KV, que depende de la longitud de contexto; a secuencia 512 el consumo adicional es moderado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16 a contextos cortos; la RTX 3090 de 24 GB se usó para la destilación, no es necesaria para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones de menor precisión, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: la librería declarada es `neuralops`, con despacho CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible; al estar en formato safetensors y basarse en Qwen2, la integración con frameworks de la familia Qwen2 requeriría adaptar el operador `compressed_attention`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2` | 501.827.200 | No disponible (evaluado a 512) | 95,76 (post-KD) | MIT | Hugging Face, librería neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (según documentación de Qwen2.5) | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens (según documentación de Qwen2.5) | No disponible | Apache 2.0 (según el modelo base) | Hugging Face, transformers |

La comparativa se limita al mismo backbone porque no se dispone de datos de otros modelos con atención SVD comparable en la información proporcionada. El modelo destilado presenta una perplejidad 6,2 veces mayor que el profesor, lo que cuantifica el coste de la sustitución de atención; a cambio, ofrece un operador subcuadrático y una licencia MIT más permisiva que la del modelo base.

## Limitaciones y advertencias

- Degradación de calidad: la perplejidad post-KD (95,76) es muy superior a la del profesor (15,38); el modelo no es adecuado para tareas que requieran la fidelidad del Qwen2.5-0.5B original.
- La perplejidad declarada tiene `verified: false` en el model-index; no ha sido verificada de forma independiente.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B y entrenarse en WikiText-2, es previsible que herede sesgos del corpus y del modelo base, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información disponible; la destilación sobre un corpus enciclopédico pequeño (WikiText-2) y la degradación de perplejidad sugieren un riesgo elevado en generación abierta.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto máxima no está documentada y la evaluación se hizo a 512 tokens.
- Restricciones de licencia: MIT, permisiva para uso comercial; no obstante, el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0 según su documentación, por lo que conviene revisar las obligaciones combinadas.
- Caveat de producción: el operador `compressed_attention` requiere la librería `neuralops` y no se documenta compatibilidad con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su despliegue directo.
- El checkpoint se presenta como resultado de investigación en "attention surgery"; no hay evidencia de evaluación en tareas downstream (razonamiento, código, matemáticas) más allá de la perplejidad en WikiText-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
