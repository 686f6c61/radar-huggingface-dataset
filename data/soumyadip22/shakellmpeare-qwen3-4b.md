# Soumyadip22/ShakeLLMpeare-Qwen3-4B

## Resumen
ShakeLLMpeare-Qwen3-4B es un adaptador LoRA/QLoRA para Qwen/Qwen3-4B-Instruct-2507 que enseña al modelo a responder preguntas modernas con un registro en inglés isabelino (early modern English) al estilo de Shakespeare, manteniendo la corrección factual. Lo publica Soumyadip22 (proyecto ShakeLLMpeare) y se distribuye bajo licencia Apache 2.0.

El repositorio incluye seis versiones del adaptador (v1 a v6), con v6 como predeterminada en la raíz del repositorio. Todas se entrenaron con QLoRA de 4 bits (base NF4), lo que reduce drásticamente los requisitos de hardware durante el ajuste; la inferencia de evaluación se ejecutó localmente en una GTX 1650 Ti de 4 GB. El tamaño del repositorio es de 0,5 GB.

Es relevante como ejemplo de transferencia de estilo mediante adaptadores PEFT de bajo rango sobre un modelo instructivo de 4B, con un pipeline reproducible (Colab y Kaggle, GPUs T4) y una evaluación preliminar comparativa entre las seis versiones y condiciones base/prompted.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con adaptador LoRA/QLoRA de rango 8 (v1-v4) y rango 16 (v5-v6) |
| Parametros totales | No especificados para el adaptador; modelo base Qwen3-4B-Instruct-2507 (etiquetado como "4B") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la del modelo base) |
| Tipos de cuantizacion | Entrenamiento QLoRA con base en 4-bit NF4; pesos del adaptador en safetensors (inferencia en el formato del base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (safetensors) con config, tokenizer y chat template por version |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT (LoRA/QLoRA) sobre Qwen/Qwen3-4B-Instruct-2507 (relacion `adapter`). Las versiones v1 a v4 usan LoRA de rango 8 con alpha 16; v5 y v6 usan rango 16 con alpha 32. El entrenamiento partio de un base cuantizado en 4-bit NF4. La version v5 se entrenó durante dos épocas sobre las obras originales de Shakespeare a una tasa de aprendizaje de 5e-5; v6 parte de v5 y continúa tres épocas sobre el dataset Shakespearean-Q&A a 1e-4, manteniendo la pregunta visible como contexto y contribuyendo a la pérdida únicamente la respuesta del asistente (assistant-only loss). El entrenamiento inicial de Q&A se hizo en Colab y el resto en Kaggle, con dos GPU T4 en el experimento de dos etapas.

Fuentes de datos: el dataset Soumyadip22/Shakespearean-QA y el corpus de Shakespeare del Proyecto Gutenberg (ebook 100). No se documenta en la información disponible el numero de tokens de entrenamiento, la composición exacta del dataset, ni el uso de RLHF o DPO; el ajuste parece ser puramente supervisado (SFT) mediante LoRA.

## Capacidades
- Generación de texto conversacional en inglés con registro isabelino (early modern English).
- Transferencia de estilo / parafraseo culto manteniendo la respuesta factual sobre preguntas cotidianas y de conocimiento general.
- Instrucciones conversacionales (chat template incluido en cada versión).
- Razonamiento y resolución de preguntas de cultura general formuladas en inglés moderno, respondidas con vocabulario y sintaxis shakesperianos.
- Soporte de cuantización para inferencia ligera vía QLoRA/PEFT.
- Capacidad multilingüe: limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información proporcionada.

## Casos de uso
- Transferencia de estilo literario en educación: transformar explicaciones de conceptos cientificos o historicos a un registro isabelino para clases de literatura comparada o teatro, usando el adaptador cargado sobre Qwen3-4B-Instruct-2507.
- Generación de contenido tematico para escenarios ambientados en la época isabelina (videojuegos, teatro interactivo, ambientación de ficción historica): el modelo responde en registro coherente manteniendo corrección factual.
- Chatbots tematicos para museos, festivales renacentistas o eventos culturales: conversaciones en inglés isabelino sobre preguntas contemporaneas, con la advertencia de validar las respuestas factuales.
- Investigación académica sobre style transfer con PEFT: comparar adaptadores de distinto rango (r8 vs r16) y esquemas de entrenamiento (original works vs Q&A) para estudiar el equilibrio entre fidelidad de estilo y preservación de conocimiento.
- Generación de diálogos y guiones: escribir escenas o replicas en tono shakesperiano sobre temas modernos, sirviendo como borrador para dramaturgos o guionistas.
- Evaluación de modelos pequeños (4B) en tareas de seguir instrucciones con restricciones estilísticas: banco de pruebas para medir degradación factual al aplicar LoRA de dominio estilístico.

## Benchmarks y rendimiento
Evaluación preliminar con 240 respuestas (30 por condición, 8 condiciones) puntuadas por ChatGPT en escalas 1-5 separadas para corrección factual y estilo shakesperiano.

| Condición | Corrección factual | Estilo shakesperiano |
|---|---:|---:|
| Baseline | 4.03 | 1.00 |
| Prompted | 3.87 | 2.17 |
| v1 | 2.93 | 2.03 |
| v2 | 3.67 | 1.97 |
| v3 | 4.07 | 1.00 |
| v4 | 3.43 | 2.43 |
| v5 | 3.90 | 1.00 |
| v6 (default) | 3.80 | **2.50** |

v6 obtiene la mayor puntuación media de estilo (2,50/5) y mejora la corrección factual respecto a v4 (de 3,43 a 3,80). El autor advierte que rango, épocas, tasa de aprendizaje y answer-only loss cambiaron a la vez, por lo que la comparación no aísla el efecto de cada cambio. Las puntuaciones son juicios preliminares generados por IA. No se han publicado benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB; en 4-bit (NF4) alrededor de 3-4 GB, más overhead del adaptador (0,5 GB en el repositorio). El autor indica que la inferencia de evaluación se ejecutó localmente en una GTX 1650 Ti (4 GB).
- GPU recomendadas: cualquier GPU con >=8 GB (RTX 3060 Ti, RTX 4060) para bf16; GTX 1650 Ti / GPUs de 4 GB con cuantización. Para entrenamiento, el autor usó dos T4 (Kaggle) y Colab.
- Cabe en GPU de consumo: sí, con cuantización en tarjetas de 4 GB; en bf16 se recomienda >=8 GB.
- Opciones de despliegue: Transformers + PEFT (flujo del autor con `PeftModel.from_pretrained`); para servirlo con vLLM o TGI usualmente conviene fusionar el adaptador al modelo base antes de desplegar. llama.cpp/Ollama requerirían convertir a GGUF tras la fusión (no documentado por el autor).
- Latencia y throughput: no disponibles; no se han publicado metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShakeLLMpeare-Qwen3-4B (v6) | base 4B + LoRA r16 | No disponible | Factual 3.80, Estilo 2.50 (eval. propia) | Apache 2.0 | HF adaptador |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible aqui | Baseline Factual 4.03, Estilo 1.00 | Apache 2.0 | HF |
| Qwen3-4B-Instruct-2507 + prompting | 4B | No disponible | Prompted Factual 3.87, Estilo 2.17 | Apache 2.0 | HF |

Observación: el ajuste LoRA no supera al base en corrección factual (3,80 vs 4,03), pero sí incrementa notablemente el estilo (2,50 vs 1,00). Frente a prompting directo, v6 mejora el estilo (2,50 vs 2,17) con una leve caída factual (3,80 vs 3,87). No se han encontrado en la información disponible otros adaptadores comparables de style transfer shakesperiano.

## Limitaciones y advertencias
- Sesgos y dominio: entrenado únicamente en inglés y sobre el canon shakesperiano; el vocabulario isabelino puede introducir arcaísmos, ambigüedad o imprecisiones en temas técnicos modernos.
- Riesgo de alucinación: la evaluación indica una caída en corrección factual frente al base (3,80 vs 4,03); las respuestas estilizadas pueden perder exactitud.
- La comparativa entre versiones es preliminar y con juicios generados por IA (ChatGPT), no por evaluadores humanos; las puntuaciones no son comparables a benchmarks estándar.
- Longitud de contexto y comportamiento a largo plazo no documentados; limitado por el base.
- Uso comercial: licencia Apache 2.0 para el adaptador y el base, pero el material del dataset tiene condiciones y créditos propios que conviene revisar antes de uso comercial.
- Dependencia del base: requiere cargar Qwen/Qwen3-4B-Instruct-2507 con la versión correspondiente del adaptador; no es un modelo autocontenido.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Soumyadip22/ShakeLLMpeare-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset Shakespearean-QA: https://huggingface.co/datasets/Soumyadip22/Shakespearean-QA
- Demo en HF Spaces: https://huggingface.co/spaces/Soumyadip22/ShakeLLMpeare
- Repositorio GitHub: https://github.com/Soumyadip-gole/ShakeLLMpeare
- Corpus de Shakespeare (Gutenberg): https://www.gutenberg.org/ebooks/100
- Adaptadores por versión: https://huggingface.co/Soumyadip22/ShakeLLMpeare-Qwen3-4B/tree/main/adapters/v1 (y v2, v3, v4, v5)
- Resultados y scorecard: https://huggingface.co/Soumyadip22/ShakeLLMpeare-Qwen3-4B/tree/main/results
