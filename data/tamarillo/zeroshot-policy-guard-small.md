# Tamarillo/zeroshot-policy-guard-small

## Resumen

Tamarillo/zeroshot-policy-guard-small es un clasificador de texto de tipo zero-shot orientado a la aplicación de políticas (policy enforcement), la clasificación de temáticas y la inferencia de lenguaje natural (NLI). Lo desarrolla el usuario Tamarillo y se construye por destilación a partir de Tamarillo/zeroshot-policy-guard-base v2, empleando como columna vertebral el modelo jhu-clsp/mmBERT-small. Con 140,6 millones de parámetros y licencia Apache-2.0, resuelve el problema de clasificar texto en etiquetas arbitrarias definidas en tiempo de inferencia sin reentrenamiento, algo útil para guardrails de LLM y filtrado de temáticas prohibidas.

La arquitectura es ModernBertForSequenceClassification con pooling de media y una cabeza de dos clases (entailment y not_entailment), lo que permite reutilizar el pipeline estándar de zero-shot-classification de transformers sin trust_remote_code. Su ventana de contexto arquitectónica es de 8.192 tokens, aunque el entrenamiento se realizó hasta 3.584 tokens y la verificación ONNX llega a 2.048 tokens.

Es relevante ahora porque ofrece una alternativa compacta (4,0 veces menor que MoritzLaurer/bge-m3-zeroshot-v2.0-c, de 567,8 millones de parámetros) con mejoras declaradas en seis suites estrictamente fuera de distribución respecto a su versión small v1, y porque incluye un ONNX INT8 de 255,9 MB con latencia de CPU de 24,5 ms para 64 tokens, lo que facilita su despliegue en entornos sin GPU y en el navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (pooling de media, dos clases: entailment / not_entailment) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (máximo arquitectónico); entrenado hasta 3.584; evaluado hasta 4.096; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); pesos safetensors en el repo |
| Idiomas soportados | 19 idiomas: en, ar, cs, de, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, zh (lista de la model card); transferencia cross-lingual vía mmBERT para vi, bg, el, sw, ur |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un backbone ModernBERT multilingüe, y se ajusta como clasificador de secuencias con pooling de media. La cabeza produce dos logits (entailment y not_entailment), de modo que cualquier etiqueta candidata se evalúa mediante una plantilla de hipótesis (por defecto "This text is about {}.") y se obtiene una probabilidad de entailment independiente por etiqueta cuando se activa multi_label.

El entrenamiento combina varios conjuntos: Tamarillo/multilingual-zeroshot-policy-2026 (dataset abierto acompañante, Apache-2.0), MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix y nvidia/Aegis-AI-Content-Safety-Dataset-2.0. La destilación desde zeroshot-policy-guard-base v2 se realiza con una combinación de Listwise, MarginMSE y Z-Score Logit-Standardized KD. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo una fase de RLHF o DPO.

## Capacidades

- Clasificación zero-shot de temáticas, intenciones y políticas definidas en tiempo de inferencia mediante etiquetas candidatas.
- Inferencia de lenguaje natural (NLI) sobre pares premisa-hipótesis, útil para detección de contradicciones y verificación de afirmaciones.
- Aplicación de guardrails: filtrado de temáticas prohibidas (ban-topics) y enforcement de políticas en pipelines de LLM.
- Clasificación multilingüe en 19 idiomas, con transferencia cross-lingual adicional a idiomas no vistos directamente.
- Soporte de multi_label para evaluar políticas independientes entre sí, o clasificación mutuamente excluyente con multi_label desactivado.
- Despliegue en CPU y en navegador mediante ONNX INT8 y transformers.js.
- Integración con el ecosistema transformers (pipeline zero-shot-classification) sin trust_remote_code.
- Capacidad de manejar contexto largo hasta 4.096 tokens en evaluación (3.584 en entrenamiento).

## Casos de uso

- Guardrails de entrada en asistentes LLM: el modelo clasifica cada mensaje del usuario contra un conjunto de políticas (por ejemplo, asesoramiento financiero personalizado, contenido médico, temas prohibidos) antes de enviarlo al modelo generativo, aprovechando la evaluación multi_label para comprobar varias políticas de forma independiente en una sola pasada.
- Moderación de contenido en plataformas: clasificación de textos contra categorías de seguridad y toxicidad, apoyándose en el entrenamiento sobre PolyGuardMix y Aegis-AI-Content-Safety-Dataset-2.0 para detectar contenido dañino en varios idiomas.
- Enrutamiento de intenciones en atención al cliente: clasificación de consultas en intenciones predefinidas (estilo CLINC150 o Banking77) sin necesidad de reentrenar cuando se añaden nuevas categorías, gracias a la naturaleza zero-shot.
- Clasificación temática de noticias y documentos: etiquetado de artículos o contratos en categorías arbitrarias con la ventana de contexto de hasta 4.096 tokens, adecuada para párrafos y secciones extensas.
- Verificación de afirmaciones y detección de contradicciones: uso de la cabeza NLI para comprobar si un texto de soporte implica, contradice o es neutro respecto a una afirmación, en pipelines de RAG o fact-checking.
- Filtrado de temáticas prohibidas en agentes autónomos: integración como paso previo en cada turno de un agente para bloquear peticiones fuera de política, con despliegue en CPU (24,5 ms para 64 tokens en ONNX INT8) que no compite por GPU con el modelo generativo.
- Clasificación en el navegador o en el borde: uso del ONNX INT8 con transformers.js para moderar o clasificar texto en cliente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre seis suites estrictamente fuera de distribución:

| Suite | Metrica | Valor |
|---|---|---|
| OOD SIB-200 (15 idiomas) | Macro F1 | 0,716 |
| OOD CLINC150 | Accuracy 10-way | 0,828 |
| OOD XNLI (15 idiomas) | Macro ROC-AUC | 0,864 |
| OOD AG News | Macro F1 | 0,716 |
| OOD Banking77 | Accuracy 10-way | 0,760 |
| OOD ContractNLI | ROC-AUC | 0,695 |

Según la model card, la versión v2 mejora sobre small v1 en las seis suites: Banking77 (0,577 a 0,760), CLINC150 (0,790 a 0,828), SIB-200 15 idiomas (0,682 a 0,716), AG News (0,687 a 0,716), ContractNLI (0,682 a 0,695) y XNLI 15 idiomas (0,854 a 0,864). Los conjuntos CLINC150 (n=400) y Banking77 (n=300) se evalúan con un conjunto de 10 candidatos (1 correcto y 9 distractores muestreados con semilla 42), por lo que no son directamente comparables con los benchmarks completos de 150 y 77 clases. La latencia en CPU del ONNX INT8 es de 24,5 ms para 64 tokens.

## Requisitos de hardware

- Inferencia en CPU viable: el ONNX Gather-INT8 ocupa 255,9 MB y procesa 64 tokens en 24,5 ms, por lo que funciona en servidores sin GPU y en portátiles convencionales.
- En GPU, el modelo completo en bf16 ocupa aproximadamente 280 MB de VRAM, por lo que cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- GPU recomendadas para alto throughput: A100, H100 o L4 para despliegues por lotes; la model card reporta mediciones de latencia en una NVIDIA A100-SXM4-40GB con bs=1.
- Opciones de despliegue: pipeline de transformers (con attn_implementation="eager" para paridad determinista con ONNX), ONNX Runtime, transformers.js en navegador, y servidores de inferencia compatibles con el ecosistema transformers.
- El repo ocupa 3,4 GB, aunque los pesos del modelo son mucho menores; conviene descargar solo los ficheros necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-small (v2) | 140,6 M | 8.192 (entrenado 3.584) | Apache-2.0 | ONNX INT8 de 255,9 MB, 19 idiomas, orientado a guardrails |
| Tamarillo/zeroshot-policy-guard-base (v2) | 307,5 M | no disponible en la información | Apache-2.0 | Modelo profesor del que se destila small; mayor tamaño |
| Tamarillo/zeroshot-policy-guard-tiny-en (v2) | 32,0 M | no disponible en la información | Apache-2.0 | Variante tiny solo para inglés |
| MoritzLaurer/bge-m3-zeroshot-v2.0-c | 567,8 M | no disponible en la información | no disponible en la información | Referencia de comparación citada por el autor; small es 4,0 veces menor |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos en el dominio propio antes de confiar en ellos.
- Las evaluaciones de CLINC150 y Banking77 usan conjuntos reducidos de 10 candidatos, no los benchmarks completos de 150 y 77 clases, lo que limita la comparabilidad con la literatura.
- El contexto efectivo de entrenamiento es de 3.584 tokens y la verificación ONNX llega a 2.048, por debajo del máximo arquitectónico de 8.192; textos más largos pueden degradar el rendimiento.
- Aunque la lista de idiomas incluye 19 lenguas, la cobertura real varía: algunos idiomas se cubren solo por transferencia cross-lingual y no por ajuste directo.
- Riesgo de alucinación de etiquetas: al ser un clasificador zero-shot, la elección y redacción de las etiquetas candidatas y de la plantilla de hipótesis influye en los resultados; plantillas mal formuladas pueden producir puntuaciones poco fiables.
- Es un clasificador, no un generador: no produce texto ni razonamiento de múltiples pasos por sí mismo; su papel en agentes es el de filtro o enrutador.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en un backbone (jhu-clsp/mmBERT-small) cuyas condiciones deben revisarse por separado.
- No se han publicado datos sobre sesgos específicos del modelo en la información disponible; dado el entrenamiento sobre datasets de toxicidad y seguridad, pueden persistir sesgos heredados de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset acompañante: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Modelo hermano base: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Modelo hermano tiny: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo de comparación citado: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0-c
