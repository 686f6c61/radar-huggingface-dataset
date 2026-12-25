# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una cuantización en NVFP4 del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs el 12 de diciembre de 2026. El modelo original es un transformer MoE de tipo Bailing (tag `bailing_moe_v3_vl`) con capacidad de entrada imagen-texto y salida de texto, orientado a conversación y generación multimodal. Esta versión cuantizada mantiene el modelo base en una revisión concreta (`1f398c937d60`) y aplica cuantización FP4 con `compressed-tensors` sobre los expertos MoE enrutados de las capas 2 a 41.

La cuantización reduce el peso del repositorio a 76,08 GB repartidos en 16 shards, lo que permite desplegar un modelo multimodal MoE de gran tamaño en GPUs con soporte NVFP4, algo imposible con los pesos BF16 originales. La relevancia práctica es directa: el modelo se sirve en vLLM con `--trust-remote-code` y ofrece una vía de despliegue viable para inferencia multimodal de producción.

La ficha describe la versión NVFP4 de Xylolabs; los detalles de arquitectura y entrenamiento del modelo base provienen de los tags y de la model card, y no se dispone de la model card completa del modelo original en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Bailing MoE v3 VL), expertos enrutados en capas 2 a 41 |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible (es MoE, pero no se publica el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (FP4 group-16) en expertos MoE enrutados; W4A16 y W4A4; visión, capas densas 0-1, atención, expertos compartidos, routers, embeddings y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 76,08 GB), `compressed-tensors` nvfp4-pack-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con arquitectura Bailing MoE v3 VL (`bailing_moe_v3_vl`). El repositorio cuantizado conserva el encoder de visión y las capas densas 0 y 1, la atención, los expertos compartidos, los routers, los embeddings y el `lm_head` en BF16, y cuantiza únicamente los expertos MoE enrutados de las capas 2 a 41 con FP4 de grupo 16. El esquema admite tanto W4A16 (pesos FP4, activaciones 16 bits) como W4A4 (pesos y activaciones FP4), según la configuración de `compressed-tensors` usada en la inferencia.

No se dispone de datos de entrenamiento del modelo base, número de tokens, composición del dataset, ni de si se aplicó RLHF o DPO; la model card de esta versión no los incluye y remite a la card del modelo original. La cuantización se documenta en `BENCHMARKS.md` y `MANIFEST` (hashes de ficheros), pero las puntuaciones de precisión de esta versión aún no están publicadas según la propia card.

## Capacidades

- Generación de texto e image-text-to-text: entrada multimodal de imagen y texto, salida de texto.
- Conversación multi-turno (tag `conversational`).
- Arquitectura MoE con expertos enrutados, lo que reduce cómputo activo por token.
- Capacidad de razonamiento, código y matemáticas: no confirmada explícitamente en la información disponible; el modelo base no detalla estas capacidades en la card de esta versión.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no confirmadas; los idiomas no están publicados.
- Modo de razonamiento con etiquetas think: no confirmado.

## Casos de uso

- Atención al cliente con imágenes: el modelo acepta capturas, fotos de productos o documentos escaneados junto con texto y mantiene conversaciones multi-turno; es adecuado para tickets con adjuntos visuales en soporte postventa.
- Descripción y extracción de información de documentos: análisis de facturas, formularios y recibos para extraer campos estructurados, usando la entrada image-text-to-text.
- Moderación de contenido multimodal: clasificación de imágenes acompañadas de texto en plataformas UGC, con la ventaja de una sola llamada para contexto visual y textual.
- Asistentes de accesibilidad: generación de descripciones en lenguaje natural de imágenes enviadas por usuarios, integrable en aplicaciones móviles mediante API.
- Automatización de comercio electrónico: generación de fichas de producto a partir de fotos y especificaciones, con revisión humana posterior.
- Análisis de capturas de pantalla en soporte técnico: diagnóstico de errores de software a partir de screenshots y texto del usuario.
- Procesamiento por lotes en vLLM: al servirse con `vllm serve`, puede usarse en pipelines de inferencia por lotes con el backend NVFP4 para reducir memoria frente al modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta versión indica que las puntuaciones de precisión «will follow» y que los detalles de calibración están en `BENCHMARKS.md`. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales para esta cuantización.

## Requisitos de hardware

- El repo cuantizado ocupa 76,08 GB en safetensors (16 shards); la VRAM necesaria para inferencia es mayor que el peso de los pesos debido a activaciones, KV cache y buffers, pero no se publican cifras exactas.
- Requiere GPU con soporte NVFP4 para aprovechar la cuantización: se espera compatibilidad en GPUs de datacenter recientes (Blackwell/H100 según soporte NVFP4 de vLLM); la card no enumera GPU concretas verificadas.
- No cabe en GPUs de consumo estándar (por ejemplo RTX 4090 con 24 GB) sin un esquema de descarga o partición no documentado.
- Opción de despliegue documentada: `vllm serve Xylolabs/LingSante-3.1-air-VL-NVFP4 --trust-remote-code`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-NVFP4 (esta versión) | MoE multimodal cuantizado NVFP4 | No disponible | No disponible | MIT | Hugging Face, vLLM con `--trust-remote-code` |
| inclusionAI/LingSante-3.1-air-VL | MoE multimodal BF16 (base) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría y tamaño para establecer una comparativa con datos verificados.

## Limitaciones y advertencias

- La cuantización FP4 introduce pérdida de precisión frente al modelo BF16; la card indica que los scores de precisión de esta versión aún no están publicados, por lo que el impacto real sobre calidad no está medido.
- Sesgos conocidos: no disponibles; no se detalla el dataset de entrenamiento del modelo base ni su composición.
- Riesgo de alucinación: no cuantificado en la información disponible; es aplicable la advertencia general de los modelos generativos multimodales.
- Idiomas y ventana de contexto: no publicados, lo que impide garantizar rendimiento fuera de los idiomas o longitudes de contexto esperados.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio por si incluyen condiciones adicionales de la cuantización o del modelo base.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código de terceros en el entorno de inferencia.
- El modelo depende de un backend con soporte NVFP4; no está verificado en runtimes alternativos como llama.cpp u Ollama.
- El tamaño del repositorio (76,1 GB) exige almacenamiento y ancho de banda considerables para descarga y carga en memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Revisión upstream: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/tree/1f398c937d6069994a156689636832c47d8c09be
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-air-vl-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
