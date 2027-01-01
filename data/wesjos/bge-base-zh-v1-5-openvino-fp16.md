# wesjos/bge-base-zh-v1.5-openvino-fp16

## Resumen

`wesjos/bge-base-zh-v1.5-openvino-fp16` es una conversión no oficial a OpenVINO en precisión FP16 del modelo de embeddings `BAAI/bge-base-zh-v1.5`, orientada a la generación de vectores para recuperación de información (retrieval) en chino y en inglés. Lo publica el usuario wesjos y está pensado para ejecutarse en CPU Intel sin necesidad de GPU, integrándose en servidores de memoria o búsqueda semántica como Hindsight.

El modelo resuelve la necesidad de obtener embeddings de 768 dimensiones de textos chinos y consultas de búsqueda en entornos donde no hay aceleradores disponibles. Al estar compilado con OpenVINO en FP16, ofrece una alternativa ligera (el repositorio ocupa 0,2 GB) y con requisitos de infraestructura mínimos, manteniendo una calidad de recuperación elevada en un subconjunto de C-MTEB.

Es relevante ahora porque permite desplegar sistemas de búsqueda semántica y RAG en chino sobre servidores CPU convencionales con latencias del orden de decenas de milisegundos por consulta y capacidad para servir múltiples peticiones concurrentes, sin depender de hardware dedicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (modelo base de embeddings, derivado de BAAI/bge-base-zh-v1.5) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto (configurable en el servidor incluido) |
| Tipos de cuantización | FP16 (única precisión distribuida) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO (FP16), con servidor OpenAI-compatible incluido |
| Dimensión del embedding | 768 (vectores CLS normalizados L2) |
| Tamaño del repositorio | 0,2 GB |
| Librería | OpenVINO |

## Arquitectura y entrenamiento

Se trata de una conversión a OpenVINO del modelo `BAAI/bge-base-zh-v1.5`, un modelo de la familia BGE (BAAI General Embedding) basado en la arquitectura BERT, especializado en generar representaciones vectoriales para tareas de recuperación y búsqueda semántica. El modelo original fue entrenado por BAAI con datos en chino e inglés, y esta versión ha sido convertida a formato OpenVINO en FP16 para su ejecución optimizada en CPU Intel.

No se dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni los procesos de ajuste (RLHF/DPO) empleados en el modelo original en la información proporcionada. La conversión FP16 ha sido validada: en seis frases de prueba, la similitud coseno frente a la versión PyTorch FP32 se redondeó a 1.000000 en todos los pares, lo que indica una pérdida numérica despreciable.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones, normalizados en L2, a partir de la representación CLS.
- Recuperación y búsqueda semántica en chino e inglés.
- Soporte para ingesta de memorias y consultas de búsqueda en sistemas tipo RAG o memoria a largo plazo (caso de uso Hindsight).
- Servidor HTTP compatible con la API de OpenAI (`POST /v1/embeddings`), incluido en el repositorio.
- Procesamiento por lotes (batch de 16 textos medido).
- Ejecución en CPU Intel con OpenVINO, sin GPU.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un modelo de extracción de características.
- No aplica prefijo de consulta por defecto en el servidor incluido.

## Casos de uso

- Búsqueda semántica en chino sobre documentación interna: el modelo genera embeddings de 768 dimensiones que permiten indexar documentos y recuperar los más relevantes para una consulta, con tiempos de 39–48 ms por consulta en un Intel Xeon Platinum 8275CL.
- Sistemas de memoria a largo plazo para asistentes (Hindsight): se usa para embeber memorias y consultas, configurando el servidor OpenAI-compatible en la variable `HINDSIGHT_API_EMBEDDINGS_OPENAI_BASE_URL` y la dimensión en 768.
- RAG sobre corpus bilingües zh/en: al soportar ambos idiomas, permite indexar documentación mixta y recuperar fragmentos relevantes para alimentar a un LLM generador.
- Duplicado y deduplicación de contenidos: la similitud coseno entre vectores normalizados permite detectar documentos o registros casi idénticos en bases de datos en chino.
- Clasificación y clustering de textos por similitud semántica: los embeddings sirven como entrada para algoritmos de clustering o clasificación ligera en pipelines de análisis.
- Atención al cliente con FAQ en chino: se indexan preguntas frecuentes y se recupera la más cercana a la consulta del usuario antes de responder, con latencia adecuada para uso interactivo.
- Servicio de embeddings de alto rendimiento en CPU: con 8 hilos y el pool de inferencia, el servidor maneja aproximadamente 22 peticiones/s, apto para entornos sin GPU.

## Benchmarks y rendimiento

Resultados de recuperación en un subconjunto de C-MTEB (200 consultas, 1.700 documentos):

| Benchmark | Métrica | Valor |
|---|---|---|
| EcomRetrieval | Recall@1 | 89% |
| EcomRetrieval | MRR | 0,924 |
| T2Retrieval | Recall@1 | 93% |

Rendimiento de inferencia medido en Intel Xeon Platinum 8275CL:

| Carga de trabajo | Tiempo medido |
|---|---|
| Una consulta corta | 39–48 ms |
| 4 peticiones concurrentes | 180 ms máx. |
| 6 peticiones concurrentes | 270 ms máx. |
| 8 peticiones concurrentes | 340 ms máx. |
| Un lote de 16 textos | 720 ms total |
| Rendimiento con 8 hilos | ~22 peticiones/s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es de embeddings y no de generación.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; está optimizado para Intel Xeon y CPUs Intel con OpenVINO.
- VRAM estimada: no aplica (ejecución en CPU); el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: no disponibles ni necesarias para este formato; el modelo está convertido para CPU Intel.
- Cabe en cualquier equipo con CPU Intel moderna y al menos ~0,5 GB de RAM libre.
- Opciones de despliegue: servidor FastAPI/Uvicorn incluido en el repositorio (`service:app`), ejecutable con `pip install openvino fastapi uvicorn tokenizers numpy`; compatible con clientes OpenAI mediante `POST /v1/embeddings`.
- Latencia y throughput: 39–48 ms por consulta corta, 340 ms máximo con 8 peticiones concurrentes y ~22 peticiones/s con 8 hilos de CPU.
- Configuración: el servidor usa 512 tokens por texto por defecto y no añade prefijo de consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| wesjos/bge-base-zh-v1.5-openvino-fp16 | no disponible | 512 tokens | zh, en | MIT | OpenVINO FP16 | Conversión CPU, servidor OpenAI-compatible incluido |
| BAAI/bge-base-zh-v1.5 | no disponible | 512 tokens | zh, en | MIT | PyTorch/safetensors | Modelo original en FP32; requiere PyTorch |
| BAAI/bge-small-zh-v1.5 | no disponible | 512 tokens | zh, en | MIT | PyTorch/safetensors | Variante más pequeña de la misma familia; no disponible en OpenVINO aquí |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial; no está respaldada por BAAI, aunque mantiene la licencia MIT del modelo original.
- Es un modelo exclusivamente de embeddings: no genera texto ni responde preguntas directamente.
- La ventana de contexto está limitada a 512 tokens por texto; textos más largos deben dividirse en fragmentos.
- El servidor incluido no añade prefijo de consulta; si la calidad de recuperación es crítica, conviene verificar si el modelo original espera algún prefijo para consultas.
- Si se cambia desde otro modelo de embeddings, es obligatorio volver a embeber las memorias existentes antes de buscar, ya que los espacios vectoriales no son compatibles.
- Los benchmarks de recuperación se han medido en un subconjunto de C-MTEB (200 consultas, 1.700 documentos); el rendimiento en otros dominios o corpus en inglés no está documentado en la información disponible.
- Los tiempos de inferencia se midieron en un Intel Xeon Platinum 8275CL concreto; en CPUs menos potentes las latencias serán mayores.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en dominios sensibles.
- La API key `local` es un marcador de posición; el servidor no requiere autenticación real, por lo que debe exponerse solo en red local o protegido.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/bge-base-zh-v1.5-openvino-fp16
- Modelo base: https://huggingface.co/BAAI/bge-base-zh-v1.5
