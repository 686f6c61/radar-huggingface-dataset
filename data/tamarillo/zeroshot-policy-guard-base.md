# Tamarillo/zeroshot-policy-guard-base

## Resumen

Tamarillo/zeroshot-policy-guard-base es un modelo de clasificacion zero-shot basado en NLI (inferencia de lenguaje natural) desarrollado por Tamarillo, orientado a guardrails de politicas, seguridad de IA y clasificacion de intenciones, temas y clausulas sin necesidad de reentrenamiento. Se construye sobre jhu-clsp/mmBERT-base, un encoder multilingue derivado de la familia ModernBERT, y cuenta con 307,5 millones de parametros en total. Su funcion principal es asignar probabilidades de "entailment" entre un texto (premisa) y etiquetas candidatas arbitrarias definidas por el usuario, lo que permite aplicar politicas personalizadas de forma dinamica.

El modelo soporta 23 idiomas (entre ellos castellano, ingles, arabe, chino, hindi, japones, coreano, portugues, frances, aleman, ruso y turco) y una longitud de contexto de hasta 3.584 tokens. Es relevante ahora porque ofrece una alternativa ligera, con licencia Apache-2.0 y sin necesidad de `trust_remote_code`, para implementar filtros de contenido, moderacion y enrutado de intenciones en pipelines de produccion, con artefactos ONNX de 1.230,7 MB en FP32 y 615,5 MB en FP16.

La model card incluye resultados de evaluacion fuera de distribucion (OOD) en seis conjuntos de datos, con un ROC-AUC macro de 0,9029 en XNLI multilingue (15 idiomas) y una precision de 0,8675 en CLINC-150, lo que respalda su uso como capa de guardrails configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | FP32 y FP16 (artefactos ONNX); no se detallan otras cuantizaciones |
| Idiomas soportados | 23: en, ar, cs, de, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, zh, vi, ur, bg, sw, el |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder tipo ModernBERT (base jhu-clsp/mmBERT-base), adaptada a clasificacion de secuencias con dos etiquetas: `0: entailment` y `1: not_entailment`. La inferencia se plantea como una tarea NLI: se compara una premisa (el texto a clasificar) con una hipotesis generada a partir de una plantilla como "This text is about {}." y la etiqueta candidata. El resultado es una probabilidad de entailment por etiqueta, lo que permite clasificacion zero-shot con etiquetas arbitrarias.

El entrenamiento se apoya en una mezcla de conjuntos de datos indicados en la model card: MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli, alisawuffles/WANLI, lytang/C2D-and-D2C-MiniCheck, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix, y dos conjuntos propios de Tamarillo: multilingual-zeroshot-policy-2026 y multilingual-nli-clause-entailment-2026. La model card indica que la version v4 se entrena "from scratch" desde el modelo base canonico; no se detallan el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. No se especifican innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Clasificacion zero-shot de politicas, intenciones, temas y clausulas NLI con etiquetas personalizadas definidas por el usuario.
- Clasificacion multilingue en 23 idiomas con una unica plantilla de hipotesis.
- Manejo de textos largos de hasta 3.584 tokens (truncando solo la premisa en la practica recomendada).
- Clasificacion de seguridad y moderacion (el entrenamiento incluye PolyGuardMix para contenido toxico).
- Deteccion de contradiccion y entailment para tareas de tipo NLI (XNLI, ContractNLI).
- Enrutado de intenciones en dominios de atencion al cliente (CLINC-150, Banking77).
- Clasificacion de temas de noticias y categorias generales (AG News, SIB-200).
- Ejecucion en CPU sin necesidad de GPU mediante ONNX Runtime, y ejecucion en WASM en navegador (demo disponible).
- No es un modelo generativo: no produce texto, codigo ni razonamiento de multiples pasos; su salida es una distribucion de probabilidades sobre etiquetas.

## Casos de uso

- Guardrails de politicas en produccion: el modelo evalua si un texto de entrada cumple o infringe una politica definida como etiqueta candidata (por ejemplo "solicitud valida", "contenido prohibido"), lo que permite filtrar peticiones antes de pasarlas a un LLM sin reentrenar el clasificador.
- Enrutado de intenciones en atencion al cliente: con CLINC-150 y Banking77 como referencia OOD, puede asignar una consulta entrante a intenciones como "disputa de facturacion" o "caida de infraestructura", habilitando enrutado automatico a departamentos.
- Moderacion de contenido toxico: entrenado con PolyGuardMix, puede clasificar texto como toxico o no toxico dentro de un pipeline de moderacion, con latencia baja en CPU.
- Clasificacion multilingue de temas: con SIB-200 (15 idiomas) y XNLI, puede etiquetar documentos en 23 idiomas con una unica configuracion, util en plataformas con contenido internacional.
- Revision de clausulas contractuales: con ContractNLI como referencia, puede detectar si una clausula implica una obligacion o condicion, como primera capa de triaje en revision legal.
- Filtrado previo en pipelines RAG: el modelo puede clasificar si un fragmento recuperado es relevante para una consulta o si pertenece a una categoria no deseada antes de pasarlo al generador.
- Demo interactiva en navegador: la Space Tamarillo/zeroshot-policy-guard-demo permite probar la clasificacion zero-shot en WASM sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en evaluacion OOD estrictamente zero-shot (v4 Clean-Room):

| Suite OOD | Metrica | Valor |
|---|---|---|
| CLINC-150 (10-way intent, n=400) | Accuracy | 0,8675 |
| Banking77 (intent, n=300) | Accuracy | 0,7233 |
| AG News (topic, n=400) | Accuracy | 0,7300 |
| SIB-200 (15 idiomas, topic, n=900) | Accuracy | 0,7778 |
| XNLI (15 idiomas, n=1.800) | ROC-AUC macro | 0,9029 (EN=0,9884) |
| ContractNLI (n=400) | ROC-AUC / Ent F1 | 0,6550 / 0,2341 |

Latencia declarada en la model card: 53,3 ms en CPU con 64 hilos a 4 tokens, y 3,28 s con 2.048 tokens. El artefacto FP16 presenta un acuerdo de 1,00000 con FP32 y una diferencia maxima de probabilidad de 0,00519.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo FP32 (1.230,7 MB) y FP16 (615,5 MB) caben holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, aunque no es necesario; el modelo esta disenado para CPU.
- Cabe en GPU consumer: si, en todas las GPU con al menos 1 GB de VRAM libre para los artefactos ONNX.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), PyTorch `transformers` con `AutoModelForSequenceClassification` (se recomienda `attn_implementation="eager"`), y WASM en navegador mediante la Space demo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,3 ms en CPU a 4 tokens con 64 hilos; 3,28 s a 2.048 tokens. No se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-base | 307,5 M | 3.584 tokens | Clasificacion zero-shot NLI multilingue (23 idiomas) | Apache-2.0 | Hugging Face + ONNX + Space |
| jhu-clsp/mmBERT-base (modelo base) | no disponible en la informacion | no disponible | Encoder multilingue | no disponible | Hugging Face |
| MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 | no disponible | no disponible | Dataset sintetico zero-shot (usado en entrenamiento) | no disponible | Hugging Face Datasets |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos frente a alternativas de la misma categoria (por ejemplo clasificadores NLI multilingues de tamano similar). Los unicos datos comparativos internos son los del modelo base y los datasets empleados.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor con `verified: false`; no hay verificacion independiente.
- El rendimiento en ContractNLI es limitado (ROC-AUC 0,6550, Ent F1 0,2341), por lo que no es adecuado como unico mecanismo de revision contractual.
- Clasificacion zero-shot: la calidad depende de la plantilla de hipotesis y de la formulacion de las etiquetas candidatas; no hay garantia de calibracion entre dominios.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su uso esta restringido a clasificacion y puntuacion de etiquetas.
- El truncado solo se aplica a la premisa en la practica recomendada (`truncation="only_first"`); textos superiores a 3.584 tokens pueden perder informacion relevante.
- Riesgo de sesgo: entrenado con datasets como MultiNLI, WANLI y PolyGuardMix, puede heredar sesgos de esos corpus; no se detallan analisis de sesgo.
- Licencia Apache-2.0 permite uso comercial con atribucion y sin garantias; no se especifican restricciones adicionales.
- La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets propios ni si hubo tecnicas de alineacion (RLHF/DPO).
- El repositorio ocupa 14,3 GB, aunque los artefactos ONNX recomendados son de 1.230,7 MB (FP32) y 615,5 MB (FP16).

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Demo WASM: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Dataset multilingue zero-shot policy: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
