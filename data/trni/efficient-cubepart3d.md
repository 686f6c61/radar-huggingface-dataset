# TrNi/efficient-cubepart3d

## Resumen

Efficient-CubePart3D es una versión cuantizada a INT4 del modelo CubePart de Roblox (arXiv 2605.28763, SIGGRAPH 2026), un generador de mallas 3D con descomposición en partes controlable y vocabulario abierto. El modelo original toma una malla 3D completa junto con un esquema de partes definido por el usuario y genera cada parte como una malla independiente, lo que permite editar, animar o reutilizar componentes de un objeto de forma aislada. Esta variante, publicada por el usuario TrNi, aplica cuantización HQQ W4A16 sobre el diffusion transformer del pipeline para reducir drásticamente su huella en disco.

La relevancia de esta ficha radica en que demuestra que es posible comprimir un modelo generativo 3D de difusión sin degradar de forma apreciable la calidad geométrica de las partes generadas: la distancia chamfer mediana frente a la versión BF16 es de 0.0114 sobre 828 partes evaluadas. El checkpoint INT4 ocupa 1.48 GB frente a los 8.58 GB del transformer original, una reducción del 82.8 %. El pico de VRAM baja de 33.71 GiB a 27.09 GiB, una mejora más modesta porque el codificador de texto Qwen3-VL y el VAE de forma permanecen en BF16.

El modelo se distribuye como un parche de cuantización que se aplica sobre un pipeline CubePart ya instanciado en BF16; no existe una ruta de carga directa solo INT4. Es, por tanto, una pieza complementaria de `TrNi/efficient-cube3d` y está pensada para entornos con GPU de 40 GB o superiores, no para tarjetas de consumo de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con descomposición en partes (CubePart), codificador de texto Qwen3-VL y VAE de forma |
| Parametros totales | 2145.6 M en `diffusion_model` (aproximado, según recuento de capas Linear) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 HQQ W4A16, group_size=128 (pesos 4 bits, activaciones 16 bits); el modelo base admite BF16 |
| Idiomas soportados | no disponible |
| Licencia | openrail |
| Formato de pesos | safetensors (checkpoint de cuantización aplicado sobre pipeline BF16) |

## Arquitectura y entrenamiento

CubePart es un modelo de difusión para generación de mallas 3D con descomposición en partes. El pipeline combina un codificador de texto Qwen3-VL, un VAE de forma que codifica la geometría de entrada y un diffusion transformer que genera las partes. La innovación principal del modelo base es la generación de partes independientes a partir de un esquema de descomposición definido por el usuario, con vocabulario abierto, lo que permite controlar qué componentes se extraen de una malla dada.

Esta variante no reentrena el modelo: aplica cuantización de solo pesos mediante HQQ a través de `torchao.quantization.int4_weight_only(group_size=128, use_hqq=True)`. Se cuantizan las capas `nn.Linear` dentro de `transformer_blocks` y `multi_transformer_blocks` del `diffusion_model`, aproximadamente 2134 M de los 2145.6 M de parámetros Linear (99.5 %). Quedan sin cuantizar `img_in`, `txt_in`, `proj_out`, `pos_embed`, `time_text_embed`, todas las capas cuyo nombre contiene `norm`, el VAE de forma y el codificador de texto. El autor eligió HQQ en lugar del redondeo a vecino más cercano porque la ruta de empaquetado tinygemm de torchao producía un error de tipos entre float32 y bfloat16 en las versiones probadas (0.10 a 0.13). No se dispone de información sobre los datos de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de mallas 3D a partir de texto y de una malla de entrada, con descomposición en partes controlable mediante esquemas definidos por el usuario.
- Generación de partes individuales como mallas independientes, lo que facilita su edición, animación y reutilización.
- Vocabulario abierto para la definición de partes, según la descripción del modelo base.
- Codificación de texto mediante Qwen3-VL, lo que implica capacidad de comprensión de instrucciones textuales para guiar la generación.
- Extracción de malla dentro del pipeline de difusión.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión general, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Prototipado de assets 3D para videojuegos: el modelo genera partes separadas de un objeto (por ejemplo, ruedas, puertas y carrocería de un vehículo) que el artista puede importar por separado en Blender o en un motor como Unity, reduciendo el trabajo manual de segmentación.
- Edición y reutilización de componentes: al obtener cada parte como malla independiente, un pipeline de producción puede sustituir una pieza concreta (un asa, una pata, un panel) sin regenerar el objeto completo, lo que ahorra cómputo frente a regenerar la malla entera.
- Generación de variantes controladas: con un esquema de partes fijo, se pueden generar múltiples objetos que compartan estructura (por ejemplo, sillas con el mismo número de patas y respaldo) y variar solo la geometría de cada componente.
- Animación y rigging asistidos: las partes separadas simplifican la asignación de huesos y la creación de jerarquías en motores de animación, ya que cada componente llega como malla aislada.
- Investigación en generación 3D eficiente: la ficha de cuantización y las métricas de chamfer distance publicadas permiten reproducir experimentos de compresión sobre modelos de difusión 3D y comparar HQQ con otras técnicas.
- Despliegue en entornos con GPU de 40 GB: con un pico medido de 27.09 GiB, el modelo cabe en una L40S o A100 de 40 GB, lo que permite ofrecer un servicio interno de generación de partes 3D sin recurrir a GPUs de 80 GB.
- Evaluación comparativa de pipelines de cuantización: sirve como referencia para medir el impacto de W4A16 en calidad geométrica (chamfer distance) y latencia en modelos de difusión 3D.

## Benchmarks y rendimiento

Calidad geométrica medida como chamfer distance (CD) entre las partes generadas por BF16 e INT4, sobre 250 prompts de 12 categorías y 828 partes en total. La métrica es la media de la distancia de vecino más cercano en ambos sentidos, con 5000 muestras de superficie sembradas por parte.

| Metrica | min | mediana | media | max |
|---|---|---|---|---|
| CD(A,B): misma malla BF16, BF16 vs INT4 | 0.0011 | 0.0114 | 0.0193 | 0.8206 |
| CD(C,D): misma malla INT4, BF16 vs INT4 | 0.0014 | 0.0118 | 0.0239 | 1.6261 |

Eficiencia medida en una NVIDIA L40S (44 GiB utilizables), PyTorch 2.8.0+cu128, torchao 0.11.0, modo eager, 50 pasos de difusión, guidance scale 7.5, sobre 10 mallas de 10 categorías:

| Metrica | BF16 | INT4 |
|---|---|---|
| Tamano del diffusion transformer en disco | 8.582 GB | 1.479 GB (82.8 % menos) |
| Pico de VRAM durante la generación | 33.71 GiB | 27.09 GiB (19.6 % menos) |
| Latencia media por generación | 34.7 a 34.8 s | 66.5 a 66.9 s |
| Tiempo de carga del pipeline | 149.4 a 161.8 s | 153.5 a 166.1 s |
| Tiempo de cuantización | n/a | 4.1 a 4.3 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo generativo 3D y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 27.09 GiB de pico medido con la configuración completa (codificador Qwen3-VL, VAE de forma y extracción de malla incluidos). Una tarjeta de 24 GB no se espera que sea suficiente según el autor.
- GPU recomendadas: NVIDIA L40S (44 GiB), A100 de 40 GB o superiores. El autor no ha probado en GPUs menores que la L40S.
- Cabe en GPU de consumo: no, según las mediciones publicadas; el pico de 27.09 GiB excede los 24 GB de una RTX 4090.
- Opciones de despliegue: pipeline de CubePart en PyTorch con torchao 0.11.0 o superior; el checkpoint INT4 se aplica sobre un pipeline BF16 ya instanciado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 66.5 a 66.9 s por generación en modo eager con 50 pasos de difusión. La cuantización INT4 es aproximadamente 1.9 veces más lenta que BF16 porque CubePart requiere `torch.compile` desactivado y la desquantización se ejecuta en modo eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrNi/efficient-cubepart3d (INT4) | 2145.6 M en diffusion transformer | no disponible | CD mediana 0.0114 frente a BF16 | openrail | Hugging Face |
| Roblox/cubepart (BF16) | 2145.6 M en diffusion transformer | no disponible | referencia BF16 | openrail | Hugging Face |
| TrNi/efficient-cube3d | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de generación 3D con descomposición en partes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 introduce un error geométrico no nulo: aunque la mediana de chamfer distance es baja (0.0114), el máximo alcanza 0.8206 en CD(A,B) y 1.6261 en CD(C,D), lo que indica que algunas partes pueden desviarse de forma apreciable.
- El pico de VRAM sigue siendo de 27.09 GiB, por lo que no cabe en GPUs de consumo de 24 GB; el ahorro de memoria es limitado porque el codificador de texto y el VAE permanecen en BF16.
- La latencia se degrada aproximadamente 1.9 veces respecto a BF16 en modo eager, ya que CubePart no admite `torch.compile` y la desquantización no se puede fusionar.
- No existe una ruta de carga directa solo INT4: es necesario cargar el pipeline BF16 completo y aplicar el checkpoint de cuantización encima, lo que mantiene el tiempo de carga en torno a 166 s.
- El autor no ha probado el modelo en GPUs inferiores a la L40S, por lo que el comportamiento en otros entornos no está verificado.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas del codificador de texto en la información disponible.
- La licencia openrail debe revisarse para uso comercial; no se detallan en la documentación proporcionada las restricciones concretas de uso.
- El modelo está orientado a la generación de geometría 3D; no se documentan capacidades de lenguaje, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrNi/efficient-cubepart3d
- Modelo base CubePart: https://huggingface.co/Roblox/cubepart
- Paper CubePart (arXiv 2605.28763): https://arxiv.org/abs/2605.28763
- Modelo complementario efficient-cube3d: https://huggingface.co/TrNi/efficient-cube3d
- Repositorio torchao: https://github.com/pytorch/ao
