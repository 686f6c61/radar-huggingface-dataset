# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen
Inkling-2-Mini-llama_cpp-GGUF es el repositorio de builds cuantizados en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicado por omko-ai. Se trata de un modelo de razonamiento de 26.070.385.152 parámetros (26B) que el autor describe como "26B-parameter reasoning model", adaptado para su ejecución en llama.cpp estándar con cuantizaciones muy agresivas de 2 y 3 bits (IQ2_XXS, Q2_K y Q3_K_M). El objetivo concreto es hacer viable un modelo de razonamiento de 26B en GPU de consumo de 16 GB y 24 GB, sacrificando el mínimo de precisión posible frente al modelo original.

La relevancia inmediata es la eficiencia de la cuantización: sobre una media de seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6), el build Omko IQ2_XXS de 10,1 GB alcanza un 83,5% de precisión frente al 86,9% del modelo original de 20,2 GB, y el Omko Q3_K_M de 14,5 GB llega al 85,2%. Con 65.536 tokens de contexto y el codificador de imagen, los builds IQ2_XXS y Q2_K caben en una GPU de 16 GB, según las notas del autor.

El modelo base es multimodal (texto e imagen), con una longitud máxima de contexto de 1.048.576 tokens según la configuración por defecto que menciona la model card, y se distribuye con licencia OOML (license_name: ooml, con enlace a LICENSE en el repositorio). El repositorio acumula 22.550 descargas y 27 likes desde su creación el 22 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de razonamiento multimodal, texto e imagen) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens recomendados en los comandos del autor; el modelo soporta hasta 1.048.576 tokens según la nota sobre el dimensionado por defecto de llama.cpp |
| Tipos de cuantizacion | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); codificador de imagen mmproj en Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license: other, license_name: ooml) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini mas alla de su condicion de modelo de razonamiento multimodal de 26B parametros con soporte de texto e imagen. El repositorio documenta el proceso de cuantizacion, no el entrenamiento: los pesos originales se convierten a GGUF mediante una receta propia denominada "Omko Fit v1", con tres variantes de baja precision (IQ2_XXS, Q2_K y Q3_K_M) y un codificador de imagen mmproj en Q8_0 procedente de ggml-org sin modificar.

El autor indica que todas las mediciones de precision se realizaron con top-k desactivado (`--top-k 0`), mientras que los archivos y los comandos publicados usan `--top-k 50`, ajuste que no ha sido evaluado. La temperatura recomendada es 1,0, que segun la model card corresponde al ajuste propio del modelo original. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles y otros idiomas no especificados, con pipeline de text-generation y etiqueta "conversational".
- Razonamiento de tipo reasoning: el modelo base se presenta explicitamente como reasoning model y los benchmarks evaluados (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT, LiveCodeBench v6) corresponden a razonamiento cientifico, matematico y de codigo.
- Procesamiento de imagen: el repositorio incluye un codificador de imagen separado (mmproj-Inkling-2-Mini-Q8_0.gguf, 0,35 GB) para entrada multimodal.
- Contexto largo: los comandos del autor fijan `-c 65536`, y el modelo admite hasta 1.048.576 tokens en la configuracion maxima de llama.cpp.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere despliegue mediante APIs compatibles con el formato de Hugging Face.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Razonamiento matematico y cientifico en local: el modelo obtiene resultados medidos en AIME 2025, HMMT February 2025, HMMT February 2026 y GPQA Diamond, por lo que puede emplearse para resolver problemas de competicion y preguntas de posgrado en una GPU de 16 GB con el build IQ2_XXS o Q2_K.
- Generacion y revision de codigo asistida: la evaluacion en LiveCodeBench v6 respalda su uso en tareas de programacion; puede integrarse en editores o pipelines mediante llama-server con API compatible con OpenAI.
- Analisis de documentos e imagenes en un flujo de chat: el codificador de imagen mmproj permite pasar imagenes junto con texto a llama-cli o llama-server, util para extraer informacion de capturas, diagramas o paginas escaneadas.
- Asistente conversacional de contexto largo: con 65.536 tokens configurados y hasta 1.048.576 en el maximo del modelo, es adecuado para conversaciones multi-turno sobre documentos extensos o historiales largos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el build Q3_K_M de 14,5 GB cabe en una GPU de 24 GB y el IQ2_XXS de 10,1 GB en una de 16 GB, lo que permite ejecutar un modelo de 26B en hardware de consumo o profesional de gama media.
- Servicio local compatible con OpenAI: llama-server expone una API OpenAI-compatible en el puerto 8080, lo que facilita sustituir llamadas a APIs en la nube en prototipos y herramientas internas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica curvas de precision frente a tamano para nueve builds, util como referencia para decidir el equilibrio entre memoria y calidad en produccion.

## Benchmarks y rendimiento
La model card publica la precision media de seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6) medida con `--top-k 0`. No se desglosan resultados por benchmark.

| Build | Tamano (GB) | Precision media (%) |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 |
| Omko Q2_K | 9,1 | 77,5 |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 |
| Omko IQ2_XXS | 10,1 | 83,5 |
| bartowski IQ2_XXS | 10,3 | 81,4 |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 |
| ISTA IQ3_XXS | 10,6 | 81,4 |
| Omko Q3_K_M | 14,5 | 85,2 |
| bartowski Q3_K_M | 14,5 | 82,8 |
| Modelo original | 20,2 | 86,9 |

## Requisitos de hardware
- VRAM estimada en llama-server tras un prompt de 62.536 tokens y una imagen, medido por el autor en una NVIDIA RTX PRO 6000 Blackwell (96 GB): Omko Q2_K 12,3 GiB, Omko IQ2_XXS 13,0 GiB, Omko Q3_K_M 17,1 GiB.
- Segun el autor, con contexto de 65.536 tokens y el codificador de imagen, Omko IQ2_XXS y Omko Q2_K caben en una GPU de 16 GB, y Omko Q3_K_M en una de 24 GB.
- GPU recomendadas: no se enumeran modelos concretos aparte de la RTX PRO 6000 Blackwell usada para las mediciones; el autor indica compatibilidad con CUDA y Vulkan en Linux y con Apple silicon en macOS.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB para IQ2_XXS y Q2_K y de 24 GB para Q3_K_M, segun las notas del autor.
- Opciones de despliegue: llama.cpp build b12672 o superior (el autor recomienda b13648), llama-cli, llama-server con API OpenAI-compatible, Ollama 0.40.25 o superior y LM Studio con runtime llama.cpp 2.89.0 (build b13489) o superior.
- Ajuste de memoria: `-ub 64` ahorra aproximadamente 8 GiB en Mac; en GPU NVIDIA con build CUDA recomienda omitirlo, ya que los prompts largos se leen el doble de rapido por unos 0,35 GiB adicionales.
- Latencia y throughput: no se publican cifras concretas; el autor remite a `llama-bench -p 64 -n 256` y a la linea `tg256` para medir la velocidad de generacion.
- Advertencia de estabilidad: con Vulkan, una de cada 14 ejecuciones de llama-bench con Omko Q2_K fallo sin causa identificada.

## Comparativa con modelos similares
Comparativa limitada a los builds del mismo modelo base y tamano, segun los datos publicados por el autor:

| Build | Tamano (GB) | Precision media (%) |
|---|---|---|
| Omko IQ2_XXS | 10,1 | 83,5 |
| bartowski IQ2_XXS | 10,3 | 81,4 |
| ISTA IQ3_XXS | 10,6 | 81,4 |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 |
| Omko Q2_K | 9,1 | 77,5 |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 |
| Omko Q3_K_M | 14,5 | 85,2 |
| bartowski Q3_K_M | 14,5 | 82,8 |

Todos comparten modelo base, contexto maximo y licencia del modelo original, con la excepcion de que la licencia aplicada en este repositorio es OOML. Modelos comparables de otros desarrolladores con 26B parametros y capacidades de razonamiento comparables: no disponible.

## Limitaciones y advertencias
- La cuantizacion introduce perdida de precision medible: el mejor build Omko IQ2_XXS queda en 83,5% frente al 86,9% del modelo original, y Omko Q3_K_M en 85,2%. El build Q2_K, mas pequeno, baja hasta 77,5%.
- Las metricas publicadas corresponden a top-k desactivado (`--top-k 0`); los comandos y archivos distribuidos usan `--top-k 50`, combinacion que el autor no ha evaluado.
- No se documentan idiomas soportados, sesgos, tasa de alucinacion ni datos de entrenamiento; no disponible.
- Restricciones de licencia: la licencia OOML no se detalla en la informacion proporcionada; debe consultarse el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El contexto por defecto de llama.cpp se dimensiona al maximo del modelo (1.048.576 tokens) si no se especifica `-c 65536`, lo que puede agotar la memoria disponible.
- Se ha observado un fallo intermitente en Vulkan con el build Q2_K (1 de 14 ejecuciones de llama-bench) sin causa conocida.
- La compatibilidad requiere versiones recientes del runtime: llama.cpp b12672 o superior, Ollama 0.40.25 o superior y LM Studio con runtime 2.89.0 o superior.

## Enlaces
- Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13648: https://github.com/ggml-org/llama.cpp/releases/tag/b13648
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Pagina en LM Studio: https://lmstudio.ai/niv-omko/inkling-2-mini
