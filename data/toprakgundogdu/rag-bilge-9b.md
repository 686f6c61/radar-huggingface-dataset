# ToprakGundogdu/RAG-Bilge-9B

## Resumen

RAG-Bilge-9B es un ajuste fino de la comunidad sobre DenizDius/Bilge-9B-Talimat, modelo que a su vez deriva de BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Lo publica el usuario ToprakGundogdu en Hugging Face y no es una versión oficial ni está avalado por TÜBİTAK BİLGEM. Está diseñado como generador específico para recuperación aumentada (RAG) en turco: responde a partir de pasajes numerados, cita la fuente con el formato `[Belge N]` y se abstiene con una frase fija cuando la respuesta no aparece en los documentos.

El modelo cuenta con 9.031.693.312 parámetros (unos 9B) en formato safetensors, con un repositorio de 18,1 GB, y soporta turco e inglés. Su relevancia radica en que aborda dos problemas típicos de los generadores RAG en producción: la fidelidad de las citas y la tasa de falsas abstencias. Según la model card, consigue un 100 % de citas correctas en WikiRAG (holdout de 120 elementos) y un 0 % de falsas abstencias, frente a modelos base como Bilge-9B-base (36,2 % de falsas abstencias) o Kıvılcım-Bilge-9B-Instruct-TR (29,8 %).

Se distribuye bajo la licencia Bilge Community 1.0 y requiere `transformers>=5` para su carga en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según etiquetas del repositorio) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en bfloat16; el autor publica una variante GGUF Q4_K_M y evalúa en 4 bits con Transformers |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `DenizDius/Bilge-9B-Talimat`, que a su vez procede de `BILGEM-AI/Bilge-9B-base`. Las etiquetas del repositorio indican Qwen3 como arquitectura subyacente. El ajuste se realizó con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, en modalidad QLoRA con precisión fp16, durante 1 época (1007 pasos) en una GPU Colab T4 (el autor indica que no tenía acceso a A100). La pérdida final de entrenamiento fue 0,7992.

Los datos de entrenamiento combinan WikiRAG-TR con una mezcla de citación y abstención basada en TQuAD, más un 15 % aproximado de conversación turca (chat replay). Se reservó un holdout de 500 elementos disjuntos a nivel de documento y se evaluó de forma independiente con `RizgarOzan/turkish-rag-eval`, que no se usó en el entrenamiento. No se menciona uso de RLHF o DPO.

## Capacidades

- Generación de texto con formato RAG: responde a preguntas a partir de pasajes numerados (`[Belge 1]`, `[Belge 2]`...).
- Citación explícita de fuentes con el formato `[Belge N]` al final de la respuesta.
- Abstención controlada: devuelve la frase fija "Bu bilgi verilen belgelerde yer almıyor." cuando la respuesta no está en los documentos.
- Resistencia a distractores: 0 % de citas a pasajes distractores en las pruebas del autor.
- Conversación multi-turno básica gracias a la mezcla de chat replay turca (15 % del entrenamiento).
- Capacidades multilingües limitadas a turco e inglés.
- Uso exclusivo como generador de texto (pipeline `text-generation`); no se declaran capacidades de visión, audio ni tool calling.

## Casos de uso

- Atención al cliente en turco: integrado tras un recuperador (BM25 o embeddings) que inyecte los artículos de la base de conocimiento como `[Belge N]`, el modelo responde con citas trazables y se abstiene cuando la pregunta queda fuera del corpus.
- Asistentes sobre documentación legal o administrativa turca: la combinación de citación obligatoria y frase de abstención fija permite auditar cada respuesta y evitar que el modelo invente referencias a artículos inexistentes.
- Búsqueda empresarial (copilot interno): con un pipeline RAG que recupere pasajes de manuales o wiki corporativos, el modelo genera respuestas concisas con el número de documento, útil para que el empleado verifique la fuente.
- Evaluación de sistemas RAG: los datos del autor muestran que el modelo sirve como baseline determinista (sin juez LLM) para medir answer/abstain/citation sobre conjuntos turcos como WikiRAG o `turkish-rag-eval`.
- Generación de resúmenes citados: dado un conjunto de fragmentos numerados, se puede pedir un resumen o síntesis con referencias `[Belge N]` a cada afirmación, útil en informes de cumplimiento normativo.
- Filtro de alucinación en chatbots existentes: se puede sustituir el LLM generador de un chatbot turco por este modelo para reducir falsas abstencias (0 % en WikiRAG holdout) manteniendo la tasa de abstención correcta (96,2 %).
- Despliegue en entornos con GPU modesta: el autor evalúa en T4 y publica Q4_K_M; en RAG con una o dos consultas por usuario es una opción viable para servicios de bajo presupuesto.

## Benchmarks y rendimiento

Datos tomados de la model card del autor (evaluación determinista en T4, WikiRAG holdout primeros 120 elementos, conjunto completo `turkish-rag-eval` con 58 elementos, 50 prompts de chat sin documentos, `repetition_penalty=1.0`, 4 bits con Transformers y Q4_K_M con llama.cpp):

| Modelo | WikiRAG answer | WikiRAG cite | Abstain | False abstain | Distractor cite | turkish-rag-eval answer | Chat `[Belge` leaks |
|---|---|---|---|---|---|---|---|
| Bilge-9B-base | 51,1 % | 36,2 % | 96,2 % | 36,2 % | 26,6 % | 41,4 % | 27/50 |
| Bilge-9B-Talimat | 56,4 % | 31,9 % | 100 % | 6,4 % | 0 % | 39,7 % | 0/50 |
| Kıvılcım-Bilge-9B-Instruct-TR | 48,9 % | 45,7 % | 100 % | 29,8 % | 2,1 % | 34,5 % | 0/50 |
| Qwen3-8B | 79,8 % | 97,9 % | 100 % | 1,1 % | 0 % | 63,8 % | 0/50 |
| RAG-Bilge-9B | 83,0 % | 100 % | 96,2 % | 0 % | 0 % | 51,7 % | 0/50 |
| RAG-Bilge-9B Q4_K_M | 87,2 % | 100 % | 96,2 % | 0 % | 0 % | 65,5 % | 0/50 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; únicamente métricas específicas de RAG en turco. Cabe destacar que la variante Q4_K_M supera a la de bfloat16 en answer rate, probablemente por efecto de la cuantización en la longitud de salida; el autor no ofrece explicación.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~18 GB solo de pesos, más activaciones y KV cache; ~20–24 GB en total para una ventana moderada.
- VRAM estimada en Q4_K_M: ~5,5–6 GB de pesos; alrededor de 7–8 GB considerando contexto.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto largo; L4, T4 o RTX 4090/3090 son suficientes en cuantización 4 bits.
- Cabe en GPU de consumo en 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB) y en bfloat16 en RTX 4090 24 GB con contexto contenido.
- Opciones de despliegue: Transformers ≥5 (uso del autor), llama.cpp con GGUF Q4_K_M (evaluado por el autor), potencialmente vLLM/TGI/Ollama vía archivo GGUF (no verificado en la model card).
- Latencia y throughput: no disponible; la model card solo documenta que la evaluación se realizó en T4.
- Ajuste crítico de inferencia: `repetition_penalty=1.0`. El autor advierte que valores mayores que 1.0 rompen sufijos, números y EOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiRAG answer | WikiRAG cite | False abstain | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| RAG-Bilge-9B | 9B | no disponible | 83,0 % (87,2 % Q4_K_M) | 100 % | 0 % | bilge-community-1.0 | Hugging Face (ToprakGundogdu) |
| Bilge-9B-Talimat | 9B | no disponible | 56,4 % | 31,9 % | 6,4 % | no disponible en la información | Hugging Face (DenizDius) |
| Kıvılcım-Bilge-9B-Instruct-TR | 9B | no disponible | 48,9 % | 45,7 % | 29,8 % | no disponible en la información | Hugging Face |
| Qwen3-8B | 8B | no disponible | 79,8 % | 97,9 % | 1,1 % | Apache 2.0 (según fuentes públicas; no verificada en la información) | Hugging Face / Alibaba |

## Limitaciones y advertencias

- Modelo comunitario no oficial: no está aprobado ni evaluado por TÜBİTAK ni por TÜBİTAK BİLGEM, tal como advierte el propio autor.
- Licencia `bilge-community-1.0`: conviene revisar el texto en https://bilge.gov.tr/license antes de uso comercial o redistribución; los términos concretos no figuran en la información disponible.
- Entrenamiento limitado a 1 época y 1007 pasos en T4; no se ha experimentado con escalas mayores ni con RLHF/DPO.
- Riesgo de alucinación fuera del formato RAG: en prompts de chat sin documentos el autor comprueba que no aparezcan fragmentos `[Belge`, pero no se evalúa la veracidad factual.
- Restricción fuerte de inferencia: `repetition_penalty=1.0`; valores superiores degradan la salida (sufijos, números, EOS).
- Idiomas limitados a turco e inglés; no hay soporte documentado de español ni de otros idiomas.
- La abstención tiene una tasa de acierto del 96,2 %, no del 100 %: existe un ~4 % de casos en los que no se abstiene cuando debería.
- Número de descargas y likes es 0 (cálculo en fecha de creación), por lo que la robustez de la evaluación no está respaldada por terceros independientes; solo hay un conjunto de evaluación externo (`RizgarOzan/turkish-rag-eval`).
- No se ha documentado la longitud de contexto máxima; el caso de uso RAG debería limitarse a conjuntos de pasajes moderados hasta verificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToprakGundogdu/RAG-Bilge-9B
- Modelo base: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo raíz (TÜBİTAK BİLGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Conjunto de evaluación independiente: https://huggingface.co/datasets/RizgarOzan/turkish-rag-eval
- Licencia: https://bilge.gov.tr/license
