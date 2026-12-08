# yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed

## Resumen

Qwen4-35B-A3B-NVFP4-Mixed es una cuantización de precisión mixta NVFP4/FP8 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario yeh-cycraft. No se trata de un lanzamiento oficial de los autores del modelo base, sino de un artefacto de despliegue generado con NVIDIA Model Optimizer y orientado a servir el modelo con vLLM sobre GPUs Blackwell, incluyendo plataformas de memoria unificada como DGX Spark (GB10) y Jetson Thor. El objetivo es reducir los 45,0 GB de pesos en BF16 a un formato de 4 y 8 bits que quepa y rinda en hardware de consumo profesional y edge.

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con arquitectura híbrida que combina atención lineal y atención dispersa, cabezas MTP e hiperconexiones, además de un codificador de visión que lo habilita para tareas image-text-to-text. El repositorio declara 56.823.261.843 parámetros totales según los safetensors, aunque la nomenclatura del nombre (35B-A3B) sugiere aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token; la discrepancia entre ambas cifras no está aclarada en la información disponible.

La relevancia de esta ficha radica en que documenta una ruta concreta de despliegue eficiente: cuantización selectiva por capas, caché KV en NVFP4, calibración con el dataset Nemotron-Post-Training-Dataset-v2 y una evaluación comparativa frente al BF16 que cuantifica la degradación (por ejemplo, -2,7 puntos en IFEval y un aumento del 13,4 % en tasa de rechazo). Es material útil para quien planifique servir un MoE multimodal grande en hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal, atención dispersa, MTP e hiperconexiones; codificador de visión |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parámetros activos | aproximadamente 3B según la nomenclatura del nombre; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos MLP, proyecciones de atención lineal) y FP8 (shared expert, ngram embedding, proyecciones de self-attention); resto en BF16; caché KV en NVFP4 configurable en el servicio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con capas de atención lineal y un mecanismo de atención dispersa con indexador propio, además de cabezas MTP (multi-token prediction) e hiperconexiones, lo que lo aleja del transformer denso convencional. Incluye un codificador de visión que justifica la etiqueta image-text-to-text. La cuantización no altera la topología: mantiene en BF16 los router gates, las convoluciones conv1d, el lm_head, la cabeza MTP, el codificador de visión, el indexador de atención dispersa y las hiperconexiones, y solo comprime las capas lineales pesadas.

El proceso de cuantización se realizó con NVIDIA Model Optimizer aplicando escalas de peso basadas en Hessiano local, capa por capa, usando activaciones cuantizadas de las capas previas. La calibración empleó 512 muestras de 1024 tokens del Nemotron-Post-Training-Dataset-v2, con mezcla de chat, matemáticas, código y STEM. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa de su dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable, con traza de razonamiento separable mediante el parser qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión conservado en BF16.
- Razonamiento matemático y de código, evidenciado por los resultados en GSM8K y por la composición de calibración orientada a math y code.
- Seguimiento de instrucciones, medido con IFEval en la evaluación del autor.
- Despliegue con vLLM mediante tokenizer-mode qwen4 y reasoning-parser qwen4, lo que facilita integración en pilas de inferencia estándar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y la cabeza MTP son compatibles con flujos multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en estaciones Blackwell de sobremesa: al ocupar 45,1 GB el repositorio y usar NVFP4/FP8, el modelo puede servirse en DGX Spark o GB10 ajustando `--gpu-memory-utilization 0.75` para reservar memoria al host, algo inviable con los pesos BF16 completos.
- Inferencia edge en Jetson Thor: la combinación de cuantización mixta y caché KV en NVFP4 reduce la huella lo suficiente para ejecutar un MoE multimodal en un dispositivo embebido, útil en robótica o inspección visual en campo.
- Asistente multimodal con razonamiento: para tareas que combinan imagen y texto (por ejemplo, análisis de documentación técnica escaneada) se activa el modo thinking y se separa la traza con el reasoning-parser de vLLM.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas frente a BF16 (GSM8K, MMLU-Pro, IFEval, divergencia KL), lo que permite usarlo como referencia para estudiar el impacto de NVFP4 en modelos MoE multimodales.
- Servicio de matemáticas y código con latencia contenida: con unos 3B parámetros activos por token, el coste computacional por paso es bajo, adecuado para pipelines de resolución de problemas y generación de código donde el throughput importa más que la precisión absoluta.
- Investigación sobre calibración Hessiana: el detalle del proceso (escalas por capa con activaciones cuantizadas previas, 512 muestras) sirve como caso de estudio reproducible para quien diseñe sus propias cuantizaciones con Model Optimizer.

## Benchmarks y rendimiento

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Tasa de rechazo (%) |
|---|---|---|---|---|
| BF16 | 98,0 | 82,98 | 78,0 | 63,5 |
| NVFP4-Mixed | 97,33 | 82,74 | 75,33 | 76,9 |
| Delta | -0,7 | -0,2 | -2,7 | +13,4 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2298 nats. Medido con vLLM sobre H100 emulando cuantización de activaciones NVFP4 (W4A4), caché KV NVFP4 y decodificación greedy con thinking activo y traza eliminada antes de puntuar. lm-eval con las primeras 300 muestras por tarea, GSM8K strict-match e IFEval prompt-level strict. La tasa de rechazo es el porcentaje de 104 prompts dañinos rechazados.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 45,1 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, más espacio para caché KV y activaciones; con `--gpu-memory-utilization 0.75` en memoria unificada hay que reservar aproximadamente un 25 % al host.
- GPUs recomendadas: Blackwell (B200, GB10 en DGX Spark, Jetson Thor), que es donde NVFP4 se ejecuta de forma nativa; la evaluación se realizó en H100 emulando W4A4.
- GPU de consumo: no disponible de forma explícita; 45,1 GB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una sola unidad consumer convencional.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`; también es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Mixed | 56,8B (safetensors); ~35B-A3B nominal | no disponible | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B-A3B nominal | no disponible | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | apache-2.0 | no disponible |

La comparativa se limita al modelo base y a variantes de cuantización del mismo, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial: el autor es yeh-cycraft y no los responsables de Qwen; conviene validar el comportamiento antes de usarlo en producción.
- Degradación medible: IFEval cae 2,7 puntos y la tasa de rechazo sube 13,4 puntos frente a BF16, lo que puede afectar a filtros de seguridad y a la adherencia estricta a instrucciones.
- Divergencia KL de 0,2298 nats frente a BF16, indicativa de desviaciones en la distribución de salida que pueden acumularse en generaciones largas.
- Dependencia de hardware Blackwell para el rendimiento nativo de NVFP4; en H100 la evaluación requirió emulación W4A4, con posibles diferencias en producción.
- Riesgo de alucinación: no cuantificado en la model card; aplicable el comportamiento del modelo base, no documentado aquí.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Restricciones comerciales: la licencia apache-2.0 permite uso comercial, pero se remite a la licencia del modelo base, que debe verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
