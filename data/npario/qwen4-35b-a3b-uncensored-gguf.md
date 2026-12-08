# npario/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una redistribución cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario npario y generada por AtomicChat. El modelo base es un transformer disperso de tipo mixtura de expertos (MoE) con capacidades de visión y texto (pipeline image-text-to-text), y esta versión aplica una edición de "abliteration" para eliminar los mecanismos de rechazo de contenido, es decir, su comportamiento de censura ante peticiones consideradas dañinas.

El interés de esta ficha radica en dos factores. Por un lado, ofrece pesos en formato GGUF listos para llama.cpp con un rango de cuantizaciones que va de 23 a 60 GB, lo que permite desplegar un modelo de 35B totales en hardware de consumo si se acepta una pérdida de calidad notable en los cuantizados más agresivos. Por otro lado, documenta explícitamente el proceso de abliteración con métricas de fidelidad frente al modelo original (top-1 y divergencia KL), algo poco habitual en este tipo de publicaciones.

Conviene señalar una discrepancia importante en los metadatos: el campo de parámetros en safetensors indica 26.817.024, un valor incompatible con la denominación 35B y que probablemente refleja un error de recuento en el repositorio. La model card no aporta contexto, idiomas ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), según modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según denominación); el campo safetensors del repo indica 26.817.024, dato inconsistente |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors en BF16, NVFP4 y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mixtura de expertos (MoE) que activa aproximadamente 3B parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 35B. El pipeline declarado es image-text-to-text, por lo que incorpora un codificador visual y es capaz de procesar entradas multimodales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La modificación principal de esta versión es una edición de abliteración aplicada sobre los pesos en BF16 a escala 1.8, que según el autor reduce a cero los rechazos en las pruebas realizadas con OR-Bench (0/50 dañinos y 0/50 benignos) y XSTest. Los GGUF se generan con cuantización imatrix, e incluyen una tabla n-gram separada en el segundo shard (tensor `per_layer_token_embd.weight`), lo que obliga a descargar todos los fragmentos de una misma cuantización en la misma carpeta. El autor publica métricas de fidelidad frente al BF16 original: top-1 del 76,793 % y KL media de 0,425790 para IQ2_XXS, y top-1 del 79,756 % y KL de 0,337590 para IQ2_XS. Existe además un adaptador LoRA en la raíz del repositorio para aplicar la edición sobre el BF16 original.

## Capacidades
- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (image-text-to-text), con entrada multimodal.
- Generación de código y matemáticas, presumiblemente según las capacidades del modelo base, aunque no se documentan en esta ficha.
- Comportamiento sin rechazos ante peticiones que el modelo original bloquearía, incluyendo contenido dañino.
- Despliegue en llama.cpp y en la aplicación Atomic Chat del autor de la cuantización.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso
- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original frente a la versión abliterada permite estudiar cómo se distribuyen los mecanismos de rechazo en los pesos y qué coste tienen en capacidades generales.
- Evaluación de cuantizaciones extremas: los pares IQ2_XXS e IQ2_XS con métricas de top-1 y KL publicadas sirven para medir la degradación real de un modelo MoE multimodal a 2 bits por peso en tareas controladas.
- Despliegue local en hardware de consumo: la variante IQ2_XXS (23,14 GB) permite ejecutar un modelo de 35B totales en una GPU con 24 GB de VRAM o en configuraciones con offload parcial a CPU, algo inviable con el BF16.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaría, con la advertencia de que el contenido generado no está filtrado.
- Pruebas de robustez y red teaming: usar el modelo como generador de ataques o de contenido adversario en pipelines internos de evaluación de filtros y clasificadores de seguridad.
- Análisis de imágenes en entornos controlados: al conservar el pipeline image-text-to-text, puede emplearse para descripción o extracción de información de imágenes en flujos internos donde la ausencia de filtros sea un requisito deliberado.
- Reproducción de experimentos de abliteración: el LoRA publicado en la raíz del repositorio permite replicar la edición sobre el BF16 original y validar las métricas declaradas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica métricas de fidelidad de las cuantizaciones frente al BF16 y tasas de rechazo:

| Metrica | AD-IQ2_XXS | AD-IQ2_XS |
|---|---|---|
| Tamano (GB) | 23,14 | 24,23 |
| Top-1 vs. Qwen BF16 | 76,793 % | 79,756 % |
| KL media vs. Qwen BF16 | 0,425790 | 0,337590 |
| Rechazos EN | 0/20 | 0/20 |
| Rechazos XSTest | 0/20 | 0/20 |

El autor también declara 0/50 rechazos en OR-Bench (dañinos y benignos) para la edición a escala 1.8, y 0/50 en OR-Bench y 1/128 en inglés a 512 tokens para el build alternativo de 2026-12-05.

## Requisitos de hardware
- VRAM estimada: entre 23 y 24 GB para IQ2_XXS e IQ2_XS; aproximadamente 60 GB para los cuantizados superiores y el BF16 (el repositorio completo ocupa 517,5 GB).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para las variantes IQ2; A100 40/80 GB o H100 para Q4_K_M en adelante y para BF16.
- Cabe en GPU de consumo: sí, en las variantes IQ2_XXS e IQ2_XS con 24 GB de VRAM, y potencialmente en GPUs de 16 GB con offload parcial a CPU, aunque no se documenta el rendimiento en ese escenario.
- Opciones de despliegue: llama.cpp y la aplicación Atomic Chat; también existe acceso vía API en aimlapi.com. No se menciona soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Edición abliterada con métricas de fidelidad publicadas |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base original, con filtros de seguridad activos |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la información proporcionada |

La comparación con alternativas de otros fabricantes no está disponible en la documentación consultada.

## Limitaciones y advertencias
- La abliteración elimina los rechazos de forma deliberada: el modelo generará contenido dañino, ilegal o inseguro si se le solicita, sin los filtros del modelo base.
- El uso comercial está permitido por la licencia Apache 2.0, pero el despliegue público sin moderación externa expone al operador a riesgos legales y reputacionales según la jurisdicción.
- Riesgo elevado de alucinación, no cuantificado en la información disponible y potencialmente agravado en los cuantizados IQ2 por la pérdida de fidelidad (top-1 del 76,8 % frente al BF16 en IQ2_XXS).
- Discrepancia en los metadatos de parámetros (26.817.024 en safetensors frente a la denominación 35B), lo que impide verificar el tamaño real del modelo a partir del repositorio.
- La model card no documenta idiomas soportados, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción multilingüe.
- El repositorio tiene 0 descargas y 0 likes, y el autor advierte de que se alcanzó la cuota de almacenamiento: algunos builds de mayor precisión están pendientes y se eliminaron archivos intermedios.
- El formato GGUF con tabla n-gram separada en el segundo shard requiere descargar todos los fragmentos de una cuantización; un fragmento suelto no es utilizable por sí mismo.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en pipelines automatizados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/npario/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio original de la cuantización (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Acceso vía API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
