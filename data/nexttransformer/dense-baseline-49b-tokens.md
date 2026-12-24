# NextTransformer/Dense-Baseline-49B-Tokens

## Resumen

NextTransformer Dense-Baseline-49B-Tokens es un checkpoint de lenguaje causal de tipo transformer denso desarrollado por NextTransformer (proyecto Interactive-Active-AI). Con 1.355.810.568 parámetros, se presenta como la línea base de referencia dentro de una comparación de arquitecturas que emplea 49.152 millones de tokens de entrenamiento. El modelo utiliza atención causal completa en todas las capas y fue preentrenado sobre el dataset ClimbMix durante 46.875 actualizaciones.

Su relevancia es metodológica más que de producto: sirve como punto de comparación cuantitativo para medir el efecto de arquitecturas alternativas (probablemente variantes lineales o dispersas de atención) bajo un mismo presupuesto de entrenamiento. El contexto es de 2.048 tokens, una ventana corta para los estándares actuales, y no se documentan capacidades de tool calling, agentes ni instrucción post-entrenamiento.

Se distribuye en formato safetensors con su propio paquete de inferencia (`nexttransformer`), tokenizer basado en tiktoken y configuración en JSON. La licencia no está especificada en los metadatos, lo que impide asumir uso comercial libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atención completa en todas las capas |
| Parametros totales | 1.355.810.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,1 GB |
| Libreria | nexttransformer |
| Tokenizador | tiktoken (tokenizer.tiktoken.json) |
| Tokens de entrenamiento | 49.152 millones |
| Actualizaciones de entrenamiento | 46.875 |

## Arquitectura y entrenamiento

El modelo es un causal LM denso con atención causal completa en cada capa, sin mecanismos de atención lineal, dispersa o híbrida. La model card indica que la configuración original y el checkpoint conservan embeddings de valor estándar, aunque la librería permite crear variantes que los omiten por defecto. La implementación se distribuye en el repositorio GitHub de Interactive-Active-AI, fijada a un commit concreto para garantizar reproducibilidad.

El preentrenamiento se realizó sobre ClimbMix durante 46.875 actualizaciones hasta consumir 49.152 millones de tokens. No se documenta en la información disponible si hubo fases de ajuste fino supervisado, RLHF o DPO; las etiquetas del Hub indican únicamente `pretrained`, `causal-lm` y `baseline`. Tampoco se especifica la composición detallada del dataset ni el hardware de entrenamiento.

## Capacidades

- Generación de texto autorregresiva con ventana de 2.048 tokens.
- Modelado de lenguaje causal para evaluación y experimentación comparativa.
- Inferencia reproducible con el paquete `nexttransformer` y `tiktoken`.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Línea base de investigación: usar el checkpoint como control en experimentos que comparan arquitecturas alternativas de atención bajo el mismo presupuesto de tokens (49.152 millones) y evaluaciones comunes (BPB, CORE-22).
- Reproducción de resultados de ablación: cargar los pesos con `strict=True` y `set_step(46875)` para reproducir las métricas publicadas (BPB 0,6672 y CORE-22 ×100 de 33,10) en entornos Python 3.10–3.13.
- Evaluación de métricas de compresión de lenguaje: emplear la validación BPB como referencia para medir cuánto mejora o empeora una variante arquitectónica frente a la atención completa.
- Prototipado de pipelines de inferencia personalizados: servir el modelo en CPU o GPU mediante el paquete `nexttransformer` para validar integraciones antes de escalar a modelos mayores.
- Docencia y formación técnica: ilustrar el comportamiento de un transformer denso canónico con atención completa y contexto corto, sin las complejidades de MoE o atención híbrida.
- Benchmarking de tokenizadores: utilizar el tokenizer tiktoken incluido para comparar tasas de compresión frente a otros vocabularios en corpus ClimbMix.

## Benchmarks y rendimiento

| Evaluación final | Resultado |
|---|---:|
| Validation BPB | 0,6672 |
| CORE-22 (×100) | 33,10 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card no incluye comparativas numéricas frente a modelos de referencia de la misma escala dentro del material proporcionado.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 5,4 GB solo para pesos (1.355.810.568 parámetros × 4 bytes), más estado de activaciones y caché KV.
- VRAM estimada en fp16/bf16: aproximadamente 2,7 GB para pesos.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 (24 GB) y RTX A6000 (48 GB) con holgura en fp16.
- También es viable en CPU, como demuestra el ejemplo oficial con `device="cpu"`, aunque con latencia alta.
- Opciones de despliegue documentadas: paquete `nexttransformer` con `safetensors.torch.load_file`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Librería | Disponibilidad |
|---|---|---|---|---|---|
| NextTransformer Dense-Baseline-49B-Tokens | 1.355.810.568 | 2.048 | No disponible | nexttransformer | Hugging Face |
| Alternativas comparables de la misma escala | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables con datos verificables en la información proporcionada. La model card no publica comparativas numéricas frente a otros checkpoints.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir permiso de uso comercial ni redistribución.
- Contexto de solo 2.048 tokens: insuficiente para casos de uso con documentos largos, RAG con múltiples pasajes o conversaciones extensas.
- Modelo únicamente preentrenado: no ha recibido alineación aparente (RLHF, DPO o SFT), por lo que previsiblemente no sigue instrucciones ni formatos de chat de forma fiable.
- Riesgo de alucinación alto en generación libre al carecer de fases de ajuste.
- Tamaño de modelo inusual (1,35B parámetros) dentro de una comparación de 49B experimentos: su nombre puede inducir a confusión con un modelo de 49B parámetros.
- Dependencia de un paquete de inferencia propio (`nexttransformer`) fijado a un commit concreto; cambios en la librería pueden romper la carga.
- Soporte de hardware y frameworks limitado al ecosistema PyTorch/safetensors documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/NextTransformer/Dense-Baseline-49B-Tokens
- Repositorio GitHub de NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Resultados de arquitectura (dense_full.json): https://github.com/Interactive-Active-AI/NextTransformer/blob/2358425b56ce6a320fc042f67fd0a32294b5e0d7/results/methods/dense_full.json
- Registro de ejecución (dense_full.json): https://github.com/Interactive-Active-AI/NextTransformer/blob/2358425b56ce6a320fc042f67fd0a32294b5e0d7/results/runs/dense_full.json
- Documentación de la librería de arquitectura: https://github.com/Interactive-Active-AI/NextTransformer/blob/v0.1.0/nexttransformer/library/README.md
