# tuahashaikh/qwen2.5-0.5b-urdu-en-chat

## Resumen

Qwen2.5-0.5B Urdu–English Chat es un modelo de chat bilingüe de 0,5 mil millones de parámetros derivado de Qwen/Qwen2.5-0.5B, desarrollado por Muhammad Tuaha, Muhammad Hamza Faisal, Muhammad Shahzaib y Hassam Ali como proyecto de asignatura del curso de LLMs en NUST (Islamabad). El objetivo es adaptar un modelo pequeño de propósito general al urdu sin perder competencia en inglés, un escenario de baja disponibilidad de recursos lingüísticos.

El ajuste se hizo en dos fases mediante LoRA (r=64, alpha=128, dropout 0,05): un preentrenamiento continuado de 15 millones de tokens con 70 % de texto web en urdu y 30 % de Wikipedia en inglés como *replay*, seguido de un ajuste supervisado sobre unas 29.500 instrucciones bilingües en formato ChatML. Los adaptadores se fusionaron tras cada etapa, de modo que el repositorio contiene un modelo `transformers` plano y no un adaptador separado.

Su relevancia es metodológica: demuestra que un presupuesto muy reducido (una única GPU Kaggle T4 en fp16) permite mejorar de forma medible la fluidez y la coherencia de idioma en urdu sobre una base de 0,5B. El propio autor advierte que es un modelo de investigación para estudiar adaptación a idiomas de bajos recursos, no una fuente fiable de respuestas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste mediante LoRA fusionado |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B); 35,2M parámetros entrenables con LoRA (7,1 %) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (la secuencia de empaquetado del preentrenamiento fue de 1024 tokens) |
| Tipos de cuantizacion | No disponible; el autor usa fp16 durante el entrenamiento y fp32 en el ejemplo de inferencia |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atención y proyecciones MLP estándar de Qwen2. Sobre él se aplican dos fases de LoRA con r=64, alpha=128 y dropout 0,05 en las siete proyecciones de atención y MLP, lo que deja 35,2 millones de parámetros entrenables (7,1 % del total). Los adaptadores se fusionan tras cada etapa.

La primera fase es un preentrenamiento continuado sobre 15 millones de tokens (70 % texto web en urdu, 30 % Wikipedia en inglés como *replay*) empaquetados a 1024 tokens. Se ejecutaron 459 pasos (una época) con lr 2e-4 y programación coseno, con un *batch* efectivo de 32 secuencias. La segunda fase es un ajuste supervisado sobre unas 29.500 instrucciones en formato ChatML, aproximadamente la mitad en urdu, durante 1844 pasos (dos épocas) con lr 1e-4 y *batch* efectivo de 32 ejemplos. Todo el entrenamiento se realizó en fp16 sobre una única GPU Kaggle T4.

Los datos de ajuste supervisado provienen de `large-traversaal/urdu-instruct`, la parte en urdu de `CohereLabs/aya_dataset` y `yahma/alpaca-cleaned` para inglés. El corpus de preentrenamiento en urdu es un rastreo web limpiado y deduplicado procedente de una asignatura anterior y no está publicado. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con soporte de plantilla de chat ChatML.
- Traducción bidireccional urdu–inglés, que según la evaluación del autor es el área con mayor mejora (de 1,0 a 7,0 en la puntuación del juez LLM para urdu→inglés).
- Respuesta en el idioma del usuario: el 98 % de las respuestas salen en el idioma adecuado según la evaluación con juez LLM sobre 60 prompts.
- Respuesta a instrucciones supervisadas: preguntas y respuestas, resumen y traducción.
- No dispone de visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de *tool calling*, *function calling* ni uso en agentes multi-paso.

## Casos de uso

- Estudio académico de adaptación a idiomas de bajos recursos: el modelo sirve como caso reproducible de preentrenamiento continuado con *replay* en inglés y LoRA sobre una base de 0,5B, con código, informe y salidas de evaluación públicos en el repositorio de GitHub del autor.
- Prototipado de asistentes conversacionales bilingües en urdu/inglés en entornos con hardware muy limitado: al ocupar alrededor de 1 GB en fp16, puede ejecutarse en una CPU o en una GPU de gama baja para demos interactivas, como muestra el Space del autor.
- Traducción urdu→inglés de frases cortas en herramientas de preprocesado: la evaluación reporta una mejora sustancial en esta tarea frente a la base, lo que permite usarlo como primer filtro antes de un modelo mayor.
- Investigación sobre coherencia de idioma en modelos pequeños: útil para medir cómo escala la transferencia de conocimiento entre inglés y urdu en modelos de 0,5B mediante pruebas de idioma de respuesta.
- Generación de datos sintéticos o aumento de corpus en urdu para entrenamiento posterior, siempre con revisión humana dado el riesgo de contenido inventado.
- Comparativa de metodologías de ajuste: permite contrastar preentrenamiento continuado más SFT frente a SFT solo, dado que el autor publica resultados de ambos escenarios y ofrece el modelo de la fase intermedia (`qwen2.5-0.5b-urdu-cpt`).

## Benchmarks y rendimiento

Perplejidad sobre texto retenido (menor es mejor):

| Modelo | Urdu | Inglés |
|---|---|---|
| Qwen2.5-0.5B (base) | 13,39 | 13,04 |
| Qwen2.5-0.5B-Instruct | 14,37 | 13,60 |
| SFT solo (sin preentrenamiento continuado) | 9,65 | 13,92 |
| Este modelo | 6,45 | 12,71 |

Evaluación con juez LLM (Gemini) sobre 60 prompts (QA, resumen y traducción en ambos idiomas, puntuación 1-10):

| Modelo | Global | Prompts en urdu | Prompts en inglés | Respuestas en el idioma correcto |
|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 3,48 | 1,93 | 5,03 | 70 % |
| Qwen2.5-0.5B-Instruct | 3,35 | 1,13 | 5,57 | 82 % |
| SFT solo | 4,23 | 4,33 | 4,13 | 97 % |
| Este modelo | 4,30 | 3,83 | 4,77 | 98 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB en fp16 (0,5B de parámetros) y unos 2 GB en fp32, el tipo usado en el ejemplo de la model card.
- GPU recomendadas: el entrenamiento se realizó en una única T4 de Kaggle; para inferencia cualquier GPU con 2 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, T4, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna por encima de 2 GB.
- Opciones de despliegue: `transformers` estándar (es la librería declarada), compatible con text-generation-inference y endpoints según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño de 0,5B implica generación en decenas de tokens por segundo en CPU moderada y cientos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad Urdu | Puntuacion juez (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 0,5B | no disponible (empaquetado a 1024) | 6,45 | 4,30 | Apache 2.0 | Hugging Face (transformers) |
| Qwen2.5-0.5B (base) | 0,5B | contexto de Qwen2.5 | 13,39 | 3,48 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | contexto de Qwen2.5 | 14,37 | 3,35 | Apache 2.0 | Hugging Face |
| SFT solo (fase intermedia del proyecto) | 0,5B | no disponible | 9,65 | 4,23 | Apache 2.0 | Repositorio del autor |

La comparativa se limita a variantes de la misma familia Qwen2.5-0.5B porque no hay modelos bilingües urdu/inglés de 0,5B con benchmarks comparables en la información disponible.

## Limitaciones y advertencias

- Alucinación factual frecuente, especialmente en urdu: el autor documenta que, preguntado en urdu por la capital de Pakistán, el modelo nombra una ciudad incorrecta mientras responde bien en inglés. La fluidez formal no implica corrección del contenido.
- Modelo de 0,5B con solo 15 millones de tokens de preentrenamiento en urdu: transfiere poco conocimiento del inglés al urdu.
- Problema conocido de tokens basura al final de las respuestas: la incrustación de `<|im_end|>` está poco entrenada en la base y LoRA mantiene las incrustaciones congeladas, de modo que la distribución del siguiente token es casi plana y el modelo emite caracteres coreanos, chinos, tailandeses, `U+FFFD` o cadenas como `FilterWhere`. El autor recomienda recortar la salida en el primer token anómalo y el repositorio del proyecto incluye un `StoppingCriteria` para ello.
- Sin soporte documentado de *tool calling*, agentes o razonamiento multi-paso.
- El corpus de preentrenamiento en urdu no está publicado, lo que limita la reproducibilidad exacta del entrenamiento.
- Licencia Apache 2.0 para los pesos; los conjuntos de datos de ajuste mantienen sus propias licencias, que deben respetarse en uso comercial derivado.
- Descargas registradas en el momento de la consulta: 19; sin datos de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de la fase de preentrenamiento continuado: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-cpt
- Demo (Space): https://huggingface.co/spaces/tuahashaikh/urdu-english-chat
- Código, informe y salidas de evaluación: https://github.com/TUAHASHAIKH/LLM-project
- Dataset de instrucciones en urdu: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
