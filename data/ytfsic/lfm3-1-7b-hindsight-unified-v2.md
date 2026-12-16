# ytfsic/LFM3-1.7B-Hindsight-Unified-v2

## Resumen

LFM3-1.7B-Hindsight-Unified-v2 es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario ytfsic, orientado especificamente a la memoria de agentes de IA locales mediante el sistema Hindsight. El modelo extrae hechos y entidades (Retain), actualiza modelos mentales, consolida memorias y responde preguntas a partir de recuerdos (Reflect), todo ello en ingles y portugues.

Con 1.728.801.536 parametros, se distribuye como safetensors en BF16 y como cuantizaciones GGUF, MLX y ONNX. Su relevancia radica en que permite ejecutar un componente de memoria persistente para agentes de forma completamente local, sin depender de un modelo frontera para las tareas de extraccion estructurada y consolidacion, manteniendo los modelos de embedding, recuperacion y reranking existentes del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (liquid, transformer de LiquidAI, con codigo personalizado) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M), MLX 8-bit y 6-bit mixto, ONNX BF16 |
| Idiomas soportados | en, pt |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (BF16), GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de la familia LFM3 de LiquidAI con modulos de codigo personalizado (configuration_lfm3.py, modeling_lfm3.py, lfm3_conv.py). El ajuste fino se ha realizado sobre esa base para tareas de memoria de agentes: extraccion de hechos y entidades, consolidacion de memorias, actualizacion de modelos mentales y respuesta basada en recuerdos. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en salidas estructuradas JSON para los cuatro flujos de Hindsight (Retain, Reflect, Consolidation y Mental Models), con un modo de razonamiento opcional (etiquetas think) que se recomienda activar para respuestas finales de Reflect, edicion de modelos mentales y cambios de consolidacion, y desactivar para Retain. El modelo es bilingue ingles-portugues.

## Capacidades

- Extraccion de hechos y entidades (Retain) con salida JSON estructurada.
- Consolidacion de memorias y actualizacion de modelos mentales.
- Respuesta a preguntas a partir de memorias (Reflect), con modo de razonamiento opcional.
- Generacion de consultas de busqueda y llamada a recuperacion (recall).
- Soporte de tool calling y function calling.
- Salidas estructuradas en JSON con esquemas personalizados.
- Capacidad bilingue: ingles y portugues.
- Modo de razonamiento (thinking) activable mediante etiquetas think.
- Integracion con sistemas de memoria de largo plazo para agentes.

## Casos de uso

- Memoria persistente para agentes locales: el modelo ejecuta Retain para extraer hechos de conversaciones y Reflect para responder consultas posteriores, todo en local sin enviar datos a un proveedor externo.
- Extraccion de entidades en pipelines de informacion: procesa texto conversacional y devuelve JSON con hechos y entidades, adecuado para alimentar bases de conocimiento o grafos.
- Consolidacion de memorias de agentes: fusiona y resume recuerdos acumulados, con modo thinking para cambios de consolidacion, reduciendo la redundancia en el almacen de memoria.
- Generacion de consultas de busqueda para recuperacion: el modelo destaca en escribir consultas y llamar a recall, por lo que encaja como planificador de recuperacion en pipelines RAG.
- Asistentes conversacionales bilingues en portugues e ingles: gestiona conversaciones multi-turno con extraccion de hechos en ambos idiomas.
- Actualizacion de modelos mentales de usuario: edita y mantiene representaciones estructuradas del estado del usuario a partir de nueva informacion.
- Automatizacion de atencion al cliente con memoria: registra preferencias y correcciones del cliente y las recupera en interacciones posteriores.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Comparativa Hindsight synthesis (200 casos, GGUF Q8_0 frente a modelo frontera) | 105 victorias, 51 empates, 44 derrotas |
| Retain estricto (24 pruebas) | Q8_0: 20 aprobadas; Q6_K: 19; Q5_K_M: 18; Q4_K_M: 19 |
| Pantalla corta de 120 pruebas | Q4_K_M: 111; Q8_0: 110 |

El modelo fue mas fuerte escribiendo consultas de busqueda y llamando a recall; acortar respuestas y fusionar memorias fueron las tareas mas dificiles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere mas de 7 GB de RAM libre en CPU (pesos expandidos a FP32 en el ejemplo del autor); GGUF Q8_0 ocupa 1,846 GB y Q6_K 1,428 GB de pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 para el formato safetensors; para GGUF, CPU o GPU via llama.cpp.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF (Q8_0 o Q6_K) en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Docker, MLX en Apple Silicon, ONNX Runtime en CPU, Transformers con codigo personalizado.
- Latencia y throughput: no disponible; el autor menciona respuestas Q8_0 en CPU con llama.cpp a temperatura cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2 | 1.728.801.536 | no disponible | lfm1.0 | Hugging Face (BF16, GGUF, MLX, ONNX) |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.536 | no disponible | lfm1.0 | Hugging Face |
| Modelo frontera usado en la comparativa Hindsight | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de la misma categoria (especializados en memoria de agentes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en la extraccion de hechos: el autor recomienda revisar los hechos propuestos antes de guardarlos en Retain.
- Las cuantizaciones agresivas pueden hacer perder habilidades especificas aunque el JSON parezca correcto; Q4_K_M fallo un caso de atribucion de hablante que Q8_0 supero.
- El modelo es bilingue (en, pt); no se garantiza rendimiento en otros idiomas.
- Licencia lfm1.0 (license: other): es necesario revisar el archivo LICENSE para las restricciones de uso comercial.
- Requiere codigo personalizado (custom_code) en Transformers; el autor advierte de revisar el codigo descargado antes de ejecutarlo.
- La evaluacion se realizo con GGUF Q8_0; el rendimiento en otros formatos puede variar.
- El modelo esta especializado en tareas de memoria de agentes; no es un modelo generalista de proposito multiple.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- MLX 6-bit mixto: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Discusiones: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Referencias arXiv citadas en tags: arxiv:2612.00514, arxiv:2512.12818
