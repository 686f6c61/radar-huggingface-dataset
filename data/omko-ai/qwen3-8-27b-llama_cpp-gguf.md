# omko-ai/Qwen3.8-27B-llama_cpp-GGUF

## Resumen

omko-ai/Qwen3.8-27B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo Qwen3.8-27B, un modelo de razonamiento de 27.000 millones de parametros desarrollado por Qwen y redistribuido por el usuario omko-ai para su uso con llama.cpp. El repositorio ofrece dos variantes principales (IQ2_S de 8,4 GB y Q4_K_M de 16,6 GB) mas un codificador de vision auxiliar en F16, lo que permite ejecutar un modelo multimodal de texto e imagen en GPUs de consumo.

El valor principal de esta publicacion es su eficiencia de cuantizacion: segun las mediciones del autor sobre 894.605 tokens, el build IQ2_S conserva el 88,4 % de coincidencia de siguiente token con el modelo original en BF16 (frente al 87,8 % del build comparable mas cercano) y el Q4_K_M alcanza el 97,1 %, lo que lo convierte en una opcion practica para desplegar un modelo de 27B en hardware modesto sin renunciar en exceso a la fidelidad del modelo base.

El modelo tiene una ventana de contexto declarada de hasta 262.144 tokens (configured a 32.768 por defecto en los ejemplos del autor) y soporte de entrada de texto e imagen. Su relevancia actual radica en que demuestra que un modelo multimodal de 27B puede caber en una GPU de 16 GB con 131.072 tokens de contexto usando cuantizacion agresiva y flash attention.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (ejemplos de ejecucion con 32.768 y 131.072) |
| Tipos de cuantizacion | IQ2_S (8,4 GB), Q4_K_M (16,6 GB); codificador de vision F16 (0,9 GB) |
| Idiomas soportados | No disponibles en los metadatos del repositorio |
| Licencia | OOML (Other, segun el repositorio; hereda del modelo base Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF |

Otros datos tecnicos: tamano del repositorio 25,9 GB; pipeline declarado image-text-to-text; runtime minimo llama.cpp build b12969 o superior; Ollama 0.40.22 o superior; requiere CUDA o Vulkan en Linux/Windows segun la plataforma.

## Arquitectura y entrenamiento

El servicio se distribuye como cuantizaciones GGUF de Qwen/Qwen3.8-27B, un modelo de razonamiento de 27B de parametros del que el repositorio no documenta detalles internos de arquitectura (atencion, normalizacion, capas) ni datos de entrenamiento. Lo que si se explicita es el probado emparejamiento multimodal: los GGUF de texto se acompanan de un codificador de vision en F16 de 0,9 GB (`mmproj-Qwen3.8-27B-llama_cpp-F16-0.9GB.gguf`) que habilita la entrada de imagenes en llama.cpp.

El autor documenta su "receta" de cuantizacion como Omko Fit v1 y compara su build con ocho builds publicos de terceros (Unsloth, ISTA, bartowski) usando dos metricas cuantitativas sobre 894.605 tokens de evaluacion generados por el propio modelo original: coincidencia de siguiente token y KLD media sobre los 1.024 tokens mas probables. El build Q4_K_M de omko alcanza 97,1 % de coincidencia y KLD 0,005, mientras que el IQ2_S llega a 88,4 % y KLD 0,097. No se menciona en la informacion proporcionada si el modelo base incorpora RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (el modelo base es descrito como "reasoning model").
- Razonamiento de multiples pasos y resolucion de problemas complejos.
- Generacion de codigo y uso de herramientas (prompts de evaluacion incluyen tool-use y coding, aunque no se detallan capacidades de function calling).
- Aritmetica y matematicas (evalua con prompts de matematica).
- Multilingue (los prompts de evaluacion incluyen datos multilingues; los idiomas concretos no estan disponibles).
- Entrada de imagenes (multimodal texto-imagen) mediante el codificador de vision F16.
- Compatibilidad con APIs estilo OpenAI (endpoints_compatible = true), lo que permite integrarlo en clientes y agentes que usen esa interfaz.
- Ejecucion en CPU y GPU mediante llama.cpp (con soporte CUDA y Vulkan).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de hasta 262.144 tokens (o 32.768/131.072 en configuraciones orientadas a memoria), lo que permite mantener historicos largos de cliente sin truncar.
- Generacion y revision de codigo en local: la variante IQ2_S (8,4 GB) permite ejecutar un modelo de 27B en una GPU de 12 GB con 131.072 tokens de contexto, utiles para tareas de programacion y tool-use en equipos de desarrollo con hardware limitado.
- Analisis de documentos e imagenes: con el codificador de vision F16 se pueden enviar capturas, diagramas o paginas escaneadas junto a texto para extraccion de datos y resumen.
- Razonamiento asistido en investigación: la preservacion del 97,1 % de coincidencia de siguiente token en Q4_K_M hace viable usar el modelo en tareas de matematicas y razonamiento de multiples pasos sin acceso a infraestructura de datacenter.
- Prototipado de agentes en estaciones de trabajo: la compatibilidad con endpoints tipo OpenAI y con llama-server permite conectar el modelo a frameworks de agentes existentes y ejecutar pruebas locales.
- Despliegue en entornos de borde o sin GPU dedicada: la variante IQ2_S cabe en CPU y en GPUs Vulkan, lo que facilita su uso en portatiles y servidores pequenos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KLD y coincidencia de siguiente token frente a otros ocho builds, lo que permite a equipos de ML elegir el punto de equilibrio entre tamano y fidelidad para su caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de fidelidad de cuantizacion frente al modelo original en BF16:

| Build | Tamano (GB) | Coincidencia de siguiente token | KLD medio |
|---|---|---|---|
| Omko IQ2_S | 8,42 | 88,4 % | 0,097 |
| Unsloth UD-IQ2_S | 8,42 | 87,8 % | 0,106 |
| ISTA IQ2_S | 9,26 | 88,0 % | 0,104 |
| ISTA IQ2_XS | 8,42 | 85,6 % | 0,154 |
| bartowski IQ2_XXS | 8,88 | 82,3 % | 0,224 |
| bartowski IQ2_XS | 9,09 | 83,7 % | 0,187 |
| bartowski Q4_K_S | 16,36 | 96,2 % | 0,009 |
| Omko Q4_K_M | 16,56 | 97,1 % | 0,005 |
| Unsloth UD-Q4_K_M | 16,56 | 97,0 % | 0,006 |
| bartowski Q4_K_M | 17,44 | 96,4 % | 0,008 |

Medicion realizada sobre 894.605 tokens generados por el modelo original a partir de 600 prompts de datasets publicos de chat, codigo, tool-use, matematicas y multilingue, con el mismo build de llama.cpp y los mismos ajustes para todos los modelos.

## Requisitos de hardware

- VRAM estimada para IQ2_S (8,4 GB de pesos): pico medido de 10,3 GiB con 131.072 tokens de contexto, flash attention y KV cache cuantizada a q4_0, sin codificador de vision; pico de 13,3 GiB con KV cache q8_0 e incluyendo el codificador de vision, tambien con 131.072 tokens.
- Cabe en GPU de consumo de 12 GB: IQ2_S + contexto de 131.072 sin vision (`--no-mmproj`, `-fa on`, `-ctk q4_0`, `-ctv q4_0`).
- Cabe en GPU de 16 GB: IQ2_S + 131.072 tokens de contexto + vision, o Q4_K_M con contextos menores.
- GPU recomendadas: cualquier GPU con soporte CUDA (NVIDIA) o Vulkan (Intel, AMD, NVIDIA) con al menos 12 GB de VRAM para IQ2_S; 16 GB o mas para incluir vision y contextos largos; no se especifican modelos concretos como A100 o H100 en la informacion disponible.
- Despliegue: llama.cpp build b12969 o superior, llama-server (API compatible con OpenAI en `http://localhost:8080/v1`), Ollama 0.40.22 o superior (`ollama run hf.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF:IQ2_S-8.4GB`), LM Studio actualizando el runtime de llama.cpp a b12969 o superior. Tambien funciona en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad de cuantizacion |
|---|---|---|---|---|---|
| omko-ai/Qwen3.8-27B-llama_cpp-GGUF (IQ2_S) | ~26,9 B | hasta 262.144 | GGUF | OOML (other) | 88,4 % coincidencia / KLD 0,097 |
| omko-ai/Qwen3.8-27B-llama_cpp-GGUF (Q4_K_M) | ~26,9 B | hasta 262.144 | GGUF | OOML (other) | 97,1 % coincidencia / KLD 0,005 |
| Unsloth Qwen3.8-27B GGUF | ~26,9 B | hasta 262.144 | GGUF | no disponible | 87,8-97,0 % coincidencia |
| bartowski Qwen3.8-27B GGUF | ~26,9 B | hasta 262.144 | GGUF | no disponible | 82,3-96,4 % coincidencia |
| ISTA Qwen3.8-27B GGUF | ~26,9 B | hasta 262.144 | GGUF | no disponible | 85,6-88,0 % coincidencia |
| Qwen/Qwen3.8-27B (original) | ~26,9 B | hasta 262.144 | BF16 (safetensors) | licencia Qwen (no detallada) | referencia |

La comparativa se limita a builds GGUF del mismo modelo base; el repositorio no referencia modelos de distinta familia como alternativas.

## Limitaciones y advertencias

- La licencia declarada es OOML ("other"), con un archivo LICENSE en el repositorio; no se ha especificado en los metadatos si permite uso comercial. Es necesario revisar los terminos del modelo base Qwen/Qwen3.8-27B antes de emplearlo en produccion.
- Los builds de 2 bits (IQ2_S) pueden degradar la calidad en tareas sensibles al razonamiento detallado; el autor no reporta benchmarks de calidad por tarea, solo fidelidad al modelo original.
- No se documentan idiomas soportados en los metadatos; aunque los prompts de evaluacion incluyen datos multilingues, no hay lista oficial de idiomas.
- No se documenta process de alineamiento (RLHF/DPO) ni filtros de seguridad del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje conversacionales; no se han publicado tasas de error especificas.
- El codificador de vision se distribuye en F16 y no se detalla su calidad ni sus limites por imagen; su inclusión reduce el margen de VRAM disponible (pico de 13,3 GiB frente a 10,3 GiB sin vision).
- Dependencia de versiones recientes de llama.cpp (build b12969 o superior) y de Ollama (0.40.22 o superior): builds mas antiguos pueden no cargar los GGUF o no soportar el archivo mmproj.
- El tamaño del repositorio (25,9 GB) puede ralentizar la descarga inicial; el ancho de banda y almacenamiento deben considerarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen3.8-27B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Pagina LM Studio: https://lmstudio.ai/niv-omko/qwen3.8-27b
