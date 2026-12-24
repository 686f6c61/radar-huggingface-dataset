# Tamarillo/zeroshot-policy-guard-base

## Resumen

Tamarillo/zeroshot-policy-guard-base es un clasificador de texto multilingue de 307,5 millones de parametros disenado para clasificacion zero-shot, inferencia de lenguaje natural (NLI) y aplicacion de politicas. Lo desarrolla el usuario Tamarillo sobre el backbone jhu-clsp/mmBERT-base y se publica bajo licencia Apache-2.0. Su funcion principal es actuar como sustituto directo de la pipeline `zero-shot-classification` de Transformers con dos clases (entailment / not_entailment), orientado a guardrails y control de politicas en produccion.

El modelo cubre 23 idiomas (entre ellos castellano, ingles, arabe, chino, hindi, japones o ruso) y una ventana de 8.192 posiciones, entrenada hasta 3.584 tokens y evaluada hasta 4.096 tokens. Se distribuye con pesos en safetensors y ONNX, con paridad ONNX verificada hasta 2.048 tokens, lo que facilita su despliegue en servidor y en navegador mediante transformers.js.

Su relevancia radica en la combinacion de tamano moderado, licencia permisiva, cobertura multilingue amplia y evaluacion estricta fuera de dominio sobre seis suites, lo que permite a los desarrolladores validar rapida y economicamente filtros de contenido, clasificadores de intencion y verificacion de politicas sin depender de modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (mmBERT-base, familia ModernBERT) con pooling por media y atencion eager |
| Parametros totales | 307.531.778 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones max; entrenado a 3.584 tokens, evaluado a 4.096 tokens, paridad ONNX a 2.048 tokens |
| Tipos de cuantizacion | No disponible como lista formal; se distribuyen pesos ONNX y safetensors (el modelo base dispone de variante cuantizada) |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue de tipo ModernBERT. Se emplea pooling por media sobre la representacion del encoder y atencion eager, sin `trust_remote_code`. La salida es una cabeza binaria de NLI (0: entailment, 1: not_entailment), apta para su uso dentro de `pipeline("zero-shot-classification")`.

El entrenamiento combina datasets publicos y propios: Tamarillo/multilingual-nli-clause-entailment-2026 (15 idiomas), Tamarillo/multilingual-zeroshot-policy-2026 (10 idiomas), MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, multi_nli, WANLI, C2D-and-D2C-MiniCheck, summeDITS, amazon_massive_intent y scenario, PolyGuardMix y Aegis-AI-Content-Safety-Dataset-2.0. La version v3 anade supervision deductiva de NLI directa en los 15 idiomas de XNLI y 8 locales adicionales de MASSIVE/politicas. No se indica en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un clasificador encoder no se espera una fase de alineamiento generativo, pero no se confirma.

## Capacidades

- Clasificacion zero-shot multietiqueta mediante plantillas de hipotesis (`"This text is about {}."`).
- Inferencia de lenguaje natural (NLI) binaria: entailment frente a not_entailment.
- Deteccion de topicos y categorias arbitrarias definidas en tiempo de inferencia.
- Clasificacion de intenciones en dominios conversacionales (CLINC150, Banking77).
- Aplicacion de politicas (policy enforcement) y filtrado para guardrails.
- Evaluacion sobre contratos y NDAs legales (ContractNLI).
- Cobertura multilingue en 23 idiomas, con evaluacion especifica en 15 idiomas de XNLI y SIB-200.
- Contexto largo (hasta 4.096 tokens en evaluacion), apto para documentos y fragmentos extensos.
- Compatibilidad directa con la pipeline de Transformers y con transformers.js mediante ONNX.

## Casos de uso

- Guardrails de contenido: el modelo clasifica respuestas generadas por un LLM contra etiquetas de politica (toxicidad, tema prohibido) en 23 idiomas, con latencia de milisegundos por muestra que permite filtrar en linea sin depender de un juez generativo.
- Clasificacion de intenciones para atencion al cliente: con la capa simple de la pipeline zero-shot, define las intenciones de negocio como etiquetas y clasifica consultas en castellano, ingles u otros idiomas, aprovechando su rendimiento en CLINC150 y Banking77.
- Enrutado de tickets y documentacion: el modelo asigna un ruteo semantico a cada ticket o fragmento segun etiquetas de area, con una ventana de 4.096 tokens que cubre descripciones largas sin trocear en exceso.
- Cumplimiento normativo y revisión de NDAs: para ContractNLI, el modelo evalua pares premisa-hipotesis sobre clausulas, obteniendo AUC de 0,668 en OOD, util como primera pasada en pipelines de revision legal donde se necesita prefiltrar clausulas potencialmente incompatibles.
- Moderacion multilingue en comunidades: con 23 idiomas y evaluacion en 15, sirve como filtro previo barato en foros, chat y comentarios, reduciendo el volumen enviado a revisores humanos o a modelos mas costosos.
- Clasificacion de articulos y noticias: define categorias tematicas arbitrarias y asigna articulos a ellas con un F1 de 0,765 en AG News OOD, sin necesidad de reentrenamiento cuando cambian las etiquetas.
- Inferencia local en navegador o edge: al distribuir ONNX y ser compatible con transformers.js, permite ejecutar la clasificacion en cliente para anonimizacion o moderacion local sin enviar el texto al servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, segun el model-index) sobre un conjunto OOD multi-suite (SIB-200 en 15 idiomas, CLINC150, XNLI en 15 idiomas, AG News, Banking77 y ContractNLI):

| Metrica | Valor |
|---|---|
| OOD SIB-200 Macro F1 (15 idiomas) | 0,796 |
| OOD CLINC150 10-way Accuracy | 0,875 |
| OOD XNLI Macro ROC-AUC (15 idiomas) | 0,891 |
| OOD AG News Macro F1 | 0,765 |
| OOD Banking77 10-way Accuracy | 0,713 |
| OOD ContractNLI ROC-AUC | 0,668 |

La model card menciona ademas comparaciones frente a `bge-m3-zeroshot-v2.0-c` (0,638 AUC en ContractNLI) y listas de la familia (`zeroshot-policy-guard-small` de 140,6 M y `zeroshot-policy-guard-tiny-en` de 32 M), si bien la informacion disponible no incluye la tabla completa de todos los modelos. No se detallan resultados de benchmarks generativos como MMLU, HumanEval o GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para 307,5 M de parametros; en bf16, en torno a 0,6 GB; con cuantizacion de 8 bits, del orden de 0,3 GB (estimacion propia a partir del tamano, no publicada).
- GPU recomendadas para produccion: NVIDIA A100-SXM4-40GB en bf16 (el autor reporta la latencia de referencia sobre esta GPU); cualquier GPU de 8 GB o superiores (RTX 3090, RTX 4090, L4, T4) es suficiente para inferencia.
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060 Ti o equivalentes de 8-12 GB; tambien en tarjetas de 4 GB si se cuantiza.
- Opciones de despliegue: `transformers` (pipeline zero-shot-classification con `attn_implementation="eager"`), ONNX Runtime, transformers.js en navegador; tasa de incorporacion a sistemas de inferencia con vLLM/TGI no es natural al ser un clasificador encoder, pero puede servirse mediante endpoints compatibles documentados en el Hub.
- Latencia de referencia del autor para el modelo tiny-en de 32 M: 13,9 ms (64 tokens) y 18,9 ms (2.048 tokens) en 1x A100 bf16; para el modelo base no se publica latencia en la informacion disponible, aunque al ser de 307,5 M se espera un coste mayor proporcional al tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-base | 307,5 M | 8.192 (eval 4.096) | 0,796 SIB-200 F1; 0,891 XNLI AUC; 0,668 ContractNLI AUC | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/zeroshot-policy-guard-small (v3) | 140,6 M | 8.192 | 0,729 SIB-200 F1; 0,870 XNLI AUC | Apache-2.0 | Hugging Face |
| Tamarillo/zeroshot-policy-guard-tiny-en (v2) | 32,0 M | 8.192 | 0,262 SIB-200 F1 (0,658 EN); 0,670 XNLI AUC (0,958 EN); 0,669 ContractNLI AUC | Apache-2.0 | Hugging Face |
| bge-m3-zeroshot-v2.0-c | No disponible | No disponible | 0,638 ContractNLI AUC | No disponible | Hugging Face |
| Modelos NLI de MoritzLaurer v2.0 (no `-c`) | No disponible | No disponible | AG News y Banking77 en dominio (†) | No disponible | Hugging Face |

No se ha podido verificar el rendimiento de modelos comparables como DeBERTa o mDeBERTa en todas las suites con el mismo protocolo; el autor indica que el modelo pequeno de la familia alcanza AUC 0,870 en XNLI (EN 0,970) y que las comparaciones de AG News y Banking77 solo son estrictamente OOD para Tamarillo y `bge-m3-zeroshot-v2.0-c`.

## Limitaciones y advertencias

- Sesgos: entrenado con datasets de moderacion (PolyGuardMix, Aegis) y NLI, puede heredar sesgos socioculturales y sesgos de etiquetado presentes en esas fuentes; no se documenta un analisis especifico de sesgos demograficos.
- Riesgo de alucinacion: al ser un clasificador y no un generador, no produce texto; el riesgo se traslada a la asignacion erronea de etiquetas, especialmente en clases ambiguas o cuando las hipotesis no estan bien formuladas.
- Rendimiento desparejo entre idiomas: la cobertura de XNLI se evalua en 15 idiomas, pero el autor no desglosa por idioma en el model-index; el AUC medio de 0,891 no garantiza la misma calidad en todos.
- Rendimiento mas bajo en legal: ContractNLI obtiene un AUC de 0,668, insuficiente como filtro unico en revisión de contratos; debe combinarse con revision humana.
- Limitacion de contexto en despliegue ONNX: la paridad ONNX esta verificada hasta 2.048 tokens, por debajo del maximo de 8.192 posiciones; usar ventanas mayores en ONNX supone un riesgo de degradacion no verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de cambios; revisar las condiciones de los datasets de entrenamiento si el modelo se redistribuye o se usa para moderacion sensible.
- Caveats de produccion: los resultados del model-index figuran como no verificados (`"verified": false`); conviene reproducir la evaluacion en el dominio propio antes de desplegar. El uso con `attn_implementation="eager"` es recomendado por el autor, lo que limita el aprovechamiento de aceleraciones como flash attention.
- El model card menciona pruebas en etiquetas `think` para algunos prompt de policy; en un clasificador encoder no hay modo de razonamiento explicito, pero conviene normalizar las etiquetas de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Modelo pequeno de la familia: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Modelo tiny en ingles: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Dataset NLI multilingue: https://huggingface.co/datasets/Tamarillo/multilingual-nli-clause-entailment-2026
- Dataset zero-shot de politicas: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Resultados de evaluacion: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base/blob/main/eval_results.json
- Perfil del autor: https://huggingface.co/Tamarillo
