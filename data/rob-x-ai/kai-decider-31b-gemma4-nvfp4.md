# rob-x-ai/kai-decider-31b-gemma4-NVFP4

## Resumen

kai-decider-31b-gemma4-NVFP4 es una cuantización NVFP4 del modelo de decisión kai-decider-31b-gemma4, publicada por el usuario rob-x-ai sobre el modelo base de kroonen-ai. No es un modelo generativo al uso: lee un estado (texto libre o un JSON) junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, lo que lo convierte en un clasificador estructurado orientado a la toma de decisiones automática. Está construido sobre una arquitectura tipo Gemma 4 y se sirve mediante endpoints específicos en vLLM 0.35.0 y SGLang 1.0.0 (`POST /v1/systemone`).

La relevancia de esta variante concreta es la cuantización: los pesos de las capas lineales se almacenan en coma flotante de 4 bits con una escala FP8 por cada 16 valores, mientras que los embeddings, la cabeza de salida y la caché KV permanecen en bf16. El resultado es un repositorio de 20,5 GB que cabe en una GPU Blackwell profesional (RTX PRO 6000) y mantiene una concordancia alta con el modelo bf16 en la opción elegida. La cuantización se realizó con NVIDIA ModelOpt 0.48.0, calibrada sobre 512 prompts del propio conjunto de entrenamiento del modelo.

El modelo declara 16.629.722.672 parámetros reales en safetensors, a pesar del "31b" del nombre, y una ventana de contexto de 32.768 tokens según los comandos de despliegue publicados. Su licencia es "muse-spark-open", una licencia personalizada que conviene revisar antes de cualquier uso comercial. Está pensado para el mercado anglófono: solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (modelo de decisión con cabecera de clasificación) |
| Parametros totales | 16.629.722.672 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 32.768 tokens (según `--max-model-len` y `--context-length` de los comandos oficiales) |
| Tipos de cuantizacion | NVFP4 (4 bits float en capas lineales, escala FP8 por 16 valores); embeddings, cabeza de salida y caché KV en bf16; repo etiquetado como 8-bit |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors (NVFP4, generado con NVIDIA ModelOpt 0.48.0) |

## Arquitectura y entrenamiento

El modelo base es un transformer tipo Gemma 4 reconvertido en modelo de decisión: en lugar de generar texto libre, recibe un estado y un conjunto de preguntas tipadas y emite una distribución de probabilidad sobre las opciones de cada pregunta. Los tipos de pregunta soportados son `choice` (elegir entre criterios), `noul` (sí/no) y `score` (puntuación). Esta variante NVFP4 aplica cuantización post-entrenamiento (PTQ) con NVIDIA ModelOpt 0.48.0 mediante `hf_ptq.py --qformat nvfp4 --kv_cache_qformat none`: las capas lineales pasan a 4 bits float con escala FP8 compartida por cada 16 valores, mientras que embeddings, output head, el resto de módulos listados en `hf_quant_config.json` y la caché KV se mantienen en bf16. La calibración usó 512 prompts del dataset de entrenamiento del modelo (kroonen-ai/kai-decider-data).

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset del modelo base; la model card remite a la del modelo original. Sí se documenta un proceso riguroso de descontaminación de benchmarks: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y el suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras, eliminando 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC, BANKING77, CLINC150, CUAD, Civil Comments, FOLIO, Amazon ESCI y Aegis 2.0, entre otros.

## Capacidades

- Clasificación estructurada de decisiones: devuelve una probabilidad por cada opción ante preguntas de tipo `choice`, `noul` y `score`.
- Procesamiento de estados en texto libre o JSON, incluyendo campos de cadena dentro de un estado JSON.
- Enrutamiento de intenciones y equipos (por ejemplo, asignar un ticket a billing, shipping o tech).
- Evaluación de solicitudes binarias (¿se pide un reembolso?, ¿requiere escalado?).
- Puntuación de opciones para ranking o priorización.
- Servicio mediante endpoint dedicado `POST /v1/systemone` en vLLM 0.35.0 y SGLang 1.0.0.
- Modo thinking desactivable vía `--default-chat-template-kwargs '{"enable_thinking": false}'` (etiquetas think en la plantilla de chat).
- No se declaran capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket, el modelo responde a una pregunta `choice` con criterios como billing, shipping o tech, devolviendo la probabilidad de cada equipo y permitiendo umbrales de confianza para escalado humano.
- Decisión automática de reembolsos: con una pregunta `noul` ("¿se solicita un reembolso?"), el modelo clasifica la solicitud y su probabilidad sirve como señal para aprobación automática o revisión manual.
- Triaje de moderación de contenido: usando estados de texto libre y preguntas binarias o de elección, se puede clasificar la gravedad o categoría de un comentario antes de aplicar políticas.
- Clasificación de intenciones en asistentes conversacionales: el modelo mapea la utterance del usuario a una intención predefinida mediante preguntas `choice`, adecuado porque devuelve distribuciones calibradas en lugar de texto generado.
- Puntuación y ranking de opciones: con preguntas `score`, se pueden ordenar candidatos (por ejemplo, variantes de respuesta o proveedores) según la probabilidad asignada.
- Extracción de decisiones en pipelines documentales: sobre estados JSON con campos estructurados (contratos, reclamaciones), el modelo evalúa condiciones tipadas y alimenta sistemas de decisión aguas abajo.
- Despliegue en infraestructura Blackwell: al ocupar 20,4 GB en NVFP4, cabe en una RTX PRO 6000 y permite servir hasta 256 secuencias concurrentes con contexto de 32.768 tokens, lo que facilita su integración en servicios de clasificación de alta concurrencia.

## Benchmarks y rendimiento

La model card reporta resultados de concordancia y precisión del modelo cuantizado frente al bf16, servido en una RTX PRO 6000 (Blackwell):

| Benchmark | vLLM 0.35.0 (concordancia con bf16) | SGLang 1.0.0 (concordancia con bf16) |
|---|---|---|
| OpenDecisions (40 ítems) | 100% | 100% |
| JevBench (40 ítems) | 97,5% | 97,5% |
| Typed Decisions (1.000 ítems) | 91,1% (accuracy 0,731) | 90,5% (accuracy 0,734) |

Datos adicionales: la accuracy del modelo bf16 en Typed Decisions es 0,714; el decision score del modelo bf16 en el test held-out es 84,04 frente a 78,82 de su modelo base. Los propios pesos bf16 servidos por los mismos motores concuerdan solo en el 89,0% (vLLM) y el 89,8% (SGLang) de las preguntas Typed Decisions, por lo que la mayor parte de la diferencia se atribuye al prompt de decisión propio de los motores y no a la cuantización NVFP4. No se publican en la información disponible resultados de MMLU, HumanEval ni GSM8K, que además no aplican directamente a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada: 20,4 GB de pesos en NVFP4, más overhead de caché KV en bf16 y activaciones; se recomienda al menos 24-32 GB de VRAM para contexto largo y concurrencia moderada.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000, B200, GB200) por el soporte nativo de NVFP4; la model card valida el modelo en una RTX PRO 6000.
- GPU de consumo: no se garantiza compatibilidad con GPUs consumer previas a Blackwell; no hay datos publicados de funcionamiento en RTX 4090 (Ada) u otras arquitecturas.
- Despliegue: vLLM 0.35.0 (imagen `vllm/vllm-openai:v0.35.0`) y SGLang 1.0.0 (imagen `lmsysorg/sglang:v1.0.0`), con endpoint `/v1/systemone`.
- Alternativas para respuestas idénticas a la evaluación del modelo: transformers sobre el modelo bf16, o llama.cpp/Ollama sobre la variante GGUF de rob-x-ai.
- Latencia y throughput: no disponibles; solo se documenta `--max-num-seqs 256` y `--max-running-requests 256` como límites de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-31b-gemma4-NVFP4 | 16,63 B | 32.768 | NVFP4 (lineales), bf16 (resto) | muse-spark-open | Hugging Face, vLLM, SGLang |
| kroonen-ai/kai-decider-31b-gemma4 (bf16) | no disponible en la información | no disponible | bf16 | muse-spark-open (según base) | Hugging Face, transformers |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | no disponible en la información | no disponible | GGUF | muse-spark-open (según base) | Hugging Face, llama.cpp, Ollama |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no se declara soporte de otros idiomas.
- No es un modelo generativo: solo responde a preguntas tipadas (`choice`, `noul`, `score`); no admite conversación libre ni tool calling.
- vLLM y SGLang construyen el prompt de decisión desde su propia plantilla de chat, no desde `decision_template.jinja`; en aproximadamente una de cada diez preguntas Typed Decisions la respuesta difiere de la del modelo en transformers, incluso en bf16. Para respuestas idénticas a la evaluación, usar transformers, llama.cpp u Ollama.
- La cuantización NVFP4 requiere GPUs Blackwell; no hay validación publicada en arquitecturas anteriores.
- Riesgo de alucinación y de calibración deficiente en estados fuera de distribución; las probabilidades deben tratarse con umbrales de confianza y supervisión humana en producción.
- Persiste solapamiento a nivel de fuente con datasets públicos usados por los benchmarks (ARC, BANKING77, CLINC150, CUAD, Civil Comments, FOLIO, Amazon ESCI, Aegis 2.0, entre otros), aunque los ítems exactos de benchmark se eliminaron del entrenamiento.
- Licencia "muse-spark-open" personalizada: revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial; la model card no detalla restricciones adicionales.
- Sin datos publicados de sesgos específicos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4#results
