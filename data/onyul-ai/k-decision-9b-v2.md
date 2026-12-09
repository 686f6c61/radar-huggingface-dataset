# onyul-ai/K-Decision-9B-v2

## Resumen

K-Decision-9B v2 es un modelo de decisión estructurada especializado en coreano, desarrollado por ONYULTEA en colaboración con la Universidad de Hallym. A diferencia de un modelo generativo convencional, recibe como entrada un estado (descripción de una situación) y un conjunto de preguntas tipadas, y devuelve en un único forward pass una distribución de probabilidad calibrada sobre todas las opciones posibles para cada pregunta. El modelo se presenta como un "motor de decisión" ligero y compatible con el paradigma System One / Jev.

Técnicamente es un fine-tuning supervisado (LoRA con r=32) sobre el modelo base Qwen/Qwen3.5-9B, con 8.953.803.264 parámetros totales (aproximadamente 9B). La arquitectura subyacente es la del transformer de Qwen3.5 en su variante de texto (`qwen3_5_text`), y el modelo se distribuye en formato safetensors con licencia Apache 2.0. El repositorio ocupa 17,9 GB.

Su relevancia radica en que aborda un problema distinto al de la generación de texto: la clasificación y enrutamiento con probabilidades calibradas y tipadas, orientado a sistemas de decisión deterministas (por ejemplo, enrutamiento de quejas ciudadanas a departamentos, evaluación de urgencia o cumplimiento normativo). El modelo fue entrenado y servido en una única GPU de consumo de 24 GB, lo que lo hace accesible para despliegues de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, variante `qwen3_5_text`); fine-tuning LoRA r=32 (int8) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenamiento y servicio en int8 según la model card) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B parámetros en su variante de texto. Sobre esa base se aplica un fine-tuning con LoRA de rango 32 en int8, según indica la model card, llevado a cabo en una sola GPU de consumo de 24 GB. El resultado es un modelo que, en lugar de generar texto libre, produce decisiones estructuradas: para cada pregunta tipada (`choice`, `noul`, etc.) devuelve la opción seleccionada y una distribución de probabilidad calibrada sobre todas las opciones.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí menciona que se usaron las regulaciones de la Universidad de Hallym como material de referencia para el entrenamiento y evaluación de decisiones de cumplimiento normativo, y que el trabajo se realizó como colaboración industria-academia entre ONYULTEA y la Universidad de Hallym. La innovación principal es el formato de salida tipado con probabilidades calibradas en un único forward pass, junto con la compatibilidad declarada con el servidor `/v1/systemone` del repositorio del proyecto.

## Capacidades

- Decisión estructurada: recibe un estado y preguntas tipadas y devuelve respuestas con distribución de probabilidad sobre todas las opciones.
- Clasificación zero-shot: la pipeline declarada es `zero-shot-classification`.
- Probabilidades calibradas: la salida incluye probabilidades por opción (por ejemplo, `gas: 0.87, water: 0.05, road: 0.08`), lo que permite umbrales y enrutamiento con confianza.
- Tipos de pregunta: soporta al menos `choice` (elección entre criterios) y `noul` (decisión binaria/sí-no con probabilidad).
- Decisiones de cumplimiento normativo: entrenado con referencia a regulaciones de la Universidad de Hallym.
- Multilingüe limitado: coreano e inglés.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` y servidor `/v1/systemone`.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de quejas ciudadanas: el modelo recibe la descripción de una incidencia (por ejemplo, olor a gas) y devuelve el departamento competente con probabilidades, como en el ejemplo de la model card (gas 0.87, water 0.05, road 0.08). Es adecuado por su salida tipada y calibrada.
- Triaje de urgencia: con preguntas de tipo `noul`, evalúa si un caso es urgente (0.93 en el ejemplo) y permite priorizar colas de atención con un umbral de probabilidad.
- Cumplimiento normativo: clasifica casos contra reglamentos institucionales (se usaron las regulaciones de la Universidad de Hallym como referencia) para decidir si una solicitud cumple o no.
- Clasificación zero-shot de textos coreanos: al declararse como pipeline `zero-shot-classification`, puede asignar categorías definidas por el usuario sin reentrenamiento.
- Enrutamiento en atención al cliente: decide el departamento o flujo de resolución a partir de un estado textual, con una latencia p50 declarada de 168 ms.
- Sistemas de decisión de bajo coste: al entrenarse y servirse en una GPU de 24 GB, encaja en despliegues on-premise o de borde con requisitos de coste ajustados.
- Evaluación de conformidad en procesos internos: decisiones binarias o multietiqueta sobre políticas internas con probabilidades auditables.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LocalLLaMA typed-decisions (2.000 decisiones, ajustado) | 0.8295 |
| KoBEST, conversión de 5 tareas (2.600 ítems) | 0.866 |
| Korean Life-Domain Holdout (7 dominios) | 0.997 |
| korean-jev-decision-index (3.000 ítems) | 0.635 |
| Decision Index 0.3, suite pública (140.000 peticiones) | Índice 30.7 · 0 errores · p50 168 ms |

No se han publicado en la información disponible comparaciones directas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~9B parámetros; en int8 se sitúa en torno a 9-10 GB de pesos, y en fp16 en torno a 18 GB. La model card indica que se entrenó y sirvió en una GPU de consumo de 24 GB.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) es suficiente según el autor; para fp16 con margen, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) según la información del autor.
- Opciones de despliegue: el repositorio del proyecto incluye `src/serve_systemone.py` con el endpoint `/v1/systemone`; también es compatible con `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 168 ms y 0 errores en la suite de 140.000 peticiones del Decision Index 0.3.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-9B (aproximadamente 9B parámetros, licencia del modelo base no indicada en la información disponible), pero no se han publicado comparaciones de rendimiento frente a alternativas de clasificación o decisión.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K-Decision-9B-v2 | 8.953.803.264 | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Hugging Face |
| Alternativas de clasificación zero-shot | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización en coreano: el modelo está entrenado principalmente para coreano, con soporte declarado de inglés; su rendimiento en castellano no está documentado.
- No es un modelo generativo: no está pensado para generar texto libre, código ni mantener conversaciones; su salida es una decisión estructurada.
- Riesgo de calibración defectuosa fuera de dominio: las probabilidades calibradas pueden no ser fiables en dominios distintos a los de entrenamiento (el rendimiento en korean-jev-decision-index, 0.635, es notablemente inferior al de otros benchmarks).
- Sesgos: no se documentan análisis de sesgos en la model card.
- Alucinación: al ser un modelo de decisión, el riesgo se traslada a decisiones incorrectas con alta confianza; se recomienda validación con umbrales y revisión humana en casos críticos.
- Contexto: la longitud máxima de contexto no está disponible, lo que limita la planificación de entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se indica en la información disponible.
- Dependencia del servidor `/v1/systemone`: el formato de entrada/salida tipado requiere el servidor del proyecto o un cliente compatible; no es un uso estándar de `transformers`.
- Descargas y adopción bajas (188 descargas, 2 likes): ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onyul-ai/K-Decision-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto: https://github.com/onyultea/k-decision
- Sitio de ONYULTEA: https://onyultea.kr
- Universidad de Hallym: https://www.hallym.ac.kr
- Escuela de Software, Universidad de Hallym: https://sw.hallym.ac.kr
- Perfil del profesor Youngwoong Ko: https://sw.hallym.ac.kr/sw/3139/subview.do
