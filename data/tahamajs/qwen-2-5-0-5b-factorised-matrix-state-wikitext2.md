# tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `factorised_matrix_state` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps Attention Surgery Zoo, y su propósito es explorar atención lineal recurrente de complejidad subcuadrática en modelos causales compactos sin perder la capacidad de recuperación de las capas de atención softmax nativas.

El modelo conserva la arquitectura base Qwen2 (24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000) y un total de 536.396.668 parámetros según los metadatos del Hub. La relevancia es fundamentalmente de investigación: demuestra el procedimiento de "cirugía de atención" y cuantifica el coste de perplejidad que introduce frente al profesor original (15,38 en WikiText-2 frente a 343,56 tras la destilación).

Se distribuye bajo licencia MIT, en formato safetensors con pesos completos en FP16 más un adaptador, y requiere la librería `neuralops` para cargarse, por lo que no es un checkpoint utilizable directamente con `transformers` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con 18/24 capas de atención sustituidas por `factorised_matrix_state` (atención lineal recurrente con estado matricial factorizado vía SVD); 6/24 capas conservan GQA softmax nativa |
| Parametros totales | 536.396.668 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1023,15 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos FP16 + adaptador) |
| Libreria de carga | `neuralops` (no compatible con `transformers` estándar) |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Topologia de cirugia | `hybrid_3_1`: capas transplantadas [0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22]; anclas GQA nativas [3,7,11,15,19,23] |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 bloques decoder, D=896, Hq=14, Hkv=2, dh=64) y aplica una cirugía determinista: 18 capas (75 %) usan el operador `FactorisedMatrixState` envuelto en `QwenAttentionAdapter`, con soporte causal autorregresivo, manejo de GQA y RoPE gestionado por el adaptador. Las 6 capas restantes (25 %, índices 3, 7, 11, 15, 19 y 23) mantienen la atención softmax GQA preentrenada para preservar el enrutamiento contextual global y las cabezas de inducción. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador ofrece despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor). La etapa 1 (30 % del presupuesto, 66 pasos) congela embeddings, MLP y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), optimizando MSE por capa más 0,25 × (1 − coseno). La etapa 2 (70 % del presupuesto, 156 pasos) hace destilación extremo a extremo sobre los 24 flujos residuales con lr 6,0e-5 y un peso de coseno de 0,50. Se usó precisión mixta FP16 con `GradScaler` y pesos maestros en FP32.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Atención lineal recurrente de complejidad subcuadrática en el 75 % de las capas, con despacho CUDA/Triton/PyTorch.
- Soporte de GQA y RoPE (theta 1.000.000) mediante adaptador.
- Capacidad de recuperación contextual global gracias a las 6 capas de atención softmax nativas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para este checkpoint; deben considerarse no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: banco de pruebas reproducible para medir el impacto de sustituir atención softmax por atención lineal recurrente con estado matricial factorizado en un modelo de 0,5B, comparando directamente contra el profesor Qwen2.5-0.5B.
- Estudio de destilación de representaciones: el protocolo en dos etapas y la telemetría publicada (PPL pre-KD de 420.412,82 frente a 343,56 post-KD) sirven como referencia para diseñar experimentos de recuperación tras cirugía de atención.
- Evaluación de kernels: al incluir despacho CUDA/Triton/PyTorch, permite comparar latencia y corrección numérica de los tres backends en el operador `factorised_matrix_state`.
- Prototipado de modelos compactos en entornos con recursos limitados: con 536M parámetros y pesos FP16 de ~1 GB, cabe en GPUs de consumo para experimentos de generación de texto en inglés.
- Validación de la topología híbrida 3:1: útil para analizar qué proporción de capas softmax es necesaria para mantener las cabezas de inducción en modelos pequeños.
- Docencia y divulgación: ejemplo práctico de cirugía de atención y destilación con presupuesto de cómputo reducido (una RTX 3090) y caché offline de representaciones del profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante pre-destilacion (zero-shot) | 420.412,82 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad del estudiante post-destilacion | 343,56 | Tras destilacion de representaciones en 2 etapas |
| Delta absoluto de perplejidad | −420.069,27 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,92 % | Recuperacion desde el pico zero-shot |

Evaluado sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en FP16 para los pesos (1023,15 MB de pesos completos más adaptador), más overhead de activaciones y caché KV; el modelo base de 0,5B con contexto corto suele caber en 2-3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 en contextos moderados; el autor entrenó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para pruebas.
- Opciones de despliegue: requiere la librería `neuralops` (los pesos no son cargables con `transformers` estándar); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El operador incluye kernels CUDA, Triton y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2 | 536M | No disponible | PPL 343,56 en WikiText-2 (validacion) | MIT | Hugging Face, requiere `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | Hasta 32.768 tokens (modelo base) | PPL 15,38 en WikiText-2 segun la model card | Apache 2.0 | Hugging Face, `transformers` |
| Qwen/Qwen2.5-1.5B | ~1,5B | Hasta 32.768 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| Otros checkpoints de NeuralOps Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (segun el repositorio) | Hugging Face |

La comparativa relevante es frente al propio profesor: el checkpoint destilado sacrifica dos órdenes de magnitud de perplejidad (343,56 frente a 15,38) a cambio de una topología mayoritariamente lineal; no se han publicado métricas de eficiencia (latencia, memoria de caché KV) que cuantifiquen la ganancia.

## Limitaciones y advertencias

- Perplejidad muy superior a la del modelo base (343,56 frente a 15,38), lo que indica una degradación sustancial de la calidad de generación pese a la recuperación del 99,92 % respecto al estado zero-shot.
- Requiere la librería `neuralops` para cargarse; no es compatible con el ecosistema `transformers`, vLLM, llama.cpp ni Ollama, lo que limita su uso en producción.
- Solo se documenta inglés como idioma soportado; el comportamiento multilingüe no está evaluado.
- La evaluación se limita a WikiText-2 con longitud de secuencia 512; no hay datos de contexto largo, razonamiento, código ni matemáticas.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al derivar de Qwen2.5-0.5B, hereda los sesgos del corpus de entrenamiento del modelo base, pero no se han medido.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar las condiciones de ambos antes de un despliegue comercial.
- Checkpoint de investigación con 85 descargas y 0 likes; no hay evidencia de validación por la comunidad ni mantenimiento garantizado.
- No se documentan longitudes de contexto efectivas del operador `factorised_matrix_state` ni su comportamiento más allá de 512 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
