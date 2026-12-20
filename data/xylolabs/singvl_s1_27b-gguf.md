# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre la arquitectura Qwen3.5-27B. A diferencia de un modelo generativo convencional, su función principal es responder preguntas con nombre propio sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas para etiquetas candidatas. El modelo puntúa las etiquetas en la última posición de entrada combinando atención bidireccional completa con Gated DeltaNet (GDN) causal.

La versión aquí descrita es una cuantización GGUF publicada por Xylolabs, orientada a ejecución con llama.cpp (build b7990 o superior) y compatible con endpoints. Incluye el decodificador cuantizado y un proyector de visión (`mmproj`) en Q8_0 o F16, lo que permite procesar indicaciones de texto e imagen en entornos de consumo. El checkpoint original y su código de inferencia son necesarios para funcionalidades como el Decision Index completo.

El modelo es relevante porque ofrece una alternativa especializada para tareas de clasificación, enrutamiento y evaluación probabilística sobre entradas multimodales, con licencia Apache 2.0 y un tamaño de 26.895.998.464 parámetros que cabe en GPUs de 24 GB en cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K en Q4_K_M con 24 GB; 32K en Q6_K con 32 GB y Q8_0 con 48 GB; máximo de evaluación 65.536 tokens en texto y 10.000 en visión |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (decodificador); mmproj en Q8_0 o F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors (inclusionAI/SingVL_S1_27B) |

## Arquitectura y entrenamiento

SingVL S1 27B se construye sobre Qwen3.5-27B y adopta un diseño de "modelo de decisión": cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. Para ello combina atención bidireccional completa con Gated DeltaNet (GDN) causal, una arquitectura híbrida que mezcla atención clásica con mecanismos de estado recurrente. El modelo soporta tres modos de decisión: Choice (selección de opción con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (valoración en 2-10 niveles ordenados con probabilidad por nivel y nivel esperado).

La cuantización GGUF ha sido generada por Xylolabs con matrices de importancia (`SingVL_S1_27B.imatrix`, 27.341 MB) y evaluada frente al decodificador BF16 original mediante divergencia KL y acuerdo top-1 en WikiText-2, chat y conjuntos held-out. No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Decisión multimodal sobre texto, JSON y hasta cuatro imágenes por consulta.
- Tres modos de salida probabilística: Choice (selección entre candidatos), Noul (verificación sí/no) y Score (escalas ordinales de 2 a 10 niveles).
- Procesamiento de indicaciones de texto e imagen mediante llama.cpp (build b7990 o superior) con `llama-cli` y `llama-mtmd-cli`.
- Evaluación de preguntas con nombre sobre documentos, contratos, formularios y contenido visual.
- Capacidades de enrutamiento y selección de herramientas (BFCL 97,40 de precisión exacta por caso; API-Bank 86,81).
- Evaluación de moderación de contenido (Hateful Memes 85,08).
- Soporte de clasificación de intenciones (BANKING77 94,79 macro-F1; CLINC150+OOS 96,93 macro-F1).
- Razonamiento visual y comprensión de gráficos e infografías (InfographicVQA 99,18; CharXiv 88,91).
- No se especifican capacidades de generación libre de texto, tool calling generativo ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo puede actuar como router que selecciona el mejor modelo o herramienta para cada consulta, con un rendimiento de 79,64 en RouterBench (objetivo de calidad) y 97,40 en BFCL para selección de funciones.
- Clasificación de intenciones en atención al cliente: con 94,79 macro-F1 en BANKING77 y 96,93 en CLINC150+OOS, es adecuado para asignar tickets y consultas a categorías predefinidas en sistemas de soporte.
- Verificación de contratos y documentos legales: con 86,67 macro-F1 en ContractNLI, puede validar si una cláusula implica una condición o si un documento cumple una premisa, devolviendo probabilidad calibrada.
- Moderación de contenido multimodal: con 85,08 en Hateful Memes, puede puntuar publicaciones que combinan imagen y texto para detectar contenido dañino antes de su publicación.
- Extracción de información de formularios e infografías: con 96,47 en KIE (CORD+FUNSD) y 99,18 en InfographicVQA, es útil para digitalizar documentos estructurados y responder preguntas sobre gráficos.
- Evaluación de calidad en pipelines de generación: el modo Score permite valorar respuestas generadas por otros modelos en escalas ordinales de 2 a 10 niveles, integrándose como juez automático en procesos de evaluación.
- Comprensión de interfaces y agentes web: con 95,68 en Mind2Web, puede interpretar capturas de pantalla de interfaces para decidir la siguiente acción en un agente de navegación.
- Análisis de razonamiento visual y científico: con 90,09 en CV-Bench, 89,18 en BLINK y 61,39 en MMMU-Pro visión, puede responder preguntas sobre diagramas, gráficos y figuras técnicas.

## Benchmarks y rendimiento

### Decision Index público 0.3

| Panel | Índice público | Solicitudes completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 74,50 | 140.178 | 0 |
| Visión | 84,496 | 12.210 | 0 |

### Visión (11 benchmarks)

| Benchmark | Precisión | Habilidad |
|---|---:|---:|
| CV-Bench | 90,09 | 83,65 |
| BLINK | 89,18 | 83,25 |
| RealWorldQA | 88,62 | 81,41 |
| CharXiv | 88,91 | 85,21 |
| InfographicVQA | 99,18 | 98,91 |
| Mind2Web | 95,68 | 94,24 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,47 | 94,19 |
| Moderation (Hateful Memes) | 85,08 | 70,16 |
| R-Bench-M | 63,16 | 55,78 |
| MMMU-Pro vision | 61,39 | 55,71 |

### Texto (selección de benchmarks)

| Benchmark | Métrica original | Bruto | Habilidad |
|---|---|---:|---:|
| BFCL | precisión exacta por caso | 97,40 | 96,49 |
| ToolRet | nDCG@10 | 73,01 | 68,84 |
| API-Bank | precisión | 86,81 | 86,56 |
| BANKING77 | macro-F1 | 94,79 | 94,72 |
| CLINC150+OOS | macro-F1 | 96,93 | 96,91 |
| RouterBench | calidad seleccionada | 79,64 | 52,26 |
| Home appliance simulator | precisión exacta por caso | 100,00 | 100,00 |
| SGD/SGD-X | macro-F1 | 60,41 | 34,13 |
| ContractNLI | macro-F1 | 86,67 | 80,72 |
| ANLI | macro-F1 | 81,98 | 73,01 |
| BPoMP | precisión | 99,50 | 99,01 |
| Humicroedit | precisión | 68,84 | 37,67 |
| POP909-CL | precisión | 84,83 | 84,71 |
| cfcolor | precisión | 74,10 | 48,21 |
| MMLU | precisión | 89,80 | 86,40 |
| GPQA Diamond | precisión | 64,29 | 52,38 |
| ARC-Easy | precisión | 99,41 | 99,21 |
| ARC-Challenge | precisión | 97,35 | 96,47 |
| WinoGrande | precisión | 95,74 | 91,48 |
| HellaSwag | precisión | 98,48 | 97,97 |
| ChessBench | precisión | 29,62 | 23,35 |
| MuSR | precisión | 95,08 | 92,18 |
| SATA-Bench | precisión exacta por caso | 54,55 | 53,95 |
| SimpleBench | precisión | 70,00 | 64,00 |

### Precisión de cuantizaciones (frente a BF16)

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 16,817 GB | 0,036781 | 94,407% | 0,020147 | 93,618% | 0,018942 | 95,343% | 2/2 |
| Xylolabs Q6_K | 22,083 GB | 0,011689 | 97,436% | 0,003349 | 97,775% | 0,002990 | 98,137% | 2/2 |
| Xylolabs Q8_0 | 28,596 GB | 0,007702 | 98,490% | 0,001606 | 98,716% | 0,001278 | 98,843% | 2/2 |

## Requisitos de hardware

- VRAM para Q4_K_M: 16,817 GB de decodificador más 0,626 GB de `mmproj` Q8_0; permite 16K de contexto en 24 GB.
- VRAM para Q6_K: 22,083 GB más 0,626 GB de `mmproj`; permite 32K de contexto en 32 GB.
- VRAM para Q8_0: 28,596 GB más 0,626 GB de `mmproj`; permite 32K de contexto en 48 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40 GB o RTX 6000 Ada para Q6_K; A100 80 GB, H100 o L40S para Q8_0.
- Cabe en GPU de consumo con Q4_K_M (24 GB) y Q6_K (32 GB, p. ej. RTX 5090 o A6000).
- Despliegue: llama.cpp build b7990 o superior (`llama-cli`, `llama-mtmd-cli`); el repositorio indica compatibilidad con endpoints.
- El archivo `SingVL_S1_27B.imatrix` (27,341 MB) es un sidecar adicional para la cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SingVL S1 27B (GGUF) | 26,9B | 16K-32K según cuantización | Decisión multimodal probabilística | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-27B (base) | ~27B | no disponible | Generación de texto | no disponible | Hugging Face |
| Modelos de clasificación multimodal (p. ej. CLIP, SigLIP) | 0,1B-1B | fijo | Clasificación imagen-texto | variable | Hugging Face |

No se dispone de comparativas directas con modelos de decisión comparables en la información proporcionada. La comparación con Qwen3.5-27B es estructural (es su base), pero no se ofrecen métricas de este último en el material disponible.

## Limitaciones y advertencias

- El modelo está diseñado para tareas de decisión con etiquetas candidatas, no para generación libre de texto; su uso como modelo conversacional general no está respaldado por la documentación.
- El Decision Index completo requiere el checkpoint original y su código de inferencia; la cuantización GGUF cubre el decodificador y el proyector de visión, no el flujo completo de evaluación.
- Los idiomas soportados no están especificados; no se garantiza cobertura multilingüe más allá de lo que herede de Qwen3.5-27B.
- El rendimiento en MMMU-Pro visión (61,39) y R-Bench-M (63,16) es notablemente inferior al de otras tareas visuales, lo que sugiere limitaciones en razonamiento visual complejo.
- ChessBench (29,62) y SATA-Bench (54,55) muestran debilidades en dominios de razonamiento estructurado y espacial.
- La cuantización Q4_K_M introduce una divergencia KL de 0,036781 en WikiText-2 y un acuerdo top-1 del 94,407%, lo que puede afectar a tareas sensibles a la calibración de probabilidades.
- Riesgo de alucinación en preguntas abiertas no evaluado en la documentación; el modelo devuelve probabilidades, no texto generado, lo que reduce pero no elimina este riesgo en el modo de decisión.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones y modificaciones indicadas en el archivo NOTICE.
- No se han publicado datos sobre sesgos demográficos, sociales o culturales del modelo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base (inclusionAI): https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card del modelo base (pin): https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de inferencia del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
