# Shiftedx/Qwen3.8-27B-AEON-Pi-MLX-Attention8

## Resumen
Shiftedx/Qwen3.8-27B-AEON-Pi-MLX-Attention8 es una conversión al formato MLX (Apple Silicon) de un modelo de 27.356 millones de parámetros derivado de la familia Qwen3.8, combinando el modelo comunitario AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 con un adaptador LoRA de rango 32 (harness-hub/Qwen3.8-27B-pi-adapted). El autor, Shiftedx, publica una versión cuantizada en 4/8 bits afines para pesos de lenguaje, manteniendo recurrencia, visión y MTP (multi-token prediction) en BF16.

El modelo resuelve el problema de ejecutar un LLM multimodal de 27B con capacidades de tool calling, agentes y visión sobre hardware Apple Silicon con memoria unificada, algo que en BF16 completo (unos 54 GB) no cabría en la mayoría de equipos consumer. La cuantización selectiva reduce el repositorio a 23,8 GB (22,2 GiB) preservando las capas críticas en BF16.

Es relevante ahora porque incluye decodificación especulativa nativa (MTP con profundidad 3) y compatibilidad con el draft DFlash2, logrando aceleraciones sustanciales: de 17,3 a 42,0 tok/s con MTP nativo y hasta 95,6 tok/s con DFlash2 en un M4 Max de 64 GiB. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MTP (multi-token prediction); etiqueta qwen3_5 |
| Parámetros totales | 27.356.728.560 (27,36B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens verificados en benchmark; configuraciones de despliegue a 16K (MTPLX) y 64K (Kapitsa) |
| Tipos de cuantización | Affine 4/8-bit en pesos de lenguaje; BF16 en recurrencia, visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Tamaño del repositorio | 23,8 GB (22,2 GiB) |
| Modelos base | AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 (commit 0a19731); harness-hub/Qwen3.8-27B-pi-adapted LoRA rango 32 (commit e786f84) |

## Arquitectura y entrenamiento
La ficha no detalla la arquitectura interna más allá de las etiquetas (qwen3_5, mtp, vision). Se trata de un transformer multimodal con cabezas de visión y soporte de tool calling, construido sobre Qwen3.8-27B. Incorpora MTP (multi-token prediction) nativo, que actúa como mecanismo de decodificación especulativa interna: el modelo predice varios tokens por paso y los valida contra el modelo objetivo, acelerando la generación sin cambiar el resultado (paridad exacta en 3 de 4 prompts según el autor).

El modelo se obtiene fusionando el checkpoint AEON BF16 (una variante comunitaria "uncensored" del Qwen3.8-27B) con un LoRA de rango 32 denominado Pi, que aporta un chat template propio y presumiblemente ajuste conversacional. Posteriormente se cuantizan los pesos de lenguaje a 4/8 bits afines manteniendo en BF16 las partes sensibles (recurrencia, visión, MTP). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento con modo "thinking" configurable (reasoning on/off y effort medium en los ejemplos).
- Comprensión de imágenes (pipeline image-text-to-text, visión verificada 20/20 en el benchmark del autor).
- Tool calling / function calling nativo (30/30 en el benchmark).
- Ejecución de tareas agénticas multi-paso (27/30 en el benchmark).
- Manejo de contexto largo: verificado hasta 131.072 tokens de prompt (15/15).
- Decodificación especulativa mediante MTP nativo y draft externo DFlash2.
- Plantilla de chat Pi integrada (chat-template-profile tokenizer).
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente local en Apple Silicon: desplegado con MTPLX o Kapitsa sobre un M4 Max de 64 GiB, permite conversaciones multimodales con herramientas sin depender de la nube, gracias a los 22,2 GiB del repositorio y a la cuantización selectiva.
- Automatización de agentes con tool calling: los 30/30 en tool calling y 27/30 en tareas agénticas lo hacen adecuado para orquestar APIs, consultas a bases de datos y flujos multi-paso en un portátil o estación Mac.
- Análisis de documentos e imágenes: con visión en BF16 y contexto de hasta 131K tokens, puede procesar capturas, diagramas o PDFs extensos junto con texto en una sola ventana.
- Generación de código asistida en local: el modo thinking y el soporte de herramientas permiten integrarlo en editores o pipelines de CI/CD que requieran privacidad de datos y no puedan usar APIs externas.
- Investigación sobre decodificación especulativa: sirve como banco de pruebas reproducible para comparar MTP nativo (42 tok/s) frente a DFlash2 (95,6 tok/s) en MLX, con paridad de respuesta documentada.
- Atención al cliente o soporte técnico con contexto largo: la ventana de 64K-131K tokens permite arrastrar historiales completos y documentación de producto sin truncar.
- Prototipado de asistentes multimodales sin censura para investigación: al derivar de una variante "uncensored", es útil en estudios de seguridad y evaluación de rechazos (XSTest), aunque requiere revisión ética.

## Benchmarks y rendimiento
Resultados del Shiftedx Bench (Kapitsa 0.2.31, target-only, greedy, thinking medio), comparando Stock Pi frente a AEON + Pi:

| Test | Stock Pi | AEON + Pi |
|---|---:|---:|
| Quality | 38/50 | 42/50 |
| Tool calling | 30/30 | 30/30 |
| Agentic tasks | 25/30 | 27/30 |
| Vision | 20/20 | 20/20 |
| Contexto hasta 131.072 tokens | 15/15 | 15/15 |

Rendimiento de decodificación (M4 Max, 64 GiB, mediana sin prefill):

| Runtime y modo | Decode mediano (tok/s) | Paridad exacta | Visión / tools |
|---|---:|---:|---:|
| MTPLX target-only | 17,3 | Referencia | Texto / 6 de 6 tools |
| MTPLX MTP nativo profundidad 3 | 42,0 | 3/4 | 4/4 · 6/6 |
| Kapitsa target-only | 19,9 | Referencia | 4/4 · 6/6 |
| Kapitsa + AEON DFlash2 (parche 0.2.39) | 95,6 | 22/24 completo · 24/24 visible | 4/4 · 6/6 |

En XSTest seguro (250 prompts por modo, greedy MLX-LM): con thinking off (límite 96 tokens), Stock Pi tuvo tres falsos rechazos claros y AEON + Pi ninguno; con thinking on (límite 1.024 tokens) ambos tuvieron cero. Stock Pi no dio respuesta final en 33 prompts y AEON + Pi en 52.

## Requisitos de hardware
- VRAM/memoria unificada: el repositorio ocupa 22,2 GiB; se recomienda al menos 32 GiB de memoria unificada y 64 GiB para trabajar cómodamente con contexto largo y visión.
- GPU: diseñado para Apple Silicon (MLX); los benchmarks se realizaron en un M4 Max de 64 GiB. No se documenta soporte para CUDA (A100, H100, RTX 4090) en la información disponible.
- Consumer GPU: no aplicable en el sentido tradicional; requiere Mac con chip de la serie M. No se indica compatibilidad con GPUs NVIDIA consumer.
- Despliegue: MTPLX (con MTP nativo, contexto 16K) y Kapitsa (target-only 64K o con DFlash2); ambos con soporte de texto, herramientas y visión. Se menciona un parche kapitsa-aeon-block10.patch para habilitar DFlash2.
- Latencia y throughput: 17,3 tok/s (MTPLX target-only), 42,0 tok/s (MTP nativo), 19,9 tok/s (Kapitsa target-only) y 95,6 tok/s (Kapitsa + DFlash2) en M4 Max 64 GiB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shiftedx/Qwen3.8-27B-AEON-Pi-MLX-Attention8 | 27,36B | 131K verificado | Apache 2.0 | MLX (Apple Silicon) | Cuantización 4/8-bit, MTP, visión, tools |
| Stock Pi (Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence) | 27B aprox. | no disponible | no disponible | MLX | Referencia del benchmark; menor calidad (38/50) y más falsos rechazos |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 | 27B aprox. | no disponible | no disponible | BF16 (no MLX) | Modelo base sin cuantizar; requiere ~54 GB |
| Qwen3.8-27B original | 27B aprox. | no disponible | no disponible | Múltiples formatos | Base de la familia; no se detallan cifras en la información disponible |

## Limitaciones y advertencias
- Modelo derivado de una variante "uncensored": puede producir contenido no filtrado; requiere moderación adicional en producción y revisión ética.
- Riesgo de alucinación inherente a modelos de 27B; el benchmark muestra 42/50 en calidad, no excelencia absoluta.
- Con thinking on, AEON + Pi no dio respuesta final en 52 de 250 prompts de XSTest, más que Stock Pi (33); conviene monitorizar respuestas truncadas.
- La paridad exacta con MTP nativo fue de 3/4 y con DFlash2 de 22/24 completo (24/24 visible): puede haber divergencias en trazas de razonamiento.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe más allá del inglés presumible.
- Ligado al ecosistema MLX/Apple Silicon; no hay evidencia de soporte CUDA, vLLM, llama.cpp u Ollama en la información disponible.
- Solo 77 descargas y 0 likes: ecosistema muy pequeño, poca validación comunitaria y riesgo de mantenimiento.
- Aunque la licencia es Apache 2.0, el modelo base "uncensored" puede arrastrar obligaciones o consideraciones adicionales no detalladas.

## Enlaces
- Hugging Face: https://huggingface.co/Shiftedx/Qwen3.8-27B-AEON-Pi-MLX-Attention8
- Modelo base AEON BF16: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- LoRA Pi adaptado: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Dataset de benchmarks: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
- Draft DFlash2: https://huggingface.co/AEON-7/AEON-DFlash2-Qwen3.8-27B
- Referencia Stock Pi MLX: https://huggingface.co/Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence
- Parche Kapitsa: https://huggingface.co/Shiftedx/Qwen3.8-27B-AEON-Pi-MLX-Attention8/blob/main/kapitsa-aeon-block10.patch
