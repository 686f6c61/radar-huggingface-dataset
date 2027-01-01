# Ygaraty/ygaraty-en-ptbr-60m

## Resumen

ygaraty-en-ptbr-60m es un modelo de traducción automática neuronal (NMT) inglés → portugués de Brasil, con arquitectura Transformer encoder-decoder de 6+6 capas y 60.456.960 parámetros. Lo desarrolla Ygaraty y se entrenó desde cero con un motor nativo ROCm/HIP (sin dependencias de PyTorch, JAX ni TensorFlow) usando el optimizador híbrido Muon + AdamW en GPU AMD Instinct MI325X/MI300X.

El modelo resuelve la traducción EN→PT-BR en un tamaño de ~60 millones de parámetros, comparable a Argos Translate `en_pb` 1.9, ofreciendo resultados competitivos en FLORES-200 devtest: 45,20 BLEU-4, 68,84 chrF y 66,92 chrF2++. Su relevancia radica en que demuestra entrenamiento NMT viable con hardware y stack ROCm de AMD, con un coste de cómputo muy bajo (4 h 36 min y 14,84 USD). Se distribuye en safetensors FP32 (241,84 MB) con inferencia disponible en PyTorch (CPU/CUDA/MPS) o en NumPy puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Pre-LN, 6 capas encoder + 6 capas decoder, d_model=512, d_ff=2048, 8 cabezas, FFN ReLU, posicional sinusoidal, embeddings de token y lm_head compartidos |
| Parametros totales | 60.456.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con buckets de longitud 32 / 64 / 128 (≤ 126 tokens de origen por segmento); no entrenado para secuencias largas |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | inglés (en) y portugués de Brasil (pt-BR), pipeline en → pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (FP32, 241,84 MB) |

## Arquitectura y entrenamiento

Se trata de un Transformer encoder-decoder clásico de tamaño Base (d_model=512, 8 cabezas, d_ff=2048, pre-LN, FFN con ReLU) con embeddings compartidos entre el tokenizador de entrada y la proyección de salida. El tokenizador es un SentencePiece Unigram de 32.000 tokens (`spm32k.model`) con PAD=0, BOS=1, EOS=2 y UNK=3.

El entrenamiento se realizó desde cero con el motor nativo de Ygaraty sobre ROCm/HIP en BF16, en 64.000 pasos, 4 h 36 min y 14,84 USD de coste de GPU en instancias MI325X/MI300X. El optimizador es un híbrido de Muon (ortogonalización Newton-Schulz de quintico en FP32, 5 pasos, con momentum de Nesterov sobre todas las matrices 2D ocultas) y AdamW (sobre embeddings y LayerNorms), con LR coseno y SWA en línea. Los datos consisten en 8.257.221 pares EN→PT-BR de 13 fuentes abiertas (Wikipedia/Wikinews/Wikivoyage PT-BR por back-translation, SciELO CC-BY, Wikimedia CX, Global Voices, WikiMatrix, datos conversacionales CC0 de Argos, DGT, Europarl), decontaminados exacta y por ventana de 13 palabras contra FLORES-200 dev/devtest. No se menciona RLHF ni DPO.

## Capacidades

- Traducción automática de inglés a portugués de Brasil, orientada a segmentos de hasta ~126 tokens de origen.
- Decodificación por beam search configurable (beam=4 y length_penalty=1,2 son los ajustes evaluados).
- Inferencia en dos backends: PyTorch (CPU, CUDA, Apple MPS con selección automática de dispositivo) y NumPy puro sin PyTorch.
- Integración vía Hugging Face Hub (`snapshot_download`) y ejecución mediante scripts (`model_pytorch.py`, `translate.py`).
- No incluye tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni generación de texto libre fuera de la tarea de traducción.

## Casos de uso

- Localización de documentación técnica y científica: traducción EN→PT-BR de artículos, guías y textos de estilo enciclopédico, que es el dominio dominante del corpus de entrenamiento (Wikipedia/Wikinews/Wikivoyage, SciELO).
- Traducción por lotes en servidores sin GPU dedicada: la variante NumPy puro permite ejecutar la inferencia en CPU en entornos donde instalar PyTorch no es viable, con un modelo de 241,84 MB en FP32.
- Integración en pipelines de CI/CD documental: traducción automática de changelogs, README y notas de versión antes de publicarlos, dividiendo párrafos en oraciones dado el límite de ~126 tokens por segmento.
- Procesamiento de corpus para investigación NMT: 8,26 millones de pares multilingües con procedencia y licencias documentadas en ATTRIBUTION.md, útil como línea base reproducible sobre ROCm.
- Traducción de contenido periodístico y comunitario: Global Voices y Wikimedia CX cubren registros informativos; los segmentos cortos de redes y noticias encajan con los buckets 32/64.
- Aplicaciones de traducción bajo demanda en hardware AMD: el modelo se entrenó y puede ejecutarse con stack ROCm/HIP, lo que lo hace adecuado para infraestructura con GPUs Instinct o Radeon.
- Etiquetado y aumento de datos multilingües: generación de traducciones de referencia para construir datasets paralelos adicionales en portugués de Brasil.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre FLORES-200 devtest, eng_Latn → por_Latn, 1.012 frases, evaluado con sacreBLEU 2.6.0 (tokenización 13a, beam_size=4, max_len=128):

| Modelo | Params | FLORES BLEU-4 | FLORES chrF | FLORES chrF2++ | Notas |
|---|---:|---:|---:|---:|---|
| OPUS-MT `tc-big-en-pt` (`>>pob<<`) | ~234M | 48,72 | 70,46 | 68,78 | referencia 4× mayor |
| **ygaraty-en-ptbr-60m (lp=1,2)** | **60,45M** | **45,20** | **68,84** | **66,92** | lp=1,2 ajustado solo en FLORES dev |
| Argos Translate `en_pb` 1.9 | ~60M | 45,22 | 68,71 | 66,81 | mismo tamaño Transformer-Base 6+6 |
| ygaraty-en-ptbr-60m (lp=0,6) | 60,45M | 45,02 | 68,74 | 66,81 | length penalty por defecto |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en FP32 (241,84 MB de pesos más estados de beam search de 4 hipótesis y el tokenizador); no se ha publicado cuantización.
- GPU recomendadas: cualquier GPU con suficiente VRAM para 0,5 GB; no se exige tarjeta de datacenter. El autor entrenó en AMD Instinct MI325X/MI300X con ROCm/HIP, por lo que ese stack es el más probado.
- Cabe en GPU consumer: sí, en cualquier GPU de consumo con más de 1 GB de VRAM (RTX 3060, RTX 4090, iGPU con ROCm, entre otras), y también en CPU con PyTorch o con la variante NumPy puro.
- Opciones de despliegue: inferencia vía los scripts del repositorio (`model_pytorch.py` con PyTorch en CPU/CUDA/MPS, o `translate.py` con NumPy); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BLEU-4 (FLORES en→pt) | chrF (FLORES en→pt) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| ygaraty-en-ptbr-60m | 60,45M | ~126 tokens por segmento (buckets 32/64/128) | 45,20 | 68,84 | CC BY-SA 4.0 | Hugging Face, inferencia PyTorch y NumPy |
| Argos Translate `en_pb` 1.9 | ~60M | no disponible | 45,22 | 68,71 | no disponible | paquete Argos Translate |
| OPUS-MT `tc-big-en-pt` (`>>pob<<`) | ~234M | no disponible | 48,72 | 70,46 | no disponible | OPUS-MT / Hugging Face |

## Limitaciones y advertencias

- El tokenizador (`spm32k.model`) se entrenó con `character_coverage=0.9995` y sin byte fallback sobre una muestra mayoritariamente enciclopédica y científica, por lo que el signo de exclamación `!` se mapea a UNK (`⁇`). Para entradas conversacionales con `!` hay que sustituirlo por `.` antes de codificar o corregirlo en post-procesado hasta la futura versión v3.1 del tokenizador.
- Límite de secuencia: entrenado con segmentos de hasta 126 tokens de origen; los párrafos largos deben dividirse en oraciones.
- Riesgo de alucinación y de omisiones en segmentos fuera de dominio, especialmente en registros coloquiales no representados en el corpus (13 fuentes abiertas, dominadas por textos enciclopédicos y científicos).
- Sesgos potenciales heredados del corpus: predominio de portugués de Brasil formal y de contenido Wikimedia/SciELO, con menor cobertura de variantes regionales.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y compartir igual; los derivados (incluidos modelos ajustados o datos generados) deben distribuirse bajo la misma licencia.
- Métricas declaradas por el autor y no verificadas (`verified: false` en el model-index).
- No soportado en vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ygaraty/ygaraty-en-ptbr-60m
- Motor de entrenamiento Ygaraty: https://github.com/ygaraty/ygaraty
- Dataset de evaluación FLORES-200: https://huggingface.co/datasets/facebook/flores
