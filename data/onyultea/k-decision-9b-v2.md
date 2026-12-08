# ONYULTEA/K-Decision-9B-v2

## Resumen

K-Decision-9B-v2 es un modelo de decisión estructurada especializado en coreano, desarrollado por ONYULTEA en colaboración con la Universidad de Hallym. Se construye mediante un ajuste fino (LoRA, r=32, int8) sobre Qwen/Qwen3.5-9B y está diseñado para recibir un estado (state) y preguntas tipadas como entrada y devolver decisiones estructuradas con distribuciones de probabilidad calibradas sobre todas las opciones en un único forward pass.

El modelo se posiciona como un motor de decisión ligero ("System One") compatible con el ecosistema Jev, orientado a tareas de clasificación zero-shot y enrutado de decisiones. Su enfoque no es la generación libre de texto, sino la producción de salidas tipadas (choice, noul) con probabilidades asociadas, lo que lo hace adecuado para sistemas de enrutamiento, triaje y cumplimiento normativo.

Con 8.953.803.264 parámetros y un repositorio de 17,9 GB, el modelo se entrenó y sirve en una única GPU de consumo de 24 GB. Su relevancia actual radica en la combinación de un modelo base de 9B con un ajuste fino especializado que ofrece salidas calibradas y estructuradas, un nicho poco cubierto por los modelos generativos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), ajuste fino LoRA sobre Qwen3.5-9B |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (usado en el entrenamiento LoRA); no se detallan otras cuantizaciones |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9B parámetros, y se ajusta mediante LoRA con rango 32 y cuantización int8. El entrenamiento se realizó en una única GPU de consumo de 24 GB, lo que indica un proceso de ajuste eficiente en memoria. La model card menciona el uso de las regulaciones de la Universidad de Hallym como material de referencia para el entrenamiento y evaluación de decisiones de cumplimiento normativo.

La innovación principal es el paradigma de decisión en un solo forward pass: el modelo recibe un estado y un conjunto de preguntas tipadas (por ejemplo, choice con criterios, o noul para decisiones binarias) y devuelve una distribución de probabilidad calibrada sobre todas las opciones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Decisiones estructuradas tipadas (choice, noul) con probabilidades calibradas por opción.
- Clasificación zero-shot mediante criterios definidos en la pregunta.
- Enrutado de decisiones (route) hacia categorías predefinidas.
- Decisiones binarias (noul) con probabilidad asociada.
- Soporte de estados textuales como entrada (por ejemplo, descripciones de casos).
- Compatibilidad con el servidor `/v1/systemone` y el ecosistema Jev.
- Capacidades multilingües limitadas a coreano e inglés.
- No se documentan capacidades de tool calling, agentes multi-paso, visión o audio en la información disponible.

## Casos de uso

- Triaje de quejas ciudadanas: el modelo recibe la descripción de una incidencia (por ejemplo, olor a gas) y devuelve la ruta departamental con probabilidades (gas 0,87, agua 0,05, carreteras 0,08), lo que permite enrutar automáticamente la solicitud al departamento correcto.
- Cumplimiento normativo: se usa para evaluar si un caso cumple o no con un conjunto de regulaciones (por ejemplo, reglamentos universitarios), devolviendo una decisión binaria con probabilidad calibrada.
- Clasificación zero-shot de documentos: dado un estado textual y criterios definidos, el modelo asigna la categoría más probable sin necesidad de entrenamiento adicional por tarea.
- Sistemas de decisión en atención al cliente: enrutado de consultas a colas o agentes especializados según el contenido del mensaje, con probabilidades que permiten umbrales de confianza.
- Automatización de decisiones administrativas: evaluación de solicitudes o incidencias con salidas estructuradas que pueden integrarse en flujos de trabajo existentes.
- Filtrado y priorización: uso de la probabilidad de urgencia (noul) para priorizar casos en función de un umbral configurable.
- Integración en pipelines de decisión: el servidor `/v1/systemone` permite desplegar el modelo como servicio HTTP con respuestas JSON estructuradas.

## Benchmarks y rendimiento

| Benchmark | Puntuación |
|---|---|
| LocalLLaMA typed-decisions (2.000 decisiones, ajustado) | 0,8295 |
| KoBEST 5 tareas (2.600 ítems) | 0,866 |
| Korean Life-Domain Holdout (7 dominios) | 0,997 |
| korean-jev-decision-index (3.000 ítems) | 0,635 |
| Decision Index 0.3 public suite (140K peticiones) | Índice 30,7 · 0 errores · p50 168 ms |

No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- Entrenamiento y servicio en una única GPU de consumo de 24 GB (según la model card).
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo completo en safetensors ocupa 17,9 GB, por lo que en fp16 requeriría al menos ~18 GB, y en int8 ~9 GB.
- GPU recomendadas: no se especifican modelos concretos; una GPU de 24 GB es suficiente según el autor (por ejemplo, RTX 3090/4090 o A10G).
- Cabe en GPU de consumo de 24 GB según la model card.
- Opciones de despliegue: servidor propio `serve_systemone.py` del repositorio de GitHub; no se documentan vLLM, llama.cpp, Ollama o TGI.
- Latencia: p50 de 168 ms en la suite Decision Index 0.3 (140K peticiones). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| K-Decision-9B-v2 | 8,95B | no disponible | apache-2.0 | Decisión estructurada, coreano |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Generación de texto general |
| Modelos de clasificación zero-shot (generales) | variable | variable | variable | Clasificación sin ajuste específico |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización limitada al coreano e inglés; el rendimiento en otros idiomas no está documentado.
- El modelo está diseñado para decisiones estructuradas, no para generación libre de texto; su uso fuera de ese paradigma puede degradar la calidad.
- La puntuación en korean-jev-decision-index (0,635) es notablemente inferior a la de otros benchmarks, lo que sugiere variabilidad según la tarea.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, pero al ser un modelo de decisión, las probabilidades calibradas deben validarse en el dominio de aplicación.
- La licencia apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-9B.
- No se detallan limitaciones de contexto ni restricciones de producción adicionales.
- El modelo se entrenó con regulaciones de la Universidad de Hallym; su generalización a otros dominios normativos no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ONYULTEA/K-Decision-9B-v2
- Repositorio GitHub: https://github.com/onyultea/k-decision
- Sitio web de ONYULTEA: https://onyultea.kr
- Universidad de Hallym: https://www.hallym.ac.kr
- Escuela de Software, Universidad de Hallym: https://sw.hallym.ac.kr
- Perfil del profesor Youngwoong Ko: https://sw.hallym.ac.kr/sw/3139/subview.do
