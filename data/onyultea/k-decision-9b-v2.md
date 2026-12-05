# ONYULTEA/K-Decision-9B-v2

## Resumen

K-Decision-9B-v2 es un modelo de decisión estructurada especializado en coreano, desarrollado por ONYULTEA en colaboración con la Universidad de Hallym. Se construye mediante un ajuste fino (LoRA int8, r=32) sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8.950 millones de parámetros. Su propósito no es la generación libre de texto, sino actuar como motor de decisión: recibe un estado (una situación descrita) y un conjunto de preguntas tipadas, y devuelve en un único forward pass decisiones estructuradas con distribuciones de probabilidad calibradas sobre todas las opciones posibles.

El modelo encaja en el paradigma que el autor denomina "System One": respuestas de baja latencia y alta determinación en lugar de razonamiento multi-paso extenso. Soporta tipos de pregunta como elección entre categorías (choice) y decisión binaria (noul), devolviendo en cada caso la probabilidad asignada a cada opción. Esto lo hace útil para enrutamiento, clasificación y cumplimiento normativo automatizado, no para diálogo abierto.

Es relevante ahora porque propone un formato de decisión tipada con probabilidades calibradas, algo poco común en modelos de 9B orientados a clasificación zero-shot, y porque declara haberse entrenado y servido en una única GPU de consumo de 24 GB. Su alcance lingüístico se limita a coreano e inglés, y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B, tag `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (~8,95 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El autor menciona entrenamiento con LoRA int8; no se detallan otros formatos de cuantización publicados |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de tipo texto, y se ajusta mediante LoRA con r=32 y precisión int8, según declara el autor. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación principal no está en la arquitectura base, sino en la interfaz de decisión: el modelo se entrena para mapear un estado y preguntas tipadas a distribuciones de probabilidad calibradas sobre opciones, en un único forward pass, en lugar de generar texto libre.

El autor menciona entrenamiento y servicio en una sola GPU de consumo de 24 GB, lo que sugiere un proceso de ajuste eficiente en memoria. Se referencia el uso de normativa de la Universidad de Hallym como material para el entrenamiento y evaluación de decisiones de cumplimiento normativo (regulation compliance decision). No se documentan detalles sobre RLHF, DPO ni sobre la composición del corpus de ajuste.

## Capacidades

- Decisión estructurada tipada: devuelve elección entre opciones (choice) con probabilidades por opción, y decisión binaria (noul) con su probabilidad.
- Clasificación zero-shot: pipeline declarado `zero-shot-classification`.
- Probabilidades calibradas: el modelo reporta distribuciones de probabilidad sobre todas las opciones, no solo la etiqueta ganadora.
- Modo System One: respuesta en un único forward pass, orientado a baja latencia.
- Soporte de criterios por opción: las preguntas de tipo choice permiten definir criterios (por ejemplo, departamento de destino) con descripciones.
- Multilingüe limitado: coreano e inglés.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de solicitudes ciudadanas: el modelo recibe una descripción del caso (por ejemplo, olor a gas en una vivienda) y devuelve el departamento competente con su probabilidad, lo que permite dirigir tickets en sistemas de atención al ciudadano con umbrales de confianza configurables.
- Clasificación de urgencia: mediante preguntas de tipo noul, se puede etiquetar un caso como urgente o no urgente con una probabilidad asociada, útil para priorizar colas de atención en centros de llamadas.
- Cumplimiento normativo automatizado: el autor cita el uso de normativa universitaria como referencia; el modelo puede evaluar si una solicitud o actuación cumple una regla y devolver la decisión con probabilidad, integrándose en flujos de revisión.
- Triaje en atención al cliente: con contexto corto y respuestas deterministas, encaja en pipelines que necesitan clasificar la intención o el departamento sin generar texto libre, reduciendo coste frente a un LLM generativo.
- Clasificación zero-shot de textos en coreano: al declararse pipeline `zero-shot-classification`, puede usarse para etiquetar documentos con categorías definidas en tiempo de inferencia, sin reentrenamiento.
- Servicio de decisión de baja latencia: el autor reporta p50 de 168 ms en su suite pública de 140K peticiones, adecuado para APIs que requieren respuestas rápidas y deterministas.
- Evaluación de decisiones de cumplimiento en entornos académicos o administrativos: dado el respaldo de la Universidad de Hallym, puede emplearse como referencia en investigación sobre decisión automatizada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| LocalLLaMA typed-decisions (test, 400 casos / 2.000 decisiones, fitted) | 0,8295 (accuracy) |
| KoBEST 5-task conversion (2.600 ítems) | 0,866 |
| Korean Life-Domain Holdout (7 dominios) | 0,997 |
| korean-jev-decision-index (3.000 ítems) | 0,635 |
| Decision Index 0.3 public suite (140K peticiones) | Índice 30,7 · 0 errores · p50 168 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors a precisión completa (fp16/bf16) sobre ~8,95B parámetros, se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 20-24 GB para contexto moderado.
- El autor declara entrenamiento y servicio en una única GPU de consumo de 24 GB (int8 LoRA, r=32), lo que sugiere que el modelo cabe en GPUs como RTX 3090 o RTX 4090 con 24 GB.
- Para cuantizaciones de 8 bits o 4 bits (no publicadas explícitamente) se reduciría el requisito, permitiendo GPUs de 16 GB o menos, aunque no se documentan formatos GGUF.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para servicio en una sola tarjeta; A100/H100 para mayor concurrencia o contextos largos.
- Opciones de despliegue: el autor proporciona un servidor propio (`serve_systemone.py`) que expone `/v1/systemone`; al ser un modelo transformers con safetensors, es compatible con vLLM, TGI o llama.cpp si se generan los formatos correspondientes, aunque no se documenta soporte oficial.
- Latencia y throughput: p50 de 168 ms en la suite pública de 140K peticiones, según el autor; no se detalla throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K-Decision-9B-v2 | ~8,95B | No disponible | Decisión estructurada tipada, coreano | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | Generación de texto general | No disponible en la información | Hugging Face |
| Modelos de clasificación zero-shot de ~9B | Variable | Variable | Clasificación de texto | Variable | Variable |

No se dispone de datos de rendimiento comparables de otros modelos de decisión estructurada en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Especialización lingüística restringida a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No es un modelo generativo de propósito general: no está pensado para diálogo abierto, redacción ni razonamiento multi-paso.
- Riesgo de alucinación en las probabilidades: aunque se declaran calibradas, no hay verificación independiente de la calibración; los resultados de benchmarks son declarados por el autor y no verificados.
- El benchmark principal (LocalLLaMA typed-decisions) aparece marcado como "fitted", lo que puede implicar ajuste sobre el conjunto de evaluación y sobreestimar el rendimiento real.
- El resultado en korean-jev-decision-index (0,635) es notablemente inferior al de otros benchmarks, lo que sugiere variabilidad según el dominio.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso con estados largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se apoya en Qwen3.5-9B; conviene verificar las condiciones de la licencia del modelo base.
- El servidor de referencia es propio del autor (`serve_systemone.py`); no hay garantía de soporte en frameworks estándar sin conversión.
- Dependencia de la definición de criterios y tipos de pregunta: un diseño deficiente de las preguntas puede degradar las decisiones.

## Enlaces

- Hugging Face: https://huggingface.co/ONYULTEA/K-Decision-9B-v2
- Repositorio del servidor: https://github.com/onyultea/k-decision
- Sitio del autor: https://onyultea.kr
- Universidad de Hallym: https://www.hallym.ac.kr
- Escuela de Software, Universidad de Hallym: https://sw.hallym.ac.kr
- Perfil del profesor Youngwoong Ko: https://sw.hallym.ac.kr/sw/3139/subview.do
