# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen
gemma-4-E2B-it-MLX-3bit es una cuantizacion a 3 bits del modelo instructivo google/gemma-4-E2B-it, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal que procesa texto e imagen (y audio en las variantes E2B, E4B y 12B) y que en esta version pequena esta disenada para ejecucion local en portatiles y dispositivos moviles.

El interes de esta ficha concreta esta en la agresividad de la cuantizacion: el repositorio ocupa 2,0 GB y aplica una mezcla de precisiones por grupo de capas (desde 2 bits en las proyecciones por capa hasta 8 bits en proyecciones auxiliares, con pesos de normalizacion en BF16). El autor reporta metricas de divergencia KL frente a la referencia BF16 medidas nativamente en mlx-lm, lo que permite evaluar la perdida de fidelidad antes de desplegar.

Es relevante ahora porque demuestra que un modelo de 4.628 millones de parametros con ventana de contexto de 128K y capacidades multimodales puede caber en 2 GB de pesos, habilitando inferencia local en equipos con memoria unificada limitada. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio en la variante E2B), con thinking modes configurables; detalles de capas no disponibles |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no se especifica si la variante E2B es densa o MoE) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 3 bits agregados (mezcla por capas: 2, 3, 4, 6 y 8 bits; RMSNorm y layer_scalar en BF16) |
| Idiomas soportados | mas de 140 lenguas segun la familia Gemma 4; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento
El modelo base Gemma 4 E2B es un transformer multimodal de Google DeepMind que acepta texto e imagen con relacion de aspecto y resolucion variables, y audio de forma nativa en las variantes E2B, E4B y 12B. La familia incorpora modos de razonamiento (thinking) configurables, soporte nativo del rol `system` y function calling. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: el autor describe un esquema Full-Hessian Block-OBS en dos pasadas combinado con GPTQ intra-bloque para MLX. La asignacion de precision es heterogenea: `embed_tokens` (con lm_head atado) a 6 bits con group_size 128; `embed_tokens_per_layer` a 2 bits con group_size 64 (con reduccion reportada del 48,9 % de MSE mediante L2-MSE clip y ALS); proyecciones por capa a 8 bits; proyecciones de atencion q, k, v y o a 6 bits; `down_proj` del MLP a 4 bits; y `gate_proj`/`up_proj` a 3 bits. Los pesos de RMSNorm y `layer_scalar` se mantienen en BF16.

## Capacidades
- Generacion de texto conversacional con plantilla instructiva y soporte de decodificacion greedy validada en mlx-lm.
- Razonamiento con modos de pensamiento configurables (etiquetas think), desactivables mediante `enable_thinking=False`.
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables (heredado de Gemma 4).
- Procesamiento de audio nativo en la variante E2B del modelo base.
- Soporte multilingue en mas de 140 idiomas segun la documentacion de la familia.
- Function calling nativo y capacidades agenticas orientadas a flujos autonomos.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores de Gemma, sin cifras concretas disponibles.

## Casos de uso
- Asistente conversacional local en Mac: con 2,0 GB de pesos y mlx-lm, el modelo puede ejecutarse integramente en memoria unificada de un portatil Apple Silicon, gestionando dialogos multi-turno con contexto largo de hasta 128K tokens.
- Procesamiento de documentos extensos en local: la ventana de 128K permite resumir o extraer informacion de contratos, informes o transcripciones sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Transcripcion y analisis de audio en dispositivo: al heredar el soporte de audio de E2B, puede emplearse para resumir reuniones o generar notas a partir de grabaciones en equipos con recursos limitados.
- Descripcion y clasificacion de imagenes en el borde: la entrada multimodal con resolucion variable permite tareas de etiquetado, moderacion o accesibilidad en aplicaciones de escritorio.
- Agentes con function calling en prototipado rapido: el soporte nativo de herramientas y del rol `system` facilita construir agentes multi-paso que invocan APIs locales durante el desarrollo en macOS.
- Generacion de codigo asistida en el editor: con un modelo de 4.628 millones de parametros y licencia Apache 2.0, puede integrarse en extensiones de IDE para autocompletado y explicacion de fragmentos sin coste de API.
- Evaluacion de tecnicas de cuantizacion: las metricas KL y de top-1 publicadas lo convierten en un caso de referencia para comparar esquemas de cuantizacion MLX frente a las variantes de 4 y 8 bits del mismo autor.

## Benchmarks y rendimiento
Metricas de fidelidad frente a la referencia BF16, medidas en mlx-lm sobre WikiText-2 (80x512), chat en texto plano (38x512) y prosa reservada (40x512). La comprobacion de respuestas usa decodificacion greedy con `enable_thinking=False` y una referencia BF16 de 6/7.

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % | 6/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: aproximadamente 2 GB solo para los pesos; con cache KV para contextos largos la cifra crece de forma proporcional a la longitud de secuencia y no se ha publicado un calculo concreto.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3 y M4); no es directamente compatible con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en el ecosistema NVIDIA requeriria conversion a otro formato.
- Opciones de despliegue: mlx-lm mediante `mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-3bit`; otros runners (llama.cpp, vLLM, Ollama, TGI) no estan soportados de forma nativa para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Formato |
|---|---:|---|---:|---|---|
| Xylolabs gemma-4-E2B-it-MLX-3bit | 4.628 M | 128K | 2,0 GB | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-E2B-it-MLX-4bit | 4.628 M | 128K | 3,2 GB | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-E2B-it-MLX-8bit | 4.628 M | 128K | 4,9 GB | Apache 2.0 | MLX safetensors |
| google/gemma-4-E2B-it (BF16) | 4.628 M | 128K | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo autor porque no se dispone de datos de fidelidad ni de rendimiento de modelos alternativos de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 3 bits degrada notablemente la fidelidad: la divergencia KL en WikiText-2 (0,489960) es casi ocho veces mayor que la de la variante de 4 bits y la concordancia top-1 cae al 73,08 %.
- El autor posiciona esta variante explicitamente para entornos con memoria limitada ("below 4.5 bits per weight: for memory-limited use"), lo que sugiere que no es la opcion recomendada cuando la precision es prioritaria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede amplificarlo en tareas de razonamiento largo.
- No se dispone de informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni evaluaciones de seguridad del modelo base.
- La lista concreta de idiomas soportados no esta disponible, solo la cifra global de la familia (mas de 140).
- La licencia del repositorio es Apache 2.0, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo original.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni CUDA publicados en este repositorio.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de las metricas reportadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit del autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 8-bit del autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Benchmarks completos del autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
