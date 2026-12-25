# soumandal/part2027-p2-qwen3-4b-lora-v4.0

## Resumen

El modelo `soumandal/part2027-p2-qwen3-4b-lora-v4.0` es un adaptador LoRA de PEFT sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el equipo SampleSizeOne (run `samplesizeone_1`). Está diseñado para la tarea PART 2027 (Parameterized Argumentative Reasoning Task, ArgMining 2027), que consiste en extraer grafos de ataque argumentativo a partir de documentos completos con enunciados de testigos y relaciones de acusación. El adaptador no resuelve el puzzle de extremo a extremo: lee el documento íntegro y genera un grafo de ataque en texto estructurado, línea a línea por enunciado, que después consume un parser regex y un solver de semántica argumentativa de Dung.

La relevancia del modelo radica en su enfoque neuro-simbiólico: el adaptador se limita a la extracción estructurada, mientras que las comprobaciones de validez sin etiquetas, la votación ponderada y el razonamiento exacto se delegan a componentes deterministas. Con la tubería completa, el equipo obtuvo 1.000 de macro-F1 binario y 1.000 de exact match estricto en los conjuntos de test 1 y 2 (n=1.000 cada uno), y 0,967 / 0,934 en el test 3 (n=1.000, con 200-500 enunciados y diseños desplazados), con un segundo puesto en el leaderboard de ambos subtasks.

El repositorio tiene un tamaño de 0,3 GB (solo los pesos del adaptador), está publicado en formato safetensors compatible con PEFT, y usa licencia Apache-2.0. Es un modelo de nicho, con 14 descargas en el momento de la consulta, orientado a investigadores y equipos que trabajen en minería de argumentos y razonamiento argumentativo estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-4B-Instruct-2507; LoRA r=32, alpha=64, dropout 0.05 en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parametros totales | 4.089B (4.022B base + 66.1M adaptador entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; los datos de entrenamiento llegan hasta 9.424 tokens |
| Tipos de cuantizacion | BF16 para entrenamiento e inferencia oficial (no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), repo 0.3 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0) |
| Libreria | peft, transformers |
| Dataset de entrenamiento | michiel/argpart y datos sinteticos |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA en precisión BF16 sobre Qwen3-4B-Instruct-2507. El rango es r=32 con alpha=64 y dropout 0.05, aplicado a los siete módulos lineales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Esto deja 66,1M de parámetros entrenables sobre un total de 4.089B. La optimización usa AdamW con lr=2e-4, betas 0.9/0.99, sin weight decay, warmup de 20 pasos, schedule coseno, grad clip 1.0, batching por presupuesto de tokens, pérdida solo en los tokens de respuesta y 1 época (1.966 pasos). El entrenamiento completo se realizó en 3,19 horas sobre 1x NVIDIA A100 80GB.

El conjunto de entrenamiento tiene 24.700 documentos con una media de 1.178 tokens y un máximo de 9.424: 5.700 del set de entrenamiento del organizador, 5.000 sintéticos en formato PART, 3.000 con formulaciones de ataque generadas desde plantillas de Qwen2.5-7B-Instruct, y 11.000 de dos generadores adicionales (5.000 + 6.000) que cubren enunciados de soporte/neutros, ataques negados y multi-target, layouts adicionales y hasta 220 testigos. El autor declara que no se usaron APIs cerradas ni comerciales. La innovación técnica destacable es la separación de responsabilidades: el adaptador produce un esquema de texto (una línea por enunciado en formato `Speaker>Target1,Target2` o `Speaker=CLAIM`, más una línea `ASSERTERS:`) que después consume un parser regex, comprobaciones de validez sin etiquetas, votación ponderada y un solver exacto de semántica de Dung para responder ambos subtasks.

## Capacidades

- Extracción de grafos de ataque argumentativo a nivel de documento completo, con una línea de salida por enunciado.
- Identificación de relaciones de acusación (attack edges) y de relaciones de soporte/neutralidad.
- Detección de ataques multi-target (`Speaker>Target1,Target2`) y enunciados simples (`Speaker=CLAIM`).
- Generación de la lista de asserters de la afirmación consultada (`ASSERTERS:`), con `-` cuando la pregunta pide qué testigos pueden ser creídos.
- Soporte de razonamiento estructurado salida-adentro: el modelo no responde al puzzle, sino que produce la representación intermedia para un solver determinista.
- Compatible con modo chat de Qwen3 (`enable_thinking=False`) y con decodificación greedy.
- Capacidad multilingüe limitada: solo inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking nativo.

## Casos de uso

- Investigación en minería de argumentos: el adaptador permite construir grafos de ataque sobre corpus argumentativos (noticias, transcripciones, debates) y alimentar un solver de semántica de Dung para obtener respuestas exactas sobre credibilidad de testigos o sobre la afirmación objetivo. Adecuado porque el esquema de salida es directamente parseable con regex y desacopla la extracción de la inferencia simbólica.
- Evaluación de robustez en PART 2027: investigadores que participen en la edición ArgMining 2027 pueden usar el adaptador como extractor de referencia y comparar con su propio pipeline, gracias a la reproducibilidad que ofrece el repositorio (semilla 0, configuración YAML publicada, sha256 de pesos incluido).
- Generación de datasets etiquetados en formato PART: el adaptador puede aplicar sobre documentos nuevos para producir propuestas de grafos de ataque que, tras comprobación humana, sirven para arrepentir conjuntos de entrenamiento o evaluación.
- Atención al estado de la argumentación en foros y plataformas de debate: con 200-500 enunciados por documento, el modelo maneja hilos largos; el presupuesto de 11 tokens por enunciado más 40 (hasta 6000 tokens de generación) cubre documentos de esa escala.
- Construcción de asistentes de verificación de discursos: un pipeline con el adaptador más el solver de Dung permitiría responder preguntas del tipo "¿qué testigos son fiables?" sobre transcripciones de audiencias o discursos parlamentarios una vez adaptado al dominio.
- Chat conversacional con modo sin razonamiento (`enable_thinking=False`): el adaptador se integra en el chat template de Qwen3, lo que facilita el despliegue mediante vLLM en un servicio HTTP de extracción documental a petición.
- Etiquetado automático en herramientas de forense de conflictos o de análisis de ataques de credibilidad: por su salida regex-compatible, puede integrarse en sistemas de extracción de estructura argumentativa sin reentrenar un modelo completo.

## Benchmarks y rendimiento

Resultados oficiales del pipeline completo (adaptador + parser regex + comprobaciones de validez + votación + solver de Dung):

| Split | Binary Macro-F1 | Binary Acc. | Multi-Label Strict Exact Match | Multi-Label Mean F1 |
|---|---|---|---|---|
| Test Set 1 (n=1.000) | 1.000 | 1.000 | 1.000 | 1.000 |
| Test Set 2 (n=1.000) | 1.000 | 1.000 | 1.000 | 1.000 |
| Test Set 3 (n=1.000; 200-500 enunciados, layouts desplazados) | 0.967 | 0.975 | 0.934 | 0.982 |

Ablación (solo adaptador + solver, sin parser regex, validaciones, name grounding, votación ni chunked retry):

| Split | Binary Macro-F1 | Multi-Label Strict Exact Match |
|---|---|---|
| Test Set 2 | 0.954 | 0.835 |
| Test Set 3 | 0.795 | 0.464 |

Ranking: 2.º puesto en ambos subtasks del leaderboard de Test Set 3. La ablación se ejecutó posteriormente al cierre del plazo sobre las etiquetas publicadas. No hay datos MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B-Instruct-2507 en BF16 ocupa aproximadamente 8 GB de pesos más KV cache. Con 8-16 GB de VRAM es suficiente para inferencia local en GPU; el adaptador añade 66,1M de parámetros (~0,13 GB en BF16).
- GPU recomendadas: entrenamiento en 1x NVIDIA A100 80GB (3,19 h documentadas). Para inferencia, cualquier GPU con >= 10 GB en BF16; opciones como RTX 3090/4090, A100 40/80 GB, H100.
- Consumer GPU: cabe en RTX 3090, RTX 4090 y RTX 4080 Super con BF16. En GPUs de 8 GB habría que cuantizar a 8 bits (aunque el autor no libera pesos cuantizados; habría que generarlos con llama.cpp o tooling PEFT).
- Opciones de despliegue: vLLM (el run oficial usó vLLM en BF16 con decodificación greedy y chunked retry cuando hay más de 60 enunciados, con chunk_size=80); PEFT + transformers (código de ejemplo en la model card); llama.cpp/Ollama serían viables tras conversión del adaptador y del base a GGUF, pero no se documentan.
- Contexto de generación: presupuesto de `11 * enunciados + 40` tokens, con tope de 6000 en el ejemplo. Para documentos de 500 enunciados, se recomienda chunked retry (chunk_size=80).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El modelo pertenece a una categoría muy específica (extractores de grafos de ataque argumentativo con enfoque neuro-simbólico) para la que no se dispone de alternativas comparables con sus mismos parámetros y licencia. Alternativas potencialmente comparables en el espacio general de modelos de 4B instruct:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Uso en PART 2027 |
|---|---|---|---|---|---|
| soumandal/part2027-p2-qwen3-4b-lora-v4.0 | 4.089B (66,1M LoRA) | no disponible (hasta 9.424 tokens de entrenamiento) | Apache-2.0 | Publico en HF | Si, especializado |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022B | no disponible en esta ficha | Apache-2.0 | Publico en HF | Base general, sin adaptacion a PART |
| Otros adaptadores PART 2027 | no disponible | no disponible | no disponible | no disponible | Especializados, pero no referenciados en la informacion |

## Limitaciones y advertencias

- Alcance estrictamente acotado a la tarea PART 2027: el adaptador no es un asistente general; fuera de la extracción de grafos de ataque rinde peor que el modelo base.
- Dependencia del pipeline externo: el solver, el parser regex, las comprobaciones de validez y el chunked retry no están en el repositorio. Usado solo el adaptador + solver, el rendimiento cae (0,954/0,835 en Set 2; 0,795/0,464 en Set 3), así que no se puede reproducir el resultado oficial sin reconstruir el pipeline.
- Riesgo de alucinación: en documentos de más de 60 enunciados el autor recomienda chunked retry, lo que indica sensibilidad a secuencias largas. La salida no está validada internamente; las comprobaciones de validez son un componente aparte.
- Idioma: solo inglés. No se garantiza rendimiento en castellano ni en otros idiomas aunque el base sea multilingüe.
- Sesgos: no documentados por el autor; el entrenamiento usa datos del organizador y datos sintéticos, sin información sobre composición social o demográfica de los documentos.
- Restricciones de licencia comercial: Apache-2.0, permisiva y compatible con uso comercial. Sin embargo, la model card no ofrece garantías de que el pipeline completo (no liberado) esté disponible con la misma licencia.
- Fecha de congelación y estado: el modelo se congeló con fecha 2026-12-06; la tarea ArgMining 2027 puede cambiar sus requisitos y versiones de evaluación. Es un repositorio con 0 likes y 14 descargas, mantenido por un usuario individual.
- Uso de etiquetas think: el autor desactiva explícitamente el razonamiento (`enable_thinking=False`); activarlo no está soportado y puede alterar el esquema de salida esperado.
- Formato de salida sensible: se necesita el texto exacto de la instrucción (INSTRUCTION) en el mensaje de usuario o el parser fallará. La model card da el texto literal; cualquier cambio rompería el pipeline.
- Comportamiento en documentos con más de 220 testigos o de layouts muy alejados no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/soumandal/part2027-p2-qwen3-4b-lora-v4.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento referencia: https://huggingface.co/datasets/michiel/argpart
- Tarea PART 2027 (ArgMining 2027): no disponible en la información proporcionada (referencia mencionada en la model card sin URL)
- Repositorio de código/solver: no disponible incluido en el repositorio del adaptador (el autor indica que el solver y el resto del pipeline no están incluidos)
- Paper del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
