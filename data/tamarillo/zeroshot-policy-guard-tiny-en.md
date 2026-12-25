# Tamarillo/zeroshot-policy-guard-tiny-en

## Resumen
Tamarillo/zeroshot-policy-guard-tiny-en es un encoder de clasificación zero-shot en inglés desarrollado por Tamarillo, pensado para aplicar guardrails de políticas y clasificar temas o intenciones personalizadas sin entrenamiento adicional. Está construido sobre jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32,03 millones de parámetros, y se publica bajo licencia Apache-2.0.

El modelo resuelve un problema práctico de despliegue: clasificar texto frente a etiquetas definidas en tiempo de inferencia mediante formulación NLI (texto, etiqueta, plantilla "This text is about {}."). Su tamaño reducido permite ejecutarlo en CPU en 8,8 ms (ONNX FP32 de 122,4 MB) o en navegador mediante WASM con ONNX FP16 de 61,3 MB y 10,5 ms en CPU, sin necesidad de `trust_remote_code`.

Es relevante porque combina formato ligero (safetensors y ONNX), compatibilidad con `transformers`, `onnxruntime` y `Transformers.js`, y métricas oficiales declaradas en conjuntos OOD como SIB-200, CLINC150, XNLI, AG News, Banking77 y ContractNLI. Su limitación principal es que solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base: jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explicitamente; el ejemplo de tokenizacion usa `max_length=2048` |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16; no se declaran cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (FP32 y FP16), Transformers.js/WASM |

## Arquitectura y entrenamiento
Arquitectura de encoder ModernBERT de 32 millones de parámetros, derivada de `jhu-clsp/ettin-encoder-32m`, adaptada a clasificacion zero-shot mediante una formulacion de inferencia de lenguaje natural (NLI). El modelo recibe pares texto-hipotesis con una plantilla configurable (`hypothesis_template="This text is about {}."`) y produce puntuaciones por etiqueta, con soporte para `multi_label=True`.

Los datasets declarados en la model card incluyen `Tamarillo/multilingual-zeroshot-policy-2026`, `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1`, `alisawuffles/WANLI`, `nyu-mll/multi_nli`, `mteb/amazon_massive_intent`, `mteb/amazon_massive_scenario`, `ToxicityPrompts/PolyGuardMix` y `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset por porcentajes ni de si se aplico RLHF, DPO u otra fase de preferencia.

## Capacidades
- Clasificacion zero-shot de texto en ingles frente a etiquetas personalizadas definidas en inferencia.
- Aplicacion de politicas y guardrails de contenido (topic banning, policy enforcement), compatible con el esquema `BanTopics` de `llm-guard`.
- Clasificacion de intenciones y escenarios en dominios conversacionales y de atencion al cliente.
- Inferencia de lenguaje natural (NLI) para determinar si un texto implica, contradice o es neutro respecto a una hipotesis.
- Clasificacion multi-etiqueta (`multi_label=True`).
- Filas de inferencia ligeras: pipeline de `transformers`, ONNX Runtime directo, SDK `tamarillo-guardrails`, `Transformers.js` en navegador.
- Ejecucion sin PyTorch en el modo ONNX y sin `trust_remote_code`.

## Casos de uso
- Guardrail de entrada en asistentes financieros: filtrar peticiones de recomendacion de inversion personalizada o consejos financieros personalizados antes de invocar al LLM, usando etiquetas especificas de politica.
- Moderacion de contenido en aplicaciones de chat: detectar categorias sensibles o no permitidas con etiquetas configuradas a tiempo de ejecucion, sin reentrenamiento.
- Clasificacion de intenciones en soporte al cliente: enrutar tickets entre dominio de banca, viajes u otros, con plantilla de hipotesis ajustada por dominio.
- Enrutamiento de consultas en sistemas RAG: seleccionar el indice o coleccion apropiada a partir de etiquetas de tema (ciberseguridad, legal, RRHH, etc.).
- Deteccion de incumplimiento en documentos largos y contratos: aplicar etiquetas de clausula o politica mediante la formulacion NLI, con umbrales configurables.
- Moderacion en navegador o dispositivo: ejecutar el modelo via ONNX FP16/WASM en clientes web o apps offline de bajos recursos para filtrar mensajes antes de enviarlos.
- Preprocesado de datos para entrenamiento: etiquetado debil de grandes volumenes de texto con etiquetas personalizadas antes de revision humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| OOD SIB-200 EN Macro F1 | 0,751 |
| OOD CLINC150 10-Way Acc | 0,780 |
| OOD XNLI EN ROC-AUC | 0,875 |
| OOD AG News Macro F1 | 0,730 |
| OOD Banking77 10-Way Acc | 0,687 |
| OOD ContractNLI ROC-AUC | 0,669 |

Los valores anteriores son los declarados por el autor en el `model-index` de la model card (`verified: false`). No se han incluido en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con modelos alternativos en esos conjuntos. El modelo ademas reporta latencias propias: 8,8 ms en CPU (ONNX FP32, 64 tokens) y 10,5 ms en CPU con ONNX FP16 para ejecucion en navegador.

## Requisitos de hardware
- Unos parametros de 32,0 M implican ejecucion en CPU sin dificultad; caben en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y en entornos sin GPU.
- Tamano de artefacto ONNX: 122,4 MB en FP32 y 61,3 MB en FP16; los pesos safetensors se distribuyen junto al repositorio de 0,7 GB en total.
- Latencias declaradas por el autor: 8,8 ms/token secuencia de 64 tokens en CPU (ONNX FP32) y 10,5 ms en WASM CPU con ONNX FP16.
- Opciones de despliegue: pipeline de `transformers` (>=4.48.0, con `attn_implementation="eager"`), `onnxruntime` directo, `tamarillo-guardrails[onnx]`, `Transformers.js` en navegador.
- No se declara soporte para vLLM, TGI, `llama.cpp` ni Ollama al tratarse de un encoder ligero, no de un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-tiny-en | 32,03 M | No disponible (ejemplo con `max_length=2048`) | Ingles | Apache-2.0 | Publico, 155 descargas |
| jhu-clsp/ettin-encoder-32m (modelo base) | ~32 M | No disponible | Ingles | Apache-2.0 | Publico, encoder general |
| Modelos NLI zero-shot encoder-based (p. ej. MoritzLaurer DeBERTa-v3 base) | Segun modelo, no disponible en la informacion | Segun modelo | Multilingue en algunos casos | Segun modelo | No disponible en esta ficha |

El resto de comparativas con modelos encoder-based de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta entrenado y evaluado solo en ingles; el uso en otros idiomas no esta garantizado aunque el dataset de entrenamiento de Tamarillo se denomine "multilingual".
- Las metricas OOD declaradas (OOD ContractNLI ROC-AUC 0,669, OOD Banking77 Accuracy 0,687) son moderadas y sugieren un rendimiento inferior en dominios legales o bancarios fuera de distribucion; conviene calibrar umbrales por caso de uso.
- La naturaleza zero-shot y NLI implica riesgo de alucinacion/clasificacion optimista: el modelo puede asignar alta probabilidad a una etiqueta no presente si la plantilla la hace plausible.
- Al ser un encoder de 32 M, el rendimiento puede degradarse frente a modelos de cientos de millones de parametros en tareas complejas o con etiquetas muy cercanas semanticamente.
- Es un clasificador, no un generador: no implementa tool calling, razonamiento multi-paso, vision ni audio.
- Licencia Apache-2.0 permite uso comercial; no se declaran clausulas adicionales de uso aceptable en la informacion proporcionada, pero conviene revisar la documentacion del paquete `tamarillo-guardrails` y las politicas de los datasets de origen.
- No se declaran cuantizaciones INT8/INT4/GGUF; la opcion mas ligera documentada es ONNX FP16 (61,3 MB).

## Enlaces
- Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- PyPI del SDK: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets citados: `Tamarillo/multilingual-zeroshot-policy-2026`, `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1`, `alisawuffles/WANLI`, `nyu-mll/multi_nli`, `mteb/amazon_massive_intent`, `mteb/amazon_massive_scenario`, `ToxicityPrompts/PolyGuardMix`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`
