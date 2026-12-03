# samadpls/onepass-decision-qwen3-1.7b

## Resumen

onepass-decision-qwen3-1.7b es un modelo de decisión tipada desarrollado por samadpls, construido como un fine-tuning LoRA del modelo base Qwen3-1.7B de Alibaba. A diferencia de un modelo generativo convencional, onepass recibe un texto de estado y una batería de preguntas tipadas (sí/no, elección única o selección de nivel en una escala) y devuelve, en un único forward pass, una distribución de probabilidad sobre cada respuesta posible de todas las preguntas simultáneamente. No genera tokens: las respuestas se leen directamente de las puntuaciones del modelo, lo que elimina por diseño la posibilidad de salidas malformadas.

El modelo está calibrado: se entrenó sobre la proporción de anotadores humanos que eligieron cada opción, no sobre una única etiqueta mayoritaria. Esta calibración se aplica con una temperatura de 1.05. El entrenamiento utilizó 68.061 textos y 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, con solo 35 millones de parámetros entrenados mediante LoRA sobre los 1.700 millones totales.

Su relevancia actual reside en que ofrece una alternativa determinista y probabilística a los clasificadores basados en generación de texto, con licencia Apache-2.0 y un tamaño que permite despliegue en hardware modesto. Está disponible en formato transformers (bf16, LoRA fusionada), GGUF y adaptador LoRA separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con LoRA fusionada |
| Parámetros totales | 1.720.574.976 (1,7B) |
| Parámetros activos | No aplica (no es MoE); 35M entrenados con LoRA |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (repo principal); GGUF en repo separado (niveles no especificados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo separado); adaptador LoRA (repo separado) |
| Temperatura de calibración | 1.05 |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamaño del repo | 6,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre él se aplicó un fine-tuning LoRA que entrena 35 millones de parámetros, tras lo cual el adaptador se fusionó en los pesos finales en bf16. La innovación clave no está en la arquitectura sino en la interfaz: en lugar de generar texto, el modelo lee las puntuaciones (logits) de los tokens correspondientes a las letras de opción (A, B, C...) y las convierte en probabilidades normalizadas. Así, para cada pregunta tipada se obtiene una distribución sobre sus opciones, todo en un solo forward pass y sin decodificación autoregresiva.

El entrenamiento utilizó 68.061 textos con 138.928 preguntas provenientes de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, Civil Comments, PAWS, VitaminC, SMS Spam, Banking77, CLINC OOS, DBpedia 14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER emotion intensities, además de conjuntos sintéticos de decisiones tipadas. La calibración se realizó sobre la distribución de respuestas de anotadores humanos (no sobre etiquetas únicas), con una temperatura de 1.05 aplicada en inferencia. El modelo se evaluó en el split de test de LocalLLaMA/typed-decisions, un conjunto en el que no fue entrenado.

## Capacidades

- Clasificación tipada en un solo paso: responde preguntas de sí/no, elección única y selección de nivel en una escala, devolviendo probabilidades para todas las opciones.
- Salida siempre bien formada: al leer las puntuaciones en lugar de generar texto, no puede producir respuestas malformadas o fuera de formato.
- Calibración probabilística: las probabilidades reflejan la proporción de anotadores humanos que eligieron cada opción.
- Procesamiento por lotes de preguntas: responde varias preguntas sobre un mismo texto de estado simultáneamente en un único forward pass.
- Soporte de múltiples tipos de pregunta mediante el esquema noul (sí/no), choice (elección única) y score (nivel en escala).
- Capacidad conversacional y de generación de texto heredada del modelo base Qwen3-1.7B (no es el foco del fine-tuning).
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento explícito documentados en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo devuelve en una sola pasada la probabilidad de que requiera reembolso (sí/no) y el equipo destinatario (elección entre opciones como facturación, técnico o ventas), con probabilidades calibradas para umbralizar la derivación automática.
- Moderación de contenido: clasificar comentarios según presencia de odio, intensidad emocional o toxicidad usando preguntas tipadas, aprovechando la calibración para fijar umbrales de revisión humana.
- Validación de respuestas en pipelines RAG: comprobar si una respuesta generada está respaldada por el contexto recuperado (pregunta sí/no), con la ventaja de que el modelo rinde especialmente bien en este tipo de verificación según los datos publicados.
- Triaje de incidentes de seguridad: etiquetar trazas de agentes y eventos de seguridad con preguntas de elección y nivel, en un solo paso por evento.
- Procesamiento de facturas y documentos: extraer decisiones tipadas (tipo de documento, nivel de confianza, categoría) de forma determinista y sin riesgo de salidas corruptas.
- Evaluación de calidad de resúmenes: asignar un nivel en una escala a la calidad de un resumen, con distribución de probabilidad que refleja el desacuerdo entre anotadores.
- Clasificación de intenciones en asistentes conversacionales: determinar la intención del usuario entre un conjunto cerrado de opciones con probabilidades calibradas para decidir si se responde automáticamente o se escala.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions. Accuracy: mayor es mejor. KL respecto al gold, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-1.7B sin fine-tuning | 0,278 | 1,914 | 0,812 | 0,611 |
| Frecuencias de etiquetas del train split (ignora la entrada) | 0,481 | 0,327 | 0,181 | 0,036 |
| onepass 1.7B | 0,646 | 0,236 | 0,129 | 0,076 |

Desglose por tipo de pregunta y flujo de trabajo (onepass 1.7B):

| Categoría | Accuracy |
|---|---|
| Sí/no | 0,755 |
| Elección única | 0,605 |
| Selección de nivel | 0,594 |
| Trazas de agente | 0,574 |
| Atención al cliente | 0,686 |
| Facturas | 0,654 |
| Incidentes de seguridad | 0,668 |

Conjuntos humanos retenidos (nunca vistos en entrenamiento):

| Conjunto | Siempre la respuesta más común | Accuracy antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0,483 | 0,495 → 0,476 |
| Cosmos QA (sentido común, elección) | 0,260 | 0,529 → 0,506 |
| SummEval (calidad de resumen, nivel) | 0,651 | 0,073 → 0,376 |
| RAGTruth (¿respuesta respaldada?, sí/no) | 0,768 | 0,476 → 0,760 |

La accuracy es mixta en estos conjuntos, pero las probabilidades mejoran en todos ellos: el KL respecto al gold cae en los cuatro.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,5 GB solo para pesos (1,7B parámetros × 2 bytes), más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,8 GB; en 4 bits, alrededor de 1 GB.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares con holgura.
- GPU profesionales recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp mediante los GGUF del repo separado, Ollama a partir de los GGUF, y TGI (el repo incluye la etiqueta text-generation-inference y endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un único forward pass sin decodificación, la latencia es sustancialmente menor que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-decision-qwen3-1.7b | 1,7B | No disponible | Decisión tipada calibrada, un solo paso | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen3-1.7B (base) | 1,7B | No disponible | Generación de texto | Apache-2.0 | Hugging Face |
| onepass-decision-qwen3-0.6b | 0,6B | No disponible | Decisión tipada calibrada, un solo paso | Apache-2.0 | Hugging Face |

Frente a Qwen3-1.7B sin fine-tuning, onepass mejora la accuracy en el benchmark de decisiones de 0,278 a 0,646 y reduce el Brier de 0,812 a 0,129. La variante de 0,6B ofrece el mismo enfoque con menor huella de hardware. No se dispone de datos de benchmarks comparativos con otros clasificadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- La accuracy en conjuntos humanos retenidos es mixta: en CondaQA y Cosmos QA el rendimiento tras el fine-tuning es similar o ligeramente inferior al del modelo base en accuracy, aunque las probabilidades mejoran.
- El modelo está diseñado exclusivamente para decisiones tipadas; usarlo como generador de texto libre no es su propósito y su calidad en esa tarea no está evaluada.
- Riesgo de alucinación en el sentido habitual reducido (no genera texto), pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- La ventana de contexto no está documentada; textos de estado muy largos pueden exceder la longitud soportada.
- Sesgos potenciales heredados de los 19 conjuntos de entrenamiento, incluidos conjuntos de moderación y emoción con sesgos demográficos conocidos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El ECE de 0,076 es superior al de la línea base de frecuencias de etiquetas (0,036), lo que indica que la calibración no es perfecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- GGUF para llama.cpp: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Variante de 0,6B: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
