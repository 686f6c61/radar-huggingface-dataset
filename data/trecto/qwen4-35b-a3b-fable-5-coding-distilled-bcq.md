# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ

## Resumen
Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ es una cuantización en formato BCQ v3.0 (no GGUF) de un fine-tune destilado en código y orientado a tareas de razonamiento, agente y matemáticas sobre Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales (A3B = 3B activos por token, según la nomenclatura). El modelo es publicado por el usuario Trecto y deriva del paquete base banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, con licencia Apache-2.0 y soporte declarado de ocho idiomas (en, zh, pt, es, ja, ko, ru, ar) más la etiqueta "multilingual".

La particularidad principal es el formato BCQ v3.0, diseñado específicamente para ejecutarse en la GPU AMD BC-250 (gama AMD de 16 GB) a través del runtime PreonStar (`p36`). El paquete ocupa 47.4 GB en el repositorio, pero deja 11.81 GiB residentes en la VRAM de la BC-250 y alcanza velocidades de decodificación de hasta ~159 t/s con decodificación especulativa (MTP) activada, o ~101 t/s en modo estándar. Es relevante ahora porque permite ejecutar un modelo MoE de 35B parámetros en hardware consumer modesto (BC-250) con quantización mixta: 71,201 filas de la cabeza de salida en `q8r` y 177,119 filas frías en `nf4b`, preservando el comportamiento del teacher BF16 con una divergencia KL de 0.0462 sobre el total de tokens del asistente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo Transformer, arquitectura Qwen4 con módulos de expertos por capa; soporta decodificación especulativa MTP; model card etiqueta pipeline como image-text-to-text (visión opcional vía `mmproj`) |
| Parametros totales | 20.480.458.752 (~20.5B en pesos del Hub); pedigrí Qwen4-35B-A3B (~35B totales, ~3B activos según nomenclatura; el Hub registra 20.5B en el repo) |
| Parametros activos | ~3B (A3B en el nombre del modelo; no verificado en la fuente más allá del nombre) |
| Longitud de contexto | ~128K seguro con `Q8`/`Q4` en BC-250 de 16 GB; ~180K seguro con `Q4`/`Q4` y MTP desactivado; modo en ejecución demonstrado `-c 65536` |
| Tipos de cuantizacion | BCQ v3.0 con mezcla: `q8r` (8 bits por rango) para cabecera de salida caliente (71,201 filas) y `nf4b` (4 bits normalizado) para filas frías (177,119); PLE en `q4` por defecto o `Q8_0` opcional; visión en `q6r` o `q8r` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual (ocho idiomas declarados + etiqueta genérica) |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); requiere PreonStar (`p36`), no llama.cpp ni Ollama; módulos de visión en safetensors (`mmproj-Qwen4-35B-A3B-q6r.safetensors`, `q8r`); PLE en ficheros `ple_ngram_q8_0.gguf` |

## Arquitectura y entrenamiento
La arquitectura es un MoE tipo Qwen4 con mezcla de expertos por capa, puntos de salida múltiple para decodificación especulativa (MTP, `--mtp-draft 5 --mtp-margin 1.0`) y un módulo opcional de visión (pipeline `image-text-to-text`). La cuantización BCQ v3.0 se construyó directamente desde pesos BF16 originales de Qwen4-35B-A3B con el adaptador LoRA (rank 32, alpha 32) fusionado, evitando el doble redondeo que sucedería si se re-cuantizara un GGUF ya cuantizado. Esta decisión afecta al rendimiento: el paquete BCQ obtiene una KL de 0.0462 respecto al teacher BF16 en la evaluación `eval6` (47,398 tokens del asistente), frente a 0.0576 de Swift-Qwen4-35B-A3B-BCQ y 0.0671 de Qwen4-35B-A3B BCQ v2.0/v3.0; la verificación cruzada con GPTQ confirma el orden.

El refinamiento de la cabeza está basado en "bucketing": las 71,201 filas calientes —que concentran el 99.5% de la masa de `eval6` más las filas calientes en los paquetes Swift y ThinkingCap, incluyendo las necesarias para el 99.5% de masa en una calibración de Wikipedia multilingüe de veinte idiomas— permanecen en `q8r`, mientras las 177,119 filas frías pasan a `nf4b` (error de fila 0.093). `lm_head` e `embed_tokens` son idénticos al modelo base, de modo que la cobertura multilingüe se hereda. La model card no documenta el número de tokens de entrenamiento del fine-tune, ni composición exacta del dataset, ni si hubo RLHF/DPO; solo indica que procede del paquete ya citado y que el teacher es un BF16 fusionado.

## Capacidades
- Generación de texto orientada a código y agentes ("coding-distilled" y "Fable-5 Coding" en el nombre), evaluado en los dominios `tools`, `agentic_code`, `math` y `chat`.
- Soporte demostrado en `eval6` para razonamiento con herramientas (`tools`: KL 0.0200, top-1 97.22%) y código agéntico (`agentic_code`: KL 0.0345, top-1 93.59%).
- Matemáticas (dominio `math` evaluado con 14,916 tokens; KL 0.0442, top-1 95.66%).
- Visión opcional mediante `mmproj` en `q6r` (338 MiB) o `q8r` (444 MiB); la etiqueta de pipeline es `image-text-to-text`.
- Multilingüe en ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) y etiqueta genérica `multilingual`.
- Decodificación especulativa mediante MTP (`--mtp-draft 5 --mtp-margin 1.0`), que aporta alrededor de un 57% de decodificación adicional en BC-250.
- Compatibilidad con runtime `p36-server` (servidor HTTP local en `127.0.0.1:8080`) con bandera `--vulkan`.

## Casos de uso
- Generación de código en pipelines locales de desarrollo: al ejecutarse en una BC-250 con ~128K de contexto seguro, puede actuar como asistente de autocompletado y generación de funciones en un flujo de trabajo sin depender de APIs en la nube.
- Agentes de código multi-paso: el dominio `agentic_code` está evaluado (KL 0.0345, top-1 93.59%) y el modelo es compatible con `p36-server` local, lo que permite orquestar bucles de razonamiento con herramientas en una estación de trabajo con BC-250.
- Ejecución de tareas con function calling y tool use: el dominio `tools` alcanza el KL más bajo (0.0200) y top-1 97.22%, adecuado para asistentes que invocan APIs locales o scripts.
- Razonamiento matemático offline: el dominio `math` mantiene KL 0.0442 y top-1 95.66% frente al teacher, suficiente para resolver ejercicios y comprobaciones numéricas sin conexión.
- Análisis de imágenes con texto en local: la pipeline es `image-text-to-text` y el `mmproj` opcional (338-444 MiB) añade visión reutilizable entre todos los paquetes Qwen4 BCQ, indicado para tareas de descripción y extracción visual en entornos sin red.
- Evaluación comparativa de cuantizaciones: los benchmarks `eval6` y la tabla de KL permiten comparar este paquete con Swift y con la base Qwen4 BCQ; útil para investigadores que quieran medir el coste de la cuantización sobre un fine-tune destilado.
- Despliegue multilingüe ligero: los pesos de `lm_head`/`embed_tokens` son idénticos a la base y la calibración de la cabecera incluyó veinte idiomas, lo que hace viable el soporte de los ocho idiomas declarados en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización (`eval6`), resultado de comparar la salida del paquete BCQ con su teacher BF16:

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5,389 | 1.362 | 1.373 | 0.0200 | 97.22 % | 99.98 % |
| agentic_code | 10,013 | 2.221 | 2.236 | 0.0345 | 93.59 % | 99.76 % |
| math | 14,916 | 1.699 | 1.708 | 0.0442 | 95.66 % | 99.89 % |
| chat | 17,080 | 2.848 | 2.873 | 0.0631 | 91.00 % | 99.80 % |
| All assistant tokens | 47,398 | 2.112 | 2.127 | 0.0462 | 93.72 % | 99.84 % |

| | All-assistant KL | Top-1 |
|---|---:|---:|
| Fable-5 Coding BCQ | 0.0462 | 93.72 % |
| Swift-Qwen4-35B-A3B-BCQ | 0.0576 | 93.16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 0.0671 | 92.79 % |

Verificación cruzada con GPTQ: 0.1062 KLD, 88.8 % top-1 (base: 0.1525, 87.6 %).

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, compilación principal de PreonStar de 2026-12-14):

| Decode | Swift BCQ | Fable-5 Coding BCQ |
|---|---:|---:|
| MTP off | 101.0-101.8 t/s | 101.0-101.3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 166.5-168.7 t/s | 158.9-159.2 t/s |

## Requisitos de hardware
- VRAM: 11.81 GiB residentes en el paquete BCQ v3.0 estándar; con PLE `Q8_0` opcional se añaden 20.27 GiB de mmap en el host.
- GPU recomendada: AMD BC-250 (16 GB); es el objetivo nativo del formato BCQ v3.0 y del runtime `p36-server --vulkan`.
- Compatibilidad consumer: sí, en BC-250 con 16 GB (contexto seguro de ~128K con `Q8`/`Q4`, ~180K con `Q4`/`Q4` y MTP desactivado). No se documenta compatibilidad con otras GPU AMD, NVIDIA ni Apple Silicon.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con soporte Vulkan; el commit 4882b3d o posterior es el mínimo para la cabeza "bucketed", y el commit 9c7d94e o posterior para PLE `Q8_0`. No funciona en llama.cpp, Ollama, vLLM ni TGI porque el formato no es GGUF.
- Latencia y throughput: ~101 t/s en decodificación estándar y ~159 t/s con MTP activado en BC-250; la cuantización de visión `q6r` reduce el tamaño un 42% (338 vs 586 MiB GGUF) y acelera ~2x la codificación de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto seguro en BC-250 | KL eval6 | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Fable-5 Coding BCQ (este) | ~20.5B (repo) / ~35B totales (pedigrí) | ~128K (Q8/Q4) / ~180K (Q4/Q4) | 0.0462 | 93.72 % | Apache-2.0 | HF (714 descargas) |
| Swift-Qwen4-35B-A3B-BCQ | ~20.5B (repo) / ~35B | no disponible | 0.0576 | 93.16 % | no disponible | HF |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | ~20.5B (repo) / ~35B | no disponible | 0.0671 | 92.79 % | no disponible | HF |

No se dispone de datos comparativos frente a modelos de otras familias (Llama, DeepSeek, etc.) porque el resto de referencias del fabricante comparten arquitectura Qwen4 y formato BCQ.

## Limitaciones y advertencias
- Formato propietario BCQ v3.0: no es GGUF, ni safetensors (salvo el `mmproj` de visión y los expertos por capa), y solo lo ejecuta PreonStar (`p36`); no hay soporte en llama.cpp, Ollama, vLLM, TGI ni en runtimes convenientes.
- Dependencia de hardware concreto: el rendimiento medido solo aplica a AMD BC-250 con Vulkan; no hay benchmarks en NVIDIA ni en otras GPU.
- Requiere versiones específicas de PreonStar (`4882b3d` o posterior para la cabeza bucketizada; `9c7d94e` o posterior para PLE `Q8_0`), lo que limita la reproducibilidad si el proyecto cambia.
- La model card indica que la evaluación `eval6` no se repitió en el runtime `p36` real, ni se validó la cabeza bucketizada en `eval6`; también falta un test KL multilingüe específico sobre este paquete, aunque se asume equivalencia por heredar `lm_head` y `embed_tokens`.
- La etiqueta de pipeline es `image-text-to-text` pero la visión es opcional y requiere descarga e inyección manual del `mmproj`; sin él, las entradas de imagen no serán procesadas.
- Advertencia sobre licencia: Apache-2.0 permite uso comercial, pero no se indica si el adapter LoRA o los datos del fine-tune raíz tienen restricciones adicionales; el autor recomienda contactar con el autor base para el detalle de la licencia y origen del checkpoint.
- La model card no documenta la longitud real de contexto entrenada ni el número de tokens de entrenamiento del fine-tune, ni si aplica RLHF/DPO; los dominios `tools`, `agentic_code`, `math` y `chat` parecen dominar el dataset pero no se listan explícitamente.
- La PLE `Q8_0` añade 20.27 GiB de mmap en host, lo que puede afectar al rendimiento del sistema en máquinas con poca memoria RAM.
- Dependencia de paso MTP: en `Fable-5 Coding BCQ` el MTP rinde algo menos que en Swift (158.9 vs 166.5 t/s), atribuido a que la cabeza de draft es la base y el cuerpo fine-tuneado acepta sus tokens con menos frecuencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Modelo base: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Comparativa Swift-Qwen4-35B-A3B-BCQ: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
