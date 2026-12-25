# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-14B es un modelo de generacion de texto derivado mediante fine-tuning de conocimiento (knowledge distillation contrastiva) de Qwen/Qwen3-4B, publicado por el autor yunjae-won el 22 de diciembre de 2026. El objetivo es mejorar el razonamiento matematico del modelo estudiante (4B parametros) usando como profesor a Qwen3-14B en una variante negativa del paradigma Negative-1Shot descrito en el paper "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027).

La idea central de la tecnica es contrastar la distribucion de salida del profesor en su prompt estandar de matematicas frente a una politica de referencia del mismo profesor guiada negativamente con un ejemplo resuelto que empieza con un enfoque invalido. El estudiante aprende a acercarse al primer comportamento (correcto) y alejarse del segundo, regularizado con una penalizacion de KL inversa hacia la politica inicial del estudiante (beta = 0.05).

Es relevante porque demuestra una forma barata de transferir capacidad de razonamiento matematico de un modelo de 14B a uno de 4B en solo 50 pasos de entrenamiento, alcanzando un 42,58 % de Accuracy@12 de media en problemas de competicion (AMC23, AIME24, AIME25, HMMT25). El modelo se distribuye con checkpoints cada 10 pasos y pensado para el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, base Qwen/Qwen3-4B con fine-tuning) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-4B soporta contexto nativo de 32.768 tokens; en evaluacion se usan 16.384 tokens de generacion maxima) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors en precision completa; no se anuncian versiones GGUF o 4/8-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 40,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con atencion completa y modo thinking opcional. Sobre esa base se aplica destilacion contrastiva de conocimiento guiada por un profesor Qwen3-14B. El metodo, denominado "Negative-1Shot (14B)", define una funcion de recompensa que compara las salidas del profesor bajo el prompt matematico estandar con las de una politica de referencia del mismo profesor a la que se le inyecta un ejemplo resuelto con un enfoque inicial invalido; el estudiante es empujado hacia la primera y alejado de la segunda. Un termino de penalizacion KL inversa con coeficiente beta = 0.05 mantiene al estudiante cerca de su politica inicial para evitar deriva.

El entrenamiento se realizo sobre el split `openthoughts_math_30k_opsd_split` durante 50 pasos, lo que explica la inclusion de checkpoints etiquetados `step-10` a `step-50` (main apunta a `step-50`). No se documentan detalles adicionales del corpus (composicion, numero exacto de tokens, filtros) ni procesos de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica adicional al backbone Qwen3: la innovacion reside exclusivamente en la metodologia de destilacion.

## Capacidades

- Generacion de texto conversacional con el pipeline `text-generation`.
- Razonamiento matematico avanzado orientado a problemas de competicion (AMC, AIME, HMMT).
- Razonamiento en cadena multi-step; la evaluacion se hizo con el modo thinking desactivado, por lo que no hay datos sobre el rendimiento con thinking activado.
- Soporte de `transformers` y compatibilidad con text-generation-inference y endpoints compatibles.
- Posible tool calling / function calling heredado de Qwen3-4B: no documentado en la model card.
- Capacidades multilingues: no documentadas; idiomas no disponibles.

## Casos de uso

- Resolucion automatizada de problemas de matematicas de competicion: el modelo puede generar 12 muestras por problema a temperatura 1.0 y proceder a la seleccion por votacion, tal como muestra la metrica Accuracy@12 con la que fue evaluado.
- Tutoria matematica paso a paso: para un estudiante, generar razonamientos detallados de problemas de tipo AIME u olimpiadas, aprovechando el formato conversacional del modelo.
- Generacion de datasets sinteticos de matematicas: usar las soluciones generadas como base para entrenar modelos mayores o para ampliar bancos de problemas, filtrando por votacion.
- Evaluacion comparativa de tecnicas de destilacion: el modelo sirve como punto de referencia dentro de la coleccion CRISP para medir el efecto de la destilacion contrastiva frente a otros enfoques.
- Integracion en pipelines de evaluacion con `text-generation-inference`: el modelo es compatible con endpoints, lo que permite desplegarlo como servicio de resolucion de problemas matematicos bajo demanda.
- Investigacion en distillation: al incluir checkpoints cada 10 pasos, permite estudiar la evolucion de la accuracy a lo largo del entrenamiento en 50 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible salvo la metrica global de evaluacion.

| Metrica | Valor | Detalles |
|---|---|---|
| Mean Accuracy@12 (step 50) | 42,58 % | Media sobre AMC23, AIME24, AIME25, HMMT25 (febrero) y HMMT25 (noviembre) |
| Configuracion de evaluacion | Thinking desactivado; 12 muestras por problema; temperatura 1.0; top-p 1.0; sin top-k; max 16.384 tokens nuevos | - |

No se proporcionan resultados por benchmark individual (MMLU, HumanEval, GSM8K, AIME por separado) ni comparaciones numericas con Qwen3-4B base u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en bf16 para los 4B parametros del modelo (sin cuantizar, mas memoria de KV cache). Con cuantizacion 8-bit bajaría a unos 4-5 GB y con 4-bit a unos 2,5-3 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: A100/H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o cualquier GPU consumer con 12-16 GB para uso local en bf16; GPUs con 8 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, 3080, 3090, 4070 Ti, 4090); en 8 GB con cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), vLLM (soportado por ser un transformer Qwen3), endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no publicada oficialmente.
- Latencia y throughput estimados: no disponibles; la evaluacion usa 12 muestras por problema con hasta 16.384 tokens cada una, lo que implica alto coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-14B | 4B | no disponible | 42,58 % Mean Accuracy@12 en AMC/AIME/HMMT | no disponible | HF, safetensors |
| Qwen/Qwen3-4B (base) | 4B | 32.768 tokens | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | HF, safetensors |
| Qwen3-14B (profesor) | 14B | no disponible | no disponible | no disponible | HF |

No se han encontrado en la informacion proporcionada otros modelos comparables de la coleccion CRISP con sus metricas individuales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: el modelo se entrena para razonamiento matematico; no hay garantias de correccion fuera de ese dominio y la metrica de 42,58 % indica que la mayoria de muestras no son correctas individualmente, de ahi la necesidad de votacion.
- Limitaciones de contexto o idioma: la model card no documenta idiomas ni la longitud de contexto efectiva del modelo fine-tuneado; el modelo se evaluo con thinking desactivado, por lo que el comportamiento con thinking activado es desconocido.
- Restricciones de licencia: la licencia no esta declarada en la ficha de Hugging Face, por lo que no se puede asumir uso comercial libre sin consultar al autor y a la licencia del modelo base Qwen3-4B.
- Caveats para produccion: el repo ocupa 40,2 GB por incluir los checkpoints `step-10` a `step-50`; conviene descargar solo el checkpoint necesario. La evaluacion se hizo con 12 muestras por problema a temperatura 1.0, un regimen costoso que puede no reflejar el uso de una sola muestra.
- El modelo se publico el 22 de diciembre de 2026 y no tiene descargas ni likes destacados; se trata de un artefacto de investigacion reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B
- Checkpoint por defecto: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B/tree/step-50
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Paper (arXiv): https://arxiv.org/abs/2612.15491
- Referencia del paper en tags: arxiv:2612.15491
