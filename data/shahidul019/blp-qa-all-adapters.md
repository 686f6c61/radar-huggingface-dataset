# shahidul019/blp-qa-all-adapters

## Resumen

BLP-QA LoRA adapter collection es una colección de 37 adaptadores PEFT LoRA entrenados para tareas de question answering (QA) en cuatro idiomas del sur de Asia: bengalí (bn), inglés (en), asamés (as) e hindi (hi). El autor, shahidul019, publica estos adaptadores como artefactos independientes que requieren el modelo base correspondiente para su uso; no son modelos autónomos ni pesos fusionados. La colección ocupa aproximadamente 6,60 GiB e incluye únicamente los directorios `adapter/`, sin logs de entrenamiento, datasets ni predicciones.

El interés de esta publicación radica en su estructura de dos pistas (2A y 2B): la pista 2A entrena adaptadores por idioma sobre cuatro familias de modelos base distintos (Gemma 4 en variantes 12B, E2B y E4B, y Qwen 3.5 en variantes 4B y 9B), mientras que la pista 2B entrena un único adaptador compartido para los cuatro idiomas sobre Qwen 3.5 9B. Los adaptadores seleccionados alcanzan valores de F1 en dev de entre 0,5061 y 0,5882 según idioma y configuración.

La relevancia actual es doble: por un lado, ofrece un punto de partida reproducible para QA multilingüe de bajo recursos en lenguas infrarrepresentadas; por otro, documenta de forma transparente las decisiones de selección de modelo, las semillas y los hiperparámetros, lo que facilita la auditoría y la replicación. No obstante, la información pública sobre licencia, idiomas declarados en el Hub y pipeline es incompleta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre modelos base transformer (Gemma 4 y Qwen 3.5) |
| Parámetros totales | no disponible (depende del modelo base; los adaptadores LoRA son de rango 16) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Bengalí (bn), inglés (en), asamés (as), hindi (hi) |
| Licencia | no disponible (sujeta a la licencia de cada modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT LoRA) |

## Arquitectura y entrenamiento

Cada artefacto es un adaptador PEFT LoRA de rango 16, alpha 16 y dropout 0, diseñado para acoplarse a un modelo base concreto: `google/gemma-4-12B-it`, `unsloth/gemma-4-E2B-it`, `unsloth/gemma-4-E4B-it`, `Qwen/Qwen3.5-4B` o `Qwen/Qwen3.5-9B`. El adaptador seleccionado de la pista 2B (compartido para los cuatro idiomas) se entrenó sobre 37.301 ejemplos oficiales con muestreo uniforme por idioma (alpha 0), semilla 42 y 74.602 extracciones a lo largo de 4.663 pasos de optimizador. La revisión del modelo base utilizada fue `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

El entrenamiento empleó supervisión únicamente sobre la respuesta (answer-only supervision), tasa de aprendizaje 2e-4, dos épocas y longitud máxima de secuencia de 1.024 tokens. No se documentan fases de RLHF ni DPO, ni innovaciones arquitectónicas más allá del propio esquema LoRA. La colección incluye también variantes piloto (`standard_pilot`) y configuraciones alternativas de balanceo (`conditioned`, `language_topic_balanced`) que se conservan como referencia pero no fueron seleccionadas.

## Capacidades

- Generación de respuestas extractivas y abstractivas para question answering en bengalí, inglés, asamés e hindi.
- Adaptación por idioma (pista 2A) o adaptador único multilingüe (pista 2B) según el caso de uso.
- Entrenamiento con supervisión answer-only, orientado a producir respuestas concisas.
- Compatibilidad con el stack PEFT de Hugging Face para carga y fusión con el modelo base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a los cuatro idiomas entrenados; no hay evidencia de generalización a otras lenguas.

## Casos de uso

- QA extractivo en bengalí para atención al ciudadano: el adaptador `runs/2a/standard/gemma-4-12b/bn/adapter` (F1 dev 0,5328) permite responder preguntas sobre documentación administrativa en bengalí usando un modelo base de 12B con contexto de 1.024 tokens.
- QA en inglés sobre base Qwen 3.5 9B: el adaptador `runs/2a/standard/qwen3.5-9b/en/adapter` (F1 dev 0,5828) es el de mayor rendimiento registrado y encaja en pipelines de respuesta sobre corpus técnicos en inglés.
- Soporte en asamés: el adaptador `runs/2a/standard/qwen3.5-9b/as/adapter` (F1 dev 0,5342) cubre una lengua con escasa cobertura comercial y puede integrarse en asistentes de consulta documental.
- QA en hindi con modelo ligero: el adaptador `runs/2a/standard/gemma-4-e2b/hi/adapter` (F1 dev 0,5326) sobre Gemma 4 E2B permite despliegue en hardware modesto manteniendo calidad razonable.
- Servicio multilingüe unificado: el adaptador compartido `runs/2b/language_balanced_alpha0/qwen3.5-9b/adapter` (F1 macro dev 0,5502) reduce el coste operativo al servir los cuatro idiomas con un único checkpoint sobre Qwen 3.5 9B.
- Evaluación comparativa de modelos base para QA de bajo recursos: la colección permite contrastar Gemma 4 (12B, E2B, E4B) frente a Qwen 3.5 (4B, 9B) en las mismas condiciones de entrenamiento y datos.

## Benchmarks y rendimiento

Resultados de F1 en dev-test (BERTScore) reportados por el autor para los adaptadores seleccionados:

| Pista | Idioma | Modelo base | F1 dev | F1 dev-test |
|---|---|---|---:|---:|
| 2A | Bengalí | gemma-4-12B-it | 0,5328 | 0,5174 |
| 2A | Inglés | Qwen3.5-9B | 0,5828 | 0,5882 |
| 2A | Asamés | Qwen3.5-9B | 0,5342 | 0,5549 |
| 2A | Hindi | gemma-4-E2B-it | 0,5326 | 0,5061 |
| 2B | Macro (4 idiomas) | Qwen3.5-9B | 0,5502 | 0,5332 |
| 2B | Bengalí | Qwen3.5-9B | — | 0,5182 |
| 2B | Inglés | Qwen3.5-9B | — | 0,5784 |
| 2B | Asamés | Qwen3.5-9B | — | 0,5281 |
| 2B | Hindi | Qwen3.5-9B | — | 0,5082 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Gemma 4 12B en fp16 requiere aproximadamente 24 GB; Qwen 3.5 9B en fp16, unos 18 GB; Gemma 4 E2B y E4B, en torno a 5 y 9 GB respectivamente; Qwen 3.5 4B, unos 8 GB. Los adaptadores LoRA añaden una sobrecarga mínima (decenas de MB).
- GPU recomendadas: A100 40/80 GB o H100 para los modelos base de 9B y 12B en fp16; RTX 4090 (24 GB) suficiente para Qwen 3.5 9B y Gemma 4 12B en cuantización de 8 bits.
- Cabe en GPU de consumo: Gemma 4 E2B, E4B y Qwen 3.5 4B en fp16 en RTX 3060/4060 Ti (12–16 GB); Qwen 3.5 9B y Gemma 4 12B requieren cuantización para caber en 24 GB.
- Opciones de despliegue: PEFT + Transformers para carga de adaptadores; vLLM y TGI admiten adaptadores LoRA multi-tenant; llama.cpp y Ollama requieren fusión previa del adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLP-QA (esta colección) | Adaptadores LoRA r=16 sobre bases de 2–12B | 1.024 | QA multilingüe bn/en/as/hi | no disponible | Hugging Face, 37 adaptadores |
| Aya-101 / Aya-23 | 13B / 8B | 8K / 8K | Multilingüe general | CC-BY-NC / Apache 2.0 | Hugging Face |
| IndicBERT / IndicBART | 0,2B / 0,4B | 512 | NLU/NLG índicas | MIT | Hugging Face |
| Gemma 2 / Qwen 2.5 base | 2–27B | 8K–128K | Propósito general | Gemma Terms / Apache 2.0 | Hugging Face |

La comparación directa es limitada porque BLP-QA no es un modelo autónomo sino un conjunto de adaptadores; su rendimiento debe evaluarse siempre junto al modelo base correspondiente y bajo la licencia de este.

## Limitaciones y advertencias

- Los adaptadores no son modelos independientes: requieren descargar el modelo base y aceptar sus términos de acceso y licencia.
- La licencia de la colección no está declarada en el Hub; el uso comercial queda supeditado a la licencia de cada modelo base (Gemma Terms para las variantes Gemma, Apache 2.0 para Qwen).
- Contexto de entrenamiento limitado a 1.024 tokens; preguntas o documentos más largos pueden degradar la calidad.
- Cobertura lingüística restringida a bn, en, as e hi; no hay evidencia de generalización a otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mecanismos de mitigación ni evaluación de fidelidad factual.
- Sesgos potenciales derivados de los datasets de entrenamiento no documentados en la model card.
- El repositorio no incluye logs, datasets ni predicciones, lo que dificulta la auditoría externa del proceso de entrenamiento.
- Algunas variantes (piloto, conditioned, language_topic_balanced) no son los modelos seleccionados y pueden ofrecer rendimiento inferior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shahidul019/blp-qa-all-adapters
- Modelo base Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
- Modelo base Gemma 4 E2B: https://huggingface.co/unsloth/gemma-4-E2B-it
- Modelo base Gemma 4 E4B: https://huggingface.co/unsloth/gemma-4-E4B-it
- Modelo base Qwen 3.5 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería PEFT: https://github.com/huggingface/peft
