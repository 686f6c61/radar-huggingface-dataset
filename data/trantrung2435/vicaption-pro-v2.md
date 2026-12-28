# trantrung2435/vicaption-pro-v2

## Resumen

ViCaption-Pro v2.0 es un paquete de checkpoints para generacion automatica de descripciones de imagenes (image captioning) en vietnamita, desarrollado por el usuario trantrung2435. Reune seis variantes entrenadas sobre el dataset combinado UIT-ViIC + KTVIC (7.943 imagenes limpias tras eliminar fugas por pHash entre splits) y cubre dominios de deportes y escenas generales. Incluye tokenizadores vietnamitas (palabra y BPE), un delta contrastivo SigLIP-2 para recuperacion de imagenes, un adaptador LoRA multiestilo ("Exp-5") sobre un VLM y un indice de busqueda hibrida (BM25 + recuperacion semantica).

El checkpoints mas grande es exp5_siglip_lora_vlm, que combina un encoder visual SigLIP-2-base con el modelo de lenguaje Qwen2.5-0.5B-Instruct mediante un proyector y un LoRA del 1,8 % de los parametros, totalizando 598,39M parametros. Las variantes mas pequenas (exp1 a exp4) van de 54,89M a 98,32M parametros y usan arquitecturas clasicas CNN-LSTM con atencion o CNN-Transformer con encoder SigLIP-2. El paquete incluye exportaciones ONNX FP32 e INT8 para CPU y un informe estadistico de benchmarks sobre 993 imagenes de test.

Es relevante porque ofrece una alternativa ligera y reproducible para captioning en vietnamita, un idioma con escasa cobertura en modelos multimodales abiertos, con licencia Apache-2.0 y despliegue via FastAPI/Gradio. La documentacion reporta resultados detallados de BLEU, CIDEr-D, ROUGE-L, CLIPScore y BERTScore frente a cinco baselines internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-LSTM con atencion (exp1), CNN-Transformer (exp2a/2b), SigLIP-2 + Transformer (exp3/exp4), VLM SigLIP-2 + Qwen2.5-0.5B-Instruct con LoRA (exp5) |
| Parametros totales | 54,89M (exp2a) a 598,39M (exp5); exp1: 55,38M; exp2b: 54,97M; exp3/exp4: 98,32M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones ONNX para CPU) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (best.safetensors, encoder_proj.safetensors, projector.safetensors, adapter_model.safetensors, contrastive_delta.safetensors) y ONNX |

## Arquitectura y entrenamiento

El paquete agrupa seis experimentos incrementales. Los dos primeros usan un backbone CNN con Transformer sobre tokenizacion por palabra o BPE. A partir de exp3 se sustituye el encoder por SigLIP-2-base-patch16-224 de 224x224. exp4 aplica Self-Critical Sequence Training (SCST) sobre exp3 para optimizar directamente metricas de secuencia, y exp5 introduce un VLM completo: SigLIP-2 como encoder visual, Qwen2.5-0.5B-Instruct como decoder de lenguaje, un proyector entrenado y un adaptador LoRA (1,8 % de parametros) que permite estilos "standard", "accessibility", "ecommerce_seo" y "detailed". Adicionalmente se incluye un delta contrastivo SigLIP-2 (contrastive_delta.safetensors) para recuperacion imagen-texto.

Los datos proceden de UIT-ViIC (dominio deportivo) y KTVIC (escenas generales) con normalizacion de tonos vietnamitas y eliminacion de captions basura. El total limpio es de 7.943 imagenes repartidas en 5.957 train, 993 val y 993 test, con validacion de fuga cruzada (0 % de duplicados por pHash entre splits). La busqueda hibrida usa un indice BM25 almacenado en JSON normalizado por tonos sobre esas 7.943 imagenes. El paquete reporta exportaciones ONNX FP32/INT8 para ejecucion en CPU.

## Capacidades

- Generacion de descripciones de imagenes en vietnamita en multiples dominios (deportes y escenas generales).
- Estilos de captioning configurables en exp5: estandar, accesibilidad, SEO de comercio electronico y detallado.
- Recuperacion imagen-texto mediante el delta contrastivo SigLIP-2 y busqueda hibrida (BM25 + semantica) sobre 7.943 imagenes.
- Segmentacion por palabras y BPE para vietnamita (tokenizadores incluidos).
- Exportacion ONNX FP32/INT8 para inferencia en CPU.
- API FastAPI y estudio Gradio de cuatro pestanas, ademas de soporte MCP.
- No se documentan capacidades de razonamiento, matematicas, codigo, tool calling ni agentes.

## Casos de uso

- Accesibilidad web: generar descripciones alternativas en vietnamita para imagenes de sitios informativos o galerias usando el estilo "accessibility" de exp5, integrado en un pipeline de pre-procesado de CMS.
- SEO de ecommerce: crear titulos y meta-descripciones para fichas de producto con el estilo "ecommerce_seo", combinando el captioner con el indice BM25 para enlazar productos similares.
- Moderacion y catalogacion de imagenes deportivas: usar exp4 (98,32M, BLEU-4 43,23) para etiquetar automaticamente imagenes de UIT-ViIC en plataformas de contenidos deportivos.
- Busqueda multimodal en archivos internos: desplegar el indice BM25 + delta contrastivo para recuperar imagenes a partir de consultas en texto vietnamita sin necesidad de etiquetas manuales.
- Generacion de datasets sinteticos: producir captions en vietnamita para imagenes no etiquetadas y reentrenar los modelos ligeros (exp1-exp3) con coste computacional bajo.
- Prototipado de asistentes visuales: montar un asistente con Gradio que responda preguntas simples sobre imagenes en vietnamita usando exp5 y qwen2.5-0.5B-Instruct como backbone de lenguaje.
- Despliegue en CPU sin GPU: usar las exportaciones ONNX INT8 de los modelos ligeros para servicios de captioning de bajo coste en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados sobre 993 imagenes de test (modo "syllable", Unicode NFC):

| Modelo | BLEU-1 | BLEU-4 | CIDEr-D | ROUGE-L | CLIPScore | BERTScore-F1 | Latencia (ms) | Parametros |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| exp1_cnn_lstm_attn_xe | 71,53 | 42,93 | 123,46 | 59,10 | 27,90 | 64,79 | 34,40 | 55,38M |
| exp2a_cnn_transformer_word_xe | 71,38 | 42,19 | 120,24 | 59,21 | 28,13 | 64,50 | 194,88 | 54,89M |
| exp2b_cnn_transformer_bpe_xe | 71,46 | 42,49 | 122,26 | 59,25 | 28,17 | 65,05 | 215,74 | 54,97M |
| exp3_siglip_transformer_xe | 70,73 | 42,82 | 124,74 | 59,28 | 28,35 | 64,30 | 199,03 | 98,32M |
| exp4_siglip_transformer_scst | 71,51 | 43,23 | 126,95 | 59,70 | 28,55 | 64,48 | 194,02 | 98,32M |
| exp5_siglip_lora_vlm | 70,08 | 39,70 | 111,96 | 58,06 | 28,05 | 63,48 | 172,01 | 598,39M (LoRA 1,8 %) |

Evaluacion por palabras segmentadas (pyvi):

| Modelo | BLEU-1 | BLEU-4 | CIDEr-D | ROUGE-L |
|---|---:|---:|---:|---:|
| exp1_cnn_lstm_attn_xe | 68,55 | 37,11 | 106,40 | 56,17 |
| exp2a_cnn_transformer_word_xe | 68,29 | 36,92 | 103,84 | 56,34 |
| exp2b_cnn_transformer_bpe_xe | 67,91 | 36,72 | 104,70 | 55,74 |
| exp3_siglip_transformer_xe | 68,17 | 37,71 | 108,84 | 56,48 |
| exp4_siglip_transformer_scst | 69,15 | 37,79 | 110,43 | 57,11 |
| exp5_siglip_lora_vlm | 65,76 | 32,81 | 94,06 | 53,53 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por tamanos, exp1-exp4 (55-98M) y exp5 (~598M) caben en GPUs consumer de 4-8 GB sin problemas una vez cargado el modelo.
- GPUs recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100) para los safetensors; las exportaciones ONNX FP32/INT8 estan pensadas para CPU.
- Cabe en GPUs consumer: si, incluso en tarjetas de 6-8 GB, ya que el checkpoint mayor pesa ~3,2 GB en el repo completo incluyendo todos los artefactos.
- Despliegue: FastAPI (uvicorn vicaption.api.main:app) y Gradio (python -m vicaption.ui.app) documentados; ONNX Runtime para CPU; base backbones SigLIP-2-base y Qwen2.5-0.5B-Instruct deben estar en cache local o permitir descarga via VICAPTION_ALLOW_HF_DOWNLOAD=1.
- Latencia reportada en el benchmark: entre 34,40 ms (exp1) y 215,74 ms (exp2b) por imagen; exp5 en 172,01 ms. No se indican throughput ni la GPU usada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Disponibilidad | Rendimiento (BLEU-4) |
|---|---|---|---|---|---|---|
| ViCaption-Pro v2.0 exp4 | 98,32M | vietnamita | Apache-2.0 | no disponible | Hugging Face + GitHub | 43,23 |
| ViCaption-Pro v2.0 exp5 (VLM) | 598,39M | vietnamita | Apache-2.0 | no disponible | Hugging Face + GitHub | 39,70 |
| ViCaption-Pro v2.0 exp1 | 55,38M | vietnamita | Apache-2.0 | no disponible | Hugging Face + GitHub | 42,93 |

No se proporcionan modelos externos comparables (por ejemplo, BLIP o BLIP-2 en vietnamita) en la informacion disponible. La comparativa se limita a las seis variantes internas del propio paquete.

## Limitaciones y advertencias

- Entrenado exclusivamente con 7.943 imagenes de dos dominios (deportes y escenas generales), por lo que la generalizacion fuera de esos dominios puede degradarse.
- Solo soporta vietnamita como idioma de generacion.
- Las metricas se reportan como comparacion interna entre variantes del paquete; no hay evaluacion frente a modelos SOTA publicos verificada de forma independiente.
- exp5 presenta el mejor CLIPScore y mejor latencia pero peor BLEU-4 (39,70) y CIDEr-D (111,96) que exp4 (43,23 y 126,95) en el modo "syllable".
- El repo pesa 3,2 GB por incluir todos los checkpoints, exportaciones ONNX y el indice de busqueda; no es necesario descargar todo para usar una sola variante.
- Requiere acceso a los backbones base google/siglip2-base-patch16-224 y Qwen/Qwen2.5-0.5B-Instruct (sus propias licencias aplican).
- Licencia Apache-2.0 permite uso comercial, pero no se documentan auditorias de sesgos ni riesgos de alucinacion en captions.
- El modelo no incluye mecanismos declarados de filtrado de contenido ni de atribucion de procedencia de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/trantrung2435/vicaption-pro-v2
- Repositorio GitHub: https://github.com/TrungDev2431/vicaption-pro
- Dataset UIT-ViIC: https://huggingface.co/datasets/ai-enthusiasm-community/UIT-ViIC
- Dataset KTVIC: https://huggingface.co/datasets/ai-enthusiasm-community/KTVIC
- Base encoder SigLIP-2: https://huggingface.co/google/siglip2-base-patch16-224
- Base LLM Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
