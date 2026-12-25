# zuosong/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF en formato Atomic Dynamic (AD) del modelo Qwen/Qwen4-35B-A3B, distribuida por el usuario zuosong con proceso de cuantización firmado por AtomicChat. El modelo base es de tipo mixture-of-experts (MoE), según se deduce de la nomenclatura 35B-A3B (35.000 millones de parámetros totales y 3.000 millones activos), e incorpora una pipeline image-text-to-text, por lo que el modelo base es multimodal. Esta build se caracteriza por haber sido sometida a un proceso de abliteración (eliminación de las direcciones de ponderación asociadas al rechazo) para retirar las capas de seguridad del modelo original, más una cuantización con matriz de importancia (imatrix).

El GGUF de AtomicChat se publica en dos revisiones: v1.8, la release original, y v6, que se para sobre un Repair LoRA separado y, según la tabla comparativa del autor de la cuantización, consume un 19,1% menos de tokens de salida y tarda un 17,1% menos en 2.400 ejecuciones emparejadas. Se ofrecen ocho formato/quantizaciones en dos shards, desde AD-IQ2_XXS hasta Q4_K_M, además de Safetensors BF16/FP8/NVFP4 y una variante MLX 4-bit fuera de este repositorio.

La propuesta es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un MoE multimodal grande sin las restricciones de contenido del modelo original, empleando llama.cpp o Atomic Chat. El repositorio declarado ocupa 517,5 GB por la acumulación de los ocho cuantizados en dos revisiones y los shards, no porque cada despliegue individual requiera ese tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (mencionada como MoE por nomenclatura 35B-A3B); detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3.000 millones (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (también Safetensors BF16, FP8 y NVFP4 en la release v1.8; MLX 4-bit en repo separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantización); Safetensors para BF16/FP8/NVFP4 |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos cada token, lo que reduce el coste de cómputo por token respecto a un modelo denso del mismo tamaño. Según la pipeline_tag declarada (image-text-to-text), el base es multimodal, por lo que el checkpoint GGUF hereda la entrada de imagen, aunque la model card de esta cuantización no detalla el preprocesador de visión ni su resolución soportada.

El proceso posterior al entrenamiento del base no se documenta en la información proporcionada. Esta build añade una abliteración (eliminación de direcciones de rechazo en los pesos) y una cuantización con matriz de importancia (imatrix). La release v6 se distribuye con un Repair LoRA separado que se debe aplicar para reproducir las métricas comunicadas; los Safetensors BF16, FP8 y NVFP4 se mantienen en v1.8.

## Capacidades
- Generación de texto multiturno; no hay datos de evaluación de razonamiento o matemáticas.
- Entrada de imagen y texto (pipeline image-text-to-text), heredada del modelo base Qwen4-35B-A3B.
- Uso en llama.cpp y en la aplicación Atomic Chat mediante archivos GGUF con sharding.
- Una variante MLX 4-bit está disponible para Apple Silicon en otro repositorio.
- Capacidad de tool calling / function calling y de modo thinking no documentada; si el base las soporta, no se verifica aquí.
- Apertura de contenido: la abliteración elimina la capa de rechazo del modelo original, permitiendo respuestas que el base restringe.
- El enfoque AD (Atomic Dynamic) sugiere cuantización guiada por dinámica/importancia, pero no se detalla en la información disponible.

## Casos de uso
- Evaluación local de modelos abliterados: investigadores de seguridad que comparan comportamiento del base Qwen4-35B-A3B frente a la versión sin rechazo pueden cargar los GGUF con llama.cpp y medir tasas de rechazo.
- Inferencia privada en equitación de escritorio: con AD-IQ2_XXS/IQ2_XS se presume que un MoE de 35B pueda ejecutarse en GPU con poca VRAM o en CPU, aunque no se publican requisitos exactos.
- Flujos multimodal de investigación sobre contenido de imagen: la pipeline image-text-to-text permitiría describir o preguntar sobre imágenes sin la capa de filtros del base.
- Prototipado de agentes o chatbots de dominio restringido: el modelo acepta entrada de imagen y texto; si el base hereda tool calling, podría integrarse en pipelines de automatización (no verificado en esta build).
- Rendimiento comparado de cuantizaciones: la tabla del autor permite medir AD-IQ2_XXS frente a Q4_K_M con el mismo prompt, útil para decidir el equilibrio calidad/tamaño.
- Cuantización de referencia para despliegues en llama.cpp: usar los shards para pruebas de latencia/throughput en servidores de desarrollo antes de migrar a una cuantización mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única comparativa es interna entre v1.8 y v6 con Repair LoRA: con 2.400 ejecuciones emparejadas, v6 emite un 19,1% menos de tokens de salida y tarda un 17,1% menos. No se publican números absolutos de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada; los parámetros activos son 3.000 millones sobre 35.000 millones totales, por lo que el peso completo debe residir en memoria aunque el coste por token sea menor.
- Cuantizaciones AD-IQ2_XXS/IQ2_XS (muy baja precisión, unos 2 bits) serían las únicas con probabilidad de caber en GPUs de 24 GB; no se han publicado las cifras exactas.
- GPUs recomendadas: no disponible; con un MoE de 35B, opciones razonables serían A100 80GB, H100 80GB o RTX 4090 24GB con cuantizaciones bajas.
- Despliegue: llama.cpp y Atomic Chat son los soportados oficialmente; vLLM y TGI no se mencionan para este GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Únicamente se reporta una mejora relativa de 17,1% en tiempo entre v1.8 y v6.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B / 3B (según nombre) | no disponible | Apache 2.0 | GGUF, Safetensors BF16/FP8/NVFP4 (v1.8), MLX 4-bit |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B / 3B (según nombre) | no disponible | Apache 2.0 | Pesos oficiales, sin abliterar |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B / 3B | no disponible | Apache 2.0 (según repo) | MLX 4-bit para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar rendimiento; la tabla se basa únicamente en metadatos públicos. No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias
- La abliteración elimina defensas de contenido del modelo; pueden aparecer respuestas dañinas, ilegales o estereotipadas que el base rechazaría.
- Riesgo de alucinación: no hay evaluación publicada del modelo base ni de esta versión que cuantifique tasas de factualidad.
- Idiomas: la model card no declara idiomas soportados; la ficha oficial del base Qwen4 sería la referencia, no disponible aquí.
- No se publican longitud de contexto ni recuento verificado de parámetros; los valores de 35B/3B proceden únicamente del nombre del modelo y de la ficha de Hugging Face indica que no están verificados.
- Licencia Apache 2.0 declarada, aunque conviene verificar el cumplimiento de los términos del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- La build v6 requiere aplicar el Repair LoRA para reproducir las métricas publicadas; usarla sin el LoRA cambia el comportamiento.
- Los dos shards de cada cuantización deben descargarse del mismo directorio/versión; mezclar v1.8 y v6 con nombres idénticos provoca errores.
- No hay garantía de calidad de percepción visual en cuantizaciones IQ2/IQ3 tras abliteración.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad de validación de estos GGUF.

## Enlaces
- [Hugging Face: zuosong/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/zuosong/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio de referencia AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- [Versión v6 del GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/v6)
- [Versión v1.8 del GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/v1.8)
- [Repair LoRA v6](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf)
- [Variante MLX 4-bit](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit)
- [Colección Uncensored](https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d)
- [Guía de Atomic Chat para ejecutar Qwen4-35B-A3B Uncensored](https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally)
- [Atomic Chat](https://atomic.chat/)
- [Repositorio GitHub Atomic-Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [Cuenta X de Atomic Chat](https://x.com/atomic_chat_hq)
- [API de AI ML para Uncensored API](https://aimlapi.com/uncensored-ai-api)
