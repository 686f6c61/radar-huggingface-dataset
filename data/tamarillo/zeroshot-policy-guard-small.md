# Tamarillo/zeroshot-policy-guard-small

## Resumen

Tamarillo/zeroshot-policy-guard-small es un modelo de clasificación zero-shot basado en NLI (inferencia de lenguaje natural) desarrollado por Tamarillo y construido sobre el encoder multilingüe jhu-clsp/mmBERT-small. Con 140.642.306 parámetros y una ventana de contexto de 3.584 tokens, permite clasificar políticas personalizadas, intenciones, temas y cláusulas NLI sin entrenamiento adicional, en 23 idiomas.

El modelo resuelve un problema recurrente en producción con LLM: la necesidad de aplicar guardarraíles, enrutar intenciones y verificar cumplimiento de políticas sin depender de un modelo generativo, lo que reduce coste y latencia. Está orientado a seguridad de IA y guardrails, con distribución en safetensors, ONNX FP32 y ONNX FP16, e inferencia sin `trust_remote_code`.

Su relevancia actual reside en la combinación de licencia Apache-2.0, soporte multilingüe amplio, contexto de 3.584 tokens (suficiente para cláusulas contractuales o prompts largos) y una huella de 140,6M de parámetros que permite ejecución en CPU con latencias declaradas de 25,9 ms con 64 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT, base jhu-clsp/mmBERT-small) para clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16; cuantizaciones adicionales (INT8, GGUF) no disponibles en la información proporcionada |
| Idiomas soportados | 23: en, ar, es, de, fr, ru, zh, hi, ja, pt, tr, th, ko, pl, nl, sv, it, id, vi, ur, bg, sw, el |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 563,1 MB / FP16 281,7 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT en su variante multilingüe mmBERT-small, con 140,6M de parámetros. Se utiliza como clasificador NLI de dos clases: `id2label: {0: "entailment", 1: "not_entailment"}`. La clasificación zero-shot se obtiene evaluando la premisa frente a una hipótesis generada por plantilla (por ejemplo, "This text is about {}.") y normalizando los logits con softmax sobre la clase de entailment.

Los datos de entrenamiento declarados incluyen MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli, alisawuffles/WANLI, lytang/C2D-and-D2C-MiniCheck, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix, además de los conjuntos propios Tamarillo/multilingual-zeroshot-policy-2026 y Tamarillo/multilingual-nli-clause-entailment-2026. No se indica el número total de tokens de entrenamiento ni la existencia de fases de RLHF o DPO; al ser un clasificador NLI, no se documenta ajuste por preferencias humanas.

Destaca la evaluación "v4 Clean-Room" estrictamente zero-shot sobre conjuntos fuera de dominio, lo que indica un enfoque de entrenamiento orientado a generalización en lugar de ajuste específico a las tareas evaluadas. El autor reporta paridad entre la ejecución en ONNX Runtime y PyTorch (acuerdo de 1,00000 y delta máximo de probabilidad de 0,00001 en FP32).

## Capacidades

- Clasificación zero-shot de etiquetas arbitrarias definidas en tiempo de inferencia, sin reentrenamiento.
- Inferencia de lenguaje natural (NLI) de dos clases: entailment / not_entailment.
- Clasificación de intenciones (evaluado en CLINC-150 y Banking77).
- Clasificación de temas y noticias (evaluado en AG News y SIB-200).
- Verificación de cláusulas y cumplimiento documental (evaluado en ContractNLI).
- Clasificación multilingüe en 23 idiomas, con evaluación cruzada en XNLI-15.
- Aplicable a guardarraíles de políticas y seguridad de IA (etiquetas policy-guardrails, ai-security).
- Ejecución sin `trust_remote_code` en transformers, ONNX Runtime y en demo WASM en navegador.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un clasificador.

## Casos de uso

- Guardarraíles de contenido en producción: clasificar cada prompt o respuesta contra un conjunto de políticas (por ejemplo, fuga de credenciales, contenido tóxico, solicitud fuera de ámbito) con umbrales de probabilidad, usando la ventana de 3.584 tokens para cubrir conversaciones largas.
- Enrutamiento de intenciones en asistentes virtuales: clasificar la petición del usuario entre un catálogo de intenciones definido por el equipo; los resultados declarados de 0,83 en CLINC-150 y 0,76 en Banking77 indican viabilidad en dominios de atención al cliente.
- Moderación multilingüe: aplicar las mismas etiquetas de política en los 23 idiomas soportados sin mantener un modelo por idioma, con evaluación reportada de 0,8758 de ROC-AUC macro en XNLI-15.
- Análisis de contratos y cumplimiento: etiquetar cláusulas frente a categorías definidas por el equipo legal; el ROC-AUC de 0,6195 en ContractNLI indica que debe usarse como filtro de primera pasada con revisión humana.
- Clasificación de tickets y correos entrantes: asignar categorías de tema o urgencia en un flujo de soporte, aprovechando la ejecución en CPU (25,9 ms con 64 hilos) para procesar volúmenes altos sin GPU.
- Filtrado previo en pipelines RAG: descartar documentos o consultas que no cumplan una política antes de invocar un LLM generativo, reduciendo coste y superficie de ataque.
- Detección de temas en flujos de noticias o redes sociales: clasificación temática multilingüe con 0,7025 de exactitud en AG News y 0,7544 en SIB-200 como referencia fuera de dominio.
- Clasificación en el navegador: despliegue del ONNX FP16 (281,7 MB) en cliente mediante WebAssembly para prefiltrar texto sin enviar datos al servidor, gracias a la demo WASM publicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), evaluación estrictamente zero-shot fuera de dominio (v4 Clean-Room):

| Suite | Metrica | Valor | Tamano de muestra |
|---|---|---|---|
| OOD CLINC-150 | Exactitud 10 vías (intención) | 0,83 | n=400 |
| OOD Banking77 | Exactitud (intención) | 0,76 | n=300 |
| OOD AG News | Exactitud (tema) | 0,7025 | n=400 |
| OOD SIB-200 | Exactitud (tema, 15 idiomas) | 0,7544 | n=900 |
| OOD XNLI-15 | ROC-AUC macro (15 idiomas, EN=0,9251) | 0,8758 | n=1.800 |
| OOD ContractNLI | ROC-AUC (Ent F1=0,1744) | 0,6195 | n=400 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni cifras de MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- Inferencia en CPU viable: el autor reporta 25,9 ms con 64 hilos y 1,74 s con 2.048 hilos.
- ONNX FP32 (`onnx/model.onnx`): 563,1 MB en disco; acuerdo 1,00000 con PyTorch y delta máximo de probabilidad de 0,00001.
- ONNX FP16 (`onnx/model_fp16.onnx`): 281,7 MB en disco; acuerdo 1,00000 y delta máximo de probabilidad de 0,00742; recomendado para descargas rápidas, GPU y WASM.
- Pesos completos en safetensors: aproximadamente 562 MB en FP32; el repositorio ocupa 6,5 GB en total por incluir múltiples artefactos.
- No requiere GPU: cabe en cualquier equipo con alrededor de 1 GB de RAM libre en FP32 y menos en FP16; también en GPUs de consumo (RTX 3060, RTX 4090) sin restricciones, aunque el cuello de botella no será la VRAM.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification` con `attn_implementation="eager"`), `pipeline("zero-shot-classification")` con `hypothesis_template`, ONNX Runtime (CPUExecutionProvider) y ONNX en WebAssembly en navegador.
- Throughput y latencia: solo se dispone de las cifras declaradas en CPU citadas arriba; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-small | 140,6M | 3.584 tokens | Clasificador zero-shot NLI multilingüe (23 idiomas) | Apache-2.0 | Hugging Face, ONNX, demo WASM |
| jhu-clsp/mmBERT-small (base) | 140,6M (aproximado, según metadatos del autor) | no disponible | Encoder multilingüe preentrenado, sin cabeza NLI | no disponible | Hugging Face |
| MoritzLaurer/zeroshot-classifiers basados en mDeBERTa/XLM-R | no disponible en la información proporcionada | no disponible | Clasificadores NLI zero-shot multilingües | no disponible | Hugging Face |
| Modelos de guardarraíles generativos (LLM pequeños) | varios miles de millones | varios miles de tokens | Clasificación/generación con LLM | variable | variable |

Los datos de los modelos alternativos no están disponibles en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar decisiones ni producir texto; la salida es una probabilidad de entailment por etiqueta.
- Riesgo de calibración deficiente en dominios muy alejados: el ROC-AUC de 0,6195 y el Ent F1 de 0,1744 en ContractNLI indican un rendimiento bajo en verificación de cláusulas contractuales; no debe usarse como único criterio en cumplimiento normativo.
- La clasificación zero-shot depende de la plantilla de hipótesis ("This text is about {}." es la usada en los ejemplos); plantillas distintas pueden alterar las probabilidades y requieren validación.
- El coste de inferencia escala linealmente con el número de etiquetas candidatas, ya que se evalúa una pasada por etiqueta.
- La truncación es `only_first` con `max_length=3584`; textos más largos ven truncada la premisa y pueden clasificarse erróneamente.
- Idiomas sin cobertura (no incluidos en los 23 soportados) no están garantizados; la evaluación multilingüe se realizó sobre 15 idiomas en XNLI.
- Los benchmarks están declarados por el autor con `verified: false`; no hay verificación independiente.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a adversarios, algo relevante dado el uso declarado en guardarraíles de seguridad.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, pero no exime de la responsabilidad sobre el uso en moderación o decisiones automatizadas.
- El repositorio ocupa 6,5 GB por los múltiples artefactos; conviene descargar solo el archivo ONNX necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Dataset propio: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Dataset propio de cláusulas NLI: https://huggingface.co/datasets/Tamarillo/multilingual-nli-clause-entailment-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets de entrenamiento citados: https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, https://huggingface.co/datasets/nyu-mll/multi_nli, https://huggingface.co/datasets/alisawuffles/WANLI, https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck, https://huggingface.co/datasets/mteb/amazon_massive_intent, https://huggingface.co/datasets/mteb/amazon_massive_scenario, https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
