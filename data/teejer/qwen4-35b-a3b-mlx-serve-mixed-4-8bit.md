# teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit

## Resumen

Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit es un reempaquetado de precisión mixta del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen, publicado por el usuario teejer sobre el checkpoint de 8 bits de ddalcu. El modelo original combina atención transformer con expertos enrutados y expertos compartidos, además de un tower de visión y tablas de n-gramas para PLE (probablemente positional/layer embeddings), lo que lo sitúa como un modelo multimodal con capacidades de generación de texto y visión. El reempaquetado reduce el peso de 59,9 GB a 43,8 GB re-cuantizando únicamente los expertos enrutados de 8 a 4 bits (grupo 64, affine), manteniendo el resto de tensores a su precisión original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon mediante MLX, con una ganancia de decodificación de aproximadamente un 15% respecto al pack de 8 bits y sin degradación medible en pruebas de coherencia. No obstante, la información pública disponible es muy escasa: no hay datos sobre licencia, idiomas, benchmarks formales ni pipeline declarado, por lo que muchas especificaciones deben marcarse como no disponibles.

El modelo está pensado para desarrolladores que trabajan con MLX y necesitan un checkpoint compacto de un MoE de ~35B de parámetros activos (A3B) con visión integrada, priorizando el rendimiento en decodificación sobre la fidelidad absoluta de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con expertos enrutados y compartidos, hyper-connections, tower de visión y tablas de n-gramas PLE |
| Parametros totales | 79.247.631.728 (según safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en 4-bit g64 affine; resto en 8-bit g64 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx-serve) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas, 256 expertos enrutados por capa y expertos compartidos, complementado con hyper-connections, un tower de visión y tablas de n-gramas para PLE en la capa 1. El reempaquetado no entrena el modelo: parte del checkpoint de 8 bits de ddalcu y re-cuantiza únicamente los bancos de expertos enrutados (`model.layers.*.mlp.switch_mlp.*`) de 8-bit g64 a 4-bit g64 mediante `mx.dequantize` seguido de `mx.quantize`, sin imatrix. El resto de tensores (atención del tronco, expertos compartidos, hyper-connections, embeddings, tablas de n-gramas y tower de visión) se copian byte a byte a su precisión original.

La innovación técnica principal es el empaquetado de precisión mixta: los bits por tensor se pueden resolver a partir de la geometría empaquetada (los pesos se empaquetan en palabras uint32), de modo que mlx-serve carga el pack sin modificaciones. El autor documenta la validación con `validate_mixed_pack.py`: los 120 bancos de expertos resuelven a 4-bit g64, los 542 tensores copiados en 8 bits y los 1702 en bf16 son idénticos al origen, y el RMSE de dequantización 4-bit frente a 8-bit es de ~0,0025 (relativo 3,5-8,9%) en los bancos comprobados. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, según la arquitectura Qwen4 subyacente.
- Procesamiento de visión gracias al tower de visión incluido en el checkpoint.
- Soporte de tablas de n-gramas PLE para decodificación asistida por n-gramas.
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack de 43,8 GB está diseñado para cargarse con mlx-serve y MLX 0.33.0, lo que permite ejecutar un MoE de gran tamaño en equipos con memoria unificada amplia (por ejemplo, Mac Studio con 64 GB o más) sin necesidad de GPU dedicada.
- Decodificación de alto rendimiento en prototipos: con ~110-124 tok/s medidos en una GPU compartida, es adecuado para iterar sobre aplicaciones de generación de texto donde la latencia de decodificación es crítica.
- Tareas multimodales ligeras: el tower de visión permite procesar imágenes junto a texto en flujos de descripción, extracción o respuesta a preguntas visuales, siempre que se valide el comportamiento del checkpoint reempaquetado.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de pasar expertos de 8 a 4 bits en tareas de aritmética, problemas verbales, trazas de código, extracción, conocimiento, lógica e instrucciones, tal como documenta el autor en su batería de pruebas a temperatura 0.
- Despliegue en entornos con memoria limitada: al reducir 16 GB respecto al pack de 8 bits, permite ajustar el modelo en configuraciones de memoria unificada que no admitirían el checkpoint original.
- Investigación sobre empaquetado mixto: el archivo `mixed-quant.json` y los scripts de validación permiten reproducir y auditar el proceso de re-cuantización para estudiar técnicas de compresión de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de validación interna: RMSE de dequantización 4-bit frente a 8-bit de ~0,0025 (relativo 3,5-8,9%) en bancos comprobados, y una ganancia de decodificación de ~+15% sobre el pack de 8 bits en la misma máquina, con prefill sin cambios. La batería de pruebas a temperatura 0 (aritmética, problemas verbales, traza de código, extracción, conocimiento, lógica y seguimiento de instrucciones) produjo respuestas idénticas o equivalentes a las del origen de 8 bits en todas las tareas.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 43,8 GB; se necesita memoria unificada o VRAM suficiente para cargar el pack completo más overhead de ejecución (aproximadamente 48-56 GB recomendados).
- GPU recomendadas: no se especifican GPU dedicadas; el formato mlx-serve está orientado a Apple Silicon (MLX). El autor menciona pruebas en una "GPU compartida" sin concretar el modelo.
- Compatibilidad con consumer GPU: no confirmada para GPUs NVIDIA/AMD; el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: mlx-serve 26.12.1 con MLX 0.33.0; se menciona el flag `--ple-gpu`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~110-124 tok/s en decodificación sobre una GPU compartida; prefill sin cambios respecto al pack de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit | 79,2B | no disponible | Mixta 4/8-bit | no disponible | Hugging Face (0 descargas) |
| ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit | no disponible | no disponible | 8-bit | no disponible | Hugging Face |
| teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4 | no disponible (9 GB menos) | no disponible | Mixta 4/8-bit con n-gramas 4-bit g32 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints más allá de la ganancia de decodificación del ~15% del pack mixto frente al de 8 bits.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el modelo base Qwen4 original.
- El reempaquetado introduce pérdida de precisión en los expertos enrutados (RMSE ~0,0025, relativo 3,5-8,9%), con posible degradación en tareas sensibles a la cuantización no cubiertas por la batería de pruebas del autor.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este checkpoint.
- El formato MLX limita el despliegue a ecosistemas Apple Silicon; no es portable a CUDA sin conversión.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación comunitaria independiente.
- El autor advierte de "source quirks" (grupos de tensores divididos entre shards) que fueron consolidados; cualquier herramienta externa que espere la disposición original puede fallar.
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit
- Modelo base (8-bit): https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Variante ngram4: https://huggingface.co/teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4
