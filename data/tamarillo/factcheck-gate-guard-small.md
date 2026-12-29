# Tamarillo/factcheck-gate-guard-small

## Resumen

Tamarillo/factcheck-gate-guard-small es un clasificador de texto basado en ModernBERT (mmBERT-small) desarrollado por Tamarillo. Su funcion es decidir si una consulta requiere verificacion factual (enrutarla a RAG o a un pipeline de comprobacion) o si, por el contrario, es una peticion de matematicas, codigo o creativa que puede resolverse sin buscar informacion externa. Es, en la practica, una "puerta" de enrutado semantico para agentes y sistemas LLM que evita lanzar comprobaciones de alucinacion innecesarias.

El modelo tiene 140,6 millones de parametros, cubre 14 idiomas (en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl y tr) y se publica bajo licencia Apache-2.0 en formatos ONNX y safetensors. Segun la model card, clasifica en 21,0 ms en CPU con cuantizacion INT8 a 64 tokens, sin requerir ejecucion de codigo remoto.

Su relevancia actual reside en la proliferacion de pipelines de agentes que combinan generacion LLM con verificacion factual: un clasificador ligero de este tipo permite desacoplar el coste de la verificacion y aplicar guardarrailes con latencia de milisegundos, incluso en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | La model card usa max_length=2048 en los ejemplos de inferencia; no se indica una longitud maxima oficial distinta |
| Tipos de cuantizacion | FP16, INT8 selectivo (ONNX); pesos PyTorch/safetensors |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr (14) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx 268,7 MB; model_int8.onnx 417,1 MB) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a multilingue. La capa de salida es una cabeza de clasificacion de dos clases: FACTCHECK_NEEDED y NO_FACTCHECK_NEEDED. No emplea atencion dispersa adicional ni mezcla de expertos: es un encoder denso con atencion bidireccional.

En cuanto a los datos de entrenamiento, la model card enumera varios datasets publicos de partida: Tamarillo/factcheck-gate-boundary-2026 (corpus de frontera del propio autor), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La card no detalla el numero total de tokens, la composicion exacta del conjunto, el proceso de anotacion ni si se aplico RLHF o DPO; estos datos deben considerarse no disponibles. Si se documenta un fichero de calibracion (calibration.json) con una temperatura T=0.9566 aplicada a los logits antes del softmax, lo que indica que el autor realizo un ajuste de calibracion de probabilidades tras el entrenamiento.

## Capacidades

- Clasificacion binaria de consultas entre "requiere verificacion factual" y "no requiere verificacion factual", con probabilidad calibrada.
- Deteccion de afirmaciones facturables (claim detection) en 14 idiomas.
- Enrutado de peticiones en pipelines RAG: indica que consultas deben activar la recuperacion de documentos.
- Guardarrailes de agentes: decide cuando conviene lanzar un check de alucinacion o una busqueda externa.
- Reconocimiento de peticiones de matematicas, programacion y creativas como no facturables, reduciendo falsos positivos.
- Soporte multilingue sin cambio de modelo para los 14 idiomas indicados.
- Ejecucion sin trust_remote_code y sin dependencia de PyTorch (backend ONNX).
- Uso en navegador mediante Transformers.js (version tiny-en) y en servidor via ONNX Runtime.

## Casos de uso

- Enrutado de consultas en un asistente RAG: antes de recuperar documentos se pasa la consulta por el gate; si devuelve NO_FACTCHECK_NEEDED se responde directamente sin coste de recuperacion ni de verificacion.
- Atencion al cliente multilingue: en un sistema con clientes en espanol, ingles, frances y aleman, el clasificador decide en milisegundos que preguntas requieren consultar la base documental y cuales son peticiones operativas o creativas.
- Guardarrail de agentes autonomos: integrar el gate en el bucle de planificacion para que las herramientas de fact-checking solo se invoquen cuando el modelo lo indica, ahorrando latencia y llamadas a APIs de verificacion.
- Control de calidad en generacion de codigo asistida: las peticiones de programacion se clasifican como no facturables y se desvian a un revisor de codigo sin pasar por el pipeline de hechos; segun la card, la tasa de falsos positivos en matematicas y codigo es del 0,83 %.
- Prefiltro en pipelines de evaluacion de LLM: marcar automaticamente que prompts de un benchmark requieren verificacion factual y que otros son creativos, para segmentar resultados de alucinacion.
- Moderacion de contenido en foros y chats: derivar consultas factuales a un servicio de comprobacion y dejar las creativas en el flujo normal, con latencia inferior a 30 ms por consulta en CPU.
- Deteccion de consultas de conocimiento en buscadores internos: enrutado de preguntas de dominio (historia, ciencia, derecho) hacia la base vectorial frente a consultas de calculo o programacion.

## Benchmarks y rendimiento

| Metrica | factcheck-gate-guard-small (140,6 M) | Contexto |
|---|---:|---|
| OOD-2 Mean AUC | 0,9979 | Maximo en la tabla de la card |
| OOD-2 Mean F1 | 0,9668 | — |
| Real Mixed OOD F1 | 0,9894 | — |
| Tasa de falsos positivos en matematicas/codigo | 0,83 % | — |
| Recall factual | 99,17 % | Segun la card |
| Latencia CPU INT8 a 64 tokens | 21,00 ms | — |
| Temperatura de calibracion | 0,9566 | calibration.json |

La model card reporta, para contexto, los valores del hermano tiny-en (OOD-2 Mean AUC 0,9748, F1 0,9906) y del base (AUC 0,9972, F1 0,9906). No se han publicado resultados detallados por benchmark tipo MMLU o HumanEval, ya que es un modelo de clasificacion y no de generacion.

## Requisitos de hardware

- Inferencia en CPU: con ONNX INT8 (417,1 MB) la latencia indicada es de 21,00 ms a 64 tokens en CPU. Cabe en cualquier maquina, incluido un portatil, sin GPU.
- Inferencia en GPU: con ONNX FP16 (268,7 MB) cabe en GPUs de gama media (RTX 3060 12 GB en adelante) con holgura; no requiere vRAM dedicada extensa.
- Consumer GPU: si, el modelo es apto para GPUs de consumo con cualquier cuantizacion: FP16 (268,7 MB) o INT8 (417,1 MB).
- Despliegue: ONNX Runtime (CPU/GPU), transformers con pipeline de text-classification, Text Embeddings Inference (etiqueta del repo), Transformers.js para navegador y Node.js.
- Throughput: no publicado.
- Dependencias: transformers >= 4.48, onnxruntime, huggingface_hub. Sin PyTorch obligatorio para el backend ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Tamaño ONNX | F1 OOD-2 | AUC OOD-2 |
|---|---:|---|---|---:|---:|---:|
| factcheck-gate-guard-small (este) | 140,6 M | 14 | Apache-2.0 | 268,7 MB FP16 | 0,9668 | 0,9979 |
| factcheck-gate-guard-tiny-en | 32,0 M | en | Apache-2.0 | 61,3 MB FP16 | 0,9906* | 0,9748 |
| factcheck-gate-guard-base | 307,5 M | 14 | Apache-2.0 | 587,1 MB FP16 | 0,9739 | 0,9972 |

No se identifican en la informacion disponible clasificadores de la misma categoria con resultados publicados que permitan una comparacion externa. Los tres modelos referenciados son del mismo autor y familia.

## Limitaciones y advertencias

- Es un clasificador binario; no genera texto ni responde preguntas. No debe usarse como sustituto de un LLM.
- La longitud de contexto recomendada en los ejemplos es 2048 tokens; las consultas mas largas se truncan y pueden perder la parte relevante.
- Sesgos: la card no publica analisis de sesgo por idioma ni por dominio; los datos de entrenamiento provienen de corpora anglocentricos en su mayoria (oasst1, HelpSteer2, orca-math, Magicoder), lo que puede introducir sesgo por dominio.
- Riesgo de alucinacion de la propia etiqueta: un clasificador puede equivocarse en consultas ambiguas (mezcla de hecho y creatividad). La tasa de falsos positivos reportada es del 0,83 % en matematicas/codigo, pero la tasa de falsos negativos en consultas factuales no se detalla.
- Calibracion: las probabilidades dependen de aplicar T=0,9566; sin ese ajuste las salidas no estan calibradas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento originales (OASST1, HelpSteer2, etc.) si se requiere trazabilidad sustitutiva.
- El enrutado a verificacion depende de un umbral que el usuario debe fijar; la eleccion del umbral afecta al compromiso entre cobertura y coste.
- El modelo base mmBERT-small es un encoder entrenado para tareas generales; no es un detector de alucinaciones de contenido generado, solo un clasificador de tipo de consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Demo interactiva (Space): https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset de frontera: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Dataset de clasificacion: https://huggingface.co/datasets/vllm-sr/fact-check-classification-dataset
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Hermano tiny-en: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Hermano base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
