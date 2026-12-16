# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16 es la variante en formato ONNX BF16 de un modelo de lenguaje de 1.700 millones de parametros desarrollado por el usuario ytfsic, afinado especificamente para tareas de memoria de agentes de IA mediante el sistema Hindsight. El modelo parte de la familia LFM3 (Liquid Foundation Model 3) y se especializa en extraccion de hechos y entidades (Retain), consolidacion de memorias, actualizacion de modelos mentales y respuesta basada en recuerdos (Reflect), con soporte bilingue ingles-portugues y salida estructurada en JSON.

Su relevancia actual radica en que permite ejecutar localmente, sobre CPU mediante ONNX Runtime, el componente de memoria de un agente sin depender de un modelo frontera en la nube, manteniendo los modelos de embeddings, recuperacion y reranking existentes. El autor reporta que, en 200 comparaciones de sintesis frente a un modelo frontera, la cuantizacion Q8_0 obtuvo 105 victorias, 51 empates y 44 derrotas, con mejor desempeno en generacion de consultas de busqueda y llamadas a recall que en tareas de resumen o fusion de memorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia LFM3 (Liquid Foundation Model 3), exportado a ONNX con decodificador con estado |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta variante ONNX); el proyecto ofrece tambien GGUF Q8_0, Q6_K, Q5_K_M y Q4_K_M, y MLX 8-bit y 6-bit mixto |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name: lfm1.0) |
| Formato de pesos | ONNX BF16 (model.onnx + model.data externo); el checkpoint base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de 1.7B parametros, propia de la familia Liquid Foundation Models, y ha sido afinado sobre el checkpoint LFM3-1.7B-Hindsight-Unified-v2 para tareas especificas de memoria de agentes. La exportacion a ONNX incluye un decodificador con estado que mantiene el estado entre tokens, pensado para ejecucion en CPU con ONNX Runtime 1.32.0, numpy 2.4.6 y transformers 5.26.0. El grafo completo genera JSON directamente en CPU, segun el autor.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO. La model card menciona dos referencias arXiv (2612.00514 y 2512.12818) asociadas al proyecto, aunque no se detalla su contenido en la informacion disponible. El modelo soporta un modo de razonamiento extendido (etiquetas think) que el autor recomienda activar para respuestas finales de Reflect, edicion de modelos mentales y cambios de consolidacion, y dejar desactivado para Retain.

## Capacidades

- Generacion de texto estructurado en JSON con esquemas personalizados.
- Extraccion de hechos y entidades (Retain) a partir de texto conversacional.
- Consolidacion de memorias: deteccion de duplicados y fusion de observaciones.
- Actualizacion de modelos mentales a partir de memorias consolidadas.
- Respuesta basada exclusivamente en memoria recuperada (Reflect), con campo `answer_found` y salida en markdown.
- Generacion de consultas de busqueda y llamadas a recall dentro de un pipeline de recuperacion.
- Soporte de tool calling y function calling.
- Modo de razonamiento extendido (etiquetas think) activable por peticion.
- Capacidades multilingues limitadas a ingles y portugues.
- Razonamiento multi-paso orientado a agentes con memoria de largo plazo.

## Casos de uso

- Memoria persistente para agentes locales: el modelo actua como extractor de hechos entre turnos de conversacion, guardando entidades y relaciones en un almacen externo sin necesidad de un LLM frontera en la nube.
- Asistentes personales en CPU: al ejecutarse via ONNX Runtime sobre CPU, permite desplegar un agente con memoria en equipos sin GPU, manteniendo los modelos de embeddings y reranking ya existentes.
- Atencion al cliente multi-turno: el modelo consolida observaciones repetidas o contradictorias de un cliente y actualiza su modelo mental, evitando duplicar entradas en la base de memoria.
- Sistemas de gestion del conocimiento: extraccion automatica de hechos y entidades de documentos y conversaciones en ingles o portugues, con salida JSON lista para ingestar en una base vectorial.
- Pipelines de agentes con tool calling: el modelo genera consultas de busqueda y llamadas a recall dentro de un bucle de razonamiento multi-paso, tarea en la que el autor reporta su mejor desempeno frente al modelo frontera.
- Edicion y depuracion de memoria de agentes: uso del modo thinking para revisar y corregir modelos mentales y cambios de consolidacion antes de persistirlos.
- Prototipado de sistemas RAG con memoria: integracion en un router local que decide cuando recuperar, cuando extraer y cuando responder, con salida estructurada verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta las siguientes evaluaciones propias sobre la cuantizacion GGUF Q8_0:

| Evaluacion | Resultado |
|---|---|
| 200 comparaciones de sintesis Hindsight frente a modelo frontera | 105 victorias, 51 empates, 44 derrotas |
| Prueba corta de 120 casos (Q8_0 vs Q4_K_M) | 110 vs 111 aciertos |
| 24 pruebas estrictas de Retain | Q8_0: 20, Q6_K: 19, Q5_K_M: 18, Q4_K_M: 19 |

El autor senala que las tareas mas dificiles fueron acortar respuestas y fusionar memorias, y recomienda revisar los hechos propuestos antes de guardarlos en Retain.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16 (tamano del repo 3,5 GB); en GGUF Q8_0 unos 1,85 GB y en Q6_K unos 1,43 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado principalmente para CPU via ONNX Runtime, y para GPU se recomienda la variante GGUF con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en Q8_0 o Q6_K; en BF16 se requiere al menos 4 GB.
- Opciones de despliegue: ONNX Runtime en CPU con el runner incluido (`run_onnx.py`), llama.cpp, LM Studio, Ollama, Docker y MLX en Apple Silicon. Las integraciones con navegador, DirectML y ONNX Runtime GenAI no estan verificadas.
- Latencia y throughput: no disponibles; el autor advierte que la primera prueba en CPU puede tardar varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16 | 1.7B | no disponible | lfm1.0 | ONNX BF16, GGUF, MLX, safetensors |
| LFM3-1.7B-Hindsight-Unified-v2 (checkpoint base) | 1.7B | no disponible | lfm1.0 | Safetensors BF16 |
| Modelo frontera usado como referencia en la evaluacion del autor | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: el autor recomienda revisar los hechos propuestos en Retain antes de guardarlos, lo que implica que la extraccion no es completamente fiable.
- Limitaciones de contexto o idioma: solo ingles y portugues; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: licencia lfm1.0 con posibles condiciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Cuantizaciones agresivas: el autor advierte que Q4_K_M fallo un caso de atribucion de hablante que Q8_0 supero, pese a obtener puntuacion similar en una prueba corta; se recomienda validar correcciones y entradas que no deberian producir hechos antes de usar cuantizaciones menores.
- Integraciones no verificadas: navegador, DirectML y ONNX Runtime GenAI no han sido probadas.
- Ejemplos de la model card: los ejemplos publicados aislan comportamientos individuales y no representan los esquemas completos de Hindsight; en produccion deben permitirse cero o multiples hechos.
- Dependencias fijadas: el runner requiere versiones concretas de onnxruntime (1.32.0), numpy (2.4.6) y transformers (5.26.0), lo que limita la compatibilidad con entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Checkpoint base: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Variante GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Discusiones del modelo: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Referencia arXiv 2612.00514: https://arxiv.org/abs/2612.00514
- Referencia arXiv 2512.12818: https://arxiv.org/abs/2512.12818
