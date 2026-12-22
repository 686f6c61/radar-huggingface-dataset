# omko-ai/Qwen3.8-27B-llama_cpp-GGUF

## Resumen

omko-ai/Qwen3.8-27B-llama_cpp-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3.8-27B, un modelo de razonamiento de 27.000 millones de parámetros desarrollado por el equipo Qwen. El autor, omko-ai, publica dos builds cuantizados (IQ2_S de 8,4 GB y Q4_K_M de 16,6 GB) más un codificador visual en F16 de 0,9 GB, pensados para ejecutarse en llama.cpp y Ollama con entrada de texto e imagen.

La relevancia de este repositorio está en su receta de cuantización propia, "Omko Fit v1", que según las mediciones del autor supera en fidelidad a ocho builds públicos comparables: su IQ2_S alcanza un 88,4 % de coincidencia en el token siguiente y un KLD medio de 0,097 frente al modelo BF16 original, y su Q4_K_M llega al 97,1 % y 0,005 de KLD. Esto permite ejecutar un modelo de 27B con contexto de hasta 131.072 tokens en GPUs de 12 y 16 GB, algo inusual para este tamaño.

El modelo base soporta hasta 262.144 tokens de contexto y entrada multimodal (texto e imagen), lo que lo sitúa en la categoría de modelos de razonamiento con visión ejecutables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer de razonamiento; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base; 131.072 tokens verificados en GPU de 12 y 16 GB con los builds cuantizados |
| Tipos de cuantizacion | IQ2_S (2 bits, 8,4 GB), Q4_K_M (4 bits, 16,6 GB); codificador visual en F16 (0,9 GB) |
| Idiomas soportados | no disponible (los datasets de evaluacion incluyen prompts multilingues) |
| Licencia | OOML (licencia "other" definida por el autor del repositorio) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base Qwen3.8-27B. La model card lo describe como un "modelo de razonamiento de 27B parametros" con entrada de texto e imagen (pipeline image-text-to-text), lo que implica un codificador visual acoplado al modelo de lenguaje.

La innovacion destacable de este repositorio concreto es la receta de cuantizacion "Omko Fit v1", que el autor evalua con dos metricas frente al modelo BF16 original sobre 894.605 tokens generados a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue: coincidencia del token siguiente (same top token) y divergencia KL media (KLD) sobre los 1.024 tokens mas probables. El autor no detalla el metodo interno de la receta. El repositorio requiere llama.cpp build b12969 o superior y Ollama 0.40.22 o superior.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento del modelo base (etiquetas think).
- Entrada multimodal: texto e imagen mediante el codificador visual mmproj en F16 (0,9 GB), que se descarga automaticamente con `-hf` en llama.cpp.
- Generacion de codigo, matematicas y uso de herramientas, segun los conjuntos de evaluacion empleados por el autor (chat, coding, tool-use, math, multilingue).
- Capacidades multilingues: los prompts de evaluacion incluyen datos multilingues, aunque no se publica la lista de idiomas soportados.
- Compatibilidad con API OpenAI (`/v1`) a traves de llama-server, con contenido `image_url` para imagenes.
- Contexto largo: hasta 131.072 tokens verificados en GPU de 12 y 16 GB; hasta 262.144 en el modelo base.

## Casos de uso

- Asistente de razonamiento en local: ejecutar el modelo con IQ2_S en una GPU de 12 GB (por ejemplo, una RTX 5080 Laptop) con contexto de 131.072 tokens y `--no-mmproj` para tareas de analisis de documentos largos sin depender de la nube.
- Analisis de imagenes y documentos escaneados: con el codificador visual mmproj, el modelo acepta imagenes via `image_url` en la API compatible con OpenAI, util para extraer informacion de capturas, diagramas o facturas en un flujo local.
- Generacion y revision de codigo en pipelines de desarrollo: los prompts de evaluacion del autor incluyen coding y tool-use; el modelo puede integrarse en un servidor llama-server local para autocompletado y revision de codigo con contexto de repositorio amplio.
- Agentes y uso de herramientas: la API compatible con OpenAI y el soporte de tool-use permiten conectar el modelo a agentes que encadenan llamadas a funciones, con la ventaja de que el modelo de 27B cabe en una GPU de consumo.
- Prototipado de aplicaciones multimodales en portatiles: con IQ2_S y cuantizacion de cache KV a q4_0, el modelo cabe en 12 GB con contexto de 131.072 tokens, adecuado para demos y desarrollo en equipos con GPU dedicada mas integrada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas reproducibles (same top token y KLD) que permiten a investigadores comparar builds GGUF de Qwen3.8-27B en el mismo runtime y configuracion.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad de cuantizaciones frente al modelo BF16 original (894.605 tokens, 600 prompts de chat, codigo, tool-use, matematicas y multilingue):

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 8,42 | 88,4 % | 0,097 |
| Unsloth UD-IQ2_S | 8,42 | 87,8 % | 0,106 |
| ISTA IQ2_XS | 8,42 | 85,6 % | 0,154 |
| bartowski IQ2_XXS | 8,88 | 82,3 % | 0,224 |
| bartowski IQ2_XS | 9,09 | 83,7 % | 0,187 |
| ISTA IQ2_S | 9,26 | 88,0 % | 0,104 |
| bartowski Q4_K_S | 16,36 | 96,2 % | 0,009 |
| Omko Q4_K_M | 16,56 | 97,1 % | 0,005 |
| Unsloth UD-Q4_K_M | 16,56 | 97,0 % | 0,006 |
| bartowski Q4_K_M | 17,44 | 96,4 % | 0,008 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden fidelidad de cuantizacion, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada: IQ2_S cabe en una GPU de 12 GB con contexto de 131.072 tokens y cache KV q4_0 (pico de 10,3 GiB, `--no-mmproj`), y en una GPU de 16 GB con cache KV q8_0 y codificador visual (pico de 13,3 GiB). Q4_K_M ocupa 16,6 GB en disco y requiere al menos 17 GB de VRAM para el modelo completo.
- GPU recomendadas: RTX 5080 Laptop GPU (medicion del autor con Vulkan), GPUs de 16 GB o mas para Q4_K_M; el repositorio es compatible con CUDA, Vulkan y CPU segun llama.cpp.
- Cabe en GPU de consumo: si, con IQ2_S en GPUs de 12 GB y 16 GB; Q4_K_M en GPUs de 24 GB o superiores.
- Opciones de despliegue: llama.cpp (build b12969 o superior, `llama-server` con API compatible con OpenAI), Ollama 0.40.22 o superior (`hf.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF:IQ2_S-8.4GB`). No se mencionan vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| omko-ai/Qwen3.8-27B-llama_cpp-GGUF | 27B | Hasta 262.144 (131.072 verificado en GPU de 12-16 GB) | OOML | GGUF en Hugging Face, 3.263 descargas | Cuantizaciones IQ2_S y Q4_K_M; multimodal con mmproj |
| Qwen/Qwen3.8-27B (modelo base) | 27B | Hasta 262.144 | no disponible en la informacion | Hugging Face | Pesos originales BF16, texto e imagen |
| Unsloth UD-IQ2_S / UD-Q4_K_M | 27B (mismo base) | no disponible | no disponible | Hugging Face | Builds GGUF comparados: 87,8 % / 0,106 y 97,0 % / 0,006 |
| bartowski IQ2_XXS / Q4_K_M | 27B (mismo base) | no disponible | no disponible | Hugging Face | Builds GGUF comparados: 82,3 % / 0,224 y 96,4 % / 0,008 |

La comparativa se limita a builds GGUF del mismo modelo base, que es lo que documenta el repositorio; no se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo derivado de Qwen3.8-27B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible; el modo de razonamiento con etiquetas think no elimina este riesgo.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no esta disponible; el contexto maximo verificado en GPU de 12-16 GB es de 131.072 tokens, no los 262.144 del modelo base.
- Restricciones de licencia: la licencia es OOML ("other"), definida por el autor; no se detallan los terminos en la informacion disponible, por lo que debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Caveat de produccion: las metricas publicadas miden fidelidad de cuantizacion frente al BF16, no calidad de tarea; el KLD de 0,097 en IQ2_S implica una deriva apreciable de probabilidades que puede afectar a tareas sensibles.
- Requiere llama.cpp build b12969 o superior y Ollama 0.40.22 o superior; el autor solo probo los pasos en Linux con CUDA y las mediciones de VRAM se hicieron en una RTX 5080 Laptop con Vulkan.
- El repositorio no incluye pesos safetensors; para el modelo original debe acudirse a Qwen/Qwen3.8-27B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
