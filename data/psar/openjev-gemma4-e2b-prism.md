# psar/openjev-gemma4-e2b-prism

## Resumen

openjev-gemma4-e2b-prism es un modelo derivado de google/gemma-4-E2B-it, desarrollado por el usuario psar, que transforma un decodificador de texto de Gemma 4 en un clasificador de decisiones con probabilidades calibradas. En lugar de generar texto libre, el modelo responde en un único forward pass a preguntas estructuradas del tipo noul (sí/no), choice (elección entre 2 y 255 opciones) y score (escalas ordinales de 2 o más niveles), devolviendo distribuciones de probabilidad y una medida de confianza calculada como `(n * p_max - 1) / (n - 1)`.

Técnicamente se apoya en una máscara de atención de estilo Prism (inspirada en Sarvam Prism): el bloque de estado y pregunta se lee de forma bidireccional, cada opción ve únicamente ese bloque y a sí misma, todas las opciones arrancan en la misma posición y el token `<|flag|>` posterior a cada opción actúa como token de respuesta. Una cabeza lineal sobre esos flags produce un logit por opción y el softmax correspondiente genera las probabilidades. El resultado es un modelo de 4.628.655.140 parámetros publicados en safetensors (9,3 GB en bf16, de los cuales 2,35B pertenecen a la tabla de embeddings por capa de Gemma 4), con código propio incluido en el repositorio y licencia restringida a investigación y uso no comercial.

La relevancia actual reside en que ofrece una alternativa determinista y calibrada a los pipelines basados en generación de texto para tareas de enrutamiento, seguridad de herramientas y toma de decisiones de agentes, con evaluación sobre DecisionBench y When2Call. La versión publicada en `main` es `sft-d3-03`, un ajuste supervisado por currículo con LoRA r16 sobre el checkpoint base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con máscara de atención Prism y cabeza lineal sobre tokens `<|flag|>` |
| Parametros totales | 4.628.655.140 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (el modelo se distribuye y evalúa en bf16/fp16/fp32) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | other (solo investigación y uso no comercial) |
| Formato de pesos | safetensors (con `trust_remote_code=True` y código propio en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un decoder de texto, y lo adapta mediante una máscara de atención tipo Prism: el bloque formado por `state` + pregunta se procesa de forma bidireccional, cada opción atiende a ese bloque y a sí misma (nunca a las demás opciones), todas las opciones se sitúan en la misma posición y el token `<|flag|>` que sigue a cada opción funciona como token de respuesta, viendo además los flags hermanos de su misma pregunta. Sobre esos flags se aplica una cabeza lineal que emite un logit por opción; un softmax por pregunta produce las probabilidades finales y la confianza se define como `(n * p_max - 1) / (n - 1)`, siguiendo la convención de Jev. El modelo soporta tres tipos de pregunta: `noul` (verdadero/falso), `choice` (de 2 a 255 opciones) y `score` (escalas ordinales de 2 o más niveles), devolviendo siempre un objeto JSON con tipo, respuesta, probabilidades y confianza.

El entrenamiento corresponde a la ejecución `sft-d3-03` (paso 1200 de 1200, el mejor por NLL de validación), un ajuste supervisado por currículo con LoRA de rango 16 y DDP sobre 2xT4 a 1.522 muestras por segundo. La cadena completa es `sft-d2-01` → `sft-d2-02` (tool calling) → `sft-d3-01` (etapa 1) → `sft-d3-03` (etapa 2). La etapa 1 incluye extracción de valores privados, enrutamiento de intenciones (77 y 151 intenciones), decisión sí/no sobre cláusulas legales, detección de amenazas, puerta de seguridad de herramientas, detección de anuncios en DOM y un conjunto nuevo de decisiones de herramienta call / ask / cannot, con un 20% de replay del mix de `sft-d2-02`. La etapa 2 añade enrutamiento a herramienta o a "none", siguiente paso de un agente de software, siguiente habilidad de un robot doméstico, selección de objetivo en página web, relevancia de producto, sección de patente y emparejamiento semántico de líneas, con un 20% de replay del mix de la etapa 1. Los datos de entrenamiento incluyen una fuente CC-BY-NC-4.0 (tickets de soporte), filas de DecisionBench bajo licencias por fila y 197 filas de Multimodal-Mind2Web (etiqueta `openrail`).

## Capacidades

- Clasificación de decisiones en un único forward pass con probabilidades calibradas y confianza explícita.
- Resolución de preguntas de tipo `noul` (sí/no), `choice` (hasta 255 opciones) y `score` (escalas ordinales).
- Invariancia frente al orden de las opciones gracias a la máscara Prism.
- Soporte de múltiples preguntas en una misma petición (`m.ask([r1, r2, ...])` procesa lotes).
- Enrutamiento de intenciones (77 y 151 intenciones en los conjuntos de entrenamiento).
- Decisiones de uso de herramientas: call_tool, ask_for_missing_info, answer_directly, cannot_answer.
- Puerta de seguridad de herramientas y detección de amenazas.
- Detección de anuncios en DOM y decisión de objetivo sobre páginas web.
- Clasificación de cláusulas legales (sí/no) y selección de secciones de patente.
- Planificación de siguiente paso en agentes de software y siguiente habilidad en robots domésticos.
- Emparejamiento semántico de líneas y evaluación de relevancia de producto.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo recibe el estado de la conversación y devuelve una distribución sobre las intenciones candidatas (hasta 255), permitiendo que el orquestador elija la rama con mejor probabilidad y utilice la confianza para escalar a un humano cuando baje de un umbral.
- Decisión de invocar herramientas en agentes: con estado, herramientas disponibles y pregunta del usuario, resuelve si hay que llamar a una herramienta, pedir información faltante, responder directamente o declarar imposibilidad, sustituyendo a la generación libre en el paso crítico de enrutamiento.
- Puerta de seguridad previa a la ejecución de herramientas: clasifica si una acción propuesta debe bloquearse antes de ejecutarse, con probabilidades calibradas que permiten fijar un umbral de rechazo conservador.
- Detección de contenido sensible en soporte al cliente: modelos entrenados con tickets de soporte (fuente CC-BY-NC) para clasificar amenazas, extracción de valores privados o cláusulas legales en conversaciones entrantes.
- Selección de objetivos en automatización web: dado el DOM o el estado de una página, elige entre opciones qué objetivo pulsar o en qué campo escribir, sin generar texto libre.
- Priorización de relevancia de producto en catálogos: puntuación ordinal con escala (`score`) sobre candidatos para reordenar resultados o filtrar lotes.
- Evaluación de calidad con calibración en pipelines de ML: al devolver probabilidades explícitas y confianza calculada, es útil como componente de decisión en sistemas donde importa la incertidumbre, no solo la clase predicha.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con `tools/eval_v2.py` de OpenJev sobre el checkpoint original):

| Eval | sft-d3-03 | sft-d3-01 | sft-d2-02 |
|---|---|---|---|
| DecisionBench held-out (7.172 filas, 43 tareas) | acc 0,779 | acc 0,781 | acc 0,771 |
| When2Call test (MCQ, 3.652 filas) | acc 0,771 | acc 0,758 | acc 0,590 |
| When2Call `call_tool` recall | 0,792 | 0,829 | 0,171 |
| When2Call `ask_for_missing_info` recall | 0,771 | no disponible | 0,894 |
| When2Call `cannot_answer` recall | 0,749 | no disponible | 0,761 |
| When2Call ECE | 0,125 | 0,124 | 0,30 |
| When2Call Decision Score (propia, estilo Artificial Analysis) | 80,5 | no disponible | 64,3 |

Notas de la model card: en DecisionBench held-out la diferencia frente al padre es de 0,7793 frente a 0,7814, dentro del ruido (dos errores estándar = 0,0086); las filas held-out no se entrenaron pero sí la partición de entrenamiento de DecisionBench y filas de los datasets públicos que alimentan algunas de sus tareas. La ganancia se concentra en las decisiones de herramienta frente a `sft-d2-02`. Decision Score se define como `50 * (1 + accuracy - Brier)`, no es una puntuación oficial ni de terceros.

## Requisitos de hardware

- Memoria de los pesos: 9,3 GB en bf16. La tabla de embeddings por capa de Gemma 4 ocupa 2,35B de los 4,65B parámetros y es un lookup.
- GPU recomendadas: T4 con `dtype=torch.float16` (dtype de entrenamiento), Ampere o posterior con `torch.bfloat16` y `device_map="cuda"`.
- Consumer GPU: cabe en GPUs de 12-16 GB en fp16/bf16 (por ejemplo RTX 4070 Ti Super, RTX 4080, RTX 4090); no cabe en GPUs de 8 GB sin cuantización adicional, que no está documentada.
- CPU: la configuración por defecto en bf16 funciona en CPU; en fp32 requiere aproximadamente 19 GB de RAM.
- Opciones de despliegue: carga directa con `transformers>=5.17` (probado con 5.17.0) y `torch`, usando `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documentan vLLM, llama.cpp, Ollama ni TGI; el modelo depende de código propio del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. La model card informa de 1.522 muestras/s en entrenamiento con DDP 2xT4, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openjev-gemma4-e2b-prism | 4,63B | No disponible | When2Call acc 0,771; DecisionBench held-out acc 0,779 | other (solo investigación y no comercial) | Hugging Face, 188 descargas |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | No disponible | Apache-2.0 según su card | Hugging Face |
| sft-d2-02 (version anterior del proyecto) | 4,63B | No disponible | When2Call acc 0,590; DecisionBench held-out acc 0,771 | other | Histórico del repositorio |
| sft-d3-01 (etapa 1 del proyecto) | 4,63B | No disponible | When2Call acc 0,758; DecisionBench held-out acc 0,781 | other | Histórico del repositorio |

No se dispone de comparativas frente a otros clasificadores de decisión de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y de calibración: aunque el modelo emite probabilidades, el ECE en When2Call es de 0,125, lo que indica que las probabilidades no son perfectamente fieles a la tasa de acierto real.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento incluye datasets públicos y tickets de soporte cuya composición no se detalla, lo que puede introducir sesgos de dominio y de idioma.
- Idiomas: la model card no declara idiomas soportados; todas las tareas descritas y los ejemplos son en inglés.
- Longitud de contexto: no se documenta; el modelo está diseñado para entradas de estado + pregunta, no para ventanas largas ni conversaciones multi-turno extensas.
- Licencia: los términos de uso son solo investigación y no comercial. Incluye datos CC-BY-NC-4.0, filas de DecisionBench con licencias por fila y filas de Multimodal-Mind2Web con etiqueta `openrail` (licencia con restricciones de uso). El base google/gemma-4-E2B-it se publica como Apache-2.0 según su card, pero la combinación en este modelo deriva en licencia `other` restringida.
- Dependencia de código propio: requiere `trust_remote_code=True` y `transformers>=5.17`; no funciona con librerías de inferencia estándar sin adaptación.
- Tareas de dominio específico: el modelo está ajustado para decisiones JSON de Jev/OpenJev; fuera de ese esquema no se garantiza el comportamiento (por ejemplo, no debe usarse como chatbot generativo).
- Evaluación: Decision Score es una métrica propia de los autores, no oficial ni de terceros; DecisionBench held-out no mejoró de forma estadísticamente significativa respecto al checkpoint anterior.
- Versión: la versión activa en `main` es `sft-d3-03`; para reproducibilidad conviene fijar `revision` con un commit o rama concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psar/openjev-gemma4-e2b-prism
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuaderno de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/main/notebook.ipynb
- Cuaderno de Kaggle: https://www.kaggle.com/kernels/welcome?src=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/main/notebook.ipynb
- Artículo arXiv:2409.00920: https://arxiv.org/abs/2409.00920
- Artículo arXiv:2003.04807: https://arxiv.org/abs/2003.04807
- Artículo arXiv:2505.11475: https://arxiv.org/abs/2505.11475
- Artículo arXiv:2209.00840: https://arxiv.org/abs/2209.00840
- Artículo arXiv:2607.02770: https://arxiv.org/abs/2607.02770
- Artículo arXiv:2305.20050: https://arxiv.org/abs/2305.20050
- Artículo arXiv:2501.08328: https://arxiv.org/abs/2501.08328
