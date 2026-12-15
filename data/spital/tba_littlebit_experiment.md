# spital/TBA_littlebit_experiment

## Resumen

`spital/TBA_littlebit_experiment` es un experimento de investigacion publicado en Hugging Face por el usuario `spital` que aplica cuantizacion de muy bajo bit ancho (LittleBit-2 con factorizacion binaria de matrices latentes) sobre el modelo base Qwen3.8-27B, un VLM hibrido de 27B parametros con backbone de atencion lineal Gated DeltaNet intercalada con atencion completa. El objetivo es demostrar que un modelo multimodal de ese tamano puede recuperarse tras una degradacion inicial a 1.0 BPW y ejecutarse en una unica GPU de consumo (RTX 5090 de 32 GB) manteniendo calidad cercana al profesor BF16 de 55.56 GB.

El checkpoint principal reportado ocupa 15.18 GB (3.0 BPW en las lineales del decodificador, 2.998 BPW efectivos) y alcanza una perplejidad 1.09x respecto al BF16 denso, con recuperacion completa de la precision en ChartQA y 98.45% de la precision OCR en TextVQA. El autor lo etiqueta explicitamente como "research preview" y "work in progress": las metricas estan verificadas en splits internos de desarrollo, los splits de confirmacion held-out siguen sellados y el codigo fuente completo solo esta disponible bajo peticion.

Es relevante ahora porque documenta tanto resultados positivos como resultados negativos empiricos (ablaciones que muestran que QAT de horizonte corto con STE degrada el modelo, que el path-splitting iso-byte pierde frente a 4p x r/2, etc.), lo que aporta informacion practica sobre que tecnicas de cuantizacion extrema funcionan y cuales no en VLMs hibridos pre-convergidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1: 48 capas Gated DeltaNet (atencion lineal recurrente) + 16 capas de atencion completa GQA (24 query heads, 4 KV heads, cada 4a capa: L3, L7, ..., L63); hidden_size 5120, intermediate_size 17408; 64 capas en total; incluye encoder de vision ViT |
| Parametros totales | 27B (modelo base Qwen3.8-27B); 24.33B en lineales cuantizadas del decodificador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LittleBit-2 con factorizacion binaria de matrices latentes; checkpoints a 3.0 BPW (2.998 BPW efectivos en lineales), 1.28 BPW y 1.40 BPW de backbone; baseline empaquetado a 1.0 BPW |
| Idiomas soportados | ingles (en) y checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo aparece con tamano 0.0 GB en la metadata de Hugging Face) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un VLM hibrido de 64 capas que combina 48 capas de Gated DeltaNet (atencion lineal recurrente con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, convolucion 1D y parametros de decaimiento) con 16 capas de atencion completa con grouped-query attention (24 cabezas de query, 4 de KV). El hidden size es 5120 y el intermediate size 17408. Incluye un encoder de vision ViT de 0.92 GB en BF16 y embeddings `embed_tokens` + `lm_head` sin atar con vocabulario de 248K tokens (5.09 GB en BF16).

El proceso de recuperacion parte de un baseline LittleBit-2 empaquetado a 1.0 BPW y aplica, en orden: SVD ponderado por RMS de activaciones, Joint-ITQ (Procrustes ortogonal), y alineacion de escalas mediante KL top-K dispersa acoplada en las 64 capas. Segun el autor, el RMS-SVD+ITQ zero-shot con 6 paths x r reduce la NLL de texto en dev de 2.8048 a 2.3674 sin un solo paso de gradiente, y la destilacion de escalas acoplada en 64 capas baja otros 0.2126 nats hasta 2.1548. Las ablaciones muestran que el QAT con STE de horizonte corto (~1M tokens) con Lion o RMS-Momentum empeora la NLL, y que el path-splitting iso-byte (6p x r/3 u 8p x r/4) pierde frente a 4p x r/2. No se indica el volumen de datos de entrenamiento ni si hubo RLHF/DPO en el proceso de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Razonamiento visual: ChartQA y OCR en TextVQA con recuperacion del 100% y 98.45% respectivamente respecto a BF16.
- Razonamiento de cadena larga: el checkpoint 3.0 BPW completo una traza de 8,932 tokens con etiquetas think resolviendo un acertijo de Einstein en checo con prueba de unicidad y tabla 5x5.
- Capacidades multilingues limitadas a ingles y checo segun la model card.
- Decodificacion incremental con cache KV determinista (paridad 48/48 en argmax y 32/32 en paridad de token/EOS).
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso fuera del caso del acertijo.

## Casos de uso

- Investigacion en cuantizacion extrema de VLMs: sirve como caso de estudio reproducible de recuperacion de un modelo hibrido de 27B degradado a 1.0 BPW mediante factorizacion binaria, con metricas de perplejidad, ChartQA y TextVQA para comparar tecnicas.
- Despliegue de un VLM de 27B en una unica RTX 5090 (32 GB): el checkpoint de 15.18 GB ocupa menos del 47% de la VRAM, lo que permite inferencia local de un modelo multimodal grande en hardware de consumo.
- Analisis de documentos con graficos y OCR: la recuperacion del 100% en ChartQA y del 98.45% en OCR de TextVQA lo hace adecuado para extraccion de datos de graficos y texto en imagenes en entornos con VRAM limitada.
- Benchmarking de tecnicas de cuantizacion: las ablaciones documentadas (QAT STE de horizonte corto, path-splitting iso-byte, RMS-SVD+ITQ, KL acoplada) permiten a otros equipos evitar semanas de computo replicando resultados negativos.
- Razonamiento estructurado en idiomas no ingleses: la resolucion completa del acertijo de Einstein en checo con traza de 8,932 tokens demuestra viabilidad para tareas de satisfaccion de restricciones en checo.
- Evaluacion de fidelidad de cache KV en modelos hibridos: la suite de 32 fixtures multimodales con paridad de token/EOS y argmax sirve para validar implementaciones de decodificacion incremental en arquitecturas Gated DeltaNet.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia BF16 denso | Notas |
|---|---|---|---|
| Perplejidad / NLL texto dev | 2.1548 | 2.0690 | Ratio 1.090x, +0.0858 nats; checkpoint 3.0 BPW 6-path, 15.18 GB |
| NLL texto dev amplio (59,234 tokens) | -0.7387 nats de mejora | no disponible | IC 95% [-0.7780, -0.7011] |
| ChartQA (exact match) | 65.63% | 65.63% | 100% de recuperacion |
| TextVQA OCR consensus | 79.38% | 80.63% | 98.45% de recuperacion; 68.75% exact-majority |
| Generacion dev (116 casos) | 0 en blanco, 0 fragmentos repetidos | no disponible | 5/5 controles de dependencia visual/texto superados |
| Acertijo de Einstein en checo | Resuelto (Němec / el aleman tiene el pez) | no disponible | Traza de 8,932 tokens, prueba de unicidad, tabla 5x5 |
| Paridad de recarga empaquetada | rel_l2 = 0.000e+00 | no disponible | Bit-exacta en todos los checkpoints exportados |
| Paridad de cache KV incremental | 48/48 argmax, 32/32 token/EOS | no disponible | max_rel_l2 = 0.0204 <= 0.0333 |
| Suite multimodal natural-cache (32 fixtures) | 90.6% a 96.9% exact gold match | no disponible | 0 fallos pre-EOS |

## Requisitos de hardware

- VRAM estimada para inferencia: 15.18 GB para el checkpoint 3.0 BPW (menos del 47% de una RTX 5090 de 32 GB); 9.95 GB para el checkpoint 1.28 BPW de backbone; 10.32 GB para el de 1.40 BPW.
- GPU recomendadas: RTX 5090 (32 GB) es la GPU de referencia usada por el autor para toda la recuperacion y evaluacion; no se documentan pruebas en A100, H100 u otras.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) segun el autor; no se especifica si cabe en GPUs de 24 GB o menos.
- Opciones de despliegue: no disponible (no se menciona vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada).
- Latencia y throughput estimados: no disponible.
- Desglose de huella: 6.06 GB de suelo BF16 sin cuantizar (5.09 GB de `embed_tokens` + `lm_head` sin atar con vocabulario de 248K, 0.92 GB de ViT, 0.05 GB de normas y estados recurrentes de Gated DeltaNet) mas 9.12 GB de lineales cuantizadas del decodificador (24.33B parametros a 2.998 BPW).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spital/TBA_littlebit_experiment (3.0 BPW) | 27B (base Qwen3.8-27B) | no disponible | 2.1548 NLL dev (1.09x BF16) | Apache 2.0 | Hugging Face, research preview |
| Qwen/Qwen3.8-27B (BF16 denso) | 27B | no disponible | 2.0690 NLL dev | no disponible en la informacion | Modelo base referenciado |
| LittleBit (NeurIPS 2025, arXiv:2506.13771) | no disponible | no disponible | no disponible | no disponible | Paper |
| LittleBit-2 (ICML 2026, arXiv:2603.00042) | no disponible | no disponible | no disponible | no disponible | Paper |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos LittleBit originales en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a las referencias de los papers citados.

## Limitaciones y advertencias

- Estado de investigacion: el autor lo declara "Technical Research Teaser (Work in Progress)"; las metricas estan verificadas solo en splits internos de desarrollo y los splits de confirmacion held-out siguen sellados.
- Codigo no publico: el codigo completo de entrenamiento, factorizacion y evaluacion solo esta disponible bajo peticion.
- Repo vacio en metadata: el tamano del repo aparece como 0.0 GB y el modelo tiene 0 descargas y 0 likes, lo que sugiere que los pesos pueden no estar efectivamente subidos o que la publicacion es preliminar.
- Huella mayor de lo anunciado: el mejor checkpoint ocupa 15.18 GB, no el tamano sub-1-bit (~3-4 GB) que sugiere el titulo de los papers LittleBit; 6.06 GB son suelo BF16 sin cuantizar.
- Idiomas limitados: solo ingles y checo; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documentan evaluaciones de alucinacion ni de sesgos; al ser un modelo cuantizado a muy bajo bit ancho, la degradacion en tareas fuera de las evaluadas (texto dev, ChartQA, TextVQA, acertijo en checo) es posible.
- Sin datos de contexto: no se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Sin datos de despliegue: no se documentan formatos de pesos, compatibilidad con vLLM/llama.cpp/Ollama ni latencias, lo que dificulta la integracion en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Resultados negativos documentados: el QAT con STE de horizonte corto degrada la NLL, y el path-splitting iso-byte pierde frente a 4p x r/2; cualquier intento de reproducir debe evitar esas tecnicas.

## Enlaces

- Hugging Face: https://huggingface.co/spital/TBA_littlebit_experiment
- Paper LittleBit (NeurIPS 2025): https://arxiv.org/abs/2506.13771
- Paper LittleBit-2 (ICML 2026): https://arxiv.org/abs/2603.00042
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset citado: https://huggingface.co/datasets/Salesforce/wikitext
