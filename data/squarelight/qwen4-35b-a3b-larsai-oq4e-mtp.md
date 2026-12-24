# squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-LarsAI-oQ4e-mtp es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario squarelight bajo la familia LarsAI. Se trata de una variante afinada y des sesgada del modelo base de Qwen, orientada a razonamiento con menos sesgo y con controles de seguridad, según indica el propio autor en la model card. El repositorio está pensado específicamente para Apple Silicon mediante la librería oMLX.

La relevancia de esta ficha radica en que empaqueta un MoE de aproximadamente 35.000 millones de parámetros totales en un peso de 35,2 GB (32,8 GiB), con una carga en memoria residente estimada de unos 33,2 GB, lo que permite ejecutarlo en Macs con 48-64 GB de memoria unificada. El autor declara una tasa mediana de 115,4 tokens por segundo con decodificación especulativa MTP activada en un Apple M5 Pro de 64 GB.

La model card menciona además mejoras de neutralidad verificadas de forma independiente y soporte de llamadas a herramientas estructuradas, aunque estos datos proceden exclusivamente del autor y no están contrastados con evaluaciones externas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), variante Qwen4, cuantizada en formato MLX |
| Parametros totales | 35B (denominación del modelo base; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (denominación A3B; dato no verificado de forma independiente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits mixta (oQ4e, 4,79 bpw) con refinado Hessiano oQe; MTP en 8 bits |
| Idiomas soportados | Inglés, coreano y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); el repositorio GGUF equivalente se distribuye por separado |
| Tamaño del repositorio | 35,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo deriva del Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la denominación del propio modelo base. La versión LarsAI incorpora un ajuste orientado a reducir sesgos y mejorar la seguridad, según la documentación del autor, aunque no se detallan en la información disponible los datos de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La cuantización es el elemento técnico más destacado. El autor indica que emplea precisión mixta oQ4e con 4,79 bits por peso, construida con una matriz de importancia imatrix de 1.024 muestras que cubre el 99,96 % de los expertos MoE, una asignación de sensibilidad por capas de 40 niveles con 625 mejoras de precisión y refinado Hessiano oQe sobre los 722 tensores del modelo. Según la model card, esto reduce el error de cuantización un 9,1 % sin capas descartadas. También se conserva la decodificación especulativa multi-token (MTP) en 8 bits, con una aceptación de borrador declarada de hasta el 78,7 % (2,65 tokens por ciclo) en código Python.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y análisis técnico en inglés; modo pensamiento desactivable (thinking=False en las pruebas del autor).
- Generación y edición de código, incluida la edición mediante diffs.
- Generación de llamadas a herramientas estructuradas: el autor declara una tasa de éxito del 100,0 % en formato estructurado.
- Extracción de información en JSON.
- Traducción inglés-coreano y resumen en coreano.
- Corrección de textos en coreano.
- Flujos de agente y razonamiento en varios pasos, según la orientación declarada del modelo.
- Decodificación especulativa MTP integrada en oMLX para acelerar la inferencia local.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y editar código en Python y otras tareas de diff con cerca de 118-123 tokens por segundo en un M5 Pro, lo que permite integrarlo en editores y terminales sin salida a la nube.
- Atención al cliente multilingüe: al soportar inglés, coreano y chino, puede gestionar conversaciones multi-turno en estos idiomas con un despliegue local, evitando el envío de datos a terceros.
- Extracción estructurada de datos: la generación de JSON con unas 137 tokens por segundo lo hace utilizable en pipelines de extracción de entidades o normalización de documentos, con la ventaja de no depender de servicios externos.
- Agentes con llamadas a herramientas: el soporte declarado de tool calling estructurado al 100,0 % permite orquestar agentes que invocan APIs o funciones internas en flujos de automatización.
- Traducción y resumen inglés-coreano: útil para equipos con documentación o soporte en coreano que necesiten resúmenes y traducciones en local sin coste por token.
- Corrección de textos en coreano: la corrección ortográfica y estilística es uno de los flujos con mayor rendimiento declarado (136,1 tokens por segundo de mediana).
- Laboratorio de investigación sobre sesgo: al ser una variante des sesgada con métricas declaradas de neutralidad, puede servir como base en estudios comparativos de sesgo y seguridad, siempre que se validen con evaluaciones propias.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El autor publica únicamente métricas de rendimiento de inferencia y tasas de calidad autoinformadas.

| Metricas de inferencia (Apple M5 Pro 64 GB, oMLX 0.8.6rc1, concurrencia 1) | Media (tok/s) | Mediana (tok/s) |
|---|---:|---:|
| Corrección de textos en coreano | 145,8 | 136,1 |
| Extracción de información JSON | 133,7 | 137,0 |
| Edición de código (diff) | 121,6 | 123,4 |
| Generación de llamadas a herramientas | 120,1 | 118,2 |
| Generación de código Python | 117,9 | 118,1 |
| Resumen en coreano | 96,7 | 97,2 |
| Análisis técnico en inglés | 94,1 | 93,9 |
| Traducción inglés-coreano | 90,0 | 96,7 (no disponible completo) |

Las métricas del autor sobre calidad son: 97,1 % de neutralidad verificada por tres proveedores independientes, reducción del 89,8 % de sesgo y evasión, 100,0 % de éxito en llamadas a herramientas estructuradas y 120/120 en fidelidad en 12 idiomas. Estas cifras no están verificadas de forma independiente en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con oMLX; el autor recomienda equipos con 48-64 GB o más de memoria unificada.
- Huella en disco: 35,2 GB (32,8 GiB).
- Memoria residente estimada: unos 33,2 GB.
- Referencia sin cuantizar en BF16: 113,0 GB de pesos y unos 115 GB cargados, para configuraciones multi-GPU o memoria unificada de 128 GB o más.
- GPU: no aplica en esta variante (requiere Apple Silicon); para NVIDIA, Linux o Windows el autor remite a su repositorio GGUF.
- Caben en GPU de consumo: no disponible para esta variante; la versión GGUF permitiría despliegues con llama.cpp/Ollama, sin cifras concretas en la información disponible.
- Opciones de despliegue: oMLX 0.8.6rc1 (probado por el autor); GGUF con llama.cpp y Ollama en el repositorio hermano.
- Rendimiento declarado: 115,4 tokens por segundo de mediana con MTP de 8 bits activado; aceptación de borrador de hasta 78,7 % en código Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LarsAI-oQ4e-mtp | 35B totales / 3B activos (no verificado) | No disponible | 115,4 tok/s mediana en M5 Pro (autor) | Apache 2.0 | Hugging Face, MLX para Apple Silicon |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (según denominación) | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B-LarsAI (GGUF) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repositorio.
- Las métricas de neutralidad, seguridad y tool calling proceden exclusivamente del autor y no tienen verificación independiente en la información disponible.
- Las tasas de rendimiento se midieron en un único equipo (Apple M5 Pro 64 GB) con oMLX 0.8.6rc1; no son extrapolables a otros chips.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y los términos del ajuste LarsAI.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas limitados a inglés, coreano y chino; el español no aparece como idioma soportado.
- La cuantización de 4 bits introduce pérdida de precisión, mitigada según el autor con refinado Hessiano, pero sin evaluación de calidad frente al BF16 en benchmarks estándar.
- La variante es específica de Apple Silicon; para otros entornos debe usarse el repositorio GGUF.
- No se detallan datos de entrenamiento ni composición del dataset del ajuste, lo que dificulta evaluar sesgos residuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF (llama.cpp / Ollama): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI
- Edición coreana: https://huggingface.co/squarelight/LarsAI-KO-v2
- Paper: https://arxiv.org/abs/2612.39059
- GitHub (rúbrica y muestras): https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://squarelight.ai
- Tarjeta en coreano: https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp/blob/main/README_KO.md
