# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen
Inkling-2-Mini-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, un modelo de razonamiento de 26.070 millones de parametros con capacidad de entrada de texto e imagen. La cuantizacion la ha realizado el usuario omko-ai aplicando su receta Omko Fit v1, y esta pensada para ejecutarse en versiones estandar de llama.cpp (build b12672 o posterior).

El modelo resuelve el problema de desplegar un modelo de razonamiento multimodal de alrededor de 26B en hardware de consumo, reduciendo el peso desde 20,2 GB del original hasta 8,7-14,5 GB segun la variante, con perdidas de precision controladas: la build Q3_K_M obtiene 85,2 % frente al 86,9 % del original en la media de seis benchmarks, y la IQ2_XXS alcanza 83,5 % con 10,1 GB.

Es relevante porque mantiene el soporte de imagen mediante un encoder `mmproj` en Q8_0, ofrece API compatible con OpenAI a traves de `llama-server`, funciona en Ollama y LM Studio, y reduce los requisitos de memoria a unos 11,1 GB a 32K de contexto. La licencia del modelo base es OOML (other), por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de razonamiento multimodal (texto e imagen); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens maximo en llama.cpp; 65.536 recomendado en los comandos de ejemplo; 8.192 o 32.768 en las mediciones |
| Tipos de cuantizacion | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); encoder de imagen Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (`license: other`, license_name: ooml) |
| Formato de pesos | GGUF (llama.cpp, libreria `gguf`) |

## Arquitectura y entrenamiento
La informacion disponible no describe en detalle la arquitectura interna del modelo base mas alla de que es un modelo de razonamiento multimodal de 26B parametros que acepta texto e imagen. Los GGUF se han generado con la receta Omko Fit v1 sobre el modelo original thinkingmachines/Inkling-2-Mini y se ejecutan en llama.cpp estandar, con el encoder visual `mmproj-Inkling-2-Mini-Q8_0.gguf` sin cambios respecto al de ggml-org.

No se indica el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. Las builds estan optimizadas para cuantizacion de baja precision (2 y 3 bits), y la model card reporta experimentos comparativos de precision contra tamano con otras builds de terceros (bartowski, AtomicChat, Unsloth, ISTA). La mayoria de precisiones se evaluaron sobre seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6.

## Capacidades
- Generacion de texto en contexto conversacional, usando una plantilla de chat.
- Razonamiento: la model card lo categorize como modelo de razonamiento, con resultados reportados en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT.
- Generacion de codigo y contestacion de problemas de programacion, medido en LiveCodeBench v6.
- Matematica competitiva, evaluado en AIME 2025 y HMMT (febrero 2025 y febrero 2026).
- Entrada de imagen: el repositorio incluye el encoder mmproj Q8_0 y `llama-server` acepta imagenes; resultados reportados en MMMU-Pro y ChartQA para la build Omko IQ2_XXS.
- API compatible con OpenAI mediante `llama-server`, lo que sugiere soporte de conversacion multi-turno y parametros tipicos de generacion.
- Ejecucion en Ollama 0.40.25 o posterior y en LM Studio con runtime de llama.cpp b12723 o superior.
- No se indica soporte de tool calling ni de agentes en la informacion disponible.
- No se indica soporte multilingue; los idiomas no estan disponibles.

## Casos de uso
- Razonamiento multimodal en laboratorio: dado que el modelo admite imagen y contextualizado por encima de 65K tokens, se puede usar con `llama-server` para hacer preguntas sobre capturas de pantalla, graficas o diagramas, con el encoder mmproj Q8_0 y la API compatible con OpenAI. La build IQ2_XXS reporta MMMU-Pro 66 % y ChartQA 81 %.
- Analisis de tablas y graficas: el modelo base obtiene valores explicitos en ChartQA; se puede desplegar para extraer datos de imagenes de graficas en pipelines internos donde no se quiera enviar datos a servidores externos.
- Resolucion de problemas matematicos y olimpiadas: la evaluacion en AIME y HMMT indica uso razonable en demostraciones y problemas matematicos de competicion; la build Q3_K_M mantiene 85,2 % de media frente al 86,9 % original.
- Generacion y revision de codigo: LiveCodeBench v6 forma parte de la evaluacion, asi que se puede integrar en un flujo de asistente local de programacion con llama.cpp, cargando el modelo en una GPU de 16-24 GB con Q2_K o Q3_K_M.
- Asistente de razonamiento local en portatil Apple silicon: la model card cita 39,6 tok/s al inicio del chat y 36,4 tok/s con 8K de contexto en un Mac mini con M5 Pro de 48 GB para Omko IQ2_XXS; encaja en prototipos de desarrollo y automatizacion personal.
- Evaluacion comparativa de cuantizaciones en un laboratorio: sirve como referencia para medir el compromiso precision/tamano en modelos de 26B con llama.cpp; la propia model card publica la tabla de precisiones para comparar variantes IQ2_XXS, Q2_K y Q3_K_M.
- Despliegue con API estilo OpenAI: `llama-server` proporciona ese formato, encaja en scripts existentes de clientes OpenAI y facilita migrar pruebas desde una API externa a un modelo local cuando el hardware lo permite.
- Chat integrado en LM Studio: la model card ofrece un enlace directo con el boton "Use Model in LM Studio", lo que permite su uso en escritorio para tareas de conversacion y consultas con imagen sin configuracion adicional.

## Benchmarks y rendimiento

Media de seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026, LiveCodeBench v6):

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| Omko Q2_K | 9,1 | 77,5 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| Omko IQ2_XXS | 10,1 | 83,5 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Omko Q3_K_M | 14,5 | 85,2 % |
| bartowski Q3_K_M | 14,5 | 82,8 % |
| Original | 20,2 | 86,9 % |

Capacidad de imagen con Omko IQ2_XXS:

| Benchmark | Build IQ2_XXS | Modelo original |
|---|---:|---:|
| MMMU-Pro | 66,0 % | 70,0 % |
| ChartQA | 81,0 % | 84,0 % |

Velocidad de generacion en llama.cpp estandar (tokens por segundo), inicio de chat / con 8.192 tokens de contexto:

| Equipo | Omko IQ2_XXS | Omko Q2_K |
|---|---:|---:|
| Mac mini Apple M5 Pro 48 GB (Metal) | 39,6 / 36,4 | 37,9 / 34,9 |
| NVIDIA H200 (CUDA) | 78,8 | no disponible |
| Intel Arc B390, Panther Lake (Vulkan) | no disponible | 12,8 |

Memoria a 32.768 tokens con KV cache en 8 bits, medida en el Mac: 11,1 GB con Omko IQ2_XXS y 10,1 GB con Omko Q2_K.

## Requisitos de hardware
- El repositorio ocupa 34,2 GB e incluye tres cuantizaciones (9,1 GB, 10,1 GB y 14,5 GB) mas el encoder mmproj Q8_0 de 0,35 GB.
- Tamanos de fichero: IQ2_XXS 10,1 GB, Q2_K 9,1 GB, Q3_K_M 14,5 GB. Cabe en GPUs de consumo de 12-16 GB con Q2_K (dejando espacio para el contexto y KV cache) y en GPU de 24 GB como RTX 4090 con Q3_K_M, aunque la model card no cita GPUs de consumo concretas.
- GPU recomendadas segun mediciones: NVIDIA H200 (78,8 tok/s con IQ2_XXS, CUDA), Apple M5 Pro 48 GB (Metal, 39,6 tok/s), Intel Arc B390 (Vulkan, 12,8 tok/s con Q2_K). El autor probo las instrucciones en Linux con Vulkan.
- Compilaciones oficiales de llama.cpp b12672 o posterior; el tutorial usa b12723. Binarios para Linux (Vulkan, CUDA 13.5), macOS arm64 y Windows (Vulkan, CUDA).
- Opciones de despliegue: `llama-cli`, `llama-server` (web chat local en http://localhost:8080 y API compatible con OpenAI), Ollama 0.40.25 o posterior con tags como `hf.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF:IQ2_XXS-10.1GB`, y LM Studio con runtime de llama.cpp b12723 o superior.
- Ejemplo de inferencia reportado: generacion a 36-40 tok/s en Mac mini M5 Pro a 8K de contexto; 78,8 tok/s en H200. La model card pide pasar `-c 65536` para evitar que llama.cpp dimensiona el contexto a 1.048.576 y `-ub 64` para un compute buffer pequeno.
- Sampling recomendado: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Original | 26,07 B | no disponible | 86,9 % | OOML | Hugging Face (thinkingmachines) |
| Omko Q3_K_M | 26,07 B | hasta 1.048.576 | 85,2 % | OOML | GGUF 14,5 GB |
| Omko Q2_K | 26,07 B | hasta 1.048.576 | 77,5 % | OOML | GGUF 9,1 GB |
| Omko IQ2_XXS | 26,07 B | hasta 1.048.576 | 83,5 % | OOML | GGUF 10,1 GB |
| bartowski IQ2_XXS | 26,07 B | no disponible | 81,4 % | no disponible | GGUF 10,3 GB |
| bartowski Q3_K_M | 26,07 B | no disponible | 82,8 % | no disponible | GGUF 14,5 GB |
| AtomicChat AD-IQ2_XXS | 26,07 B | no disponible | 76,4 % | no disponible | GGUF 10,4 GB |
| Unsloth UD-Q2_K_XL | 26,07 B | no disponible | 75,7 % | no disponible | GGUF 9,1 GB |
| ISTA IQ3_XXS | 26,07 B | no disponible | 81,4 % | no disponible | GGUF 10,6 GB |

No se dispone en la informacion proporcionada de modelos comparables de otros autores con el mismo tamano y arquitectura; la comparativa se hace con cuantizaciones del mismo modelo base.

## Limitaciones y advertencias
- La licencia del modelo base es OOML (`license: other`), y no se han detallado sus condiciones en la informacion disponible; hay que revisar `LICENSE` antes de uso comercial o redistribucion.
- Al ser cuantizaciones, existe perdida de precision: la IQ2_XXS baja la media de 86,9 % a 83,5 %, y la Q3_K_M a 85,2 %. La Q2_K queda en 77,5 %.
- En imagen la degradacion es visible: MMMU-Pro baja de 70,0 % a 66,0 % y ChartQA de 84,0 % a 81,0 % con IQ2_XXS.
- No se indica el soporte de idiomas; ante preguntas multilingues, los resultados estan sin determinar por el autor.
- No se indica soporte de tool calling ni de agentes; no conviene asumir function calling.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El tamano maximo de contexto en llama.cpp es 1.048.576 tokens, pero hay que fijar `-c 65536` o un valor similar; no haberlo hecho provoca reservas de contexto muy grandes.
- Los resultados de velocidad medidos usan llama.cpp estandar y no estan comparados con vLLM u otros runtimes.
- El ejemplo de ejecucion se probo en Linux con Vulkan; los resultados en otro hardware pueden variar.
- Existe una version complementaria para Apple silicon (omko-ai/Inkling-2-Mini-AppleSilicon-MLX) con soporte especifico para MLX.

## Enlaces
- Repositorio GGUF: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12723: https://github.com/ggml-org/llama.cpp/releases/tag/b12723
- Pagina en LM Studio: https://lmstudio.ai/niv-omko/inkling-2-mini
- Version para Apple silicon (referenciada): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
