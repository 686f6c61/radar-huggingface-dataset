# nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink es un ajuste fino multimodal de código abierto de tipo dense y razonamiento, publicado por el usuario nerkyor sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Combina un backbone de texto denso de 27.854.794.240 parámetros (etiquetado comercialmente como 30B) con una torre de visión congelada de 50 capas, y se distribuye como un paquete unificado que reúne cuantizaciones BF16, FP8, INT8, NVFP4, GGUF, MLX y motores propios (NInfer, Strata, Basalt, Radiance) junto con borradores de decodificación especulativa DFlash-2.

El modelo está orientado a ingeniería de software y razonamiento algorítmico, con un diseño de dos etapas de RL en línea (RLOO) que, según el autor, eleva LiveCodeBench hasta 96/100 y la media macro de tres suites a 92,74%. Su segundo eje diferencial es "EfficientThink": una compresión del razonamiento que, también según la model card, reduce el gasto total de tokens de pensamiento en un 37,5% sin truncamientos en un límite de generación de 94K.

Es relevante ahora porque agrupa en un único repositorio todas las variantes cuantizadas y los borradores especulativos, con rutas de despliegue declaradas para GPUs de 16 GB y 24 GB y para Apple Silicon, lo que reduce la fricción de evaluar un modelo de ~28B parámetros en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con 39 capas de atención de ventana deslizante (SWA, ventana 2048, RoPE) y 13 capas de atención global completa (NoPE, theta=0); GQA 16:1 (32 Q / 2 KV × 128); Output Sigmoid Gate; QK-Norm sin parámetros; Logit Softcapping 20.0; torre de visión congelada de 50 capas |
| Parámetros totales | 27.854.794.240 (metadatos del Hub; denominación comercial 30B) |
| Parámetros activos | No disponible (modelo denso, sin MoE) |
| Longitud de contexto | Hasta 500K tokens en configuraciones optimizadas; 102.400 tokens en la evaluación de paridad del autor; 256K–500K en guías de despliegue |
| Tipos de cuantización | BF16, FP8 (block128), INT8 W8A8, NVFP4-W4A16, NVFP4-W4A4, GGUF (incluye Q3/Q4 con imatrix), MLX; formatos compressed-tensors y calibración Cholesky-Hessian |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, MLX; borradores DFlash-2 en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El backbone es un transformer denso con una combinación híbrida de atención: 39 capas de atención de ventana deslizante de 2048 tokens con RoPE y 13 capas de atención global completa sin codificación posicional (NoPE, theta=0), lo que concentra el coste cuadrático en pocas capas y permite ventanas efectivas de cientos de miles de tokens. Usa agrupación 16:1 de query/key-value (32 cabezas de query y 2 de key-value de 128 dimensiones), un gate sigmoide en la salida, QK-Norm sin parámetros aprendidos y softcapping de logits de 20,0. El componente multimodal es una torre de visión congelada de 50 capas, distribuida en GGUF como `mmproj` en BF16 (3,60 GiB).

El post-entrenamiento se describe en dos etapas de RL en línea con RLOO: una etapa 1 orientada a la longitud de las trayectorias (`--traj-mean-loss` con triple gate) y una etapa 2 en policy con la política de referencia reanclada al checkpoint `s1_r08`. El autor reporta una mejora de LiveCodeBench de 93/100 a 96/100 y una reducción del 37,5% en tokens de pensamiento (de 3.181.216 a 1.988.512) sin truncamientos en el límite de 94K. También declara una calibración propia con imatrix de 256 bloques y el uso de decodificación especulativa con borradores DFlash-2.

## Capacidades

- Generación de texto y razonamiento con cadenas de pensamiento comprimidas (etiquetas think), con esfuerzo de razonamiento configurable (`reasoning_effort=xhigh` en la evaluación).
- Generación y finalización de código, con énfasis en algoritmos competitivos e ingeniería de software.
- Razonamiento matemático de competición (el autor reporta AIME 2026 Avg@4 de 119/120).
- Entrada multimodal imagen-texto mediante la torre de visión de 50 capas y el proyector `mmproj`.
- Contexto largo de hasta 500K tokens en configuraciones optimizadas.
- Despliegue conversacional compatible con endpoints del Hub.
- Decodificación especulativa nativa con DFlash-2, empaquetada en cada subcarpeta de precisión.
- Ejecución en llama.cpp con imatrix, MLX para Apple Silicon y backends ROCm.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Asistencia a programación en IDE: el modelo puede resolver problemas algorítmicos y refactorizaciones con contexto de repositorio amplio gracias a su ventana declarada de hasta 500K tokens, y las cuantizaciones reactivas permiten ejecutarlo en GPUs de 16–24 GB.
- Automatización de revisión de código en CI/CD: su base de código de 96/100 en LiveCodeBench lo hace apto para sugerencias y parches, con decodificación especulativa DFlash-2 para reducir latencia en pipelines.
- Razonamiento matemático y científico verificado: sus cifras declaradas de GPQA Diamond y AIME lo sitúan para asistentes de análisis cuantitativo con verificación posterior.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y la torre de visión permiten extracción y razonamiento sobre capturas, diagramas o esquemas técnicos.
- Despliegue local en Apple Silicon: las subcarpetas MLX permiten ejecutar el modelo en Macs con memoria unificada mediante el motor Apple MLX.
- Investigación en cuantización y técnicas de RL: el repositorio sigue una metodología reproducible documentada (RLOO de dos etapas, imatrix homologada, matriz de cuantización de 9 niveles) que sirve como punto de partida para experimentos comparativos.
- Servicio de atención técnica bilingüe (inglés/chino): el soporte declarado de ambos idiomas permite conversaciones multi-turno con contexto largo en entornos industriales.

## Benchmarks y rendimiento

Datos declarados por el autor bajo evaluación de paridad en BF16 puro (`seed=20260519`, `reasoning_effort=xhigh`, contexto 102.400, límite de generación 94.208, sandbox SafeProc):

| Benchmark | Resultado | Nota |
|---|---|---|
| LiveCodeBench | 96/100 (96,00%) | Partida de 93/100, +3,00 pp respecto al paso previo |
| GPQA Diamond | 181/198 (91,41%) | — |
| MMLU | 454/500 (90,80%) | Agregado en la suite de 798 ítems: 731/798 (91,60%) |
| Media macro de 3 suites | 92,74% | (91,41% + 90,80% + 96,00%) / 3 |
| AIME 2026 Avg@4 | 119/120 (99,17%) | 850/918 (92,59%) en 4 suites |
| GGUF Q4_LynnStyle (24 GB, 5,136 bpw) | 733/798 (91,84% macro) | GPQA 184/198, MMLU 458/500, LCB 91/100; 133,8 tok/s |
| GGUF Q3_LynnStyle (16 GB, 3,964 bpw) | 736/798 (92,64% macro) | Reducción de tokens de pensamiento de -32,6% |

No hay resultados de benchmarks independientes publicados: todos los datos provienen de la model card del autor.

## Requisitos de hardware

- VRAM estimada: el autor indica un objetivo mínimo de 16 GB de VRAM para la variante GGUF Q3_LynnStyle (43,4 GiB de pesos dentro de 1,5–4 GB de peso efectivo con cuantización de 3,964 bpw) y de 24 GB para Q4_LynnStyle (16,65 GiB, 5,136 bpw); las variantes BF16, FP8, INT8 y NVFP4 requieren GPUs de centro de datos o de 48 GB o más.
- GPU recomendadas: el repo etiqueta explícitamente `sm120` (NVIDIA RTX 50), ROCm y Apple Silicon; también hay rutas para 12–32 GB+ en las guías de despliegue.
- Cabe en GPUs de consumo: sí, en concreto RTX 4090/5090 (24 GB) con Q4_LynnStyle y en GPUs de 16 GB con Q3_LynnStyle; en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp (con imatrix), SGLang (con DFlash-2 para decodificación especulativa), transformers, motores propios NInfer, Strata, Basalt y Radiance; MLX.
- Rendimiento: el autor declara 133,8 tok/s para Q4_LynnStyle en 24 GB; el tamaño del repo es de 545,8 GB, así que conviene descargar solo el subdirectorio necesario.
- El contexto de 256K–500K se asocia a configuraciones específicas de motores SM120 en GPUs de 16 GB; fuera de ellas, la ventana práctica es menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 27,85B (denso) | Hasta 500K (optimizado) | Apache 2.0 | LCB 96/100, GPQA 91,41%, MMLU 90,80%, macro 92,74% | Hugging Face y ModelScope |
| Muse-Glimmer-1.5-30B (base) | 30B (etiqueta) | No disponible | Apache 2.0 | GPQA 91,92%, MMLU 91,40%, LCB 93/100 | Hugging Face |
| Qwen3.8-27B-Coder390-EfficientThink (mismo autor) | 27B (etiqueta) | No disponible | No disponible en la información | Macro por debajo de Coder393 | Hugging Face |
| Qwen4-35B-A3B-Agentic387 (mismo autor) | 35B (MoE, 3B activos por etiqueta) | No disponible | No disponible en la información | No disponible | Hugging Face |

Las variantes del mismo autor usan nomenclatura comparable (`Coder390`, `Agentic387`), pero no se ha publicado una comparativa directa de métricas en la información disponible. No se han identificado alternativas de terceros comparables con datos verificados en el material proporcionado.

## Limitaciones y advertencias

- Todos los benchmarks y cifras de tokens provienen del autor; no hay evaluación independiente ni replicaciones publicadas.
- El modelo base solo declara inglés y chino; el rendimiento en castellano no está respaldado por evaluaciones.
- El número de parámetros de la etiqueta comercial (30B) difiere del metadato real (27,85B); conviene usar este último para cálculos de memoria.
- La cuantización de 16 GB (Q3) se evalúa con 798 ítems, pero el contexto de 256K–500K declarado depende de motores y GPUs específicos (SM120), por lo que no debe asumirse en cualquier backend.
- El repositorio pesa 545,8 GB; la descarga completa es cara y el despliegue requiere seleccionar subcarpetas.
- Riesgo de alucinación en tareas de código fuera de las suites evaluadas; las métricas de LCB no garantizan corrección en repositorios privados.
- Licencia Apache 2.0 sin restricciones comerciales declaradas, pero no se ofrece aviso de patentes ni garantía; el etiquetado `region:us` puede condicionar la exposición de endpoints.
- Las cifras de "EfficientThink" (reducción del 37,5% de tokens) se refieren a la evaluación de 798 ítems y no necesariamente a cargas arbitrarias.
- Las rutas de despliegue en motores propios (NInfer, Strata, Basalt, Radiance) no están documentadas en la información disponible más allá de los mapas de la model card.

## Enlaces

- [Hugging Face: nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink](https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink)
- [ModelScope: Merkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink](https://modelscope.cn/models/Merkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Qwen3.8-27B-Coder390-EfficientThink (misma familia de nomenclatura)](https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2)
- [Qwen4-35B-A3B-Agentic387 (misma familia de nomenclatura)](https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387)
