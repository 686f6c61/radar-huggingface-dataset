# syntropic-clx/Clyx_0.3-635.51M-BASE

## Resumen

Clyx 0.3 — 635.51M BASE es un modelo de lenguaje causal decoder-only de 635,5 millones de parametros entrenado desde cero por syntropic-clx, sin reutilizar pesos preentrenados de terceros. Se distribuye como checkpoint BASE, es decir, sin ajuste por instrucciones ni alineamiento: su funcion es la continuacion de texto y servir como base para experimentacion e investigacion en modelos de lenguaje de pequeno tamano.

La arquitectura es un Transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion con query grouping (GQA, 24 cabezas de query y 4 de clave/valor), codificacion posicional RoPE con base 10.000, tamano oculto de 1.536, 24 capas y un vocabulario de 32.768 tokens con tokenizer ByteLevel BPE y embeddings atados. El contexto maximo es de 2.048 tokens, aunque el entrenamiento se realizo con secuencias de 1.024 tokens.

El modelo se entreno sobre aproximadamente 2,12 mil millones de tokens de entrenamiento y 20,8 millones de validacion, con una mezcla de texto en ruso, texto en ingles, codigo Python y codigo C/C++. El corpus preparado es privado y no se incluye en el repositorio. Su relevancia actual es acotada: se trata de una pieza de investigacion reproducible y de bajo coste computacional (entrenada en una unica A100 SXM4 de 80 GB en BF16) util para estudiar implementaciones propias de Transformer, hacer preentrenamiento adicional o servir de punto de partida para un ajuste supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), implementacion propia en PyTorch |
| Parametros totales | 635.512.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (export en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en), ruso (ru); incluye codigo Python y C/C++ en el corpus |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP32, 3 shards, ~2,54 GB) con `model.safetensors.index.json` |

| Parametro adicional | Valor |
|---|---|
| Tamano oculto | 1.536 |
| Capas | 24 |
| Cabezas de query / clave-valor | 24 / 4 (GQA) |
| Tamano intermedio (FFN) | 4.096 |
| Normalizacion | RMSNorm |
| Activacion | SwiGLU |
| Codificacion posicional | RoPE, base 10.000 |
| Vocabulario | 32.768 tokens |
| Tokenizer | ByteLevel BPE |
| Embeddings | Atados entrada/salida |
| Precision de exportacion | FP32 |
| Hardware de entrenamiento | NVIDIA A100 SXM4 80 GB, BF16 mixed precision |
| Optimizador | Fused AdamW, LR inicial 3e-4, minimo 3e-5, cosine decay con warmup, grad clipping 1.0 |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de Transformer decoder-only con las modificaciones habituales de los LLM modernos: pre-normalizacion con RMSNorm, SwiGLU en la capa feed-forward, atencion con grouped-query attention (ratio 6:1 entre cabezas de query y de clave/valor, lo que reduce el coste de cache KV) y RoPE como codificacion posicional relativa. Los embeddings de entrada y la cabeza de salida estan atados, lo que ahorra 32.768 x 1.536 parametros. La implementacion es propia, en PyTorch, y se exporta en FP32 dividida en tres shards de Safetensors.

El entrenamiento se realizo desde cero, sin pesos externos, sobre un corpus privado de unos 2,12 mil millones de tokens de entrenamiento y 20,8 millones de validacion, compuesto por texto en ruso, texto en ingles, codigo Python y codigo C/C++. Se optimizo con Fused AdamW, BF16 mixed precision, programacion cosine con warmup, LR inicial 3e-4 y final 3e-5, con clipping de gradiente 1.0 y secuencias de 1.024 tokens, dentro de un presupuesto objetivo de 2.000.011.264 tokens presentados. El checkpoint publicado corresponde al mejor checkpoint de validacion de esa ejecucion. No se documentan fases de RLHF, DPO ni SFT; tampoco innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion y continuacion de texto en ingles y ruso, con calidad variable segun dominio y prompt.
- Modelado de codigo Python y C/C++ a nivel de continuacion de secuencias, no de resolucion de tareas.
- Razonamiento y matematicas: no disponible como capacidad fiable; al ser un modelo BASE, un prompt como "2 + 2 =" se trata como texto a continuar, no como una peticion.
- Tool calling / function calling: no soportado de forma fiable (la model card lo descarta explicitamente para este checkpoint).
- Agentes y razonamiento multi-paso: no soportado sin ajuste adicional.
- Capacidades multilingues: limitadas a ingles y ruso, con corpus que no cubre otros idiomas.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio, sin etiquetas think).
- Base para preentrenamiento adicional, ajuste por instrucciones y adaptacion de dominio por parte del usuario.

## Casos de uso

- Experimentacion con continuacion de texto multilingue: el modelo permite estudiar como un Transformer de 635 M parametros entrena desde cero en una mezcla bilingue ingles/ruso, comparando curvas de perdida y calidad de continuacion con prompts controlados.
- Estudio y validacion de implementaciones propias de Transformer: al ser una implementacion custom con GQA, RMSNorm, SwiGLU y RoPE, sirve como referencia para verificar que una implementacion propia reproduce pesos y salidas coherentes.
- Preentrenamiento adicional sobre corpus compatible: el checkpoint BASE puede continuar el preentrenamiento con un corpus nuevo (por ejemplo, dominio juridico o medico en ruso) usando el mismo tokenizer ByteLevel BPE y una ventana de 1.024-2.048 tokens.
- Punto de partida para SFT o instruction tuning: investigadores con pocos recursos pueden aplicar un ajuste supervisado ligero para convertir el modelo en un asistente de dominio acotado, con la advertencia de que partira de una base de solo 2B tokens vistos.
- Generacion de codigo como autocompletado experimental: dado su entrenamiento con Python y C/C++, puede usarse para probar autocompletado de fragmentos cortos en entornos de investigacion, no en produccion.
- Evaluacion comparativa de modelos pequenos from-scratch: sirve como baseline de 635 M parametros en estudios sobre escalado, mezcla de datos y tecnicas de tokenizacion, con coste de inferencia muy bajo.
- Docencia y divulgacion: su tamano permite ejecutarlo en una unica GPU consumer y explicar de extremo a extremo el pipeline de entrenamiento e inferencia de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman puntuaciones de MMLU, GSM8K, ARC, HumanEval ni de otros benchmarks para esta release, y advierte de que una perdida de lenguaje menor no implica capacidad de seguir instrucciones ni de razonar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: unos 2,54 GB solo para pesos, mas cache KV y activaciones; en la practica, entre 4 y 6 GB para contextos de 2.048 tokens.
- VRAM estimada en BF16/FP16: aproximadamente 1,3 GB para pesos, con margen para cache KV; ClyxBox usa BF16 nativo en GPUs CUDA compatibles y FP32 en el resto (incluida NVIDIA T4).
- GPUs recomendadas: A100 SXM4 80 GB para reproducir el entrenamiento; para inferencia basta una T4, RTX 3060 12 GB, RTX 4090 o cualquier GPU con 6 GB o mas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: el runtime oficial es ClyxBox (`pip install clyxbox==2026.12.3`), con `ClyxPipeline.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Clyx 0.3 — 635.51M BASE | 635,5 M | 2.048 | en, ru, codigo | Apache-2.0 | Entrenado desde cero, BASE, sin benchmarks publicados |
| GPT-2 medium (referencia de tamano) | 355 M | 1.024 | en | MIT | Modelo historico de OpenAI; comparacion solo por orden de magnitud |
| Pythia-410M (referencia de tamano) | 410 M | 2.048 | en | Apache-2.0 | Suite de EleutherAI con checkpoints intermedios y evaluacion publica |
| SmolLM-360M (referencia de tamano) | 360 M | 2.048 | en, codigo | Apache-2.0 | Modelo pequeno de Hugging Face con datos curados |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No esta ajustado por instrucciones, ni alineado, ni entrenado para seguridad: puede generar texto incompleto, repetitivo, gramaticalmente incorrecto, factualmente erroneo o incoherente.
- Riesgo alto de alucinacion: no debe usarse como base de datos factual ni como asistente conversacional de produccion sin entrenamiento y evaluacion adicionales.
- Contexto limitado a 2.048 tokens y entrenamiento con secuencias de 1.024; el rendimiento decae fuera de esa ventana.
- Cobertura linguistica restringida a ingles y ruso; no hay garantias en otros idiomas.
- El corpus de entrenamiento es privado y las fuentes originales conservan sus propias licencias; la licencia Apache-2.0 del repositorio no sustituye esas obligaciones, por lo que hay que revisar las licencias de origen antes de redistribuir comercialmente o integrar el modelo en un producto.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus bilingue no filtrado es esperable que herede sesgos de las fuentes; no se ha realizado ninguna evaluacion de sesgo.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- El runtime ClyxBox es propio y la version fijada (2026.12.3) condiciona la reproducibilidad; no hay integracion estandar con ecosistemas como transformers o vLLM.
- El repositorio incluye solo pesos, configuracion, tokenizer y documentacion; no se publican datos, scripts de entrenamiento ni resultados de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntropic-clx/Clyx_0.3-635.51M-BASE
- Runtime de inferencia ClyxBox (PyPI): `python -m pip install --upgrade clyxbox==2026.12.3` (no se proporciona URL de repositorio en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
