# trantrung2435/vicaption-pro-v2

## Resumen

ViCaption-Pro v2.0 es un conjunto de checkpoints para generación automática de descripciones de imágenes (image captioning) en vietnamita, publicado por el usuario trantrung2435 bajo el alias de proyecto TrungDev2431. El repositorio empaqueta seis variantes de modelo con distintas combinaciones de codificador visual (ConvNeXt-Small y SigLIP-2 Base) y decodificador textual (LSTM con atención, transformer moderno y un VLM basado en Qwen2.5-0.5B-Instruct con LoRA), junto con un índice de búsqueda híbrida BM25, exportaciones ONNX y tokenizadores BPE propios.

El problema que resuelve es la descripción visual en vietnamita con una calidad formalmente medida sobre el dataset UIT-ViIC (3.619 imágenes, sin fuga de pHash entre particiones). La variante exp4 (SigLIP-2 Base + transformer moderno entrenado con SCST multi-muestra) alcanza 49,89 de BLEU-4 y 137,67 de CIDEr-D en evaluación por sílabas, mientras que exp5 (VLM con LoRA) prioriza diversidad léxica con Div-1 de 3,13.

Es relevante ahora porque combina pesos en `safetensors` (sin pickle), evaluación reproducible en dos modos (sílabas y palabras con `pyvi`) y un stack de despliegue con FastAPI y Gradio, lo que permite probar captions en vietnamita con hardware moderado. El tamaño del repositorio es de 1,5 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-encoder + decoder: ConvNeXt-Small o SigLIP-2 Base como codificador visual; LSTM con atención, transformer moderno (RoPE/RMSNorm/SwiGLU) o VLM SigLIP-2 + MLP2xGELU + Qwen2.5-0.5B-Instruct con LoRA (r=16) |
| Parametros totales | 54,16M (exp1), 54,65M–54,69M (exp2), 98,08M (exp3 y exp4), 598,39M con LoRA al 1,9% de parámetros entrenables (exp5) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (hay exportación ONNX, pero la model card no detalla cuantizaciones) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`best.safetensors`, `projector.safetensors`, `adapter_model.safetensors`) y ONNX; índice de búsqueda en JSON normalizado (`search_index/bm25_tokens.json`) |

## Arquitectura y entrenamiento

El repositorio reúne seis experimentos de arquitectura. Los cuatro primeros son modelos encoder-decoder clásicos: codificador visual ConvNeXt-Small o SigLIP-2 Base seguido de un decodificador LSTM con atención adaptativa o de un transformer moderno con RoPE, RMSNorm y SwiGLU. El quinto (exp5) es un VLM: codificador SigLIP-2, proyector MLP2xGELU y Qwen2.5-0.5B-Instruct ajustado con LoRA de rango 16, con vocabulario BPE propio de Qwen2.5. La tokenización varía entre los modelos: palabra (1.261 entradas) o BPE (1.418 entradas).

El entrenamiento se organiza en etapas. Los experimentos 1 a 4 usan pérdida cross-entropy (Stage 1 XE); exp4 añade una segunda etapa de SCST multi-muestra (Self-Critical Sequence Training) que optimiza métricas de generación directamente, lo que explica su mejor BLEU-4 y CIDEr-D. Exp5 se entrena en modo "VLM LoRA Multi-Style" con estilos diferenciados (`standard`, `accessibility`, `ecommerce_seo`, `detailed`). El dataset es UIT-ViIC (3.619 imágenes, 0% de fuga por pHash). La model card no detalla el número de tokens ni la composición del corpus más allá de esta fuente.

## Capacidades

- Generación de descripciones de imágenes en vietnamita, en modo estándar y en cuatro estilos controlables (`standard`, `accessibility`, `ecommerce_seo`, `detailed`) en exp5.
- Extracción de características visuales con ConvNeXt-Small o SigLIP-2 Base para pipeline de recuperación.
- Búsqueda híbrida texto-imagen combinando similitud semántica (SigLIP-2) y BM25 léxico sobre tokens en JSON normalizado.
- Inferencia local mediante API FastAPI y estudio Gradio de cuatro pestañas (según la model card).
- Exportación a ONNX para despliegue en entornos sin PyTorch o con runtime optimizado.
- Salida de informes de análisis cualitativo de errores (error analysis reports).
- Evaluación reproducible en dos modos: segmentación por sílabas y segmentación de palabras compuestas con `pyvi`.

## Casos de uso

- Generación de textos alternativos accesibles en webs vietnamitas: usar el estilo `accessibility` de exp5 para producir descripciones concisas orientadas a lectores de pantalla, con la ventaja de que el modelo está entrenado específicamente en vietnamita.
- Catalogación automática de productos de e-commerce: el estilo `ecommerce_seo` permite generar títulos y descripciones con palabras clave para fichas de producto en tiendas en línea.
- Búsqueda de imágenes en repositorios multimedia en vietnamita: la búsqueda híbrida BM25 + SigLIP-2 permite consultas tanto por texto libre como por palabras clave exactas.
- Moderación y etiquetado de contenido de redes sociales: usar embeddings SigLIP-2 para clasificar accesibilidad de imágenes subidas por usuarios.
- Asistencia a personas con discapacidad visual: desplegar el modelo en dispositivo (54M de parámetros en exp1 o exp2, con latencias de 33 a 215 ms) para narrar imágenes en aplicaciones móviles.
- Anotación semiautomática de datasets de visión: generar captions iniciales sobre UIT-ViIC o datasets propios para acelerar el etiquetado humano.
- Generación de metadatos en sistemas de gestión documental: combinar el VLM exp5 con los estilos controlados para producir descripciones coherentes con diferentes formatos de ficha.

## Benchmarks y rendimiento

Evaluación por sílabas (Unicode NFC, detokenización idéntica entre modelos; BLEU y ROUGE en [0,100], CIDEr-D = raw_CIDEr × 100):

| Modelo | BLEU-1 | BLEU-2 | BLEU-3 | BLEU-4 | CIDEr-D | ROUGE-L | Div-1 | Div-2 | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| exp1_cnn_lstm_attn_xe | 74,87 | 63,60 | 54,43 | 47,32 | 126,34 | 64,77 | 2,55 | 6,40 | 33,74 |
| exp2a_cnn_transformer_word_xe | 73,99 | 62,54 | 53,44 | 46,36 | 124,74 | 63,54 | 2,44 | 6,57 | 184,04 |
| exp2b_cnn_transformer_bpe_xe | 76,04 | 64,90 | 55,71 | 48,38 | 127,43 | 65,62 | 2,46 | 6,17 | 214,56 |
| exp3_siglip_transformer_xe | 74,66 | 63,45 | 54,41 | 47,24 | 126,90 | 64,46 | 2,14 | 5,32 | 188,63 |
| exp4_siglip_transformer_scst | 75,55 | 65,20 | 56,66 | 49,89 | 137,67 | 67,05 | 1,71 | 4,13 | 183,51 |
| exp5_siglip_lora_vlm | 73,48 | 61,74 | 52,26 | 44,70 | 121,07 | 64,11 | 3,13 | 8,50 | 186,28 |

Evaluación por palabras compuestas (`pyvi`, segmentación a nivel de palabra vietnamita):

| Modelo | BLEU-1 | BLEU-4 | CIDEr-D | ROUGE-L |
|---|---:|---:|---:|---:|
| exp1_cnn_lstm_attn_xe | 70,22 | 38,59 | 103,55 | 58,90 |
| exp2a_cnn_transformer_word_xe | 69,22 | 37,61 | 101,90 | 57,68 |
| exp2b_cnn_transformer_bpe_xe | 70,90 | 38,86 | 102,16 | 59,81 |
| exp3_siglip_transformer_xe | 69,74 | 37,95 | 104,21 | 58,74 |
| exp4_siglip_transformer_scst | 70,81 | 39,67 | 112,61 | 61,51 |
| exp5_siglip_lora_vlm | 68,50 | 35,45 | 97,78 | 57,88 |

Todas las cifras provienen de la model card y no se han publicado comparaciones con referencias externas en la información disponible. El dataset UIT-ViIC no cuenta con particiones adicionales verificadas para extrapolar a otros dominios.

## Requisitos de hardware

- VRAM estimada: 54–598M de parámetros en precisión nativa (FP32/FP16) requieren entre ~0,5 y ~2,5 GB de VRAM según variante. No hay cuantizaciones oficiales documentadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4070, RTX 4090, A100, H100), aunque exp1 (33,74 ms) y exp5 (186,28 ms) funcionan en CPU.
- Cabe en GPU consumer: sí; exp1 y exp2 caben incluso en GPUs integradas o CPU modernas por el tamaño de los encoders (ConvNeXt-Small).
- Opciones de despliegue: PyTorch (librería declarada `pytorch`), ONNX (exportación incluida en el repo), FastAPI + Uvicorn (API REST), Gradio 4-Tab Studio (interfaz web), y la CLI `hf download` para local-dir.
- Latencia y throughput: 33,74 ms (exp1), 183–215 ms (exp2 a exp5) según la tabla de benchmarks, presumiblemente en GPU y con batch individual; no se especifica la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | BLEU-4 (Vi) | Licencia |
|---|---|---|---:|---|
| ViCaption-Pro exp4 (este repo) | 98,08M | SigLIP-2 + transformer + SCST | 49,89 | Apache-2.0 |
| ViCaption-Pro exp5 (este repo) | 598,39M (LoRA 1,9%) | SigLIP-2 + Qwen2.5-0.5B LoRA | 44,70 | Apache-2.0 |
| ViCaption-Pro exp1 (este repo) | 54,16M | ConvNeXt-Small + LSTM-Attn | 47,32 | Apache-2.0 |
| Modelos de captioning vietnamita fuera del repo | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la información proporcionada comparativas con modelos externos de captioning en vietnamita ni con VLMs genéricos (Gemini, GPT-4V, Qwen-VL) evaluados sobre UIT-ViIC.

## Limitaciones y advertencias

- Solo soporta vietnamita (`vi`); no hay evaluación multilingüe ni garantías de coherencia si se introducen otros idiomas.
- Entrenado sobre UIT-ViIC (3.619 imágenes); el rendimiento en dominios fuera de distribución (satélite, médico, documento, ilustración) no está verificado.
- exp4 (mejor BLEU-4) tiene Div-1 de 1,71 y Div-2 de 4,13, lo que indica captions más repetitivos; exp5 es más diverso (3,13/8,50) pero pierde 5 puntos de BLEU-4 frente a exp4.
- El exportador v3 de exp5 no incluye `encoder_proj.safetensors`; la carga desde adaptador legacy emite un aviso y usa una proyección identidad como fallback, lo que puede degradar la precisión. Markdown de la model card lo describe como corregido en v4 de `VLMLoRACaptioner.save_adapter()`.
- exp5 requiere `google/siglip2-base-patch16-224` y `Qwen/Qwen2.5-0.5B-Instruct` cacheados o `VICAPTION_ALLOW_HF_DOWNLOAD=1`; la descarga de backbones no está incluida en los 1,5 GB del repo.
- Licencia Apache-2.0: uso comercial permitido con atribución y aviso de cambios; verificar obligaciones de redistribución si se modifica el modelo.
- Riesgo de alucinación: la model card incluye informes de análisis de errores cualitativos, lo que sugiere errores de descripción; el modelo no tiene mecanismo de abstención ni de citación de evidencia.
- El autor tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria externa ni issues reportadas; los propios benchmarks no han sido auditados por terceros.
- No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO fuera del SCST.
- No hay información sobre reducción de sesgos de género o culturales en las descripciones generadas.

## Enlaces

- Hugging Face: https://huggingface.co/trantrung2435/vicaption-pro-v2
- Repositorio de código: https://github.com/TrungDev2431/vicaption-pro
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/ai-enthusiasm-community/UIT-ViIC
- Backbone visual: https://huggingface.co/google/siglip2-base-patch16-224
- Backbone VLM de exp5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
