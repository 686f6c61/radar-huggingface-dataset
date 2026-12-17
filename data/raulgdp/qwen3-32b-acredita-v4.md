# raulgdp/qwen3-32b-acredita-v4

## Resumen

Qwen3-32B ChatAcredita v4 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-32B, desarrollado por Raúl Ernesto Gutiérrez de Piñerez R (Escuela de Ingeniería de Sistemas y Computación, Universidad del Valle), especializado en responder preguntas sobre acreditación universitaria colombiana del CNA y del programa de Ingeniería de Sistemas y Computación (EISC) de dicha universidad. El modelo está diseñado para operar como generador dentro de un pipeline RAG (BGE-M3, Qdrant, reranker y top-K de chunks), respondiendo únicamente con el contexto documental recibido y rechazando explícitamente cuando la información no está presente.

Con 32.762.123.264 parámetros (aproximadamente 32,8 mil millones), el modelo hereda la arquitectura transformer de Qwen3-32B y se ha entrenado mediante SFT con QLoRA y, potencialmente, DPO, usando datos generados y evaluados por modelos de lenguaje (Llama 3.3 70B como generador y DeepSeek-R1-0528 como juez). Su relevancia radica en que ejemplifica un caso de uso vertical muy específico: un asistente de dominio restringido que prioriza la fidelidad al contexto y la citación de fuentes sobre la generación libre, algo crítico en procesos de acreditación donde la alucinación es inaceptable.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la librería transformers y text-generation-inference. El autor lo marca explícitamente como estado de investigación, advirtiendo que no debe usarse en decisiones reales sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-32B) |
| Parametros totales | 32.762.123.264 (~32,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con longitud máxima de 2560 tokens) |
| Tipos de cuantizacion | bf16 (~65 GB), 4 bits NF4 (~18-20 GB) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B, un transformer denso de 32,8 mil millones de parámetros. El ajuste fino se realizó en dos fases: primero SFT con QLoRA (rango 32, alpha 64, 2 épocas, tasa de aprendizaje 1e-4, lote efectivo 16, pérdida solo sobre la respuesta con `completion_only_loss`, sin packing, longitud máxima 2560 tokens), y después DPO (beta 0.1, tasa de aprendizaje 5e-6) sobre el modelo SFT fusionado, condicionado a que existieran al menos 300 pares mejor/peor. Los adaptadores se fusionaron en bf16.

Los datos de entrenamiento se construyeron a partir de chunks de documentos de acreditación almacenados en una colección de Qdrant, anotados por factor, característica y programa. Un agente generador (meta-llama/llama-3.3-70b-instruct) produjo una pregunta y una respuesta de referencia por chunk o grupo de chunks, además de tres respuestas candidatas con el prompt de la aplicación. Un agente juez (deepseek/deepseek-r1-0528) evaluó cada candidato en fidelidad, completitud, citas y alucinaciones contra el contexto recibido. Los contextos de entrenamiento simulan un RAG realista: chunk correcto más distractores recuperados de Qdrant, y una parte de los ejemplos sin la respuesta, donde lo correcto es rechazar. Solo se usaron respuestas aprobadas por el juez. El número exacto de ejemplos de SFT y DPO no está disponible en la model card.

## Capacidades

- Generación de texto en español orientada a preguntas y respuestas sobre acreditación universitaria colombiana (CNA) y el programa EISC de la Universidad del Valle.
- Respuesta estrictamente basada en el contexto documental proporcionado, con instrucción explícita de rechazar cuando la información no está presente.
- Citación de fuentes al final de la respuesta con el formato `[Fuente: nombre_documento.pdf]`.
- Manejo de listas: si el contexto contiene una lista, el modelo debe incluir todos los elementos que aparezcan.
- Operación sin bloque de razonamiento (entrenado con `enable_thinking=False` en la plantilla de chat).
- Integración como generador en pipelines RAG (BGE-M3, Qdrant, reranker).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente de consulta sobre acreditación CNA en un pipeline RAG: el modelo recibe chunks recuperados de Qdrant y responde citando la fuente, lo que permite a gestores de calidad universitaria consultar requisitos por factor y característica sin revisar manualmente cientos de páginas.
- Verificación de completitud de informes de autoevaluación: dado un contexto documental con listas de criterios, el modelo incluye todos los elementos presentes, útil para comprobar que un informe cubre cada característica exigida.
- Rechazo controlado ante preguntas fuera de dominio: al estar entrenado con ejemplos sin respuesta, el modelo devuelve la frase exacta de rechazo cuando el contexto no contiene la información, lo que reduce alucinaciones en consultas oficiales.
- Apoyo a la elaboración de respuestas a pares académicos: el modelo puede redactar borradores citando los documentos fuente, que luego revisa un humano antes de incorporarlos a un proceso oficial.
- Formación de nuevos evaluadores: como herramienta de consulta interna para que el personal de la universidad se familiarice con los criterios de acreditación y sus fuentes documentales.
- Integración en un chatbot institucional con trazabilidad: la citación obligatoria `[Fuente: nombre_documento.pdf]` permite auditar cada respuesta y rastrear el documento original, requisito habitual en entornos regulados.
- Evaluación comparativa de pipelines RAG: el modelo sirve como generador de referencia para medir fidelidad y completitud frente a otros modelos (Llama 3.3 70B, versiones anteriores como acredita v1) con el mismo contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla de evaluación con columnas para "Este modelo", "Llama 3.3 70B (mismo contexto)" y "acredita v1", con métricas de respuestas aprobadas, fidelidad (1-5), completitud (1-5) y rechazo correcto sin información, pero las celdas están vacías y el autor indica que deben completarse con los resultados de la celda de evaluación. No se deben asumir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 65 GB en bf16; aproximadamente 18 a 20 GB cuantizado a 4 bits (NF4).
- GPU recomendadas: no se especifican en la model card; por tamaño, un modelo de 32,8B en bf16 requiere GPUs de 80 GB (A100, H100) o múltiples GPUs consumer. En 4 bits NF4 cabe en una GPU de 24 GB (RTX 4090, RTX 3090) con margen ajustado.
- Cabe en GPU consumer: sí, en cuantización 4 bits NF4 sobre RTX 4090 o RTX 3090 (24 GB); en bf16 no cabe en una sola GPU consumer.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `AutoTokenizer` y `AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`, `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B ChatAcredita v4 | ~32,8B | No disponible (entrenamiento a 2560 tokens) | Sin datos publicados | Apache 2.0 | Hugging Face (raulgdp/qwen3-32b-acredita-v4) |
| Qwen/Qwen3-32B (base) | ~32,8B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Llama 3.3 70B Instruct | ~70B | No disponible en esta ficha | Usado como referencia en la tabla de evaluación (celdas vacías) | Licencia Llama 3.3 | Hugging Face |
| acredita v1 | No disponible | No disponible | Usado como referencia en la tabla de evaluación (celdas vacías) | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card. No hay datos de rendimiento publicados para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El juez del pipeline de entrenamiento es otro modelo de lenguaje (DeepSeek-R1-0528), que puede equivocarse; los datos aprobados heredan sus errores.
- La calidad de las respuestas depende del recuperador: si el contexto no trae la información, el modelo debería rechazar, pero no siempre lo hará.
- Entrenado exclusivamente con documentos de acreditación colombiana; no es fiable para otros marcos de acreditación ni para dominios distintos.
- No sustituye la revisión por personas de los resultados que se usen en procesos oficiales de acreditación.
- Fuera de un pipeline RAG, el modelo puede inventar datos; no está pensado para responder sin contexto documental.
- El prompt debe coincidir exactamente con el de entrenamiento (system prompt y formato de usuario con `Contexto documental:` y `Pregunta:`); desviaciones pueden degradar el comportamiento.
- Debe usarse `enable_thinking=False` en la plantilla de chat, ya que el entrenamiento se hizo sin bloque de razonamiento.
- Parte de los datos de entrenamiento son salidas de Llama 3.3 70B; antes de hacer público el modelo, el autor advierte de revisar las condiciones de la licencia de Llama 3.3 sobre el nombre de modelos derivados.
- Estado de investigación: el autor recomienda revisar la sección de evaluación antes de usarlo en decisiones reales.
- El número de ejemplos de SFT y DPO y si el DPO se aplicó no están completados en la model card.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/raulgdp/qwen3-32b-acredita-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Agente generador citado: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Agente juez citado: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
