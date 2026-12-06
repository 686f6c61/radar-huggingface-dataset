# TheDrainFlorist/Qwen3.6-35B-A3B-VQ-3.4bpw

## Resumen

Qwen3.6-35B-A3B-VQ-3.4bpw es una cuantización vectorial (vector quantization, VQ) del modelo multimodal Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario independiente TheDrainFlorist. El objetivo es ofrecer una build compacta de 13,8 GiB (torre de visión incluida) para Apple Silicon, pensada para equipos donde la build de paridad de 18,7 GiB no cabe. Funciona con `mlx-lm` estándar y con `mlx_vlm`, y el repositorio incluye un `model.py` propio con kernels de expertos MoE optimizados.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre. El repositorio declara 6.167.467.376 parámetros en los safetensors publicados, un dato que no cuadra con la designación "35B-A3B" del nombre y del modelo base; conviene verificarlo antes de usarlo en producción. La licencia es Apache 2.0 y el pipeline declarado es text-generation, aunque las etiquetas y la model card mencionan capacidades multimodales.

La relevancia de esta ficha está en su enfoque de compresión: el autor afirma que esta build iguala o supera en perplejidad a la cuantización de 4 bits de 19 GiB con un 73 % de su tamaño, a costa de una degradación medible frente a bf16. Es una pieza de nicho para inferencia local en Mac, no una alternativa generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal con torre de visión |
| Parametros totales | 35B según el nombre y el modelo base; 6.167.467.376 declarados en safetensors (dato inconsistente, verificar) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización vectorial (VQ) a 3,4 bits por peso; incluye cabecera MTP en 6 bits (grupo 32) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp-head-q6.safetensors` y `model.py` incluido |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, según la información disponible. Esta build no reentrena el modelo: aplica cuantización vectorial sobre los pesos del release bf16, con codebooks por geometría y kernels específicos para los expertos MoE (cargas de código uint32 para la geometría d2, dispatch especializado sin plantillas). El repositorio incluye además una cabecera de predicción multi-token (MTP) de 0,70 GiB, extraída de la capa `mtp.*` del release bf16 y cuantizada a 6 bits con grupo 32, destinada a decodificación especulativa.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es el propio esquema de cuantización vectorial y su instrumento de evaluación: el autor mide divergencia KL contra los logits cacheados (top-64) del profesor bf16 sobre 12.288 tokens en tres corpus (prosa, código público y literario), y advierte explícitamente de que la perplejidad no es monótona en calidad en esta familia, por lo que recomienda ordenar las builds por KL y no por perplejidad.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, según el pipeline declarado.
- Procesamiento multimodal: la model card indica que la torre de visión está incluida en los 13,8 GiB y que el bundle carga bajo `mlx_vlm`.
- Razonamiento y código: el autor reporta métricas específicas sobre un corpus de código público, lo que indica uso previsto en generación de código.
- Decodificación especulativa mediante cabecera MTP incluida (`mtp-head-q6.safetensors`), con soporte en el runtime Knurlogic.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: la build ocupa 13,8 GiB y alcanza 15,6 GB de memoria pico medida en un M3 Ultra, por lo que encaja en equipos donde la build de 18,7 GiB o la de 8 bits (38,8 GB pico) no caben.
- Generación de código en local para desarrolladores: el autor reporta que la ventaja frente a la cuantización de 4 bits se amplía en corpus de código (+1,9 % de perplejidad frente a +4,6 %), lo que la hace adecuada para autocompletado y revisión de código en estaciones de trabajo Apple Silicon.
- Prototipado de asistentes conversacionales en inglés: el pipeline text-generation y el soporte de `mlx-lm` permiten levantar un servidor de chat local sin infraestructura GPU dedicada.
- Experimentación multimodal ligera: al incluir la torre de visión y cargar bajo `mlx_vlm`, sirve para probar flujos de imagen-texto en local, con la cautela de que la cuantización agresiva puede degradar la calidad visual más que la textual.
- Evaluación de técnicas de cuantización: el repositorio publica un instrumento reproducible de KL contra profesor bf16 sobre tres corpus, útil para investigadores que comparen esquemas VQ frente a cuantización afín.
- Despliegue con decodificación especulativa: la cabecera MTP de 6 bits permite acelerar la generación en el runtime Knurlogic, adecuada para entornos de un solo usuario donde la latencia importa más que el throughput agregado.
- Servicio en clúster de Macs: el autor menciona despliegue multi-Mac con Knurlogic y una rama de exo con soporte MTP, aunque advierte de que con MTP activo el servicio es secuencial y no apto para cargas concurrentes.

## Benchmarks y rendimiento

Calidad medida por el autor (perplejidad relativa a bf16 y acuerdo top-1, corpus de prosa, 2048 tokens, instrumento antiguo):

| Build | Tamano | Perplejidad vs bf16 | Acuerdo top-1 |
|---|---|---|---|
| bf16 | 65,4 GiB | 1,000x | 100 % |
| mlx-community 8-bit | 35 GiB | 0,999x | 96,18 % |
| Build de paridad del mismo autor | 18,7 GiB | 0,991x | 90,75 % |
| Este modelo | 13,8 GiB | 1,029x | 87,33 % |
| mlx-community 4-bit | 19 GiB | 1,041x | 85,61 % |

Divergencia KL (millinats por token, menor es mejor) frente al profesor bf16, 12.288 tokens, tres corpus:

| Build | GiB | Prosa | Código | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.4bpw (este) | 13,8 | 73,3 | 520,2 | 207,5 | 267,0 | 89,4 % |
| VQ-3.8bpw | 15,7 | 44,5 | 423,6 | 101,4 | 189,8 | 91,4 % |
| VQ-4.6bpw | 18,7 | 33,7 | 409,2 | 58,3 | 167,1 | 92,7 % |
| VQ-5.4bpw | 22,2 | 21,6 | 345,1 | 33,5 | 133,4 | 94,0 % |

Velocidad medida en un Mac Studio M3 Ultra (3 pares, prompt de 2048 tokens, 128 tokens generados, sin drafting):

| Métrica | Este modelo | Qwen3.6-35B-A3B-8bit |
|---|---|---|
| Decodificación | 59,1 tok/s (1,00x) | 59,2 tok/s |
| Prefill | 2353 tok/s (0,84x) | 2845 tok/s |
| Memoria pico | 15,6 GB | 38,8 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 15,6 GB de pico medidos en M3 Ultra; el autor indica que la build pesa 13,8 GiB con la torre de visión incluida.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada; el autor valida en Mac Studio M3 Ultra. No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: no hay información sobre CUDA; el formato es MLX y está orientado a Apple Silicon, por lo que no es directamente usable en RTX 4090 ni similares sin conversión.
- Opciones de despliegue: `mlx-lm` estándar, `mlx_vlm` para multimodal, runtime Knurlogic (recomendado por el autor desde la revisión de octubre de 2026) y una rama de exo con soporte MTP (camino sustituido por Knurlogic).
- Latencia y throughput: 59,1 tok/s de decodificación y 2353 tok/s de prefill en M3 Ultra; el autor advierte de que las cifras absolutas varían entre chips Apple y debe compararse la ratio.
- Decodificación especulativa: la cabecera MTP de 0,70 GiB se activa automáticamente en Knurlogic; con MTP en exo el servicio pasa a ser secuencial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (VQ-3.4bpw) | 35B totales / 3B activos (6,17B declarados en safetensors) | no disponible | 1,029x perplejidad vs bf16; KL medio 267,0 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.6-35B-A3B-8bit (mlx-community) | 35B totales / 3B activos | no disponible | 0,999x perplejidad vs bf16 | Apache 2.0 | MLX, 35 GiB |
| Qwen3.6-35B-A3B 4-bit (mlx-community) | 35B totales / 3B activos | no disponible | 1,041x perplejidad vs bf16 | Apache 2.0 | MLX, 19 GiB |
| Build de paridad VQ-4.6bpw (mismo autor) | 35B totales / 3B activos | no disponible | 0,991x perplejidad vs bf16; KL medio 167,1 | Apache 2.0 | MLX, 18,7 GiB |

## Limitaciones y advertencias

- Degradación de calidad real: el autor reconoce una pérdida de aproximadamente 3,8 % de perplejidad frente a la build de paridad de 18,7 GiB; si hay RAM suficiente, recomienda esa otra build.
- Inconsistencia en el recuento de parámetros: los safetensors declaran 6.167.467.376 parámetros frente a los 35B del nombre y del modelo base; hay que verificar el contenido real del repositorio antes de integrarlo.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización agresiva a 3,4 bits puede incrementar la degradación en tareas de razonamiento y código, como muestran los valores de KL en el corpus de código (520,2 millinats).
- Dependencia de runtime propio: el repositorio incluye un `model.py` específico; usar `mlx-lm` sin ese bundle puede dar resultados distintos. El autor mantiene fijable la revisión anterior por commit.
- Ecosistema limitado: formato MLX y dependencia de Apple Silicon; no hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama.
- Decodificación especulativa: con MTP activo en exo el servicio es secuencial, no apto para cargas concurrentes o multiagente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben respetarse igualmente; conviene revisar la licencia del release original de Qwen.
- Trazabilidad: publicación de un autor individual con 99 descargas y 1 like; no hay validación independiente de las métricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.6-35B-A3B-VQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime Knurlogic: https://github.com/noahzelezny/Knurlogic
- Rama exo con soporte MTP: https://github.com/noahzelezny/exo
