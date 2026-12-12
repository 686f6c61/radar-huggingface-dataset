# ytfsic/LFM3-1.7B-Hindsight-Unified-v2

## Resumen

LFM3-1.7B-Hindsight-Unified-v2 es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario ytfsic, orientado especificamente a dotar de memoria a agentes de IA locales mediante el framework Hindsight. El modelo resuelve el problema de la gestion de memoria a largo plazo en agentes: extraccion de hechos y entidades (Retain), actualizacion de modelos mentales, consolidacion de memorias y respuesta a preguntas a partir de memorias almacenadas (Reflect), todo ello en ingles y portugues.

Se trata de un modelo de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) con pesos en safetensors BF16, construido sobre la arquitectura LFM3 de LiquidAI y distribuido con licencia lfm1.0. Su relevancia radica en que permite ejecutar localmente el ciclo completo de memoria de un agente sin depender de modelos frontera, manteniendo los modelos de embeddings, recuperacion, reranking y decision existentes del usuario.

El modelo se publica con variantes GGUF (Q8_0 y Q6_K), MLX (8-bit y 6-bit mixto) y ONNX BF16, lo que facilita su despliegue en CPU, GPU, Apple Silicon y entornos Docker. La model card reporta una evaluacion con GGUF Q8_0 en 200 comparaciones de sintesis frente a un modelo frontera, con 105 victorias, 51 empates y 44 derrotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, segun modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q6_K, GGUF Q5_K_M, GGUF Q4_K_M, MLX 8-bit, MLX 6-bit mixto, ONNX BF16 |
| Idiomas soportados | en, pt |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16), GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parametros. El fine-tune se ha realizado sobre ese checkpoint base para especializarlo en tareas de memoria de agentes dentro del framework Hindsight. La model card menciona archivos de modelado personalizados (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`), lo que indica que la implementacion requiere codigo propio y no es compatible directamente con el modelado estandar de transformers sin cargar ese codigo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se distribuye en BF16 y se ofrecen conversiones a GGUF, MLX y ONNX. La model card advierte que las cuantizaciones agresivas pueden hacer perder habilidades especificas aunque el JSON de salida parezca correcto, y recomienda Q8_0 como primera opcion. Se citan dos referencias arXiv (arxiv:2612.00514 y arxiv:2512.12818) en los tags, pero no se detalla su contenido en la informacion proporcionada.

## Capacidades

- Extraccion de hechos (Retain): genera JSON estructurado con los hechos extraidos de una fuente, incluyendo quien dijo que y correcciones.
- Extraccion de entidades: identifica entidades dentro de las memorias.
- Consolidacion de memorias: fusiona y actualiza memorias existentes.
- Actualizacion de modelos mentales (Mental Models): edita y mantiene representaciones mentales del agente.
- Reflect: responde preguntas a partir de memorias almacenadas, con campo `answer_found` y respuesta en markdown.
- Generacion de consultas de busqueda y llamada a recall: segun la evaluacion, es la tarea donde el modelo rinde mejor.
- Tool calling / function calling: etiquetado como capacidad del modelo.
- Salida estructurada en JSON.
- Modo thinking: se puede activar para respuestas finales de Reflect, edicion de modelos mentales y cambios de consolidacion.
- Bilinguismo ingles-portugues.
- Memoria a largo plazo para agentes locales.

## Casos de uso

- Memoria de agentes conversacionales locales: el modelo gestiona el ciclo Retain-Reflect para que un agente recuerde hechos de conversaciones anteriores sin depender de un modelo frontera, manteniendo los embeddings y el reranking existentes.
- Extraccion de hechos en pipelines de informacion: procesa documentos o transcripciones para generar JSON con hechos y entidades, integrable en un sistema de informacion estructurada.
- Consolidacion de memorias en produccion: fusiona memorias duplicadas o desactualizadas, activando el modo thinking para los cambios de consolidacion.
- Asistente personal con memoria a largo plazo: almacena preferencias y eventos del usuario (por ejemplo, fechas de reuniones) y responde consultas de tipo Reflect a partir de esas memorias.
- Despliegue en CPU o hardware modesto: la variante GGUF Q8_0 (1,846 GB) permite ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos sin GPU dedicada.
- Integracion en Apple Silicon: las variantes MLX 8-bit (1,991 GB) y 6-bit mixto (1,755 GB) permiten ejecutar el modelo en Macs con chip Apple.
- Servicio ONNX en CPU: la variante ONNX BF16 con decodificador incluido permite desplegar el modelo en entornos de inferencia ONNX Runtime sin GPU.
- Automatizacion de atencion al cliente con memoria: el agente conserva el historial de cada cliente y responde con base en memorias consolidadas, revisando los hechos propuestos antes de guardarlos.

## Benchmarks y rendimiento

La model card reporta una evaluacion con GGUF Q8_0 en 200 comparaciones de sintesis de Hindsight frente a un modelo frontera (no identificado en la informacion disponible):

| Metrica | Resultado |
|---|---|
| Victorias | 105 |
| Empates | 51 |
| Derrotas | 44 |

Resultados por tarea (segun la model card): el modelo fue mas fuerte escribiendo consultas de busqueda y llamando a recall; acorto respuestas y fusiono memorias con mayor dificultad.

Pruebas de Retain estricto con distintas cuantizaciones (24 pruebas):

| Cuantizacion | Pruebas superadas |
|---|---|
| Q8_0 | 20 |
| Q6_K | 19 |
| Q5_K_M | 18 |
| Q4_K_M | 19 |

En una prueba corta de 120 casos, Q4_K_M obtuvo 111 frente a 110 de Q8_0, pero fallo un caso de atribucion de hablante que Q8_0 supero.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los tamanos de pesos son 3,458 GB (BF16), 1,846 GB (GGUF Q8_0), 1,428 GB (GGUF Q6_K), 1,991 GB (MLX 8-bit) y 1,755 GB (MLX 6-bit mixto).
- RAM para BF16 en CPU: la model card indica que el ejemplo expande los pesos BF16 a FP32 en CPU y requiere mas de 7 GB de RAM libre mas el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos. La model card menciona que en un dispositivo NVIDIA compatible con BF16 y con una build de PyTorch compatible se puede usar `--device cuda`.
- Cabe en GPU consumer: si, dado el tamano de pesos (1,4-3,5 GB segun formato), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Docker, MLX (Apple Silicon), ONNX Runtime (CPU), transformers con codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2 | 1.728.801.536 | no disponible | lfm1.0 | Hugging Face (BF16, GGUF, MLX, ONNX) |
| LiquidAI/LFM3-1.7B (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Modelo frontera de comparacion (no identificado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en memoria de agentes para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Las cuantizaciones agresivas (Q4_K_M y menores) pueden hacer perder habilidades especificas aunque la salida JSON parezca correcta; se recomienda revisar la atribucion de hablante, las correcciones y las entradas que no deberian producir hechos.
- Para Retain, la model card recomienda revisar los hechos propuestos antes de guardarlos.
- El modelo es mas debil acortando respuestas y fusionando memorias.
- Solo soporta ingles y portugues.
- La licencia lfm1.0 es de tipo "other"; deben revisarse las condiciones de uso comercial en el archivo LICENSE.
- Requiere codigo personalizado (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`); la model card advierte de revisar ese codigo y ejecutar solo revisiones de confianza.
- Riesgo de alucinacion: no se documenta de forma explicita, pero al ser un modelo de 1,7B especializado en extraccion, la revision de hechos propuestos mitiga este riesgo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Variante GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Guia de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/blob/main/DEPLOYMENT.md
- Ejemplos de peticiones y respuestas (examples.json): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/blob/main/examples.json
- Discusiones: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper arxiv:2612.00514: https://arxiv.org/abs/2612.00514
- Paper arxiv:2512.12818: https://arxiv.org/abs/2512.12818
