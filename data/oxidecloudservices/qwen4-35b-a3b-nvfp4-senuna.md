# oxidecloudservices/Qwen4-35B-A3B-NVFP4-Senuna

## Resumen

Qwen4-35B-A3B-NVFP4-Senuna es un reempaquetado del checkpoint cuantizado NVFP4 de NVIDIA del modelo Qwen4-35B-A3B, preparado por oxidecloudservices para plataformas que sirven modelos con versiones de vLLM anteriores al soporte nativo de Qwen4, como Senuna AI. El modelo original es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen, que procesa texto e imágenes y genera texto.

Los pesos no se han modificado: los archivos safetensors son idénticos al original de NVIDIA en SHA-256. Solo cambian los archivos de configuración y tokenizer, que adaptan la arquitectura (`Qwen4ExpForConditionalGeneration`) y el formato para su carga en motores más antiguos. El repositorio ocupa 46,9 GB en formato NVFP4.

La relevancia de esta ficha es limitada y experimental: el autor indica explícitamente que no se han ejecutado pruebas en GPU con Senuna ni con vLLM 0.33.0, por lo que debe tratarse como una release candidate. El modelo base tiene un contexto configurado de 262.144 tokens (soporta hasta 1.048.576) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal; clase `Qwen4ExpForConditionalGeneration` en este repo vs. `Qwen4MoeForConditionalGeneration` en el original |
| Parametros totales | 35B por nombre del modelo (recuento sin verificar); tamano del repo 46,9 GB en NVFP4 |
| Parametros activos | 3B por nombre del modelo (sin verificar) |
| Longitud de contexto | 262.144 tokens configurados; el modelo base soporta 1.048.576 |
| Tipos de cuantizacion | NVFP4 (8-bit segun tags; cuantizacion nativa NVIDIA NVFP4 generada con Model Optimizer) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4), con configuracion para transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura Mixture-of-Experts multimodal orientada a entradas de texto e imagen (pipeline `image-text-to-text`). La nomenclatura 35B-A3B indica aproximadamente 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token. El checkpoint de NVIDIA está cuantizado a NVFP4 mediante Model Optimizer, un formato de precisión reducida (FP4 con escalas de bloque) diseñado para hardware Blackwell.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá del propio formato NVFP4 y de la compatibilidad con tool calling y reasoning parsers de vLLM (`qwen3_coder` y `qwen3`). Este repositorio en concreto no introduce ningún entrenamiento adicional: solo renombra la arquitectura y reempaqueta tokenizer y configuración.

## Capacidades

- Generación de texto y de respuestas multimodales a partir de texto e imágenes (entrada image-text-to-text).
- Razonamiento en modo pensamiento (reasoning parser `qwen3` en vLLM).
- Soporte de tool calling / function calling (parser `qwen3_coder` y flag `--enable-auto-tool-choice`).
- Capacidad de agente y razonamiento multi-paso derivada del soporte de tool calling.
- Comprensión de imágenes integrada en la conversación (pipeline multimodal).
- Capacidades multilingües: no disponible la lista concreta de idiomas.
- Compatibilidad con prefix caching y decodificación batcheada en vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens y aceptar imágenes enviadas por el usuario (capturas, fotos de productos) gracias a su pipeline image-text-to-text.
- Automatización de soporte técnico con tool calling: el soporte de function calling y el parser `qwen3_coder` permiten integrar el modelo en flujos que invocan APIs o sistemas internos.
- Procesamiento de documentos con imágenes: análisis de facturas, diagramas o capturas combinando texto e imagen en una misma ventana de contexto amplia.
- Agentes multi-paso: el modo de razonamiento (`qwen3` reasoning parser) junto con tool calling facilita pipelines de agentes que encadenan decisiones y llamadas a herramientas.
- Prototipado de asistentes visuales en entornos Senuna o vLLM antiguos: al no requerir `--trust-remote-code` y estar adaptado a Senuna, sirve para desplegar capacidades multimodales en plataformas con vLLM 0.33.0.
- Evaluación de inferencia en GPU Blackwell: con 48 GB o más de VRAM (por ejemplo RTX PRO 5000 Blackwell) y 64 GiB de memoria de host, puede ejecutarse en un único acelerador, lo que lo hace adecuado para experimentación en un solo nodo.
- Clasificación o resumen de contenido mixto texto-imagen en pipelines internos, aprovechando la ventana de 262.144 tokens para lotes largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: una GPU Blackwell con 48 GB o más de VRAM (por ejemplo, RTX PRO 5000 Blackwell), segun la model card.
- Memoria host: 64 GiB para el contenedor del modelo.
- El peso cuantizado a NVFP4 ocupa 46,9 GB, por lo que no cabe en GPUs de consumo estándar (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en NVFP4 nativo; según el autor, la versión FP8 está orientada a GPUs de 96 GB.
- Motor de ejecución: vLLM 0.33.0 (motor GPU documentado de Senuna) o una versión con soporte para la arquitectura `Qwen4ExpForConditionalGeneration`.
- Configuración sugerida por el autor: `--max-model-len 262144`, `--gpu-memory-utilization 0.90`, `--max-num-seqs 16`, `--max-num-batched-tokens 8192`, `--enable-prefix-caching`, `--no-enable-flashinfer-autotune`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3`.
- Latencia y throughput: no disponibles; el modelo no ha sido probado en ejecución real por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| oxidecloudservices/Qwen4-35B-A3B-NVFP4-Senuna | 35B totales / 3B activos (sin verificar) | 262.144 (hasta 1.048.576) | NVFP4 | Apache-2.0 | Release candidate, sin pruebas GPU publicadas |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | Hasta 1.048.576 segun model card original | NVFP4 | Apache-2.0 | Checkpoint de NVIDIA con soporte nativo en vLLM |
| Qwen4-35B-A3B-FP8-Senuna | 35B totales / 3B activos | 262.144 configurado | FP8 (mayor precision, requiere GPU de 96 GB) | Apache-2.0 | Mencionado en la model card como version de mayor precision |

## Limitaciones y advertencias

- Estado experimental: el autor no ha ejecutado este checkpoint en Senuna ni en vLLM 0.33.0; solo ha verificado la carga de configuración y tokenizer con Transformers 5.20.2 y la lectura del código de vLLM. Tratarlo como release candidate.
- El tokenizer de compatibilidad permite que el usuario introduzca tokens de control como `<|im_end|>`; con usuarios no confiables hay que filtrar esos strings.
- El modelo base a veces intercala palabras en chino dentro de texto en inglés a temperatura 1.0 (observado por el autor en otras builds de Qwen4-35B-A3B, no específicamente en esta).
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la información disponible.
- No se especifican sesgos conocidos ni lista de idiomas soportados.
- Requiere hardware Blackwell con 48 GB o más de VRAM; no es viable en GPUs de consumo comunes.
- Este repositorio no es una release oficial de Qwen, NVIDIA ni Bull; es un reempaquetado de terceros bajo la misma licencia Apache-2.0.
- La licencia Apache-2.0 permite uso comercial, pero conviene validar el comportamiento del modelo in situ dado que no hay pruebas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oxidecloudservices/Qwen4-35B-A3B-NVFP4-Senuna
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Guía de uso para Senuna: GUIDE.md (enlazado dentro del propio repositorio)
