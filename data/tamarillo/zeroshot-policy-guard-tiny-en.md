# Tamarillo/zeroshot-policy-guard-tiny-en

## Resumen

Tamarillo/zeroshot-policy-guard-tiny-en es un clasificador de texto zero-shot en ingles construido sobre la arquitectura ModernBERT y afinado por Tamarillo para tareas de politicas, temas y NLI (inferencia de lenguaje natural). Con solo 32 millones de parametros, su proposito es actuar como capa de guardrails en pipelines de LLM: clasificar si un texto incumple una politica, detectar temas prohibidos o medir la relacion entre premisa e hipotesis sin necesidad de reentrenar un modelo por cada regla nueva. La version v2 se destila desde Tamarillo/zeroshot-policy-guard-base v2 mediante tecnicas de knowledge distillation (Listwise, MarginMSE y Z-Score Logit-Standardized KD) con un tokenizador cruzado.

El modelo es relevante por su relacion tamano-rendimiento: con 32,0 M de parametros y licencia Apache-2.0, ofrece inferencia en CPU de 8,8 ms por secuencia de 64 tokens (122,4 MB en ONNX FP32) y una variante FP16 de 61,3 MB pensada para ejecutarse en el navegador via transformers.js y WebAssembly. La ventana de contexto arquitectonica es de 7.999 tokens, aunque el entrenamiento se realizo hasta 3.584 tokens y la verificacion ONNX llega a 2.048.

Se distribuye en formatos safetensors y ONNX, con soporte para la libreria transformers (pipeline zero-shot-classification) y para transformers.js. Esta pensado exclusivamente para ingles; para cobertura multilingue (18+ idiomas) el autor remite a los hermanos small v2 (140,6 M) y base v2 (307,5 M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (pooling medio, sin trust_remote_code) |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens (maximo arquitectonico); entrenado hasta 3.584; evaluado hasta 4.096; ONNX verificado a 2.048 |
| Tipos de cuantizacion | ONNX FP32 (122,4 MB) y ONNX FP16 (61,3 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificacion de secuencias con dos etiquetas de salida: 0 = entailment y 1 = not_entailment. El backbone de partida es jhu-clsp/ettin-encoder-32m, un encoder de 32 M de parametros. La clasificacion zero-shot se realiza formulando cada etiqueta candidata como una hipotesis con la plantilla "This text is about {}." y midiendo la probabilidad de entailment; el autor recomienda multi_label=True para politicas independientes y False para clases mutuamente excluyentes. El pooling del clasificador es de tipo medio y no requiere codigo remoto.

El entrenamiento combina varios conjuntos: Tamarillo/multilingual-zeroshot-policy-2026 (dataset companero abierto bajo Apache-2.0), MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, WANLI, MultiNLI, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix y nvidia/Aegis-AI-Content-Safety-Dataset-2.0. La innovacion tecnica principal es la destilacion desde el modelo base v2 (307,5 M) mediante una combinacion de Listwise KD, MarginMSE y estandarizacion de logits por Z-Score con tokenizador cruzado, lo que permite que un modelo 10 veces menor recupere gran parte del rendimiento del profesor. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (en un clasificador NLI no serian el mecanismo habitual).

## Capacidades

- Clasificacion zero-shot de texto en ingles: asigna probabilidades de pertenencia a etiquetas definidas en tiempo de inferencia sin reentrenamiento.
- Deteccion de temas prohibidos (ban-topics) para guardrails de LLM y agentes.
- Aplicacion de politicas (policy enforcement) mediante hipotesis en lenguaje natural.
- NLI: evaluacion directa de pares premisa-hipotesis para entailment y not_entailment.
- Clasificacion de intenciones y temas en dominios como banca, noticias y asistentes conversacionales.
- Clasificacion multietiqueta: probabilidad independiente por politica cuando se activa multi_label=True.
- Integracion con llm-guard y con adaptadores de codigo abierto (duoi-bt/tamarillo-guardrails).
- Ejecucion en navegador via ONNX FP16 y transformers.js, sin backend Python.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; es un clasificador, no un generador.

## Casos de uso

- Guardrails de entrada en un chatbot: antes de enviar el prompt al LLM, el clasificador evalua si el texto pertenece a categorias prohibidas (por ejemplo, asesoramiento financiero personalizado) con latencia de 8,8 ms en CPU, lo que permite filtrar en tiempo real sin GPU.
- Moderacion de contenido en produccion: combinacion de las etiquetas de toxicidad y seguridad de PolyGuardMix y Aegis para bloquear mensajes daninos; el modelo devuelve una probabilidad por etiqueta que se puede umbralizar.
- Enrutado de intenciones en asistentes conversacionales: con un conjunto de 10 intenciones candidatas logra un 0,780 de accuracy en CLINC150 OOD y un 0,687 en Banking77 OOD, suficiente para derivar consultas al flujo adecuado.
- Clasificacion tematica de documentos y noticias: 0,751 de Macro F1 en SIB-200 EN y 0,730 en AG News permiten etiquetar articulos o tickets con categorias definidas dinamicamente.
- Verificacion de contratos y clausulas: con 0,669 de ROC-AUC en ContractNLI OOD puede usarse como primer filtro para detectar si una clausula implica una obligacion concreta, aunque requiere revision humana por su menor rendimiento en este dominio.
- Despliegue en el navegador o en el edge: la variante ONNX FP16 de 61,3 MB se ejecuta en WebAssembly con transformers.js, util para extensiones, demos y aplicaciones que no pueden enviar datos a un servidor.
- Filtrado previo en pipelines RAG: clasificar la consulta del usuario contra un catalogo de temas para decidir que indices consultar, con coste de CPU despreciable frente a un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Suites OOD estrictamente zero-shot; para CLINC150 (n=400) y Banking77 (n=300) se usa un conjunto de 10 candidatos con semilla fija (1 gold + 9 distractores), por lo que no son comparables con benchmarks de 150 o 77 clases.

| Suite | Metrica | Valor v2 |
|---|---|---|
| OOD SIB-200 EN | Macro F1 | 0,751 |
| OOD CLINC150 | Accuracy 10-way | 0,780 |
| OOD XNLI EN | ROC-AUC | 0,875 |
| OOD AG News | Macro F1 | 0,730 |
| OOD Banking77 | Accuracy 10-way | 0,687 |
| OOD ContractNLI | ROC-AUC | 0,669 |

Evolucion respecto a v1 segun el autor: CLINC150 pasa de 0,525 a 0,780; Banking77 de 0,497 a 0,687; SIB-200 EN de 0,549 a 0,751; AG News de 0,679 a 0,730; XNLI-EN de 0,874 a 0,875; ContractNLI retrocede de 0,704 a 0,669. Latencia declarada: 8,8 ms en CPU a 64 tokens (ONNX FP32) y 10,5 ms en CPU a 64 tokens (ONNX FP16), con concordancia 14/14 en sondas cortas y 8/8 en sondas de 2K tokens para la variante FP16.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo cabe en CPU. En GPU, el peso FP32 ocupa unos 128 MB y el FP16 unos 64 MB, mas activaciones minimas.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta latencias en 1x NVIDIA A100-SXM4-40GB con bs=1 y bf16 para ModernBERT. Una RTX 4090 o incluso una GTX 1650 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el caso de uso principal es CPU y navegador.
- Opciones de despliegue: transformers (pipeline zero-shot-classification con attn_implementation="eager"), ONNX Runtime (FP32 o FP16), transformers.js para WASM en navegador y, por su formato ONNX, integracion en servidores de inferencia compatibles con ONNX.
- Latencia y throughput: 8,8 ms por secuencia de 64 tokens en CPU (FP32 ONNX) y 10,5 ms (FP16 ONNX); no se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-tiny-en (v2) | 32,0 M | 7.999 (entrenado a 3.584) | Ingles | Apache-2.0 | Objetivo: guardrails y clasificacion zero-shot en CPU/navegador |
| Tamarillo/zeroshot-policy-guard-small (v2) | 140,6 M | no disponible | 18+ idiomas | Apache-2.0 (segun hermano) | Misma familia, mayor cobertura linguistica |
| Tamarillo/zeroshot-policy-guard-base (v2) | 307,5 M | no disponible | 18+ idiomas | Apache-2.0 (segun hermano) | Modelo profesor de la destilacion; mayor calidad |
| jhu-clsp/ettin-encoder-32m | 32 M | no disponible | Ingles | no disponible | Backbone base sin afinado para guardrails |

No se dispone en la informacion proporcionada de resultados comparativos frente a clasificadores NLI genericos como DeBERTa o mDeBERTa; la model card menciona que se incluyeron en la evaluacion del autor, pero no se aportan sus cifras.

## Limitaciones y advertencias

- Solo ingles: no debe usarse para textos en castellano u otros idiomas sin un modelo multilingue de la misma familia.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y negativos en la clasificacion; los umbrales deben calibrarse por caso de uso.
- El rendimiento en ContractNLI es el mas bajo de la tabla (0,669 ROC-AUC) y retrocede respecto a v1, por lo que la verificacion contractual requiere supervision humana.
- Los benchmarks de CLINC150 y Banking77 usan un subconjunto de 10 candidatos con semilla fija; no son comparables con resultados de la literatura sobre las versiones completas de 150 y 77 clases.
- Los resultados del model-index estan marcados como no verificados; proceden del propio autor.
- La ventana de contexto entrenada (3.584 tokens) es menor que la arquitectonica (7.999); textos mas largos pueden degradar la calidad aunque el modelo los acepte.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio y de cumplir la normativa aplicable en moderacion de contenido.
- El repositorio tiene muy poca traccion (110 descargas, 0 likes en el momento de la consulta); conviene evaluar su estabilidad antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset companero: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores de codigo abierto: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small v2: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Modelo hermano base v2: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base

Nota: los resultados de la busqueda web sobre "Tamarillo" corresponden a la fruta Solanum betaceum y no guardan relacion con este modelo; se han descartado por no ser relevantes.
