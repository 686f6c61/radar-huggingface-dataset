# Tamarillo/zeroshot-policy-guard-tiny-en

## Resumen

Tamarillo/zeroshot-policy-guard-tiny-en es un modelo encoder de clasificación zero-shot y NLI en inglés desarrollado por Tamarillo, entrenado a partir de jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT). Con 32.031.746 parámetros, resuelve la clasificación de políticas, intenciones, temas y cláusulas NLI personalizadas sin necesidad de ajuste fino, usando una plantilla de hipótesis y la cabeza binaria entailment/not_entailment.

El modelo está pensado para guardrails de seguridad de IA y clasificación de contenido en producción: se distribuye en safetensors y ONNX (FP32 de 128,4 MB y FP16 de 64,3 MB), sin `trust_remote_code`, y es compatible con transformers.js y ONNX Runtime en navegador y CPU. Su ventana de contexto de 3.584 tokens permite evaluar documentos largos (contratos, políticas internas, correos) en una sola pasada.

Es relevante ahora porque ocupa un nicho de "Browser WASM tier" con licencia Apache-2.0: baja latencia en CPU (9,5 ms declarados) y despliegue sin GPU, lo que lo hace apto para filtrado previo de peticiones, moderación en cliente y detección de intenciones en entornos con restricciones de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; safetensors en precisión nativa; no se declaran GGUF ni INT8 |
| Idiomas soportados | inglés (en); evaluación multilingüe declarada en SIB-200 y XNLI-15 como OOD |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx, onnx/model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parámetros, y se formula como clasificación de secuencias con dos etiquetas (`id2label: {0: "entailment", 1: "not_entailment"}`). La inferencia zero-shot se construye emparejando la premisa con una hipótesis generada por plantilla (por ejemplo, "This text is about {}.") y aplicando softmax sobre el logit de entailment para cada etiqueta candidata; con `multi_label=True` y la plantilla adecuada el resultado coincide con el softmax binario independiente.

Según la model card, la versión v4 se entrena desde cero sobre un conjunto de datasets que incluye MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli, alisawuffles/WANLI, lytang/C2D-and-D2C-MiniCheck, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix y los datasets propios Tamarillo/multilingual-zeroshot-policy-2026 y Tamarillo/multilingual-nli-clause-entailment-2026. No se declara el número de tokens de entrenamiento ni si hubo DPO o RLHF; al tratarse de un modelo discriminativo de clasificación, no aplica RLHF en el sentido de modelos generativos. El autor describe la evaluación como "Strictly Zero-Shot OOD Eval (v4 Clean-Room)".

## Capacidades

- Clasificación zero-shot de etiquetas arbitrarias personalizadas: políticas, intenciones, temas y categorías definidas por el usuario.
- NLI (inferencia de lenguaje natural) a nivel de cláusula, orientada a verificación de contratos y políticas.
- Clasificación multietiqueta mediante evaluación independiente por etiqueta (`multi_label=True`).
- Ventana de 3.584 tokens, orientada a documentos largos como contratos o correos extensos.
- Integración directa con Hugging Face `pipeline("zero-shot-classification")` y `AutoModelForSequenceClassification`.
- Inferencia en ONNX Runtime (CPU), pure PyTorch y transformers.js para navegador (WASM).
- Casos de guardrails y seguridad de IA (etiquetado `policy-guardrails`, `ai-security`).
- No es un modelo generativo: no produce texto, ni tool calling, ni razonamiento multi-paso.

## Casos de uso

- Clasificación de intenciones en atención al cliente: con 3.584 tokens de contexto y evaluación zero-shot, se etiquetan consultas entrantes (facturación, incidencias técnicas, fugas de credenciales) sin entrenar un clasificador específico; la model card muestra una consulta de facturación con probabilidad 0,9994 para "billing and invoice dispute".
- Guardrails de entrada y salida en pipelines LLM: el modelo actúa como filtro previo que etiqueta solicitudes frente a un catálogo de políticas antiabuso (por ejemplo, intentos de extracción de credenciales o temas prohibidos) con latencia de milisegundos en CPU.
- Moderación de contenido en el cliente (navegador): la distribución ONNX FP16 de 64,3 MB con transformers.js permite moderar texto en la propia página sin enviar datos a un servidor.
- Detección de temas en flujos de correo o tickets: clasificación zero-shot de mensajes largos (newsletter, reclamaciones, documentación) en categorías definidas por el equipo, sin reentrenamiento.
- Verificación de cláusulas contractuales (ContractNLI): comprobación preliminar de si un párrafo de contrato cumple o no una condición de política, útil como filtro de primera pasada antes de revisión humana.
- Enrutado de documentos en pipelines de ingesta: asignación de un documento a uno de N departamentos o colas a partir de taxonomías cambiantes, sin mantener un modelo supervisado por cada taxonomía.
- Filtración de contenido tóxico o sensible en plataformas con recursos limitados: inferencia en CPU o WASM sin GPU y licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (OOD, estrictamente zero-shot, v4 Clean-Room). No constan re-evaluaciones por terceros (`verified: false`):

| Suite | Metrica | Valor | Tamano de muestra |
|---|---|---|---|
| CLINC-150 | OOD 10-Way Intent Accuracy | 0,73 | n=400 |
| Banking77 | OOD Intent Accuracy | 0,6467 | n=300 |
| AG News | OOD Topic Accuracy | 0,665 | n=400 |
| SIB-200 | OOD 15-Lang Topic Accuracy | 0,3011 | n=900 |
| XNLI-15 | OOD Macro ROC-AUC | 0,6793 (EN=0,9187) | n=1.800 |
| ContractNLI | OOD ROC-AUC | 0,6624 (Ent F1=0,0947) | n=400 |

Datos operativos declarados en la model card: 9,5 ms en CPU a 64 hilos y 0,75 s con 2.048 hilos; `onnx/model.onnx` (FP32, 128,4 MB) muestra acuerdo 1,00000 y `max Δp = 0,00000` con PyTorch; `onnx/model_fp16.onnx` (64,3 MB) mantiene acuerdo 1,00000 con `max Δp = 0,00781`.

## Requisitos de hardware

- VRAM: al ser un encoder de 32 M de parámetros, la inferencia cabe holgadamente en CPU; con pesos FP32 el consumo ronda los 128 MB de estado más activaciones (las activaciones dependen de la longitud de captura, hasta 3.584 tokens).
- GPU recomendadas: no requiere GPU; funciona en cualquier GPU con soporte de PyTorch u ONNX Runtime GPU. No se publican referencias con A100, H100 o RTX 4090.
- GPU consumer: cabe en cualquier RTX, GTX o incluso iGPU; también se ejecuta en CPU y en WASM en navegador.
- Despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch `transformers`, `pipeline("zero-shot-classification")`, transformers.js para WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de clasificación).
- Latencia throughput: 9,5 ms por inferencia en CPU a 64 hilos y 0,75 s a 2.048 hilos según el autor; la latencia escala con la longitud de la premisa y con el número de etiquetas candidatas, porque requiere una pasada por etiqueta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-tiny-en | 32,0 M | 3.584 | CLINC-150 0,73; Banking77 0,6467; XNLI-15 0,6793 | Apache-2.0 | HF, ONNX, wasm |
| jhu-clsp/ettin-encoder-32m | ~32 M | 8.192 (base) | no disponible | Apache-2.0 | HF |
| Modelos NLI tipo moritzlaurer/deberta-v3-xsmall-mnli | ~70 M | 512 | no disponible en esta ficha | MIT (según su model card) | HF |

Nota: para comparar con modelos zero-shot de mayor tamaño (DeBERTa-v3-base/large NLI) convendría revisar sus reportes específicos; en la información disponible no hay datos de esos modelos, así que la comparación numérica se limita al extracto anterior.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; el entrenamiento incluye datos de toxicidad y conjuntos sintéticos, lo que puede introducir sesgos de etiquetado en dominios sensibles.
- Alucinación: no es un modelo generativo, por lo que no "alucina" texto, pero las probabilidades del softmax binario se reparten por etiqueta de forma independiente y pueden sobreestimar confianza cuando las etiquetas se solapan o son muy parecidas.
- Multilingüe: aunque se evalúa en SIB-200 y XNLI-15 como OOD, los resultados son bajos (0,3011 y 0,6793; EN=0,9187 en XNLI-15); en producción debe usarse en inglés, el único idioma declarado.
- Documentos > 3.584 tokens: el código de ejemplo usa `truncation="only_first"`, de modo que las partes posteriores de la premisa se descartan silenciosamente; hay que segmentar manualmente.
- ContractNLI: ROC-AUC 0,6624 y Ent F1 0,0947 indican baja precisión en la detección de cláusulas, insuficiente para automatización total; conviene usarlo como filtro con revisión humana.
- Rendimiento zero-shot muy OOD: CLINC-150 0,73 y Banking77 0,6467 son inferiores a clasificadores supervisados; menor fiabilidad cuanto más se alejen las etiquetas del dominio de entrenamiento.
- Licencia Apache-2.0: uso comercial permitido con atribución; no se declaran restricciones adicionales.
- Datos de benchmarks sin verificar (`verified: false`): conviene reproducir la evaluación antes de adoptarlo en producción.
- Algunas capacidades del autor no constan en la ficha (por ejemplo, números exactos de tokens de entrenamiento o composición del dataset); deben considerarse no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Búsqueda web: solo se han encontrado resultados sobre la fruta tamarillo sin relación con el modelo, por lo que no se incluyen.
