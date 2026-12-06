# Tamarillo/zeroshot-policy-guard-base

## Resumen

Tamarillo/zeroshot-policy-guard-base es un clasificador de texto multilingüe de tipo zero-shot, especializado en la aplicación de políticas (policy enforcement), la clasificación de temas y la inferencia de lenguaje natural (NLI). Lo desarrolla Tamarillo y se construye mediante fine-tuning del backbone jhu-clsp/mmBERT-base, un modelo ModernBERT multilingüe. Con 307,5 millones de parámetros, está pensado como sustituto directo del pipeline `zero-shot-classification` de Transformers y de los filtros `BanTopics` y `FactualConsistency` de llm-guard, devolviendo dos clases: `0: entailment` y `1: not_entailment`.

El modelo aborda un problema concreto en el despliegue de sistemas con LLM: la necesidad de un clasificador ligero, determinista y multilingüe que decida si un texto entra dentro de una política (por ejemplo, temas prohibidos o coherencia factual) sin depender de un modelo generativo grande. Frente al clasificador comercial MoritzLaurer/bge-m3-zeroshot-v2.0-c (567,8 M de parámetros), es un 1,85 veces más pequeño y, según el autor, supera a este en varias suites estrictamente zero-shot y fuera de dominio (OOD).

La relevancia actual reside en su orientación a guardrails de agentes y LLM: licencia Apache-2.0, exportación ONNX con paridad verificada, soporte de transformers.js y una ventana de contexto larga para un encoder (hasta 8.192 posiciones en arquitectura, con entrenamiento hasta 3.584 tokens y evaluación hasta 4.096). Todo ello lo hace apto para moderación de contenido y enrutado de intenciones en producción multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (ModernBERT, backbone jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 (307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens maximos de arquitectura; entrenado hasta 3.584; evaluado hasta 4.096; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (611,4 MB); safetensors en precision completa; no se detallan otras cuantizaciones |
| Idiomas soportados | 19 idiomas: en, ar, cs, de, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, zh; transferencia cruzada a vi, bg, el, sw, ur via mmBERT |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (transformers, transformers.js) |
| Pooling | mean (classifier_pooling="mean") |
| Etiquetas de salida | 0: entailment, 1: not_entailment |
| trust_remote_code | no requerido |
| Tamano del repo | 7,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT para clasificacion de secuencias, con pooling de tipo media y atencion configurada en modo eager para garantizar paridad determinista con la exportacion ONNX. No requiere `trust_remote_code`, lo que simplifica su integracion en pipelines estandar de Transformers. La cabeza de clasificacion produce dos logits (entailment y not_entailment), lo que permite reutilizarlo como clasificador zero-shot de etiquetas arbitrarias mediante plantillas de hipotesis.

El fine-tuning se realizo sobre el backbone multilingue jhu-clsp/mmBERT-base. Los datasets declarados incluyen Tamarillo/multilingual-zeroshot-policy-2026 (conjunto abierto publicado por el autor bajo Apache-2.0), MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, WANLI, MultiNLI, MASSIVE intent y scenario, PolyGuardMix y nvidia/Aegis-AI-Content-Safety-Dataset-2.0. El entrenamiento cubre 18 locales de MASSIVE, 10 idiomas de Qwen3 y 17 idiomas de PolyGuardMix, y se amplia la cobertura a otros idiomas mediante transferencia cruzada del backbone. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO; al tratarse de un clasificador discriminativo, el ajuste se orienta a la tarea de NLI y clasificacion.

## Capacidades

- Clasificacion zero-shot de temas e intenciones con etiquetas definidas en tiempo de inferencia y plantilla de hipotesis configurable.
- Clasificacion NLI binaria (entailment / not_entailment) sobre pares premisa-hipotesis sin envolver en plantilla.
- Aplicacion de politicas y guardrails: deteccion de temas prohibidos, moderacion de contenido y verificacion de coherencia factual en el marco de llm-guard.
- Soporte multilingue en 19 idiomas, con evaluacion zero-shot en 15 idiomas sobre XNLI y SIB-200.
- Manejo de contexto largo: entrenado hasta 3.584 tokens y evaluado hasta 4.096, util para documentos y contratos.
- Modo multi-etiqueta (`multi_label=True`) para puntuar politicas de forma independiente, o clasificacion mutuamente excluyente con `multi_label=False`.
- Exportacion ONNX con paridad verificada (14/14 en pruebas cortas y 8/8 en pruebas de 2K tokens) y compatibilidad con transformers.js.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por si mismo; su funcion es clasificar y puntuar.

## Casos de uso

- Moderacion de contenido en produccion: se define una lista de politicas (por ejemplo, "discurso de odio", "contenido sexual", "violencia") y el modelo puntua cada mensaje de forma independiente con `multi_label=True`, actuando como filtro previo a un LLM generativo.
- Guardrails de agentes con llm-guard: sustitucion directa de los filtros `BanTopics` y `FactualConsistency`, con la ventaja de una latencia baja en CPU gracias a la exportacion ONNX INT8 (49,9 ms a 64 tokens).
- Enrutado de intenciones en asistentes conversacionales: clasificacion de la consulta del usuario en un conjunto de intenciones (soporte, facturacion, ventas) usando la plantilla "This text is about {}.", con cobertura multilingue para usuarios de 19 idiomas.
- Clasificacion de tickets y correos: asignacion automatica de categoria o departamento en bandejas de entrada multilingues, aprovechando la ventana de contexto para correos largos con historial.
- Verificacion de coherencia en RAG: comprobacion de si una respuesta generada esta respaldada por el contexto recuperado (NLI), como paso de validacion antes de mostrarla al usuario.
- Analisis de contratos y documentos legales: evaluacion de pares premisa-hipotesis sobre clausulas (por ejemplo, "el contrato permite la cesion a terceros"), con contexto de hasta 4.096 tokens.
- Clasificacion de noticias y temas en agregadores: etiquetado tematico zero-shot de articulos sin necesidad de reentrenar, util para taxonomias que cambian con frecuencia.
- Despliegue en el navegador o en el borde: uso con transformers.js y ONNX para filtrado local sin enviar datos a un servidor, relevante por privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`). Las suites son estrictamente zero-shot y fuera de dominio; para las suites multiclase se usa una plantilla de hipotesis y conjuntos de candidatos deterministas con semilla 42.

| Suite (OOD) | Metrica | zeroshot-policy-guard-base | bge-m3-zeroshot-v2.0-c (referencia del autor) |
|---|---|---|---|
| SIB-200 15 idiomas | Macro F1 | 0,794 | 0,777 |
| CLINC150 (10 vias) | Accuracy | 0,863 | 0,775 |
| XNLI 15 idiomas | Macro ROC-AUC | 0,895 | 0,934 |
| AG News | Macro F1 | 0,775 | 0,675 |
| Banking77 (10 vias) | Accuracy | 0,710 | 0,630 |
| ContractNLI | ROC-AUC | 0,626 | 0,638 |

Rendimiento de inferencia declarado: 49,9 ms por inferencia en CPU a 64 tokens con el ONNX Gather-INT8 de 611,4 MB. La model card no publica throughput en GPU ni latencias para secuencias largas.

## Requisitos de hardware

- VRAM estimada: con 307,5 M de parametros, la inferencia en FP16 requiere aproximadamente 0,6 GB de pesos mas activaciones; en FP32, unos 1,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para cargas moderadas. Para alto throughput, una RTX 4090, L4, A10G, A100 o H100 ofrecen margen de sobra.
- GPU consumer: si, en practicamente todas (GTX 1060 6 GB en adelante, RTX 3060, RTX 4060, RTX 4090). Incluso en CPU es viable gracias al ONNX INT8.
- Opciones de despliegue: Transformers (`pipeline("zero-shot-classification")` con `attn_implementation="eager"`), ONNX Runtime, transformers.js en navegador, y servidores compatibles con endpoints de Hugging Face. No se documentan recetas especificas para vLLM o TGI, ya que no es un modelo generativo.
- Latencia y throughput: 49,9 ms en CPU a 64 tokens (ONNX INT8). Para secuencias de 2.048 tokens la latencia aumenta de forma aproximadamente cuadratica por la atencion; la model card no publica cifras concretas para esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-base | 307,5 M | 8.192 (entrenado 3.584) | Apache-2.0 | Lidera SIB-200, CLINC150, AG News y Banking77 OOD segun el autor |
| MoritzLaurer/bge-m3-zeroshot-v2.0-c | 567,8 M | no disponible | no disponible | Mejor en XNLI (0,934) y ContractNLI (0,638); 1,85 veces mas grande |
| Tamarillo/zeroshot-policy-guard-small | 140,6 M | no disponible | Apache-2.0 | Version hermana mas ligera del mismo autor |
| Tamarillo/zeroshot-policy-guard-tiny-en | 32,0 M | no disponible | Apache-2.0 | Version hermana en ingles, minima |

La comparativa se limita a los datos publicados por el autor; no se dispone de evaluaciones independientes que contrasten estas cifras con otros clasificadores zero-shot como DeBERTa-NLI o los modelos de MoritzLaurer en su version base.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`); conviene reproducirlos antes de tomar decisiones de produccion.
- Es un clasificador discriminativo, no un generador: no razona, no ejecuta herramientas ni mantiene conversaciones. Su uso como "modelo" debe entenderse en el contexto de guardrails y clasificacion.
- Rendimiento inferior al de bge-m3-zeroshot-v2.0-c en XNLI (0,895 frente a 0,934) y ContractNLI (0,626 frente a 0,638), por lo que para tareas legales o de inferencia estricta puede no ser la mejor opcion.
- La cobertura de 19 idiomas incluye varios por transferencia cruzada (vi, bg, el, sw, ur), sin fine-tuning directo; la calidad en esos idiomas puede ser menor.
- La ventana de 8.192 tokens es teorica: el entrenamiento solo llego a 3.584 y la evaluacion a 4.096, por lo que el rendimiento mas alla de 4.096 tokens no esta garantizado.
- La paridad ONNX solo se verifico hasta 2.048 tokens; para secuencias mas largas en ONNX conviene validar el comportamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos o negativos en la clasificacion, especialmente con etiquetas ambiguas o plantillas de hipotesis mal disenadas.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base mmBERT-base y los datasets de terceros pueden tener sus propias condiciones que conviene revisar.
- El modelo tiene un numero muy bajo de descargas (95) y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset companero: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Modelo hermano tiny-en: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
