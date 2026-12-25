# omko-ai/Qwen3.5-4B-llama_cpp-GGUF

## Resumen

`omko-ai/Qwen3.5-4B-llama_cpp-GGUF` es una build cuantizada en formato GGUF del modelo Qwen3.5-4B, desarrollado por el equipo Qwen (Alibaba) y empaquetado por Omko para su ejecución en llama.cpp. El modelo base es un modelo de 4.205.751.296 parámetros con capacidades de razonamiento y entrada multimodal texto+imagen, y esta build concreta aplica cuantización de 3 bits (esquema IQ3_XXS propietario de Omko, denominado "Omko Fit") para reducir el peso a 1,9 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con ventana de contexto de hasta 131.072 tokens (ampliable a 262.144 según la model card) y el codificador visual en una GPU de 12 GB, con un pico de memoria medido de 7,7 GiB. El autor reporta una fidelidad del 92,2 % en "same top token" respecto al modelo BF16 original y un KLD medio de 0,052, métricas que sitúa por delante de otras builds públicas de tamaño comparable.

El repositorio ocupa 2,6 GB e incluye tanto los pesos del modelo como el proyector multimodal (`mmproj`), con soporte de API compatible con OpenAI vía `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base Qwen3.5-4B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (la model card indica que el modelo admite hasta 262.144) |
| Tipos de cuantizacion | IQ3_XXS (3 bits), build propietaria "Omko Fit"; proyector visual en F16 |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el conjunto de evaluación incluye prompts multilingües) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-llama_cpp-OM-IQ3_XXS-1.9GB.gguf` y `mmproj-Qwen3.5-4B-llama_cpp-F16-0.7GB.gguf`) |

## Arquitectura y entrenamiento

La build es una cuantización del modelo base `Qwen/Qwen3.5-4B`, un modelo de razonamiento de 4B parámetros con soporte de entrada texto e imagen. La model card del repositorio no detalla la arquitectura interna del modelo base, la composición del dataset de entrenamiento, el número de tokens usados ni si hubo etapas de RLHF o DPO; todos esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es el proceso de cuantización "Omko Fit", con el que el autor produce pesos IQ3_XXS de 1,9 GB. La validación se realizó comparando la build con el modelo BF16 original sobre 106.008 tokens procedentes de 60 prompts de dominio público (chat, código, tool-use, matemáticas y multilingüe), midiendo dos métricas: "same top token" (frecuencia con la que la build elige el mismo siguiente token que el original) y KLD medio sobre los 1.024 tokens más probables del modelo original. La build incluye además el codificador visual en un archivo `mmproj` separado de 0,7 GB, y el autor indica que esta build omite MTP (multi-token prediction).

## Capacidades

- Generación de texto y razonamiento: el modelo base se describe como un "4B-parameter reasoning model".
- Entrada multimodal: acepta texto e imagen (`pipeline_tag: image-text-to-text`), con el proyector visual incluido en el repositorio.
- Conversación multi-turno: el modelo está etiquetado como conversacional y el servidor expone una API compatible con OpenAI.
- Tool calling / uso de herramientas: el conjunto de evaluación del autor incluye prompts de tool-use, lo que indica soporte de esta capacidad en el modelo base.
- Matemáticas: el conjunto de evaluación incluye prompts de matemáticas.
- Capacidades multilingües: el conjunto de evaluación incluye prompts multilingües, aunque la lista de idiomas no está disponible.
- Contexto largo: ventana de 131.072 tokens en la configuración recomendada, con soporte declarado hasta 262.144.
- Despliegue vía llama.cpp, Ollama y LM Studio con API compatible con OpenAI.

## Casos de uso

- **Asistente de visión por computador en GPU de consumo (12 GB)**: combinando el modelo IQ3_XXS (1,9 GB) con el proyector visual F16 (0,7 GB), la build ocupa 7,7 GiB de pico, por lo que se puede ejecutar en una GPU de 12 GB y responder a consultas sobre imágenes (descripción, OCR aproximado, VQA) con una ventana de contexto de 131.072 tokens.
- **Procesamiento de documentos largos en local**: la ventana de 131.072 tokens (y hasta 262.144 según la model card) permite analizar contratos, informes o transcripciones extensas en una máquina sin acceso a la nube, con llama.cpp como runtime.
- **Agentes con uso de herramientas en entornos de desarrollo**: el modelo expone una API compatible con OpenAI en `http://localhost:8080/v1`, lo que facilita integrarlo en frameworks de agentes que esperan ese estándar; el conjunto de evaluación del autor cubre prompts de tool-use, lo que indica que el modelo base está entrenado para ese flujo.
- **Asistencia a la programación en local**: el conjunto de evaluación incluye prompts de código; la cuantización de 3 bits reduce el peso a 1,9 GB, lo que permite mantener el modelo cargado junto a otros procesos en una sola GPU de 12 GB.
- **Razonamiento matemático con contexto largo**: el modelo base se describe como un modelo de razonamiento y el autor evaluó prompts de matemáticas; con 131.072 tokens de contexto se pueden encadenar problemas extensos y cadenas de razonamiento largas.
- **Chatbot de atención al cliente multilingüe self-hosted**: la build corre en Ollama (0.40.25 o superior) y LM Studio, lo que permite desplegar un chatbot multilingüe (los prompts de evaluación incluyen datos multilingües) en servidores modestos sin GPUs de datacenter.
- **Despliegue en CPU sin GPU**: llama.cpp permite ejecutar la build en CPU; con 1,9 GB de pesos IQ3_XXS, es viable en portátiles sin GPU dedicada, a cambio de latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16 original sobre 106.008 tokens y 60 prompts:

| Build | Tamaño (GB) | Same top token | KLD medio |
|---|---|---|---|
| AtomicChat Q2_K | 1,92 | 85,4 % | 0,185 |
| ISTA Q2_K_XL | 1,94 | 89,0 % | 0,105 |
| Unsloth UD-Q2_K_XL | 1,94 | 87,0 % | 0,145 |
| **Omko IQ3_XXS (esta build)** | **1,95** | **92,2 %** | **0,052** |
| Unsloth UD-IQ3_XXS | 1,95 | 89,2 % | 0,099 |
| bartowski IQ2_M | 1,95 | 85,7 % | 0,176 |

Nota del autor: KLD depende del texto de evaluación, por lo que las comparaciones deben hacerse dentro de la misma columna y no con números medidos sobre otros textos. Todas las builds se ejecutaron con el mismo binario de llama.cpp y los mismos ajustes.

## Requisitos de hardware

- **VRAM estimada**: pico medido de 7,7 GiB con IQ3_XXS, contexto de 131.072 tokens y codificador visual, según la medición del autor en una NVIDIA RTX PRO 6000 Blackwell (96 GB).
- **GPU recomendadas**: el autor indica que la build cabe en una GPU de 12 GB; la medición se hizo en una RTX PRO 6000 Blackwell. No se especifican modelos concretos adicionales.
- **GPU de consumo**: sí cabe en GPUs de 12 GB (por ejemplo, gamas de 12 GB de NVIDIA); el autor indica que en portátiles con GPU integrada y dedicada hay que seleccionar la dedicada con `--device`.
- **CPU**: compatible con cualquier CPU que soporte llama.cpp (build b13489 o superior).
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama 0.40.25 o superior (`ollama run hf.co/omko-ai/Qwen3.5-4B-llama_cpp-GGUF:OM-IQ3_XXS-1.9GB`), LM Studio (runtime de llama.cpp b13489 o superior). vLLM y TGI no se mencionan en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Ajustes de muestreo recomendados por el autor**: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 1.5`, con `-ngl 99 -c 131072`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-ai/Qwen3.5-4B-llama_cpp-GGUF (esta build) | 4.205.751.296 (base) | 131.072 (hasta 262.144) | 92,2 % same top token, KLD 0,052 vs BF16 | OOML v1.0 (base Apache 2.0) | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B | 4.205.751.296 | 131.072 / 262.144 (según model card) | Modelo original BF16 (referencia) | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ3_XXS (misma familia, mismo tamaño) | 4B (base) | no disponible | 89,2 % same top token, KLD 0,099 | no disponible | build pública en GGUF |
| bartowski IQ2_M (misma familia, mismo tamaño) | 4B (base) | no disponible | 85,7 % same top token, KLD 0,176 | no disponible | build pública en GGUF |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Cuantización de 3 bits**: aunque la fidelidad reportada es alta (92,2 % same top token, KLD 0,052), la build IQ3_XXS introduce deriva de probabilidades respecto al BF16 original; en tareas sensibles a precisión (matemáticas, código) conviene validar contra el modelo original.
- **Licencia**: la build se distribuye bajo OOML v1.0 (Omko Open Model License), no bajo Apache 2.0; el modelo base sí es Apache 2.0. El texto de OOML debe revisarse antes de uso comercial.
- **Idiomas**: no se publica lista de idiomas soportados; la evaluación incluyó prompts multilingües, pero no se detallan qué idiomas.
- **Arquitectura y entrenamiento del base no documentados**: la model card no describe arquitectura interna, dataset, número de tokens ni si hubo RLHF/DPO; estos datos son no disponibles.
- **MTP omitido**: la build indica explícitamente "no MTP", lo que descarta la decodificación especulativa con multi-token prediction del modelo base.
- **Runtime mínimo**: requiere llama.cpp b13489 o superior y Ollama 0.40.25 o superior; versiones anteriores pueden no cargar los archivos.
- **Riesgo de alucinación**: no se publican datos específicos de tasas de alucinación para esta build; aplican las limitaciones habituales de un modelo de 4B cuantizado a 3 bits.
- **Medición de rendimiento**: las métricas de la tabla comparativa provienen de una única evaluación del propio autor (60 prompts, 106.008 tokens) y no han sido replicadas por terceros en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen3.5-4B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit (Space de Omko): https://huggingface.co/spaces/omko-ai/README
- Página de Omko en LM Studio: https://lmstudio.ai/niv-omko/qwen3.5-4b
- Sitio de Omko: https://omko.ai
- Perfil del autor en Hugging Face: https://huggingface.co/omko-ai
