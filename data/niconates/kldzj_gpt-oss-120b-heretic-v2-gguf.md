# niconates/kldzj_gpt-oss-120b-heretic-v2-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `kldzj/gpt-oss-120b-heretic-v2`, una variante "abliterated" (decensored) del gpt-oss-120b de OpenAI, publicada por el usuario niconates. El modelo base original es un transformer de tipo Mixture of Experts (MoE) con 116.829.156.672 parámetros totales según los safetensors del modelo del que deriva. Las cuantizaciones han sido generadas por bartowski con llama.cpp build b7120 y el método imatrix, e incluyen formatos bf16 y MXFP4_MOE.

La relevancia de esta ficha reside en que se trata de una variante sin censura (abliterated/heretic) de un modelo de gran tamaño, orientada a casos de uso donde el filtrado de contenido del modelo original resulta limitante. El repositorio es exclusivamente de cuantización: no introduce cambios en los pesos más allá de la compresión, por lo que hereda las capacidades y limitaciones del modelo base.

El modelo usa licencia Apache 2.0 y está etiquetado para uso con vLLM y llama.cpp. Los datos de benchmarks específicos de esta variante no están disponibles en la información proporcionada; cualquier evaluación de rendimiento debe remitirse al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, según modelo base gpt-oss-120b |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, MXFP4_MOE (formatos publicados); el autor menciona además Q3_K_XL, Q4_K_L, Q4_0, IQ4_NL y Q8_0 en la guía de descarga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `kldzj/gpt-oss-120b-heretic-v2`, que a su vez deriva del gpt-oss-120b de OpenAI: un transformer con capas MoE. El prompt format documentado incluye canales de razonamiento (`analysis`, `commentary`, `final`) y un campo `Reasoning: medium`, lo que indica soporte de modo de razonamiento con niveles configurables. El knowledge cutoff declarado en el prompt format es 2024-06.

Esta variante concreta es una cuantización, no un reentrenamiento: bartowski aplicó quantización con imatrix usando un dataset de calibración combinado (gist de bartowski1182 y un subconjunto de `combined_all_small.parquet` de Ed Addario). El modelo base es una versión "heretic/abliterated", técnica que modifica los pesos para eliminar la dirección de rechazo aprendida, reduciendo la censura del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO aplicado.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat estructurado por canales.
- Modo de razonamiento configurable (el prompt format indica `Reasoning: medium`), con separación entre análisis interno y respuesta final.
- Comportamiento "decensored": el modelo base ha sido modificado para reducir rechazos ante contenido que el original filtraría.
- Compatibilidad con vLLM y llama.cpp, incluyendo LM Studio.
- Soporte de cuantización MXFP4_MOE específica para modelos gpt-oss (implementada en llama.cpp PR #15091).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles explícitamente, aunque el formato de canales sugiere soporte de razonamiento por etapas.

## Casos de uso

- Investigación sobre alineación y censura: comparar el comportamiento del modelo heretic frente al gpt-oss-120b original para estudiar qué direcciones de rechazo se eliminan y con qué efectos colaterales.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo original rechazaría, aprovechando la naturaleza abliterated.
- Despliegue local con llama.cpp o LM Studio: el formato GGUF y las cuantizaciones MXFP4_MOE permiten ejecutar el modelo en hardware propio sin depender de APIs externas.
- Servicio de inferencia con vLLM: el tag `vllm` y `endpoints_compatible` indican que puede servirse como endpoint compatible con la API de OpenAI, útil para integrar en aplicaciones existentes.
- Experimentación con cuantización MoE: el formato MXFP4_MOE es específico de gpt-oss y permite evaluar el equilibrio calidad/velocidad frente a bf16 en un MoE de 116B parámetros.
- Evaluación de robustez frente a jailbreaks: al ser un modelo ya decensored, sirve como referencia de comportamiento sin salvaguardas para estudiar ataques adversariales y defensas.
- Fine-tuning posterior sobre la base cuantizada: aunque el GGUF no es ideal para entrenamiento, el bf16 del modelo base permite adaptaciones con LoRA sobre la variante heretic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye benchmarks de velocidad de llama.cpp sobre un modelo distinto (qwen2 3B) para ilustrar el repacking de pesos Q4_0, no aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: bf16 completo ocupa 65,37 GB; MXFP4_MOE ocupa 63,39 GB. Las cuantizaciones Q4_K_M y Q8_0 mencionadas en las instrucciones de descarga reducen el tamaño, aunque no se especifican sus tamaños exactos en la información disponible.
- GPU recomendadas: para bf16 o MXFP4_MOE se requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU. Para cuantizaciones Q4 más agresivas, posiblemente una RTX 4090 (24 GB) no sea suficiente por el tamaño total del MoE; se necesitaría reparto en CPU o múltiples GPU.
- Cabe en consumer GPU: no de forma completa en una sola GPU consumer de 24 GB; las cuantizaciones Q4 podrían requerir offloading a CPU o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (build b7120 o superior), LM Studio, vLLM (para pesos completos o MXFP4 según soporte), y cualquier proyecto basado en llama.cpp.
- Latencia y throughput: no disponibles para este modelo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| niconates/kldzj_gpt-oss-120b-heretic-v2-GGUF | 116,8B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Variante decensored cuantizada |
| kldzj/gpt-oss-120b-heretic-v2 | 116,8B (MoE) | no disponible | Apache 2.0 | HF | Modelo base heretic sin cuantizar |
| gpt-oss-120b (OpenAI) | 116,8B (MoE) | no disponible | Apache 2.0 | HF | Modelo original con alineación estándar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated: elimina los mecanismos de rechazo del original, por lo que puede generar contenido dañino, ofensivo o inexacto sin advertencia. No es adecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de alucinación, inherente a los modelos de lenguaje y potencialmente agravado por la modificación de pesos.
- La cuantización introduce pérdida de calidad respecto al bf16 original; las cuantizaciones más agresivas (Q3, Q4) pueden degradar el razonamiento.
- No se especifican los idiomas soportados; el prompt format está en inglés y el knowledge cutoff es 2024-06.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo decensored puede violar políticas de plataformas o legislación según el contexto de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El autor del repositorio (niconates) no es el autor del modelo base ni de las cuantizaciones (bartowski); conviene verificar la integridad de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niconates/kldzj_gpt-oss-120b-heretic-v2-GGUF
- Modelo base: https://huggingface.co/kldzj/gpt-oss-120b-heretic-v2
- Repositorio de cuantizaciones de bartowski: https://huggingface.co/bartowski/kldzj_gpt-oss-120b-heretic-v2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b7120: https://github.com/ggml-org/llama.cpp/releases/tag/b7120
- PR de soporte MXFP4_MOE: https://github.com/ggml-org/llama.cpp/pull/15091
- PR de online repacking: https://github.com/ggml-org/llama.cpp/pull/9921
- PR de IQ4_NL: https://github.com/ggml-org/llama.cpp/pull/10541
- Dataset de calibración imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration/blob/main/combined_all_small.parquet
- Gist de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
