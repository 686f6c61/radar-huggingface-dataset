# omko-ai/Qwen3.5-4B-llama_cpp-GGUF

## Resumen

omko-ai/Qwen3.5-4B-llama_cpp-GGUF es una cuantizacion GGUF en 3 bits del modelo Qwen3.5-4B de Qwen, empaquetada por Omko para su ejecucion en llama.cpp. El modelo base es un modelo de razonamiento de 4.205.751.296 parametros con entrada de texto e imagen y una ventana de contexto de hasta 262.144 tokens, segun la model card. El artefacto publicado ocupa 2,6 GB en el repositorio e incluye el fichero de pesos cuantizado (1,9 GB, formato IQ3_XXS) y un codificador de vision en F16 de 0,7 GB.

La relevancia de esta build reside en su eficiencia: segun las mediciones del autor, Omko IQ3_XXS obtiene un 92,2% de coincidencia en el siguiente token con el modelo original BF16 y un KLD medio de 0,052 sobre 106.008 tokens evaluados, frente a un 89,2% y 0,099 de la build mas cercana en tamano (Unsloth UD-IQ3_XXS). Con un pico de 7,7 GiB, el autor indica que cabe en una GPU de 12 GB manteniendo los 131.072 tokens de contexto y el codificador de vision.

La licencia del artefacto es la Omko Open Model License (OOML) v1.0, mientras que el modelo base se distribuye bajo Apache 2.0. El modelo se publica con pipeline image-text-to-text y es compatible con endpoints de inferencia tipo OpenAI a traves de llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de razonamiento; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en configuracion recomendada; el modelo admite hasta 262.144 tokens |
| Tipos de cuantizacion | IQ3_XXS (3 bits) para los pesos; codificador de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | OOML v1.0 (Omko Open Model License) para esta build; Apache 2.0 para el modelo base |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B: no se especifica si emplea atencion estandar, atencion lineal, SSM o una combinacion hibrida, ni se documentan el numero de capas, cabezas de atencion o dimensiones del modelo. Tampoco se aportan datos sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Lo que si documenta la model card es el proceso de cuantizacion: Omko aplica una receta propia denominada "Omko Fit" para producir la build IQ3_XXS, y evalua la fidelidad de la cuantizacion comparando cada build con el modelo original BF16 sobre 106.008 tokens generados a partir de 60 prompts de chat publico, codigo, uso de herramientas, matematicas y multilingue. La metrica de coincidencia en el siguiente token y el KLD medio se calculan sobre los 1.024 tokens mas probables del modelo original. La model card indica que la build no incluye MTP (multi-token prediction) y que el runtime requiere llama.cpp build b13489 o superior.

## Capacidades

- Generacion de texto conversacional en formato chat, con etiquetas think para el modo de razonamiento del modelo base.
- Razonamiento multi-paso y resolucion de problemas, segun la descripcion del modelo base como "reasoning model".
- Entrada de imagen mediante el codificador de vision incluido (mmproj en F16), con pipeline image-text-to-text.
- Uso de herramientas y function calling, inferido de que los prompts de evaluacion incluyen "tool-use" y de la compatibilidad con la API OpenAI de llama-server.
- Capacidades multilingues: los prompts de evaluacion incluyen datos multilingues, aunque no se detalla la lista de idiomas soportados.
- Contexto largo de hasta 262.144 tokens, con 131.072 tokens recomendados en una GPU de 12 GB.
- Integracion con agentes y aplicaciones mediante la API compatible con OpenAI en `http://localhost:8080/v1`.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con un pico de 7,7 GiB, el modelo cabe en una GPU consumer de 12 GB y permite desplegar un chatbot con contexto de 131.072 tokens sin depender de servicios en la nube.
- Analisis de documentos extensos: la ventana de hasta 262.144 tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada, manteniendo coherencia entre secciones.
- Procesamiento de imagenes con texto asociado: el codificador de vision en F16 habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Generacion y revision de codigo en entornos con recursos limitados: la build cuantizada permite ejecutar un modelo de 4B con capacidades de codigo en portatiles o estaciones de trabajo sin GPU dedicada de gama alta, usando llama.cpp sobre CPU o Vulkan.
- Agentes con uso de herramientas: la compatibilidad con la API OpenAI de llama-server facilita conectar el modelo a frameworks de agentes que requieran function calling y razonamiento multi-paso.
- Evaluacion e investigacion de cuantizacion: la model card publica metricas de fidelidad (coincidencia de siguiente token y KLD) frente a otras builds, lo que resulta util para estudiar el impacto de la cuantizacion en modelos de razonamiento.
- Despliegue en entornos air-gapped: al ejecutarse integramente con llama.cpp y pesos GGUF locales, el modelo puede operar sin conexion a internet en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son las metricas de fidelidad de la cuantizacion frente al modelo original BF16:

| Build | Tamano (GB) | Coincidencia siguiente token | KLD medio |
|---|---|---|---|
| AtomicChat Q2_K | 1,92 | 85,4% | 0,185 |
| ISTA Q2_K_XL | 1,94 | 89,0% | 0,105 |
| Unsloth UD-Q2_K_XL | 1,94 | 87,0% | 0,145 |
| Omko IQ3_XXS (esta build) | 1,95 | 92,2% | 0,052 |
| Unsloth UD-IQ3_XXS | 1,95 | 89,2% | 0,099 |
| bartowski IQ2_M | 1,95 | 85,7% | 0,176 |

Las metricas se midieron sobre 106.008 tokens con el mismo build de llama.cpp y los mismos ajustes para todas las builds. La model card advierte que el KLD depende del texto evaluado y que las comparaciones deben hacerse dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada: pico de 7,7 GiB en GPU de 12 GB con contexto de 131.072 tokens, codificador de vision incluido y sin MTP, segun el autor.
- GPU recomendadas: el autor verifico el funcionamiento en NVIDIA RTX PRO 6000 Blackwell (96 GB) con CUDA; la build esta disenada para caber en cualquier GPU de 12 GB o superior.
- GPU consumer: si, cabe en GPUs de 12 GB (por ejemplo, gama RTX xx70/xx80 con 12 GB o mas) y en GPUs integradas o CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp build b13489 o superior, con llama-server para exponer una API compatible con OpenAI; soporte de CUDA y Vulkan (se mencionan builds `ubuntu-vulkan-x64` y `win-vulkan-x64`).
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo.
- Almacenamiento: 2,6 GB para el repositorio completo (1,9 GB de pesos IQ3_XXS y 0,7 GB del codificador de vision F16).

## Comparativa con modelos similares

La comparativa disponible se limita a otras builds cuantizadas del mismo modelo base Qwen3.5-4B, ya que no se proporcionan datos de modelos alternativos de otros desarrolladores:

| Build | Tamano | Coincidencia siguiente token | KLD medio | Licencia |
|---|---|---|---|---|
| Omko IQ3_XXS | 1,95 GB | 92,2% | 0,052 | OOML v1.0 |
| Unsloth UD-IQ3_XXS | 1,95 GB | 89,2% | 0,099 | no disponible |
| ISTA Q2_K_XL | 1,94 GB | 89,0% | 0,105 | no disponible |
| Unsloth UD-Q2_K_XL | 1,94 GB | 87,0% | 0,145 | no disponible |
| bartowski IQ2_M | 1,95 GB | 85,7% | 0,176 | no disponible |
| AtomicChat Q2_K | 1,92 GB | 85,4% | 0,185 | no disponible |

El modelo original Qwen/Qwen3.5-4B (BF16, Apache 2.0) sirve como referencia de calidad, pero no se dispone de una comparativa con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion respecto al modelo original: incluso la mejor build evaluada mantiene un 92,2% de coincidencia en el siguiente token, lo que implica un 7,8% de divergencia en la prediccion.
- La licencia OOML v1.0 es una licencia propia del autor; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el fichero LICENSE y NOTICE antes de usarla en produccion.
- El modelo base se distribuye bajo Apache 2.0, pero la build cuantizada cambia la licencia a OOML; conviene verificar la compatibilidad de ambas en el uso previsto.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones por idioma del modelo base en la informacion proporcionada.
- La build no incluye MTP (multi-token prediction), lo que puede afectar al rendimiento de decodificacion especulativa frente a otras variantes.
- Requiere llama.cpp build b13489 o superior; versiones anteriores pueden no cargar correctamente los ficheros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre esta build concreta.
- No se especifican los idiomas soportados, aunque la evaluacion incluyo prompts multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/Qwen3.5-4B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta de cuantizacion (Omko Fit): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Organizacion Omko en Hugging Face: https://huggingface.co/omko-ai
- Sitio web de Omko: https://omko.ai
