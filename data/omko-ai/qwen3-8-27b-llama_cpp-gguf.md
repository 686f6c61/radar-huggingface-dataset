# omko-ai/Qwen3.8-27B-llama_cpp-GGUF

## Resumen

Qwen3.8-27B-llama_cpp-GGUF es una distribucion de cuantizaciones GGUF del modelo Qwen3.8-27B, un modelo de razonamiento de 27.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). El repositorio lo mantiene el usuario omko-ai, que publica dos builds principales: un IQ2_S de 8,4 GB orientado a GPUs de 12 GB y un Q4_K_M de 16,6 GB para GPUs de 16 GB o superiores. El modelo acepta entrada de texto e imagen, con un codificador visual separado de 0,9 GB en F16.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de 27B en hardware de consumo con llama.cpp, manteniendo hasta 131.072 tokens de contexto en 12 GB de VRAM (solo texto) o en 16 GB con el codificador visual. El autor publica una comparativa de fidelidad (same top token y KLD) frente a otros ocho builds publicos, lo que aporta un criterio objetivo para elegir la cuantizacion.

La arquitectura subyacente es la del Qwen3.8-27B original, que no se detalla en la informacion disponible. Los pesos se distribuyen en formato GGUF para llama.cpp, con licencia Omko Open Model License (OOML) v1.0 para los builds, mientras que el modelo base se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.8-27B, transformer multimodal texto-imagen) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo; 131.072 tokens verificados en 12 GB (texto) y 16 GB (con vision) |
| Tipos de cuantizacion | IQ2_S (8,4 GB), Q4_K_M (16,6 GB); codificador visual F16 (0,9 GB) |
| Idiomas soportados | No disponible (los datasets de calibracion incluyen prompts multilingues) |
| Licencia | OOML v1.0 (Omko Open Model License) para los builds; Apache 2.0 para el modelo base |
| Formato de pesos | GGUF |
| Runtime | llama.cpp build b12969 o superior |
| Tamano del repo | 25,9 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Qwen3.8-27B; solo se indica que es un modelo de razonamiento de 27B con entrada de texto e imagen, y que el codificador visual se distribuye como un fichero mmproj separado en F16. No se dispone de informacion sobre composicion del dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

La innovacion tecnica documentada esta en el proceso de cuantizacion. El autor mide la fidelidad de cada build frente al modelo BF16 original sobre 894.605 tokens generados por el propio modelo a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue. Se reportan dos metricas: same top token (frecuencia con la que el build elige el mismo siguiente token que el original) y mean KLD (divergencia de las probabilidades del siguiente token sobre los 1.024 tokens mas probables del original). El build Omko IQ2_S alcanza 88,4% de same top token y 0,097 de KLD; el Q4_K_M alcanza 97,1% y 0,005, mejor que los builds comparables de Unsloth, ISTA y bartowski incluidos en la tabla.

## Capacidades

- Generacion de texto y razonamiento: el modelo base se describe como "reasoning model".
- Entrada multimodal: acepta imagenes junto a texto mediante el codificador visual mmproj (F16, 0,9 GB).
- Codigo y matematicas: los prompts de calibracion cubren coding y math, lo que sugiere capacidad en ambos dominios, aunque no se publican benchmarks.
- Uso de herramientas: los prompts de evaluacion incluyen tool-use, lo que indica soporte de tool calling en el modelo base.
- Multilingue: los datasets de calibracion incluyen prompts multilingues; no se detalla la lista de idiomas.
- Conversacion multi-turno: pipeline image-text-to-text con tag conversational.
- Contexto largo: hasta 262.144 tokens en el modelo original, con 131.072 verificados en configuraciones de 12 y 16 GB.

## Casos de uso

- Inferencia local en GPU de 12 GB: con el build IQ2_S y los flags `-c 131072 -fa on -ctk q4_0 -ctv q4_0 --no-mmproj` se obtiene un pico de 10,3 GiB en una RTX 5080 Laptop, lo que permite desplegar un modelo de 27B en portatiles de gama alta.
- Analisis de documentos e imagenes en 16 GB: con IQ2_S, `-c 131072 -fa on -ctk q8_0 -ctv q8_0` y el mmproj cargado se alcanza un pico de 13,3 GiB, adecuado para preguntas sobre capturas, diagramas o PDF renderizados.
- Asistente de codigo en estaciones de trabajo: el build Q4_K_M (16,6 GB, 97,1% same top token) preserva casi por completo el comportamiento del BF16 y encaja en GPUs de 24 GB, util para autocompletado y refactorizacion en IDE.
- Razonamiento de contexto largo: con 131.072 tokens verificados se pueden procesar repositorios completos o transcripciones extensas sin truncar, manteniendo coherencia multi-turno.
- Pipelines de agentes con tool calling: el modelo base soporta uso de herramientas segun los prompts de evaluacion; integrado en llama.cpp permite orquestar llamadas a APIs desde un servicio local sin dependencia de la nube.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye la metodologia y los numeros de KLD, lo que sirve como referencia para comparar otras tecnicas de cuantizacion sobre el mismo modelo.
- Despliegue en CPU o GPUs sin CUDA: al ser GGUF para llama.cpp, funciona en Vulkan (Linux y Windows), CPU y otras backends soportadas, lo que facilita entornos heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al BF16 original:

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

Medido sobre 894.605 tokens (respuestas del modelo original a 600 prompts de chat, codigo, tool-use, matematicas y multilingue). KLD mas bajo es mejor. Las cifras solo son comparables dentro de esta tabla.

## Requisitos de hardware

- VRAM para IQ2_S en 12 GB: `-c 131072 -fa on -ctk q4_0 -ctv q4_0 --no-mmproj`, pico de 10,3 GiB (solo texto).
- VRAM para IQ2_S en 16 GB: `-c 131072 -fa on -ctk q8_0 -ctv q8_0`, pico de 13,3 GiB (con vision).
- VRAM para Q4_K_M: 16,6 GB de pesos; requiere al menos 20-24 GB para contexto amplio con cache KV.
- GPUs verificadas: RTX 5080 Laptop (Vulkan). El autor indica que funciona en cualquier GPU o CPU soportada por llama.cpp (CUDA, Vulkan, etc.).
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas para IQ2_S y 24 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp build b12969 o superior (`llama-cli`, `llama-server`); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Omko Qwen3.8-27B IQ2_S (este repo) | 26,9B | 262.144 (131.072 verificado en 12 GB) | GGUF | OOML v1.0 | 88,4% same top token, KLD 0,097 |
| Unsloth UD-IQ2_S (Qwen3.8-27B) | 26,9B | No disponible | GGUF | Segun build | 87,8% same top token, KLD 0,106 |
| ISTA IQ2_S (Qwen3.8-27B) | 26,9B | No disponible | GGUF | Segun build | 88,0% same top token, KLD 0,104 |
| bartowski Q4_K_M (Qwen3.8-27B) | 26,9B | No disponible | GGUF | Segun build | 96,4% same top token, KLD 0,008 |

La comparativa se limita a builds del mismo modelo base, ya que la informacion disponible no incluye otros modelos de categoria similar. No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El build IQ2_S pierde aproximadamente un 11,6% de fidelidad en el siguiente token respecto al BF16 (88,4% same top token); puede degradar tareas sensibles a la precision como matematicas o codigo complejo.
- El modo texto en 12 GB requiere `--no-mmproj`, por lo que se pierde la capacidad de vision en esa configuracion.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar el fichero LICENSE y NOTICE antes de uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La lista de idiomas soportados no esta publicada; solo se sabe que la calibracion incluyo prompts multilingues.
- El contexto maximo de 262.144 tokens no esta verificado en las configuraciones de 12 y 16 GB; en esas GPUs el maximo comprobado es 131.072.
- Requiere llama.cpp build b12969 o superior; versiones anteriores pueden no cargar los ficheros correctamente.
- El repositorio tiene 0 likes y 840 descargas, lo que indica poca validacion comunitaria independiente.
- El autor solo ha probado los pasos en Linux con CUDA; el soporte en Vulkan se menciona pero la validacion es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Perfil del autor: https://huggingface.co/omko-ai
