# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 es una compilación cuantizada a 4 bits del modelo Qwen3.5-9B (8.95B parámetros, contexto nativo de 262K tokens) desarrollada por Igor M. Zhuk bajo el alias Nondual-Observer. Se distribuye como un checkpoint de 4,45 GB (el 27% del tamaño en 16 bits) obtenido mediante cuantización data-free, es decir, sin textos de calibración, y aplicando una técnica propietaria de edición esférica de pesos que el autor denomina Spherical Weight Editing. El resultado se empaqueta en un formato de pesos propio (`.sph`) que requiere la librería `cuckoo-sph` para su carga.

La propuesta diferencial no es solo la compresión: el autor afirma que 114 rotaciones que preservan la norma, aplicadas exclusivamente en las capas 28 a 31, reparan el cierre del razonamiento (reasoning closure) sin reentrenamiento. Esto permitiría usar un único perfil de decodificación (temperatura 0,6, presence penalty 0,75, top-p 0,95, top-k 20) para código, matemáticas, ciencia e instrucciones, frente a los dos perfiles contradictorios que, según la model card, necesita el modelo base en 16 bits. Las capas 0 a 27 permanecen intactas.

El modelo se apoya teóricamente en la Distinction Observable Theory (DOT), publicada en dos preprints con identificadores arXiv 2612.00140 y 2612.00141, y en releases previos del autor (SGNE-CC v1 y v2). La licencia es `cuckoo-non-commercial-research-1.0`, de uso exclusivamente no comercial e investigación, lo que condiciona fuertemente su adopción en producción. El repositorio acumula 1451 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (con Gated DeltaNet y Multi-Token Prediction segun tags); cuantizacion data-free con spherical weight editing |
| Parametros totales | 8,95B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens nativos (256K segun tag); evaluado hasta 80K en benchmarks |
| Tipos de cuantizacion | 4 bits (pesos en formato `.sph`); capas de normalizacion y compuertas de memoria recurrente en FP32 |
| Idiomas soportados | en, ru, zh (la model card declara estos tres; los tags incluyen tambien ar) |
| Licencia | cuckoo-non-commercial-research-1.0 (uso no comercial e investigacion) |
| Formato de pesos | `.sph` (propietario, libreria `cuckoo-sph`); tamano del repo 4,9 GB |
| Modelo base | Qwen/Qwen3.5-9B (Apache-2.0) |
| Acelerador opcional | MTP (Multi-Token Prediction), 123 MB, preservado en el build |
| Tamanos de referencia | 4,45 GB (4 bits) frente a 17 GB (16 bits) |

## Arquitectura y entrenamiento

Cuckoo v1 no entrena un modelo nuevo: parte de los pesos de Qwen3.5-9B y los transforma. La cuantizacion a 4 bits es data-free, sin corpus de calibracion, lo que segun el autor evita el sesgo de dominio que introducen los textos de calibracion. Las capas de normalizacion y las compuertas de memoria recurrente se mantienen en FP32 para preservar estabilidad numerica, y se conserva un acelerador MTP de 123 MB que permite decodificacion multi-token.

La innovacion central son 114 rotaciones exactas que preservan la norma aplicadas dentro de las capas 28 a 31. El autor sostiene que estas rotaciones estabilizan el cierre del razonamiento en los propios pesos, sin reentrenamiento ni listas de palabras prohibidas. Las capas 0 a 27 no se modifican. La base teorica es la Distinction Observable Theory, expuesta en dos preprints (arXiv 2612.00140 y 2612.00141) y en el repositorio DOTheory. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO, ya que corresponden a Qwen3.5-9B y no se detallan aqui.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento explicito mediante etiquetas think.
- Generacion de codigo: evaluado en MultiPL-E con 48 tareas a 8K de contexto.
- Matematicas: evaluado en GSM8K y AIME 2026, incluyendo trazas de razonamiento largas a 80K.
- Instrucciones complejas: evaluado en AllenAI IFBench (300 prompts) y ARC-Challenge.
- Contexto largo: soporta hasta 262K tokens nativos; evaluado en LongBench v2 con documentos de 24K a 194K.
- Decodificacion especulativa mediante el acelerador MTP opcional.
- Capacidades multilingues en ingles, ruso y chino (y arabe segun tags).
- Compatibilidad con Apple Silicon (Metal) y CUDA; el autor publica un motor CUDA v2 para GPUs de hasta 5 GB de VRAM.
- Soporte declarado de OpenAI tools, SSE y json_schema en la release v1.1.0 (tool calling y function calling).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico en entornos con VRAM limitada: con 4,45 GB de pesos, el modelo cabe en GPUs de consumo y permite ejecutar problemas tipo AIME o GSM8K con trazas largas alli donde el modelo en 16 bits (17 GB) no entra.
- Analisis de documentos largos: los 262K tokens de contexto nativo permiten procesar contratos, informes o bases de codigo extensas en una sola pasada; el autor reporta 65,0% en LongBench v2 sobre documentos de hasta 194K.
- Generacion de codigo en pipelines locales: el perfil unico de decodificacion evita el ajuste por tarea y el modelo mantiene identificadores y sintaxis sin bucles, segun la model card; util para asistentes de codigo en estaciones de trabajo sin GPU de datacenter.
- Prototipado e investigacion en Apple Silicon: con 41 tok/s en decodificacion simple y 61 tok/s con MTP en un M1 Max, es viable para experimentacion interactiva en portatiles Mac.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de cuantizacion data-free con verificacion SHA-256 y trazas publicas, util para investigadores que comparan metodos de compresion.
- Despliegue en servidores modestos con CUDA: el motor CUDA v2 para GPUs de hasta 5 GB permite servir el modelo en tarjetas de gama baja para tareas de clasificacion, extraccion o resumen por lotes.
- Experimentacion con tool calling: el soporte de OpenAI tools y json_schema permite integrarlo en agentes ligeros y flujos de function calling en local.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las baselines se ejecutaron con los perfiles oficiales de Qwen3.5-9B y sin herramientas externas; Cuckoo v1 uso su perfil unico en todas las pruebas.

| Benchmark | 16 bits (17 GB) | 4 bits | Cuckoo v1 (4,45 GB) |
|---|---|---|---|
| MultiPL-E Code (48 tareas, 8K) | 77% | 60% | 79% |
| GSM8K-200 (32K) | 92,5% | 97,0% | 97,0% |
| ARC-Challenge-200 (32K) | 98,0% | 96,5% | 96,5% |
| AIME 2026 (30 tareas, 32K) | 66,0% | 63,3% | 66,7% |
| AllenAI IFBench (100 emparejadas, 32K) | 64,0% | 65,0% | 67,0% |
| Combinado 32K (530 tareas) | 87,7% | 88,9% | 89,4% |
| AIME 2026 (30 tareas, 80K) | 88,3% | 70,0% | 86,7% |

Resultados adicionales reportados: IFBench completo (300 prompts) con 63% estricto y 65% laxo; LongBench v2 completo (100 documentos, 24K a 194K, tope 32K) con 65,0% (65/100), 3,0% de cutoffs (1% bucle, 2% limite de tope) y 4,3k tokens de salida completados de media.

Cutoffs (trazas think sin cerrar puntuadas como 0):

| Benchmark | 16 bits | 4 bits | Cuckoo v1 |
|---|---|---|---|
| MultiPL-E Code (8K) | 6,3% | 29% | 0% |
| GSM8K-200 (32K) | 1,0% | 0% | 0% |

No se han publicado en la informacion disponible resultados de MMLU ni HumanEval bajo esa denominacion.

## Requisitos de hardware

- VRAM estimada: 4,45 GB para los pesos en 4 bits; el autor publica un motor CUDA v2 para GPUs de hasta 5 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA con al menos 5 GB (el autor menciona el objetivo de <= 5 GB); no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Apple Silicon: probado en Apple M1 Max con Metal; 41 tok/s en decodificacion simple y 61 tok/s con MTP (3,8x sobre 16 bits), hasta 570 tok/s con batch 6.
- GPU de consumo: si, cabe en GPUs de consumo con 5 GB o mas de VRAM; el autor ofrece un notebook de Colab para T4.
- Opciones de despliegue: libreria `cuckoo-sph` (obligatoria para el formato `.sph`), motor CUDA v2 del repositorio GitHub, backend Metal para Apple Silicon, notebook de Colab T4. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los unicos datos publicados son los de M1 Max (41/61 tok/s y 570 tok/s en batch 6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) | 8,95B | 262K | `.sph` 4 bits, 4,45 GB | No comercial (research) | 89,4% combinado 32K; 79% MultiPL-E |
| Qwen3.5-9B (16 bits) | 8,95B | 262K | safetensors, 17 GB | Apache-2.0 | 87,7% combinado 32K; 77% MultiPL-E |
| Qwen3.5-9B (4 bits estandar) | 8,95B | 262K | 4 bits (no detallado) | Apache-2.0 (derivada) | 88,9% combinado 32K; 60% MultiPL-E; 29% cutoffs en codigo |

La comparativa mas directa es contra el propio modelo base en 16 y 4 bits, que son las unicas referencias publicadas por el autor. Cuckoo v1 mejora al 4 bits estandar en codigo (79% frente a 60%) y elimina los cutoffs en MultiPL-E (0% frente a 29%), a costa de una licencia no comercial. Frente al 16 bits, iguala o supera en la mayoria de pruebas a 32K, pero queda por debajo en AIME 2026 a 80K (86,7% frente a 88,3%). No se dispone de comparaciones con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `cuckoo-non-commercial-research-1.0`: prohibido el uso comercial; solo investigacion. Esto invalida su adopcion en produccion sin acuerdo adicional con el autor.
- Formato de pesos propietario (`.sph`) y libreria `cuckoo-sph`: no hay soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita el despliegue y la portabilidad.
- Dependencia de un unico autor y de una teoria propia (DOT) con preprints no revisados por pares en la informacion disponible; la reproducibilidad depende de los artefactos del repositorio GitHub.
- Rendimiento inferior al 16 bits en AIME 2026 a 80K (86,7% frente a 88,3%), lo que sugiere degradacion en razonamiento muy largo.
- Riesgo de alucinacion y de bucles en trazas de razonamiento: el autor reporta un 1% de bucles y un 2% de limite de tope en LongBench v2, aunque los cutoffs en MultiPL-E y GSM8K son del 0%.
- Cobertura idiomatica limitada a en, ru y zh (y ar segun tags); no se declara espanol.
- Los benchmarks son autoinformados por el autor, con baselines ejecutadas por el mismo; no hay evaluacion independiente en la informacion disponible.
- El modelo base Qwen3.5-9B es Apache-2.0, pero la licencia derivada restringe el uso; conviene revisar los terminos exactos del archivo LICENSE antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Release v1.1.0: https://github.com/Nondual-Observer/cuckoo-v1/releases/tag/v1.1.0
- Notebook Colab T4: https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Paper 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Paper 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoria DOT, parte I: https://hexagonmath.org/abs/2612.00140v1
- Teoria DOT, parte II: https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI Zenodo Cuckoo v1: https://doi.org/10.5281/zenodo.24706353
- DOI Zenodo DOTheory: https://doi.org/10.5281/zenodo.23481643
- Release previo SGNE-CC v1: https://doi.org/10.5281/zenodo.24235218
- Release previo SGNE-CC v2: https://doi.org/10.5281/zenodo.24398165
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
