# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs. El modelo base es un transformer de tipo MoE (Mixture of Experts) con arquitectura `bailing_moe_v3_vl`, orientado a tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con salida textual. La cuantización reduce el peso del repositorio a 77,89 GB distribuidos en 17 shards, manteniendo en BF16 las capas densas, atención, expertos compartidos, routers, encoder de visión, embeddings y `lm_head`, y aplicando FP4 con grupo de 16 solo a los expertos enrutados de las capas 2 a 41 más la capa MTP 42.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware con soporte NVFP4 (GPU Blackwell y posteriores) mediante vLLM, con una pérdida de calidad medida frente a BF16 (KL media de 0,0397 en W4A16 y 0,0746 en W4A4 sobre WikiText-2, chat y texto reservado). Es una opción práctica para despliegues de inferencia multimodal de alto rendimiento donde el presupuesto de VRAM es la restricción principal.

La licencia es MIT, heredada del modelo base, lo que facilita el uso comercial. No se dispone de información sobre el número de parámetros totales ni activos, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`bailing_moe_v3_vl`), con capa MTP (multi-token prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se indica el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas de grupo de 16) en expertos enrutados; BF16 en capas densas, atención, expertos compartidos, routers, encoder de visión, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (17 shards, 77,89 GB), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con componente de visión, identificado en los tags como `bailing_moe_v3_vl`. La cuantización NVFP4 se aplica de forma selectiva: los expertos enrutados de las capas 2 a 41 y la capa MTP 42 usan FP4 con grupo de 16, mientras que el resto de componentes (capas densas 0 y 1, atención, expertos compartidos, routers, encoder de visión, embeddings y `lm_head`) permanecen en BF16. Esta estrategia preserva la precisión en las partes sensibles del modelo y comprime únicamente los bloques de expertos, que concentran la mayor parte de los parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona una capa MTP (multi-token prediction), lo que sugiere soporte para decodificación especulativa o predicción de múltiples tokens, aunque no se detallan los mecanismos de entrenamiento asociados. La cuantización se realizó con `compressed-tensors` y se ofrecen dos variantes de activación: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida textual (`image-text-to-text`).
- Razonamiento y conversación multi-turno (tag `conversational`).
- Procesamiento de imágenes mediante encoder de visión integrado.
- Arquitectura MoE con expertos enrutados y expertos compartidos, lo que permite escalar parámetros totales con coste de cómputo reducido por token.
- Capa MTP (multi-token prediction) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla, fotos de productos o documentos escaneados junto con texto y generar respuestas conversacionales, gracias a su pipeline image-text-to-text y su naturaleza conversacional.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o tickets combinando el encoder de visión con la generación de texto, desplegado con vLLM para servir peticiones concurrentes.
- Asistentes de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en tiempo real, aprovechando la cuantización NVFP4 para reducir la VRAM necesaria en servidores con GPU Blackwell.
- Generación de código asistida por capturas: el modelo puede interpretar diagramas, interfaces o mensajes de error en imagen y producir código o explicaciones, integrándose en pipelines de desarrollo.
- Moderación de contenido multimodal: clasificación y descripción de imágenes y texto combinados en flujos de revisión automatizada, con la ventaja de la licencia MIT para uso comercial.
- Investigación en modelos MoE multimodales: evaluación de técnicas de cuantización FP4 (W4A16 frente a W4A4) sobre un modelo MoE real, usando las métricas de KL y top-1 publicadas como referencia.
- Despliegue en producción con vLLM: el modelo se sirve con `vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`, adecuado para entornos que ya usan vLLM y necesitan un modelo multimodal cuantizado.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16, medidas sobre WikiText-2, chat y texto reservado (posiciones 256..510). No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 77,89 GB | 0,063899 | 90,82% | 0,023379 | 94,62% | 0,031913 | 92,73% | 0,039730 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 77,89 GB | 0,116903 | 87,78% | 0,045701 | 92,86% | 0,061222 | 90,07% | 0,074609 | 6/7 |

La variante W4A16 mantiene una KL media de 0,0397 y un acuerdo top-1 medio en torno al 92,7%, mientras que W4A4 duplica aproximadamente la divergencia (KL media 0,0746) y baja el top-1 medio al 90,2%. En ambos casos se aciertan 6 de 7 respuestas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 77,89 GB en pesos NVFP4; se necesita al menos esa cantidad de VRAM más overhead de activaciones y KV cache, por lo que el despliegue requiere GPU de 80 GB o superior (o múltiples GPU).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por el soporte nativo de NVFP4; también H100/H200 y A100 de 80 GB si el runtime soporta la emulación o conversión del formato. No cabe en GPU de consumo (RTX 4090 de 24 GB) en su configuración completa.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`), según la model card. Existe una versión GGUF en `Xylolabs/Ling-3.2-air-GGUF` para llama.cpp/Ollama, aunque la cuantización NVFP4 está pensada para vLLM.
- Latencia y throughput estimados: no disponibles. La capa MTP puede reducir la latencia de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-NVFP4 | no disponible (MoE) | no disponible | NVFP4 safetensors (77,89 GB) | MIT | Hugging Face |
| inclusionAI/Ling-3.2-air | no disponible (MoE) | no disponible | BF16 (modelo base) | MIT | Hugging Face |
| Xylolabs/Ling-3.2-air-GGUF | no disponible (MoE) | no disponible | GGUF | MIT | Hugging Face |

La comparativa se limita al modelo base y a la versión GGUF del mismo autor, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. La diferencia principal entre las tres variantes es el formato de cuantización y el tamaño resultante: NVFP4 para vLLM en GPU Blackwell, BF16 como referencia de precisión y GGUF para entornos con llama.cpp.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo multimodal entrenado con datos no especificados, es previsible que herede sesgos del dataset del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la cuantización FP4 introduce divergencia adicional frente a BF16 (KL media 0,0397 en W4A16 y 0,0746 en W4A4), lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- Caveats para producción: el modelo requiere `--trust-remote-code` en vLLM y hardware compatible con NVFP4 para aprovechar el formato; en GPU sin soporte nativo de FP4 el rendimiento puede degradarse. La variante W4A4 presenta mayor pérdida de precisión que W4A16, por lo que conviene validar la tarea concreta antes de elegir una u otra. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Versión GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
