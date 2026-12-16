# omko-ai/Qwen3.8-27B-llama_cpp-GGUF

## Resumen

Qwen3.8-27B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo base Qwen/Qwen3.8-27B, un modelo de razonamiento de 27.000 millones de parametros (26.895.998.464 pesos completos segun los metadatos del Hub) desarrollado originalmente por el equipo Qwen. El repositorio, publicado por omko-ai, distribuye dos variantes de cuantizacion (IQ2_S de 8,4 GB y Q4_K_M de 16,6 GB) junto con un codificador de vision en F16 de 0,9 GB para entrada de imagen, todo optimizado para ejecutarse en llama.cpp a partir de la build b12969.

Su relevancia radica en que permite desplegar un modelo multimodal de 27B con ventana de hasta 262.144 tokens en hardware de consumo: la variante IQ2_S cabe en una GPU de 12 GB con 131.072 tokens de contexto en modo solo texto (pico de 10,3 GiB) y en una GPU de 16 GB con el codificador de vision activo (pico de 13,3 GiB). El autor publica ademas una comparativa de fidelidad frente al modelo original BF16 y frente a builds de terceros (Unsloth, ISTA, bartowski), con metricas de coincidencia de token siguiente y divergencia KL media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; el repositorio solo documenta el formato GGUF) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens; 131.072 tokens verificados en GPU de 12 GB y 16 GB |
| Tipos de cuantizacion | IQ2_S (2-bit, 8,4 GB), Q4_K_M (4-bit, 16,6 GB); codificador de vision en F16 (0,9 GB) |
| Idiomas soportados | no disponible (los prompts de evaluacion incluyen datos multilingues) |
| Licencia | Omko Open Model License (OOML) v1.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento o si hubo RLHF/DPO); esa informacion corresponde a la model card de Qwen/Qwen3.8-27B y no esta incluida en la informacion proporcionada. Lo que si se detalla es el proceso de cuantizacion: los builds siguen la receta "Omko Fit v1", con un changelog publicado en el Space omko-ai/README.

La evaluacion de fidelidad se realizo sobre 894.605 tokens generados por el modelo original BF16 a partir de 600 prompts de conjuntos publicos de chat, codigo, uso de herramientas, matematicas y multilingue, sin usar esos prompts para construir los builds. Se midieron dos metricas: coincidencia de token siguiente con el original (same top token) y divergencia KL media (mean KLD) sobre los 1.024 tokens mas probables del original. Omko IQ2_S obtiene 88,4% de coincidencia y KLD 0,097; Omko Q4_K_M alcanza 97,1% y KLD 0,005. Todas las builds de la comparativa se ejecutaron con la misma build de llama.cpp y los mismos ajustes.

## Capacidades

- Generacion de texto y razonamiento (el modelo base se describe como "reasoning model").
- Entrada multimodal de texto e imagen mediante el codificador de vision mmproj en F16 (0,9 GB), con contenido `image_url` en la API compatible con OpenAI.
- Contexto largo de hasta 262.144 tokens, con configuraciones verificadas de 131.072 tokens en 12 GB y 16 GB de VRAM.
- Uso en modo conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Los prompts de evaluacion cubren chat, codigo, tool-use, matematicas y multilingue, lo que sugiere soporte para esas tareas en el modelo base, aunque el repositorio no detalla capacidades de function calling ni de agentes.
- No se documenta modo thinking ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con Q4_K_M (16,6 GB) se obtiene una fidelidad del 97,1% respecto al BF16, adecuada para autocompletado, revision y generacion de codigo en un equipo con GPU de 16-24 GB, sin depender de APIs externas.
- Analisis de documentos e imagenes: el codificador de vision permite pasar capturas, diagramas o documentos escaneados como `image_url` a traves del servidor llama-server, con 131.072 tokens de contexto para documentos extensos.
- Razonamiento matematico de varios pasos: el modelo base esta orientado a razonamiento y los prompts de evaluacion incluyen matematicas; con la variante Q4_K_M se preserva casi toda la distribucion del modelo original (KLD 0,005).
- Despliegue en portatil con GPU de 12 GB: IQ2_S con `-c 131072 -fa on -ctk q4_0 -ctv q4_0 --no-mmproj` alcanza un pico de 10,3 GiB, medido en una RTX 5080 Laptop con Vulkan, lo que permite contexto largo en hardware movil.
- Servidor compatible con OpenAI para agentes: llama-server expone `http://localhost:8080/v1`, de modo que frameworks de agentes y aplicaciones existentes pueden conectarse sin cambios de codigo.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (same top token y mean KLD sobre 894.605 tokens) permiten a un equipo decidir entre IQ2_S y Q4_K_M segun su presupuesto de VRAM y su tolerancia a la deriva respecto al BF16.
- Procesamiento multilingue: los conjuntos de evaluacion incluyen datos multilingues, aunque el repositorio no lista los idiomas soportados de forma explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La unica tabla de rendimiento disponible compara la fidelidad de las cuantizaciones frente al modelo original BF16:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 8,42 | 88,4% | 0,097 |
| Unsloth UD-IQ2_S | 8,42 | 87,8% | 0,106 |
| ISTA IQ2_XS | 8,42 | 85,6% | 0,154 |
| bartowski IQ2_XXS | 8,88 | 82,3% | 0,224 |
| bartowski IQ2_XS | 9,09 | 83,7% | 0,187 |
| ISTA IQ2_S | 9,26 | 88,0% | 0,104 |
| bartowski Q4_K_S | 16,36 | 96,2% | 0,009 |
| Omko Q4_K_M | 16,56 | 97,1% | 0,005 |
| Unsloth UD-Q4_K_M | 16,56 | 97,0% | 0,006 |
| bartowski Q4_K_M | 17,44 | 96,4% | 0,008 |

Medicion sobre 894.605 tokens y 600 prompts; KLD menor es mejor. Las cifras solo son comparables dentro de la misma columna y texto de evaluacion.

## Requisitos de hardware

- VRAM para IQ2_S (8,4 GB): pico de 10,3 GiB en GPU de 12 GB con `-c 131072 -fa on -ctk q4_0 -ctv q4_0 --no-mmproj` (solo texto).
- VRAM para IQ2_S con vision: pico de 13,3 GiB en GPU de 16 GB con `-c 131072 -fa on -ctk q8_0 -ctv q8_0` y el mmproj F16 de 0,9 GB.
- VRAM para Q4_K_M (16,6 GB): no se publican cifras de pico; por el tamano del archivo requiere una GPU de al menos 20-24 GB para contexto largo.
- GPU recomendadas: el autor verifico en una RTX 5080 Laptop con Vulkan; se mencionan builds de llama.cpp para CUDA (Linux) y Vulkan (Linux y Windows). No se publican requisitos especificos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: si, IQ2_S en 12 GB y 16 GB; Q4_K_M previsiblemente en 24 GB.
- Despliegue: llama.cpp build b12969 o superior; `llama-server` con API compatible con OpenAI en el puerto 8080; descarga con `-hf omko-ai/Qwen3.8-27B-llama_cpp-GGUF:IQ2_S-8.4GB` o `:Q4_K_M-16.6GB`. No se documentan opciones para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B GGUF (Omko IQ2_S) | 26,9B | hasta 262.144 | OOML v1.0 | GGUF | 88,4% same top token, KLD 0,097 |
| Qwen3.8-27B GGUF (Omko Q4_K_M) | 26,9B | hasta 262.144 | OOML v1.0 | GGUF | 97,1% same top token, KLD 0,005 |
| Unsloth UD-Q4_K_M (Qwen3.8-27B) | 26,9B | no disponible | no disponible | GGUF | 97,0% same top token, KLD 0,006, 16,56 GB |
| bartowski Q4_K_M (Qwen3.8-27B) | 26,9B | no disponible | no disponible | GGUF | 96,4% same top token, KLD 0,008, 17,44 GB |
| Qwen/Qwen3.8-27B (original) | 26,9B | 262.144 | no disponible | no disponible | Referencia BF16; texto e imagen |

No se dispone de datos de modelos comparables de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_S introduce una deriva medible frente al BF16: 11,6% de tokens distintos y KLD 0,097, lo que puede degradar tareas sensibles al razonamiento fino.
- El codificador de vision exige 0,9 GB adicionales y, en configuracion de 16 GB con KV en q8_0, el pico sube a 13,3 GiB; en 12 GB es obligatorio `--no-mmproj`.
- La licencia OOML v1.0 es una licencia propia del autor ("other"), no una licencia estandar; deben revisarse sus terminos antes de uso comercial.
- El repositorio no documenta sesgos conocidos, tasas de alucinacion, idiomas soportados ni restricciones de contexto especificas; esa informacion deberia consultarse en la model card del modelo base Qwen/Qwen3.8-27B.
- Requiere llama.cpp build b12969 o superior; builds antiguas pueden no cargar los archivos.
- Las metricas de fidelidad solo son comparables dentro del mismo texto de evaluacion; no deben mezclarse con cifras de otras evaluaciones.
- En equipos con GPU integrada y dedicada es necesario seleccionar la dedicada con `--device` para evitar errores de asignacion.
- No se documentan capacidades de function calling ni de agentes; conviene validarlas antes de usarlo en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF/blob/main/LICENSE
