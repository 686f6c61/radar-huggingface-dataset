# pratikgx/Inkling-2-Mini-Base-MLX-4bit

## Resumen

Inkling 2 Mini Base MLX 4-bit es una conversión cuantizada del modelo base `thinkingmachines/Inkling-2-Mini-Base`, desarrollado por Thinking Machines Lab y publicado el 11 de diciembre de 2026 bajo licencia Apache 2.0. La conversión la firma el usuario `pratikgx` y está pensada para ejecutarse en Apple Silicon mediante la librería MLX. Se trata de un modelo multimodal (entrada de texto e imagen, salida de texto) con arquitectura de mezcla de expertos (MoE), 26.388.559.360 parámetros totales y 5.400 millones de parámetros activos según la model card original, con entrenamiento declarado hasta 512K tokens de contexto.

El interés de esta ficha radica en que es una cuantización híbrida poco habitual: conserva los pesos de los expertos enrutados en NVFP4 (4 bits, grupo de 16) tal y como vienen del checkpoint oficial, y solo recuantiza los 178 módulos restantes (proyecciones de atención, embeddings y capas no expertas) con cuantización afín de 4 bits y grupo de 64. El resultado son 17,31 GB en disco y una media declarada de 5,247 bits por peso, lo que permite cargar un modelo de 26,4B en una máquina con 64 GB de memoria unificada.

Es un modelo **base**, sin ajuste conversacional ni modo de razonamiento, orientado a investigación, fine-tuning y exploración de modelos base. No debe usarse como chatbot sin un ajuste posterior; para uso asistencial el autor original recomienda `Inkling-2-Mini`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), `model_type` `inkling2_loop`; multimodal texto+imagen |
| Parametros totales | 26.388.559.360 (26,4B) |
| Parametros activos | 5,4B (según model card del modelo base) |
| Longitud de contexto | Entrenamiento hasta 512K tokens; probado en esta conversión hasta 128K |
| Tipos de cuantizacion | Híbrida: expertos enrutados en NVFP4 (4 bits, grupo 16) + 178 módulos en afín 4 bits (grupo 64); media 5,247 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); repo de 17,3 GB (17.334.725.211 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos y un `model_type` específico denominado `inkling2_loop`, que requiere una versión de `mlx-lm` con soporte explícito (0.32.3.dev28 o superior; la 0.32.2 no lo reconoce). El checkpoint oficial ya distribuye los pesos de los expertos enrutados en NVFP4 con grupo de 16, un formato de cuantización de 4 bits orientado a hardware Blackwell. La conversión aquí descrita respeta esos pesos y solo aplica cuantización afín de 4 bits con grupo de 64 a las proyecciones de atención, embeddings y demás capas no expertas, lo que explica la media de 5,247 bits por peso en lugar de los 4 bits nominales.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card original solo indica que es un modelo preentrenado base con entrenamiento hasta 512K de contexto y capacidades multimodales. La conversión se realizó con `mlx_lm.convert` en aproximadamente 5 segundos sobre un Mac mini M5 Pro de 64 GB, un dato que sugiere que el proceso es puramente de recuantización de pesos y no requiere cómputo significativo.

## Capacidades

- Generación de texto por completación: al ser un modelo base, se invoca con texto crudo y sin plantilla de chat (flag `--ignore-chat-template` en `mlx-lm`).
- Razonamiento matemático few-shot: la model card reporta 18/20 en un test de tres ejemplos resueltos seguidos de 20 problemas.
- Generación de código: 10/10 en completación de 10 funciones tras restaurar un espacio inicial que el detokenizador en streaming de MLX elimina de la primera línea.
- Completación factual: 8/8 en ocho prompts de hechos.
- Recuperación de información en contexto largo (needle recall): 5/5 a 16K y 5/5 a 32K, con cinco profundidades cada uno.
- Multimodalidad declarada (texto e imagen de entrada, texto de salida), aunque esta conversión solo se probó con texto.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking mode): no, es un modelo base sin ajuste conversacional.

## Casos de uso

- Investigación sobre modelos base: sirve para estudiar el comportamiento de un MoE de 26,4B con 5,4B activos en completación de texto sin sesgo conversacional, útil para analizar capacidades emergentes antes de un ajuste.
- Fine-tuning sobre Apple Silicon: al ser una conversión MLX de 17,3 GB, se puede cargar y ajustar en un Mac con 64 GB de memoria unificada, lo que abarata la experimentación frente a clústeres de GPU.
- Evaluación de cuantizaciones híbridas: el esquema NVFP4 + afín 4 bits permite comparar la degradación de un modelo con expertos ya cuantizados frente a cuantizaciones uniformes, como hace el autor con su conversión de 8 bits y un GGUF Q4_K_M.
- Completación de código en local: con 10/10 en funciones y 39,39 tok/s a contexto 512, encaja en asistentes de autocompletado offline para entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con needle recall perfecto a 32K y contexto probado hasta 128K, puede usarse para extracción de información en contratos o informes extensos, aunque con latencia alta (258 s hasta el primer token a 128K).
- Prototipado de pipelines multimodales: aunque esta conversión solo se validó con texto, el modelo base declara entrada de imagen, lo que permite experimentar con tareas visión-lenguaje tras un ajuste específico.
- Benchmarking de hardware: el conjunto de datos de rendimiento publicado (tok/s, memoria pico, TTFT por longitud de contexto) sirve como referencia reproducible para comparar Mac mini M5 Pro con otras plataformas.

## Benchmarks y rendimiento

Rendimiento medido el 11 de diciembre de 2026 en un Mac mini M5 Pro de 64 GB (macOS 27.2.1, alimentación por corriente), completación cruda greedy con 256 tokens generados; mediana de 3 ejecuciones tras un calentamiento descartado, salvo 64K y 128K que son ejecuciones únicas.

| Contexto | Prompt tok/s | Generación tok/s | Tiempo al primer token | Memoria pico MLX (GB) |
|---|---:|---:|---:|---:|
| 512 | 928,3 | 39,39 | 0,552 s | 18,77 |
| 4K | 1114,1 | 38,02 | 3,678 s | 20,66 |
| 16K | 990,1 | 35,93 | 16,550 s | 21,04 |
| 32K | 894,2 | 32,72 | 36,646 s | 21,58 |
| 64K | 714,7 | 27,40 | 91,706 s | 22,67 |
| 128K | 508,0 | 20,44 | 258,004 s | 25,01 |

Comparativa de velocidad a contexto 512 en la misma sesión: 39,39 tok/s para esta conversión, 31,77 tok/s para los pesos oficiales en MLX y 34,54 tok/s para un GGUF Q4_K_M en llama.cpp. El autor advierte que las cuantizaciones difieren entre motores, por lo que no es una comparación pura de motor.

Pruebas de cordura de completación (no son un ranking de calidad):

| Prueba | Resultado |
|---|---|
| Matemáticas few-shot (3 ejemplos, 20 problemas) | 18/20 |
| Completación de código (10 funciones) | 10/10 tras restaurar 1 espacio inicial |
| Completación factual (8 prompts) | 8/8 |
| Needle recall a 16K (5 profundidades) | 5/5 |
| Needle recall a 32K (5 profundidades) | 5/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 18,8 GB de pico a contexto 512 y 25,0 GB a 128K según las mediciones en MLX; el repo ocupa 17,3 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB (probado en M5 Pro); no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 32 GB de memoria unificada, aunque el autor solo validó 64 GB. En GPUs NVIDIA de consumo no hay soporte MLX nativo.
- Opciones de despliegue: `mlx-lm` 0.32.3.dev28 o superior (obligatorio por el `model_type` `inkling2_loop`); el autor menciona además un GGUF Q4_K_M ejecutable en llama.cpp, aunque no forma parte de este repo.
- Latencia y throughput: 39,39 tok/s a contexto 512 y 20,44 tok/s a 128K; tiempo al primer token de 0,552 s a 512 y 258 s a 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pratikgx/Inkling-2-Mini-Base-MLX-4bit (esta ficha) | 26,4B | 5,4B | 512K entrenamiento | Apache 2.0 | MLX, safetensors |
| pratikgx/Inkling-2-Mini-Base-MLX-8bit | 26,4B | 5,4B | 512K entrenamiento | Apache 2.0 | MLX, safetensors |
| thinkingmachines/Inkling-2-Mini-Base | 26,4B | 5,4B | 512K entrenamiento | Apache 2.0 | Pesos oficiales |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Ajustado para asistente |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la velocidad a contexto 512 citada en la sección anterior (39,39 tok/s esta conversión, 31,77 tok/s pesos oficiales en MLX, 34,54 tok/s GGUF Q4_K_M).

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional ni modo de razonamiento: no debe desplegarse como chatbot sin un fine-tuning previo.
- La multimodalidad está declarada en el modelo original, pero esta conversión solo se probó con texto; el comportamiento con imágenes no está validado.
- El detokenizador en streaming de MLX elimina un espacio inicial en la primera línea de las completaciones de código, lo que puede romper la syntaxis si no se corrige en postproceso.
- Requiere una versión concreta de `mlx-lm` (0.32.3.dev28 o superior); versiones anteriores no cargan el `model_type` `inkling2_loop`.
- La latencia a contextos largos es elevada: 258 s hasta el primer token a 128K, lo que desaconseja su uso interactivo con ventanas muy grandes.
- No hay información sobre sesgos, tasa de alucinación ni cobertura idiomática; deben evaluarse empíricamente antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo de Thinking Machines Lab conviene revisar los términos del modelo original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-4bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Conversión hermana de 8 bits: https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-8bit
- Modelo ajustado para asistente: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de benchmarks en M5 Pro: https://huggingface.co/datasets/pratikgx/inkling-2-mini-base-m5-pro-mac-mini-bench
- Nota de campo del autor: https://github.com/pratikgx/local-ai-field-notes/blob/main/notes/2026-12-11-inkling-2-mini-base.md
