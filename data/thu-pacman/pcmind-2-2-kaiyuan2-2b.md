# thu-pacman/PCMind-2.2-Kaiyuan2-2B

## Resumen

PCMind-2.2-Kaiyuan2-2B es un modelo de lenguaje base de 2.032 millones de parámetros desarrollado por el grupo thu-pacman (Universidad de Tsinghua), dentro de la familia PCMind / Kaiyuan. Se trata de una actualización intermedia del pipeline de preentrenamiento Puro-2B que modifica la mezcla de datos y la configuración del optimizador, manteniendo la arquitectura original. El modelo se ha entrenado desde cero sobre aproximadamente 1,4 billones de tokens en BF16 usando el clúster CloudBrain III con 256 dispositivos Ascend 910C.

La relevancia de este modelo radica en dos factores. Por un lado, demuestra que es posible entrenar un modelo competitivo de 2B parámetros íntegramente sobre hardware Ascend (no NVIDIA), lo que resulta relevante para el ecosistema de cómputo alternativo. Por otro, su receta de entrenamiento combina el optimizador MuonH con AdamW y una programación de learning rate lineal continua a través de dos fases, con una puntuación media de 61,65 en un protocolo propio de 15 tareas, ligeramente por encima de Qwen2.5-1.5B (60,47) aunque por debajo de Qwen3-1.7B-Base (65,33) y Qwen3.5-2B-Base (63,12).

Es un modelo exclusivamente base: no ha pasado por ajuste de instrucciones ni post-entrenamiento, por lo que su uso previsto es la continuación de texto, el few-shot prompting y el fine-tuning posterior. Su ventana de contexto es de 4.096 tokens y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 2.032.264.192 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16/safetensors) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Capas / hidden / FFN | 28 / 2.048 / 6.144 |
| Cabezas de atencion / KV heads | 16 / 8 (GQA) |
| Embeddings de entrada/salida | No compartidos (untied) |
| Precision de entrenamiento | BF16 |
| Hardware de entrenamiento | CloudBrain III: 32 nodos / 256 Ascend 910C |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa compatible con la clase `Qwen3ForCausalLM`, con 28 capas, dimensión oculta de 2.048, FFN de 6.144 y atención con 16 cabezas de consulta frente a 8 cabezas KV (grouped-query attention). Los embeddings de entrada y salida no están compartidos, lo que incrementa ligeramente el recuento de parámetros respecto a variantes con pesos atados. No emplea mezcla de expertos ni mecanismos de atención lineal; es un transformer convencional optimizado para eficiencia en el rango de los 2B parámetros.

El entrenamiento se realizó en dos fases sobre un total de 1,4 billones de tokens. La fase 1 consumió 439.382.704.128 tokens de Ultra-FineWeb-L3 (preguntas y respuestas y datos multiestilo en inglés) durante 69.838 pasos. La fase 2 añadió 960.900.366.336 tokens con la siguiente composición: ClimbMix (36,47 %), YuLan-Mini-Text-Datasets (17,24 %), Dolma3-Dolmino (12,18 %), el remanente de la fase 1 (0,18 %) y la cola de la fase 2 del pipeline Puro (33,93 %). Se usó el optimizador combinado MuonH + AdamW, reduciendo la relación de learning rate entre ambos de 10:1 a 2:1, con picos de 0,005 (AdamW) y 0,01 (MuonH), 1.000 pasos de warmup y un decaimiento lineal continuo entre ambas fases hasta 1e-5 y 2e-5 respectivamente. El batch global fue de 1.536 con micro-batch de 2 y acumulación de gradiente de 6, con paralelismo de datos de 128 y paralelismo de pipeline de 2. No se aplicó RLHF, DPO ni ningún otro post-entrenamiento.

## Capacidades

- Generación de texto y continuación de texto en inglés y chino, orientada a modelos base sin ajuste conversacional.
- Razonamiento de sentido común y comprensión lectora a nivel de modelo pequeño (ARC, PIQA, SIQA, WinoGrande, HellaSwag).
- Razonamiento matemático básico-intermedio (GSM8K, MATH) y generación de código (HumanEval, MBPP) en modo few-shot.
- Aprendizaje en contexto mediante few-shot prompting, dado que no dispone de instrucciones ajustadas.
- Base para fine-tuning supervisado y posteriores etapas de alineación.
- No soporta tool calling ni function calling de forma nativa (no ha recibido post-entrenamiento para ello).
- No soporta agentes ni razonamiento multi-paso orquestado de serie.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- Capacidades multilingües limitadas a inglés y chino según la model card.

## Casos de uso

- Fine-tuning supervisado para dominios verticales: al ser un modelo base de 2B con licencia Apache 2.0, puede ajustarse con SFT sobre datos propios (legal, médico, atención al cliente) sin coste de licencia y desplegarse en hardware modesto.
- Generación de código asistida en entornos con restricciones de cómputo: con 31,71 en HumanEval y 57,59 en MBPP en modo few-shot, es adecuado para autocompletado de funciones y snippets en IDE, no para tareas complejas de ingeniería de software.
- Investigación en recetas de entrenamiento: sirve como referencia reproducible para estudiar el efecto de MuonH frente a AdamW, la programación de learning rate entre fases y mezclas de datos, dado que el informe Puro documenta la receta completa.
- Prototipado de asistentes conversacionales en chino e inglés: tras un ajuste de instrucciones ligero, puede emplearse en chatbots de dominio acotado con contexto de hasta 4.096 tokens.
- Evaluación comparativa de hardware alternativo: útil para equipos que quieran medir el rendimiento de inferencia en Ascend u otras plataformas no NVIDIA, ya que el modelo fue entrenado íntegramente en Ascend 910C.
- Generación de datos sintéticos y aumento de corpus: puede usarse para producir continuaciones y variaciones de texto en inglés y chino dentro de pipelines de aumento de datos, con revisión humana posterior.
- Clasificación y extracción de información vía prompting few-shot: tareas de etiquetado, análisis de sentimiento o extracción de entidades en textos en inglés o chino, aprovechando su rendimiento en BoolQ (80,43) y CSQA (70,43).

## Benchmarks y rendimiento

Resultados publicados por el autor bajo un protocolo propio de 15 tareas, en BF16, con prompts de modelo base y decodificación greedy. La media Avg15 es la media aritmética no ponderada.

| Benchmark | PCMind-2.2-Kaiyuan2-2B | Qwen2.5-1.5B | Qwen3-1.7B-Base | Qwen3.5-2B-Base |
|---|---:|---:|---:|---:|
| MMLU | 60,92 | 61,55 | 65,40 | 63,71 |
| ARC-C | 81,36 | 78,31 | 81,02 | 83,73 |
| ARC-E | 91,18 | 90,83 | 92,24 | 93,12 |
| CSQA | 70,43 | 73,79 | 74,20 | 73,05 |
| PIQA | 78,51 | 76,22 | 76,33 | 76,77 |
| SIQA | 65,92 | 64,89 | 68,42 | 68,94 |
| WinoGrande | 62,67 | 60,14 | 59,27 | 58,48 |
| BoolQ | 80,43 | 76,21 | 79,42 | 85,50 |
| HSwag | 66,68 | 61,98 | 59,96 | 63,50 |
| GSM8K | 66,41 | 67,48 | 75,66 | 70,66 |
| MATH | 31,26 | 32,36 | 42,52 | 35,44 |
| MBPP | 57,59 | 57,98 | 64,59 | 42,80 |
| HumanEval | 31,71 | 32,93 | 51,83 | 33,54 |
| MMLU-Pro | 30,25 | 30,10 | 38,24 | 37,37 |
| BBH | 49,51 | 42,35 | 50,86 | 60,24 |
| **Avg15** | **61,65** | **60,47** | **65,33** | **63,12** |

El modelo supera a Qwen2.5-1.5B en la media agregada y en tareas como ARC-C, PIQA, WinoGrande, BoolQ, HellaSwag y BBH, pero queda por debajo en MMLU, GSM8K, MATH, HumanEval y MMLU-Pro. Frente a Qwen3-1.7B-Base y Qwen3.5-2B-Base, la brecha es más amplia en razonamiento matemático y generación de código.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB con contexto completo de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 2,1 GB de pesos; en 4 bits, aproximadamente 1,1 GB, aunque el autor no publica pesos cuantizados oficiales.
- GPU recomendadas para producción: A100, H100, L40S o Ascend 910C (plataforma de entrenamiento original). Para desarrollo, cualquier GPU consumer con 8 GB o más.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y superiores, incluso en BF16 con contexto completo.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (etiqueta `text-generation-inference` y `endpoints_compatible`), además de llama.cpp u Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. Por tamaño, se espera un throughput alto en GPU modernas, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg15 (protocolo del autor) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PCMind-2.2-Kaiyuan2-2B | 2,03B | 4.096 | 61,65 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 | 60,47 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,7B | 32.768 | 65,33 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Base | ~2B | no disponible | 63,12 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos por el autor en su evaluación. El contexto de 4.096 tokens es notablemente inferior al de la familia Qwen, lo que reduce su atractivo para tareas de contexto largo. La ventaja principal del modelo es su licencia permisiva y su receta de entrenamiento reproducible sobre hardware Ascend.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a preguntas ni sigue instrucciones de forma fiable sin fine-tuning previo.
- Ventana de contexto de solo 4.096 tokens, muy inferior a la de modelos contemporáneos de tamaño similar (32K o más en la familia Qwen).
- Riesgo elevado de alucinación en generación libre, especialmente fuera de los dominios cubiertos por los datos de entrenamiento (web, QA y multiestilo en inglés y chino).
- Sesgos potenciales heredados de los corpus de preentrenamiento (Ultra-FineWeb-L3, ClimbMix, YuLan, Dolma3-Dolmino), no documentados ni mitigados por el autor.
- Cobertura lingüística limitada a inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será bajo.
- Sin soporte nativo de tool calling, agentes ni modo de razonamiento extendido.
- Rendimiento débil en matemáticas avanzadas (MATH 31,26) y generación de código (HumanEval 31,71) en comparación con alternativas del mismo rango.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- El modelo se ha entrenado en Ascend 910C; no se documentan problemas de portabilidad a GPU NVIDIA, pero la validación de inferencia en otras plataformas no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thu-pacman/PCMind-2.2-Kaiyuan2-2B
- Informe Puro (arXiv): https://arxiv.org/abs/2608.27370
- Framework de entrenamiento Puro-Megatron: https://github.com/thu-pacman/Puro-Megatron
- Framework de procesamiento de datos Kaiyuan-Spark: https://github.com/thu-pacman/Kaiyuan-Spark
- Coleccion PCMind / Kaiyuan: https://huggingface.co/collections/thu-pacman/pcmind-21-kaiyuan-2b
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset ClimbMix (espejo): https://huggingface.co/datasets/OptimalScale/ClimbMix
- Dataset ClimbMix (NVIDIA upstream): https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset YuLan-Mini-Text-Datasets: https://huggingface.co/datasets/yulan-team/YuLan-Mini-Text-Datasets
- Dataset Dolma3-Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125
- Datos de entrenamiento Puro: https://huggingface.co/datasets/thu-pacman/Puro-2B
