# tahamajs/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por el operador `FullAttention` de la librería NeuralOps, manteniendo 6 capas ancla con la atención GQA original de Qwen2. El resultado es un modelo denso de 535.364.224 parámetros de pesos con topología híbrida 3:1, entrenado después mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo forma parte de la Attention Surgery Zoo de Hoosha AI, un banco de pruebas controlado para comparar arquitecturas de atención dentro de un mismo backbone. Su utilidad principal no es la generación de texto en producción, sino la evaluación empírica del impacto de reemplazar mecanismos de atención en modelos causales pequeños. Tras la cirugía, la perplejidad cero-shot se dispara a 460.802,45 y la destilación la reduce un 99,95 % hasta 215,59, todavía muy lejos del baseline del profesor (15,38).

Es relevante ahora porque documenta de forma reproducible el coste de recuperación de una sustitución de operadores de atención y proporciona pesos FP16 en safetensors junto con un adaptador, lo que permite reproducir el experimento en una única GPU de consumo como la RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso Qwen2 con topología híbrida 3:1 (18/24 capas con `FullAttention` de NeuralOps envuelto en `QwenAttentionAdapter`, 6/24 capas con GQA nativa de Qwen2) |
| Parametros totales | 535.364.224 (pesos del checkpoint en el Hub); 494 M declarados para el backbone Qwen2.5-0.5B base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; evaluado a secuencia de 512 tokens |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en FP16 (1021,18 MB) más adaptador |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; los metadatos del Hub indican "no disponibles") |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, 1021,18 MB, más adaptador) |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen2.5-0.5B`: 24 capas de decodificador, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza d_h=64 y RoPE con theta=1.000.000. Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `FullAttention`, que es atención multi-cabeza escalada estándar (Vaswani et al., 2017) con soporte causal, GQA y RoPE, mientras que [3, 7, 11, 15, 19, 23] conservan la atención GQA nativa como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, sin proyecciones de salida duplicadas y con expansión de cabezas KV de 2 a 14. El operador dispone de despacho de kernels en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento es una destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM para el profesor. La etapa 1 (presupuesto del 30 %, 117 pasos) congela embeddings, MLP y `lm_head` y entrena solo atención y normalizaciones con AdamW (lr=2.0e-4), pesos maestros FP32 y AMP FP16 con `GradScaler`. La información disponible se interrumpe en ese punto del protocolo. En la evaluación a secuencia 512 (batch_size=8, grad_accum=4) la perplejidad pasa de 460.802,45 tras la cirugía a 215,59 tras la destilación, frente a 15,38 del profesor.

## Capacidades

- Generación de texto causal autorregresiva y modelado de lenguaje.
- Soporte de GQA y RoPE en las capas sometidas a cirugía, además de atención causal enmascarada.
- Funciona como variante experimental dentro de un banco de comparación de arquitecturas de atención, no como modelo optimizado para tareas downstream.
- Capacidad multilingüe limitada de facto al inglés según la model card.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento extends (etiquetas think) en la información disponible.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación reproducible sobre cirugía de atención: sustituir 18 de 24 capas por un operador estándar y medir la caída de perplejidad es un experimento de ablación que cabe en una RTX 3090 con 24 GB.
- Validación de pipelines de destilación por representaciones ocultas: el checkpoint sirve como referencia de partida (perplejidad 460.802,45) y de llegada (215,59) para comparar protocolos de destilación.
- Desarrollo y depuración de dispatch de kernels CUDA/Triton/PyTorch: el operador `FullAttention` con despacho en tres niveles permite verificar corrección numérica y rendimiento de cada ruta.
- Benchmarking de la librería NeuralOps: al estar serializado como parte de la Attention Zoo, se integra en la evaluación comparativa frente a otras variantes de atención del mismo backbone.
- Estudio de balanceo entre eficiencia y recuperación de contexto: la convivencia de 18 capas intervenidas y 6 anclas GQA permite medir cuántas capas nativas son necesarias para conservar el enrutamiento contextual.
- Docencia y prototipado sobre modelos compactos: 535 M de parámetros en FP16 ocupan algo más de 1 GB, lo que permite ejecutar experimentos de mecanismos de atención en portátiles con GPU de gama media.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por el Hub):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) en WikiText-2 (validación) | 15,38 | Referencia de atención GQA softmax causal |
| Perplejidad del estudiante antes de destilación (cero-shot) | 460.802,45 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación post-KD | 215,59 | Declarada en el model-index, `verified: false` |
| Delta absoluto de perplejidad | -460.586,86 | Reducción lograda mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación respecto al pico post-cirugía |

Evaluado en WikiText-2 (`wikitext-2-raw-v1`, split de validación) con longitud de secuencia 512, batch_size=8 y grad_accum=4 en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1021,18 MB en FP16 más adaptador, por lo que se necesita algo más de 1 GB solo para pesos; con caché KV, pooling y overhead del runtime, entre 2 y 3 GB en FP16.
- GPU recomendadas para el entrenamiento destilado que describe el autor: NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicados al profesor gracias a la caché offline de representaciones.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y portátiles con 4 GB o más de VRAM en FP16; en cuantización int8 o int4 el margen aumenta, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: la librería de referencia es `neuralops` y los pesos están en safetensors con adaptador; vLLM, TGI, llama.cpp y Ollama requieren conversión previa porque el checkpoint incorpora operadores `FullAttention` personalizados que no son estándar en los runtimes de `transformers`.
- Latencia y throughput: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` | 535,36 M | No disponible | 215,59 post-KD (profesor 15,38) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494 M | No disponible | 15,38 (referencia del profesor, WikiText-2) | Apache 2.0 | Hugging Face, ecosistema `transformers` |
| Otras variantes de la Attention Zoo de Hoosha AI | No disponible | No disponible | Consultables en `Hooshaai/neuralops-results` | No disponible en la información proporcionada | Hugging Face, leaderboard de la Attention Zoo |

La comparativa directa más relevante es frente al modelo base: el checkpoint sometido a cirugía y destilación multiplica por unas 14 veces la perplejidad del profesor (215,59 frente a 15,38), lo que cuantifica el coste de sustituir el mecanismo de atención en un modelo de 0,5 B con este protocolo de destilación.

## Limitaciones y advertencias

- La perplejidad post-destilación (215,59) está muy lejos del baseline del profesor (15,38): el modelo no es adecuado para producción ni para tareas generativas de calidad sin un entrenamiento adicional mucho más prolongado.
- La métrica de 215,59 está marcada como no verificada (`verified: false`) y procede exclusivamente del autor.
- El protocolo de destilación que describe la model card se corta en la etapa 1 (117 pasos, 30 % del presupuesto); no se detalla la etapa 2 en la información disponible, por lo que la reproducibilidad completa no está garantizada.
- Los pesos incorporan operadores de atención personalizados (`FullAttention`, `QwenAttentionAdapter`) que requieren la librería `neuralops`; la carga directa en `transformers`, vLLM, TGI, llama.cpp u Ollama no está soportada de serie.
- El modelo se ha destilado únicamente sobre WikiText-2 en inglés a secuencia 512; no hay evidencia de capacidades multilingües, de contexto largo ni de seguimiento de instrucciones.
- No se han publicado resultados en benchmarks estándar de razonamiento, código o matemáticas, por lo que las capacidades downstream son desconocidas.
- Aunque la licencia del checkpoint es MIT, el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; para uso comercial debe comprobarse la compatibilidad de obligaciones de atribución de ambas licencias.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; la drástica degradación de perplejidad sugiere mayor probabilidad de generaciones incoherentes o erroneas.
- No se publican cifras de latencia, throughput ni consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-full-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `FullAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard de la Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de métricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
