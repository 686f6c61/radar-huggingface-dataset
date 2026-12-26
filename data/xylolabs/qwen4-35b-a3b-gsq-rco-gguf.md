# Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen
Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta no uniforme del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con `llama.cpp`. El modelo base es un modelo MoE multimodal (pipeline image-text-to-text) de 35,9 mil millones de parámetros totales, desarrollado por el equipo Qwen, que combina atención lineal y dispersa para lograr una ventana de contexto nativa de 1.000.000 de tokens. Esta variante cuantizada está pensada para despliegues con memoria limitada y mantiene, además, la cabeza MTP (multi-token prediction), un proyector de visión Q8_0 y tablas n-gram compartidas.

La publicación destaca por ser una cuantización de precisión mixta con asignación por tensor (GSO-RCO) que conserva el sistema de n-gram embeddings de la arquitectura original. Proporciona tamaños que van de 13,4 GB (IQ2_S, 2,75 bpw) a 16,6 GB (IQ3_S, 3,50 bpw) para el backbone GGUF, con un n-gram complementario de 11,5 GB o 21,8 GB.

Con 11.524 descargas desde el 17 de diciembre de 2026, resulta relevante para desarrolladores que quieran ejecutar localmente un modelo MoE de la familia Qwen4 con capacidades multimodales y agentes de largo alcance sin necesidad de hardware de data center. La licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer híbrido (atención lineal + atención dispersa) con n-gram embeddings y cabeza MTP |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | No disponible (denominación A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 1.000.000 de tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); proyector de visión Q8_0; n-gram en Q8_0 o IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce el coste de caché y acelera la inferencia en secuencias largas hasta los 1.000.000 de tokens. A ello se suma un mecanismo de n-gram embeddings que mejora la calidad sin añadir cómputo ni memoria de acelerador en tiempo de ejecución, y una cabeza MTP (multi-token prediction) que permite decodificación especulativa a nivel de modelo.

La variante de Xylolabs aplica una cuantización mixta no uniforme (GSQ-RCO, con asignación por tensor) que rebaja el backbone a 2,75-3,50 bpw para hacer viable el despliegue en memoria reducida, y acompaña los pesos de tablas n-gram compartidas cuantizadas (Q8_0 o IQ4_NL) y un proyector de visión en Q8_0. No se dispone de datos detallados sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento conversacional de múltiples turnos con contexto extremadamente largo (1.000.000 de tokens nativos).
- Capacidad multimodal image-text-to-text: acepta imágenes vía el proyector Q8_0 (`llama-mtmd-cli`).
- Capacidades de agente de largo alcance (long-horizon agentic), según el modelo base.
- Soporte de decodificación especulativa mediante la cabeza MTP integrada en los GGUF.
- Integración con n-gram embeddings que mejora la calidad sin sobrecoste de memoria en tiempo de inferencia.
- Capacidad de código y chat con aceleración cuantificada documentada (1,28x en código, 1,20x en chat con MTP frente a decodificación estándar sobre H200).
- Compatible con endpoints (`endpoints_compatible`) y con `llama.cpp` (cli, server y mmd-cli).
- Multi-step reasoning y tool calling: no confirmado en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con 1.000.000 de tokens de contexto, lo que permite conservar el historial completo del cliente y documentos de soporte sin truncar.
- Análisis documental de gran volumen: cuantización de bajo bpw (13-16 GB) que permite procesar contratos, registros o expedientes extensos localmente con `llama.cpp` y caché reducida gracias a la atención lineal.
- Generación de código en producción: soporte de `llama-server --jinja` y decodificación especulativa MTP, con una aceleración medida de 1,28x en código en H200 frente a decodificación estándar.
- Asistentes visuales locales: pipeline image-text-to-text con proyector Q8_0; útil para análisis de capturas, facturas o documentación escaneada con `llama-mtmd-cli`.
- Agentes de largo alcance en infraestructura modesta: el backbone de 13-16 GB junto con n-gram de 11,5 GB (IQ4_NL) cabe en GPU de consumo de VRAM alta, permitiendo ejecutar tareas agénticas de múltiples pasos en local.
- Chat multilingüe con aceleración cuantificada: el autor documenta mejoras de 1,20x en coreano y 1,20x en chat con MTP; adecuado para despliegues multilingües en `llama-server`.
- Evaluación comparada de cuantizaciones: disponible la métrica KL frente a BF16 en WikiText-2, chat y texto reservado, útil para elegir el balance memoria/calidad en un pipeline de despliegue.

## Benchmarks y rendimiento
Precisión (KL divergence frente a BF16, medidas en H200 con `llama.cpp` `59b7165`, `-ngl 99`, n-gram Q8_0):

| Cuantización | Tamaño | bpw | Wiki KL | Chat KL | Held KL | Media KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,110589 | 0,056566 | 0,127860 | 0,098338 | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,136445 | 0,069670 | 0,161984 | 0,122700 | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,177519 | 0,090303 | 0,202761 | 0,156861 | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,220928 | 0,113916 | 0,257617 | 0,197487 | 6/7 |

Velocidad de decodificación con MTP (H200, IQ4_NL PLE, IQ3_XXS): 1,14x en inglés, 1,20x en coreano, 1,28x en código y 1,20x en chat. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para el backbone: 13,4 GB (IQ2_S) a 16,6 GB (IQ3_S), más el n-gram complementario (11,5 GB en IQ4_NL o 21,8 GB en Q8_0).
- Conjunto completo mínimo aproximado: ~25 GB (IQ2_S + n-gram IQ4_NL) y ~38 GB (IQ3_S + n-gram Q8_0), sin contar overhead de contexto KV.
- GPUs recomendadas: NVIDIA H200 (entorno de medida oficial); inferior a esto no se documenta pero, por tamaño, encaja en GPUs de 24-32 GB VRAM si se separan el backbone y el n-gram o se reduce el contexto.
- GPU de consumo: viable en tarjetas tipo RTX 4090 (24 GB) usando IQ2_S + n-gram IQ4_NL y ventanas moderadas; no se confirma directamente en la información.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`, `llama-mtmd-cli`) y run guide de model zoo de Xylolabs; compatible con endpoints.
- Decodificación especulativa: activar con `--spec-type draft-mtp --spec-draft-n-max 2` en `llama-server` (desactivada por defecto).
- Latencia y throughput: no disponibles numéricamente; solo ratios relativos (1,14x-1,28x) frente a decodificación estándar con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35,9B | 1.000.000 | safetensors | Apache-2.0 | BF16, compatible con Transformers, vLLM, SGLang, TokenSpeed |
| Xylolabs Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B | 1.000.000 | GGUF | Apache-2.0 | 13,4-16,6 GB backbone, MTP + visión Q8_0 |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35,9B | 1.000.000 | GGUF | Apache-2.0 | No documentadas en la información disponible |

## Limitaciones y advertencias
- El autor indica explícitamente que las cuantizaciones por debajo de 4,5 bpw están pensadas para entornos con memoria limitada, con lo que cabe esperar mayor divergencia KL (hasta 0,197 de media en IQ2_S).
- La salida greedy con la cabeza MTP puede diferir de la decodificación estándar.
- La cabeza MTP está desactivada por defecto en `llama-server`; es necesario activarla manualmente para obtener las aceleraciones reportadas.
- Los idiomas soportados no están declarados en la información, aunque se citan evaluaciones en inglés y coreano.
- Riesgo de alucinación: inherente al modelo base y no se havenido mitigaciones adicionales en la cuantización.
- La licencia es Apache-2.0 en pesos; el uso comercial amplio queda permitido pero sujeto a las condiciones de atribución habituales.
- No hay resultados publicados en la información sobre benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad frente a otros modelos de la familia no está cuantificada más allá de la KL.
- La cuantización mixta no uniforme no es estándar en todas las herramientas: requiere el build `llama.cpp` indicado o superior.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Run guide de Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gsq-rco-gguf/
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Página de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
