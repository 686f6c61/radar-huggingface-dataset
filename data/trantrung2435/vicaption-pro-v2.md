# trantrung2435/vicaption-pro-v2

## Resumen
ViCaption-Pro v2.0 es un sistema de image captioning y recuperación multimodal en vietnamita desarrollado por el usuario trantrung2435 (repositorio TrungDev2431/vicaption-pro). Resuelve la generación de descripciones automáticas de imágenes en vietnamita con evaluación cuidadosa y sin fuga de datos, además de búsqueda de imágenes mediante un índice híbrido denso + BM25.

El release combina checkpoints de dos iteraciones distintas: los modelos de captioning, tokenizadores y exportaciones ONNX provienen de Kaggle Version 6 (commit fbba3e9), mientras que el modelo contrastivo SigLIP-2 y el índice de búsqueda híbrido provienen de Kaggle Version 5 (commit 04641bc), elegido por su mejor top-1 recall y MRR. Cubre dos dominios: deportes (UIT-ViIC) y escenas generales (KTVIC), con 7.943 imágenes limpias.

La relevancia actual reside en que ofrece una cadena completa y reproducible (entrenamiento, evaluación, exportación ONNX INT8, API FastAPI, UI Gradio y servidor MCP) para un nicho poco cubierto: captioning y retrieval en vietnamita. Los pesos ocupan 4,3 GB en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder multimodal: CNN (ConvNeXt-Small en exp1) o SigLIP-2 (base patch16-224) como encoder visual; LSTM con atención o Transformer como decodificador; variante VLM con Qwen2.5-0.5B-Instruct + LoRA |
| Parámetros totales | 54,89M - 98,32M (modelos de captioning); 598,39M en la variante LoRA VLM (LoRA 1,8%) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (captioning de una sola descripción por imagen) |
| Tipos de cuantización | ONNX FP32 y ONNX INT8 (dynamic quint8 per-channel matmul/GEMV) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
El sistema agrupa cinco experimentos de captioning: exp1 (CNN-LSTM con atención, entrenamiento con cross-entropy), exp2a y exp2b (CNN-Transformer con tokenización por palabra y BPE), exp3 (SigLIP-2 + Transformer con cross-entropy), exp4 (SigLIP-2 + Transformer con SCST, Self-Critical Sequence Training, 10 épocas) y exp5 (VLM con Qwen2.5-0.5B-Instruct y LoRA, 4 épocas, con estilos estándar, accesibilidad, SEO de e-commerce y detallado).

El conjunto de datos combina UIT-ViIC y KTVIC, con 7.943 imágenes limpias (5.957 train / 993 val / 993 test) y 0 % de fuga cross-dataset según pHash. Los textos se normalizan en la colocación de tildes del vietnamita y se eliminan captions basura. Además, se entrena un checkpoint contrastivo SigLIP-2 (contrastive_delta.safetensors) y un índice de búsqueda híbrido con BM25 sobre captions generados (sin ground truth de test en el índice BM25), combinado con fusión RRF (dense=0,95 / bm25=0,05, k=20).

## Capacidades
- Generación de descripciones de imágenes en vietnamita en múltiples estilos: estándar, accesibilidad, SEO de e-commerce (formato "Ảnh: ...") y detallado.
- Evaluación canónica en modo sílaba (Unicode NFC) y modo segmentado por palabras (pyvi).
- Recuperación de imágenes texto-a-imagen mediante embedding contrastivo SigLIP-2 y búsqueda híbrida denso + BM25 con RRF.
- Exportación ONNX FP32 e INT8 con verificación de fidelidad (coseno ≥ 0,95).
- Servicio de inferencia mediante FastAPI y UI Gradio de 4 pestañas con soporte MCP.
- No se documentan capacidades de tool calling, agentes, matemáticas, audio ni visión más allá del captioning.

## Casos de uso
- Catalogación automática de imágenes en vietnamita: generación de descripciones para bases de datos de imágenes deportivas (UIT-ViIC) y escenas generales (KTVIC), con latencias de ~34 ms (exp1) a ~200 ms (exp3/exp4) por imagen.
- Búsqueda de imágenes por texto en producción: índice híbrido con R@10 de 36,05 % en galería completa de 7.943 imágenes y 70,39 % en galería de test, útil para motores de búsqueda visual internos o galerías de medios.
- Generación de metadatos SEO para e-commerce: el estilo exp5 produce captions con formato "Ảnh: ..." pensado para fichas de producto en vietnamita.
- Descripciones de accesibilidad: el estilo "accessibility" de exp5 permite generar texto alternativo para lectores de pantalla en sitios web en vietnamita.
- Despliegue en CPU sin GPU: el checkpoint ONNX INT8 de exp1 ocupa 54,93 MB (3,46 veces menor que FP32) con throughput de 8,64 img/s en CPU y fidelidad alta (coseno 0,958-0,977), adecuado para entornos sin acelerador.
- Evaluación comparativa de modelos de captioning: el repositorio incluye scripts y métricas canónicas reproducibles (BLEU, CIDEr-D, ROUGE-L, CLIPScore, BERTScore) para benchmark de sistemas en vietnamita.
- Prototipado de asistentes multimodales: la variante VLM (Qwen2.5-0.5B + LoRA) con API FastAPI y servidor MCP facilita integrar captioning en agentes o flujos de automatización.

## Benchmarks y rendimiento

Evaluación canónica en modo sílaba (N = 993 imágenes de test):

| Modelo | BLEU-1 | BLEU-4 | CIDEr-D | ROUGE-L | CLIPScore | RefCLIP | BERTScore-F1 | Latencia (ms) | Params |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exp1_cnn_lstm_attn_xe | 71,49 | 42,99 | 123,67 | 59,17 | 27,91 | 42,33 | 64,82 | 34,13 | 55,38M |
| exp2a_cnn_transformer_word_xe | 71,38 | 42,19 | 120,24 | 59,21 | 28,13 | 42,57 | 64,50 | 201,54 | 54,89M |
| exp2b_cnn_transformer_bpe_xe | 71,46 | 42,49 | 122,26 | 59,25 | 28,17 | 42,50 | 65,05 | 222,05 | 54,97M |
| exp3_siglip_transformer_xe | 70,73 | 42,82 | 124,79 | 59,28 | 28,36 | 42,86 | 64,32 | 203,89 | 98,32M |
| exp4_siglip_transformer_scst | 71,90 | 42,98 | 128,32 | 60,06 | 28,79 | 43,36 | 64,71 | 197,99 | 98,32M |
| exp5_siglip_lora_vlm | 70,14 | 39,96 | 111,67 | 57,91 | 27,99 | 42,29 | 63,05 | 175,86 | 598,39M |

Evaluación segmentada por palabras (pyvi):

| Modelo | BLEU-1 | BLEU-4 | CIDEr-D | ROUGE-L |
| :--- | ---: | ---: | ---: | ---: |
| exp1_cnn_lstm_attn_xe | 68,53 | 37,18 | 106,56 | 56,22 |
| exp2a_cnn_transformer_word_xe | 68,29 | 36,92 | 103,84 | 56,34 |
| exp2b_cnn_transformer_bpe_xe | 67,91 | 36,72 | 104,70 | 55,74 |
| exp3_siglip_transformer_xe | 68,18 | 37,69 | 108,88 | 56,48 |
| exp4_siglip_transformer_scst | 69,45 | 37,20 | 110,65 | 57,27 |
| exp5_siglip_lora_vlm | 66,01 | 32,81 | 93,29 | 53,31 |

Retrieval contrastivo SigLIP-2 (test, N = 993):

| Métrica | Zero-shot | Contrastivo | Cambio |
| :--- | ---: | ---: | ---: |
| R@1 | 20,44 % | 33,23 % | +12,79 pp |
| R@5 | 39,88 % | 58,41 % | no disponible como delta |
| R@10 | 50,25 % | 70,09 % | no disponible como delta |
| MRR | 30,25 % | 45,46 % | no disponible como delta |
| MedianRank | 10,0 | 3,0 | no disponible como delta |

Búsqueda híbrida sin fuga (galería completa de 7.943 imágenes): Dense R@1 12,79 %, R@5 28,90 %, R@10 35,65 %; Hybrid RRF R@1 12,79 %, R@5 29,10 %, R@10 36,05 %. En galería de test: Dense R@1 33,33 %, R@10 70,19 %; Hybrid RRF R@1 32,63 %, R@10 70,39 %.

Benchmark ONNX CPU del encoder visual (convnext_small.fb_in22k_ft_in1k_384, entrada 1x3x224x224):

| Runtime | Precisión | Tamaño (MB) | Media (ms) | P95 (ms) | Throughput (img/s) | Coseno global | Máx. dif. |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PyTorch CPU | FP32 | — | 135,63 | 140,65 | 7,37 | 1,0000 | 0,00e+00 |
| ONNX Runtime CPU | FP32 | 190,33 | 145,19 | 189,65 | 6,89 | 1,000000 | 8,59e-05 |
| ONNX Runtime CPU | INT8 | 54,93 | 115,70 | 120,17 | 8,64 | 0,977270 | 1,77e+00 |

Estado de calidad INT8: pass_high_fidelity (coseno Grid 0,958162 y Global 0,977270).

## Requisitos de hardware
- Tamaño del repositorio: 4,3 GB (índice híbrido incluido); los checkpoints individuales son de 55M a 98M de parámetros (salvo la variante VLM de 598M).
- El checkpoint ONNX INT8 de exp1 ocupa 54,93 MB y se ejecuta en CPU a 8,64 img/s; los modelos de 55M-98M caben con holgura en GPU consumer (RTX 4090, RTX 3080 o inferiores).
- La variante exp5 (Qwen2.5-0.5B + LoRA, 598M) requiere descargar y cachear los backbones google/siglip2-base-patch16-224 y Qwen/Qwen2.5-0.5B-Instruct, o activar VICAPTION_ALLOW_HF_DOWNLOAD=1.
- VRAM estimada: no disponible de forma explícita; por tamaño de parámetros, los modelos de captioning deberían requerir menos de 2 GB en FP32 y la variante VLM menos de 4 GB, pero el autor no publica mediciones de VRAM.
- Opciones de despliegue: FastAPI (uvicorn, puerto 8000), Gradio con soporte MCP (puerto 7860) y ONNX Runtime para CPU; no se mencionan vLLM, llama.cpp ni TGI.
- Latencia: 34,13 ms por imagen (exp1, probablemente sin encoder CNN de gran tamaño) y ~176-222 ms para las variantes SigLIP/Transformer/VLM; throughput ONNX INT8 de 8,64 img/s en CPU.

## Comparativa con modelos similares
No se han publicado datos de benchmarks frente a modelos externos en la información disponible. La comparativa interna del repositorio es la siguiente:

| Modelo | Parámetros | CIDEr-D (sílaba) | ROUGE-L (sílaba) | Latencia (ms) | Licencia |
| :--- | ---: | ---: | ---: | ---: | :--- |
| exp1_cnn_lstm_attn_xe | 55,38M | 123,67 | 59,17 | 34,13 | Apache-2.0 |
| exp4_siglip_transformer_scst | 98,32M | 128,32 | 60,06 | 197,99 | Apache-2.0 |
| exp5_siglip_lora_vlm | 598,39M | 111,67 | 57,91 | 175,86 | Apache-2.0 |

## Limitaciones y advertencias
- El modelo solo soporta vietnamita; no hay evaluación en otros idiomas.
- El conjunto de datos se limita a dos dominios (deportes con UIT-ViIC y escenas generales con KTVIC); el rendimiento fuera de esos dominios no está medido.
- No se publican análisis de sesgos ni tasas de alucinación.
- La calidad INT8 en CPU tiene un coseno de 0,977 y una diferencia máxima de 1,77 frente a FP32, lo que puede afectar a descripciones finas; la fidelidad se califica como pass_high_fidelity, pero no es idéntica a FP32.
- La variante exp5 es la de menor calidad en métricas de captioning (CIDEr-D 111,67 frente a 128,32 de exp4) y añade 598M de parámetros.
- La recuperación híbrida en galería completa es modesta (R@1 12,79 %, R@10 36,05 %); en galería de test el híbrido RRF reduce ligeramente R@1 frente al denso (32,63 % frente a 33,33 %).
- El índice BM25 se construye solo con captions generados y sin ground truth de test, por diseño; cualquier reindexación debe respetar esa condición para mantener la ausencia de fuga.
- La licencia Apache-2.0 permite uso comercial, pero los backbones externos (SigLIP-2, Qwen2.5-0.5B-Instruct, ConvNeXt) deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La model card se corta en la sección "Security & Seria...", por lo que las recomendaciones de seguridad no están completas en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/trantrung2435/vicaption-pro-v2
- Repositorio GitHub: https://github.com/TrungDev2431/vicaption-pro
- Dataset UIT-ViIC: https://huggingface.co/datasets/ai-enthusiasm-community/UIT-ViIC
- Dataset KTVIC: https://huggingface.co/datasets/ai-enthusiasm-community/KTVIC
- Backbone SigLIP-2: https://huggingface.co/google/siglip2-base-patch16-224
- Backbone Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
