# Xylolabs/GLM-5.4-NVFP4

## Resumen
GLM-5.4-NVFP4 es una cuantización en formato NVFP4 (4 bits de coma flotante nativo de NVIDIA) de GLM-5.4-BF16, el modelo insignia de Z.ai desarrollado sobre la arquitectura Loop Transformer. La cuantización la ha publicado Xylolabs con el objetivo de reducir el espacio en disco del checkpoint original de 1.508 GB a 466,1 GB (un 69% menos), manteniendo una divergencia KL de 0,0216 frente al modelo BF16 en respuestas con razonamiento y un 96,3% de coincidencia Top-1.

El modelo subyacente tiene 754.000 millones de parámetros y ejecuta 28 de sus 78 capas dos veces por token, lo que le permite alcanzar niveles de inteligencia comparables a modelos de 2-3 billones de parámetros según su autor. Es multimodal (texto e imagen) y está orientado a razonamiento, generación de código y uso como agente.

Su relevancia ahora radica en que permite servir un modelo frontier de más de 750.000 millones de parámetros en una sola máquina con cuatro NVIDIA H200 (109,2 GiB de pesos por GPU), con 142.662 tokens de contexto efectivo utilizables tras cargar los pesos, e integración con tool calling y thinking mode en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (MoE con 78 capas, 28 de ellas ejecutadas dos veces por token) |
| Parametros totales | 754.000 millones (dato del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 142.662 tokens disponibles tras cargar los pesos en 4x H200; configuración de servicio con --max-model-len 131072 |
| Tipos de cuantizacion | NVFP4 (4 bits de coma flotante, modelo ya cuantizado; solo se distribuye la variante cuantizada) |
| Idiomas soportados | Inglés y chino (según la model card; el modelo subyacente está optimizado para código) |
| Licencia | GLM-5.4 License (licencia "other", igual que el original) |
| Formato de pesos | Safetensors (vía ModelOpt), librería vLLM; repositorio de 466,2 GB |

## Arquitectura y entrenamiento
GLM-5.4-NVFP4 hereda la arquitectura Loop Transformer del modelo base GLM-5.4-BF16: una red de mezcla de expertos (MoE) con 78 capas, de las cuales 28 se aplican dos veces por token. Este esquema de "capas reutilizadas" busca acercar el rendimiento de modelos de 2-3 billones de parámetros con un presupuesto de parámetros mucho menor. El modelo es multimodal (entrada de texto e imagen) y soporta thinking mode con etiquetas think, además de un nivel de esfuerzo de razonamiento configurable (por defecto el más alto). La propia model card indica que la versión incluye la capa MTP (multi-token prediction), pero solo se ha probado en un modelo acortado.

Sobre el entrenamiento original (número exacto de tokens, composición del dataset, técnicas de RLHF/DPO o refuerzo) no hay información en la model card proporcionada; en los tags se cita el informe técnico arXiv:2602.15763 ("GLM-5: from Vibe Coding to Agentic Engineering"). La cuantización NVFP4 se realizó con ModelOpt a partir de los pesos BF16 de la revisión a546af7b52 de zai-org/GLM-5.4-BF16. Las métricas de fidelidad publicadas: KL de 0,0216 y 0,0211 en dos conversaciones con thinking, 0,0440 en WikiText-2, 0,0378 en texto reservado de coreano y código, y 96,3% de Top-1. La model card advierte de que, sin bloque de thinking vacío en chat, la distancia respecto a BF16 se multiplica por diez (0,24), porque el modelo está diseñado para razonar antes de responder.

## Capacidades
- Generación de texto y razonamiento con thinking mode activado por defecto (etiquetas think), con esfuerzo configurable mediante `reasoning_effort` en `chat_template_kwargs`.
- Generación y comprensión de código, orientado a "Generalized Coding" según el autor.
- Entrada multimodal texto-imagen (pipeline image-text-to-text).
- Tool calling y function calling nativos, con parsers `glm47` de reasoning y tool calls en vLLM, y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso.
- Ventana de contexto larga: se ha probado una pregunta sobre un prompt de 100.000 tokens.
- Multilingüe: inglés y chino, con pruebas específicas en coreano.
- Compatibilidad con decodificación especulativa vía capa MTP (incluida en el checkpoint, pero solo arrancada en un modelo acortado).

## Casos de uso
- Agentes de programación autónomos: integrar el modelo como backend en un agent loop (por ejemplo, con el parser de tool calls `glm47`) para editar código, ejecutar comandos y resolver tareas de varios pasos con contexto de 131k tokens.
- Atención al cliente multiparte en inglés o chino: la ventana de 142.662 tokens permite mantener conversaciones largas con historial acumulado sin truncar.
- Análisis de documentos técnicos de gran longitud: preguntas sobre prompts de 100.000 tokens (probado en la model card), útil para revisión de contracts, informes o bases de código completas.
- Revisión de código en CI/CD: invocar el endpoint de vLLM desde pipelines para detectar regresiones, generar parches y validar cambios con tool calling.
- Análisis de imágenes con texto asociado: descripción técnica de diagramas, capturas de interfaz o documentación escaneada combinada con preguntas.
- Investigación sobre cuantización: comparar la fidelidad NVFP4 frente a BF16 usando los ficheros BENCHMARKS.md y accuracy-by-size.csv como referencia.
- Despliegue on-premise de un modelo frontier: una máquina con 4× H200 permite servir internamente el modelo sin depender de la API de Z.ai, manteniendo datos sensibles dentro de la organización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son las métricas de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL, respuestas A (con thinking) | 0.0216 |
| KL, respuestas B (con thinking) | 0.0211 |
| KL, WikiText-2 | 0.0440 |
| KL, texto reservado (coreano y código) | 0.0378 |
| Top-1 (coincidencia de siguiente token) | 96.3% |
| KL con bloque de thinking vacío | ~0.24 (referencia BF16 también degrada) |
| Pruebas superadas en vLLM (4× H200) | 11 de 11 tareas cortas |

Los números se obtuvieron en NVIDIA H200, donde vLLM mantiene las entradas de los expertos en BF16.

## Requisitos de hardware
- VRAM: 109,2 GiB de pesos por GPU en configuración tensor-parallel de 4; el resto de la memoria queda para KV cache y activaciones. El repo pesa 466,2 GB.
- GPU recomendadas: NVIDIA H200 (validación oficial con 4 unidades). La model card indica que el fichero no se ha probado en otras GPUs.
- ¿Cabe en GPU de consumo? No. 109,2 GiB por GPU con 4 GPUs supera cualquier tarjeta de consumo (RTX 4090 tiene 24 GB).
- Despliegue: vLLM con imagen `vllm/vllm-openai:glm54` (requiere build específico; la versión lanzada no carga el modelo si se usa sin Docker) y `VLLM_USE_RUST_FRONTEND=1` para imágenes. El modelo base también soporta SGLang, TokenSpeed y Transformers (documentación `glm_loop`).
- Configuración validada: `--tensor-parallel-size 4 --max-model-len 131072 --max-num-seqs 16 --gpu-memory-utilization 0.92`.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4 (este) | 754.000 M | 142.662 tokens (4× H200) | NVFP4 | GLM-5.4 License | Publicado 2026-12-24 |
| GLM-5.4-BF16 (base) | 754.000 M | no disponible en esta ficha | BF16 (1.508 GB) | GLM-5.4 License | Disponible en zai-org |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | — |

No hay comparativa con modelos externos en la información proporcionada.

## Limitaciones y advertencias
- La cuantización solo se ha validado en 4× H200; no hay datos de fidelidad en otras GPUs (por ejemplo, arquitecturas sin soporte nativo NVFP4).
- La ventana de contexto útil se reduce a 142.662 tokens tras cargar los pesos; no es la longitud máxima del modelo en BF16.
- Estabilidad del razonamiento: si se desactiva el thinking mode, el modelo se aleja mucho de BF16 (KL ~0.24), por lo que no se recomienda su uso en modo no razonador.
- El modo thinking está activado por defecto con el nivel de esfuerzo máximo, lo que aumenta coste y latencia por respuesta salvo que se configure `reasoning_effort: low`.
- Idiomas: cobertura oficial únicamente en inglés y chino; el resto (coreano se ha probado, pero no se documenta como soportado).
- Licencia "other" con nombre GLM-5.4: hay que leer `LICENSE` y `NOTICE` antes de uso comercial; no se detallan aquí las restricciones.
- La capa MTP está incluida pero solo se ha iniciado en un modelo acortado; el rendimiento de decodificación especulativa no está validado.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K), por lo que las comparaciones de calidad con otros modelos no son verificables a partir de esta ficha.
- El recuento de parámetros del autor no está verificado; no se debe inferir VRAM a partir de él y sí usar las cifras medidas (109,2 GiB por GPU).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Informe técnico (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Receta de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Cookbook de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de Transformers (`glm_loop`): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de métricas citados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el repositorio de Hugging Face)
