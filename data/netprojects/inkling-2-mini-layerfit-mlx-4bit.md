# netprojects/Inkling-2-Mini-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Inkling 2 Mini de Thinking Machines, optimizada especificamente para Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura "looped": 26,4B parametros totales, aproximadamente 3,4B activos por token, 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token), y una ventana de contexto de hasta 1M de tokens con entrada de texto e imagen.

El trabajo de cuantizacion lo firma netprojects y utiliza su metodo LayerFit, que asigna formato y numero de bits por grupo de capas midiendo el impacto de cada decision sobre la salida del modelo, en lugar de aplicar una receta uniforme. El resultado ocupa 16,5 GB (mas 0,64 GB del borrador de decodificacion especulativa DSpark) y conserva el 98,6% de coincidencia de siguiente token con la implementacion de referencia de Thinking Machines, con una KL media de 0,0023 frente a 0,0291 de una cuantizacion 4-bit plana del mismo tamano.

Su relevancia practica es que permite ejecutar un modelo MoE de 26,4B con vision y contexto de hasta 1M en Macs de 32-48 GB usando MLX-VLM estandar, con tool calling funcional y decodificacion especulativa incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas ("looped"): 24 capas, las 12 centrales se ejecutan 3 veces (48 pasadas por token) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit LayerFit (receta mixta por capa): expertos enrutados de capas 0-19 en NVFP4 nativo sin cambios; expertos de capas 20-23 en 5 o 6 bits afines (grupo 64); atencion, embeddings y capa de salida en 8 bits; encoder de vision en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), incluye borrador MTP `mtp.safetensors` de 0,64 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped" de Thinking Machines: 24 capas en las que las doce centrales se recorren tres veces, lo que da 48 pasadas de capa por token con solo 24 capas fisicas. De los 26,4B de parametros, unos 3,4B estan activos por token gracias al enrutado disperso de expertos. El modelo acepta texto e imagen y soporta contextos de hasta 1M de tokens.

La cuantizacion de netprojects se basa en LayerFit, una busqueda de receta por capa que mide cuanto cambia la salida del modelo con cada eleccion de formato y bits, y concentra el presupuesto de precision donde mas importa. En esta build, los expertos enrutados de las capas 0-19 se mantienen byte a byte en el NVFP4 original (sin error anadido), los de las capas 20-23 pasan a 5-6 bits afines, y atencion, embeddings y capa de salida quedan en 8 bits. El encoder de vision se cuantiza a 4 bits. Ademas se incluye el borrador de decodificacion especulativa DSpark (`mtp.safetensors`) para acelerar la generacion. La receta completa por capa esta en `quant-recipe.json` del repositorio. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen (pipeline image-text-to-text) con encoder de vision incluido.
- Contexto de hasta 1M tokens, adecuado para documentos largos y conversaciones extensas.
- Tool calling / function calling: funciona con MLX-VLM 0.8.1 o superior desde PyPI.
- Decodificacion especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), con el runtime opcional inkling2-mlx v0.2.9 para decodificacion mas rapida.
- Razonamiento matematico: 48/50 en GSM8K (50 preguntas) segun la evaluacion del autor de la cuantizacion.
- Capacidades multilingues: no disponible (no se detallan idiomas).
- Compatible con LM Studio y con el ecosistema MLX en Apple Silicon.

## Casos de uso

- Asistente local en Mac para analisis de documentos largos: con hasta 1M tokens de contexto, el modelo puede ingerir informes, contratos o bases de codigo extensas y responder preguntas sobre ellas sin trocear el contenido, todo en local.
- Atencion al cliente automatizada: conversaciones multi-turno con memoria larga y tool calling para consultar sistemas internos, ejecutandose en hardware Apple Silicon sin depender de la nube.
- Analisis de imagenes y documentos escaneados: el encoder de vision permite extraer informacion de capturas, formularios o diagramas y combinarla con razonamiento textual en el mismo prompt.
- Generacion de codigo asistida en el IDE: el soporte de tool calling y la integracion con MLX-VLM permiten conectarlo a agentes de edicion de codigo que invocan funciones y ejecutan pasos encadenados.
- Prototipado de agentes multi-paso en local: la combinacion de MoE con 3,4B activos y decodificacion especulativa DSpark reduce el coste por token, lo que hace viable iterar sobre flujos de agentes en una maquina de 32-48 GB.
- Investigacion sobre cuantizacion y evaluacion de modelos: el repositorio publica la receta por capa (`quant-recipe.json`), metricas KL frente al modelo original y comparativas entre builds de 2, 2.5, 3, 4 y 4/8 bits, lo que lo convierte en una referencia reproducible para estudiar cuantizacion mixta.
- Despliegue de chat multimodal en LM Studio: al cargar en stock MLX-VLM, se puede usar como backend conversacional con vision en estaciones de trabajo Mac.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (comparados con la implementacion de referencia de Thinking Machines en Transformers sobre los pesos originales):

| Build | Tamano | Coincidencia de siguiente token | KL vs referencia | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit (minimo error, 64 GB+) | 19,5 GB + 0,64 GB draft | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB draft | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5-bit | 10,8 GB + 0,64 GB draft | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2-bit (16 GB Macs) | 9,5 GB + 0,64 GB draft | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| LayerFit 4-bit (esta build) | 16,5 GB + 0,64 GB draft | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Comparativa a igual tamano (16,5 GB) frente a una cuantizacion 4-bit plana:

| Build | Coincidencia de siguiente token | KL vs referencia |
|---|---|---|
| 4-bit plana, 16,5 GB | 95,9% | 0,0291 |
| LayerFit 4-bit, 16,5 GB | 98,6% | 0,0023 (92% menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida por el autor: 23,6 GB con un prompt de 8K tokens para esta build de 16,5 GB.
- Macs recomendados segun el autor: 32 GB y 48 GB (la build mas rapida); 64 GB o mas para la build 4/8-bit de menor error (19,5 GB, 27,8 GB de pico).
- No cabe en Macs de 16 GB en esta build; para 16 GB existe la variante 2-bit (9,5 GB, 17,05 GB de pico) y para 24 GB la 2.5-bit (10,8 GB, 18,25 GB de pico).
- El autor recomienda que la descarga no supere el 60% de la memoria del equipo; para 16 GB sugiere ajustar `sudo sysctl iogpu.wired_limit_mb=12800` (efectivo hasta reiniciar).
- Despliegue: MLX-VLM 0.8.1 o superior desde PyPI (tool calling incluido), runtime opcional inkling2-mlx v0.2.9 para decodificacion especulativa, y LM Studio.
- GPU CUDA (A100, H100, RTX 4090) y backends como vLLM, llama.cpp u Ollama: no disponibles para este formato MLX; estan orientados a Apple Silicon.
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-4bit (esta build) | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX (Apple Silicon), 16,5 GB |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Pesos originales en Transformers; sin cuantizar |
| netprojects/Inkling-2-Mini-MLX-4-8bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX, 19,5 GB; menor error (KL 0,0018) pero requiere 64 GB+ |
| netprojects/Inkling-2-Mini-LayerFit-MLX-3bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX, 14,1 GB; menor huella, KL 0,0157 |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce error respecto al modelo original: KL media de 0,0023 y 98,6% de coincidencia de siguiente token, lo que implica divergencias en generaciones largas.
- La build esta pensada exclusivamente para Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA/AMD ni con vLLM, llama.cpp u Ollama.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio fue reemplazado por una nueva build LayerFit v0.7 el 29 de noviembre de 2026, por lo que los hashes y resultados pueden variar respecto a versiones anteriores.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas de entrenamiento del modelo base.
- El contexto de 1M tokens es el maximo teorico del modelo base; la memoria pico medida corresponde a prompts de 8K tokens, y prompts mucho mas largos requieren mas RAM.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Thinking Machines.
- El borrador especulativo DSpark anade 0,64 GB y requiere el runtime inkling2-mlx para aprovecharse; con MLX-VLM estandar funciona sin el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build 4/8-bit (minimo error): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 2-bit para 16 GB: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Otros modelos de netprojects para Mac: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
