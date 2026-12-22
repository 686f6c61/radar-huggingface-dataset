# RajeshKothiya/meddroid-v9-complex-v7

## Resumen

MedDroid-v9 Complex Cases v7 es un ajuste fino del modelo médico MedDroid-v9 (a su vez un LoRA sobre google/medgemma-4b-it) orientado a la emisión de segundas opiniones clínicas offline sobre casos complejos. Lo publica el usuario RajeshKothiya en Hugging Face y se distribuye como un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,5 GB, con 3.880.263.168 parámetros en los metadatos del Hub.

El modelo resuelve un problema muy concreto: producir salidas JSON estructuradas y válidas con un diagnóstico principal (p_dx) y una lista de diagnósticos diferenciales (p_qt) a partir de casos clínicos, penalizando explícitamente formatos inválidos, códigos ICD-10 erróneos y el eco de pistas del enunciado. Su relevancia radica en que, según la model card, eleva la validez de formato del 57 % al 92 % y reduce los errores de p_dx de 43 a 8 sobre el conjunto de evaluación retenido de 100 casos de MedCaseReasoning, lo que lo hace utilizable en entornos sin conexión con llama.cpp.

Se trata de un modelo de nicho, con 2 descargas y 0 likes en el momento de la consulta, pensado para investigación y soporte a la decisión clínica no comercial, no como herramienta de diagnóstico autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/medgemma-4b-it, vía LoRA MedDroid-v9); detalles internos no disponibles |
| Parametros totales | 3.880.263.168 (~3,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la evaluación se realizó con ctx=8192 |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes |
| Idiomas soportados | No disponibles |
| Licencia | other (términos de Google Health AI Developer Foundations + restricción a uso de investigación y soporte clínico no comercial) |
| Formato de pesos | GGUF (archivo único, ~2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un transformer decoder-only de unos 3,9 mil millones de parámetros, sobre el que se aplicó primero un LoRA (CryptoGod97/meddroid-v9-lora) y después un proceso de ajuste específico para casos complejos. El pipeline de entrenamiento descrito en la model card consta de tres fases: destilación JSON con pistas de profesor (136 casos únicos de train.parquet de zou-lab/MedCaseReasoning convertidos en 272 pares JSON sin pistas, validados con validate == [], rank == 1 y al menos 4 diferenciales), SFT con QLoRA durante 2 épocas a lr=3e-5 con entrenamiento solo sobre respuestas y MAX_SEQ=3072, y finalmente DPO denso aplicado 3 veces con la librería trl 1.20.0 (modelo de referencia congelado tras el SFT, beta=0.15, lr=8e-6, 2 épocas).

La innovación técnica principal es el diseño de las preferencias del DPO: se penalizan explícitamente las salidas con menos de 3 diferenciales, los códigos ICD-10 inválidos, el eco de las pistas del enunciado y el intercambio del orden del diagnóstico Rank-1. Este sesgo de entrenamiento explica la mejora de validez de formato (del 57 % al 92 %) y la práctica eliminación de errores de p_dx (de 43 a 8) observada en la evaluación.

## Capacidades

- Generación de texto clínico estructurado en JSON con campos p_dx (diagnóstico principal) y p_qt (diferenciales), con al menos 4 diferenciales exigidos en entrenamiento.
- Razonamiento clínico sobre casos complejos y emisión de segundas opiniones offline.
- Codificación ICD-10 dentro de las salidas (penalizada si es inválida durante el DPO).
- Formato conversacional (tag conversational en el Hub) y compatibilidad con endpoints.
- Evaluación realizada con llama.cpp en modo offline con ctx=8192 y temperatura 0,2.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Segunda opinión clínica offline: en entornos hospitalarios o rurales sin conexión a internet, el modelo puede ejecutarse con llama.cpp en local para generar un diagnóstico principal y una lista de diferenciales estructurada a partir de la historia del paciente, gracias a su formato GGUF Q4_K_M de 2,5 GB.
- Triage y priorización de casos complejos: la salida JSON con p_dx y p_qt permite alimentar sistemas de apoyo a la decisión que ordenan pacientes por riesgo o urgencia sin necesidad de postprocesado pesado, dado el 92 % de validez de formato reportado.
- Sistemas de soporte a la codificación clínica: la penalización de ICD-10 inválidos durante el DPO hace que el modelo sea útil como borrador de codificación diagnóstica que un profesional revisa después.
- Investigación en razonamiento médico: el modelo sirve como baseline reproducible sobre MedCaseReasoning para comparar técnicas de destilación y DPO en dominios clínicos, con métricas Top-1/Top-3/Top-5 y de validez de formato ya publicadas.
- Educación médica y simulación de casos: generación de diagnósticos diferenciales razonados para residentes que practican la formulación de hipótesis diagnósticas, siempre con supervisión docente.
- Integración en pipelines de evaluación offline: al ser un GGUF compatible con llama.cpp y con endpoints, puede desplegarse en estaciones de trabajo modestas para validar prompts y protocolos antes de pasar a modelos mayores.
- Prototipado de asistentes clínicos conversacionales: el formato conversacional permite construir chatbots de segunda opinión en entornos de investigación, con la advertencia de que no sustituyen el juicio médico.

## Benchmarks y rendimiento

Resultados reportados en la model card con llama.cpp offline, Q4_K_M, ctx=8192 y temperatura 0,2, sobre 100 casos retenidos de MedCaseReasoning:

| Modelo | Top-1 | Top-3 | Top-5 | Formato válido | Errores p_dx | Errores p_qt |
|---|---|---|---|---|---|---|
| v1 Baseline (CryptoGod97/meddroid-v9) | 22,0 % (22/100) | 38,0 % (38/100) | 40,0 % (40/100) | 57 % (43 errores) | 43 | 0 |
| v7 (este modelo) | 27,0 % (27/100) | 40,0 % (40/100) | 40,0 % (40/100) | 92 % (8 errores) | 8 | 0 |

Conjunto rápido test_cases_20.jsonl (20 casos):

| Métrica | Resultado |
|---|---|
| Top-1 | 45,0 % (9/20) frente al 35,0 % del baseline |
| Top-3 / Top-5 | 50,0 % (10/20) |
| Formato válido | 95 % (19/20) frente a 11/20 del baseline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M distribuida, más overhead de contexto (la evaluación usó ctx=8192, que añade memoria para la KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para Q4_K_M; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo holgadamente, aunque el modelo está dimensionado para equipos modestos.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 4-8 GB de VRAM, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, usado en la evaluación), Ollama, y servidores compatibles con endpoints; vLLM y TGI no están documentados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en MedCaseReasoning (100 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Complex Cases v7 (este) | ~3,88 B | No disponible (evaluado a 8192) | Top-1 27 %, formato 92 % | other (uso no comercial) | GGUF Q4_K_M en Hugging Face |
| MedDroid-v9 v1 Baseline (CryptoGod97/meddroid-v9) | ~3,88 B (misma base) | No disponible | Top-1 22 %, formato 57 % | No disponible | Referenciado como modelo base en el Hub |
| google/medgemma-4b-it | ~4 B | No disponible en esta ficha | No disponible | Google Health AI Developer Foundations Terms | Modelo original de Google |

No se dispone de datos comparativos con otros modelos médicos de tamaño similar (por ejemplo, variantes de MedGemma o Meditron) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: se aplican los términos de Google Health AI Developer Foundations y una restricción explícita a uso de investigación y soporte clínico no comercial; no es apto para diagnóstico autónomo ni para uso comercial sin revisión legal.
- Riesgo de alucinación clínica: el modelo es un ajuste fino de 3,88 B parámetros con Top-1 del 27 % en casos complejos; la mayoría de sus diagnósticos principales no coinciden con la referencia, por lo que cualquier salida requiere validación por un profesional sanitario.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre MedCaseReasoning, puede heredar los sesgos de ese dataset.
- Limitaciones de idioma: los idiomas soportados no están disponibles; el entrenamiento y la evaluación parecen centrados en inglés, por lo que el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: no se documenta la longitud máxima de contexto del modelo; la evaluación se hizo a 8192 tokens, y secuencias más largas pueden degradar la calidad o la validez del JSON.
- Caveat de producción: la validez de formato del 92 % implica que aproximadamente 1 de cada 12 salidas puede no ser JSON parseable; conviene incluir reintentos o validación estructural en cualquier pipeline.
- Advertencia de procedencia: el modelo tiene un historial de publicación muy limitado (2 descargas, 0 likes) y depende de un LoRA de terceros (CryptoGod97/meddroid-v9-lora) cuya documentación no está incluida en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RajeshKothiya/meddroid-v9-complex-v7
- Modelo base (LoRA): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo original de Google: https://huggingface.co/google/medgemma-4b-it
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Términos de Google Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
