# Tamarillo/zeroshot-policy-guard-small

## Resumen

`Tamarillo/zeroshot-policy-guard-small` es un clasificador de texto de 140,6 millones de parámetros construido sobre `jhu-clsp/mmBERT-small`, un encoder derivado de la familia ModernBERT con soporte multilingüe. Su función es la clasificación zero-shot de políticas, temas y relaciones de inferencia natural (NLI), con una salida binaria de dos clases (`0`: entailment, `1`: not_entailment) que lo convierte en un sustituto directo del pipeline `zero-shot-classification` de Transformers.

El modelo resuelve un problema concreto de producción: aplicar guardarraíles y reglas de política sobre texto libre sin necesidad de entrenar un clasificador específico por caso de uso. En lugar de reentrenar, el desarrollador define etiquetas candidatas en tiempo de inferencia y el modelo puntúa la implicación entre el texto y cada hipótesis generada a partir de la etiqueta.

Es relevante ahora porque la versión v3 amplía la cobertura a 23 idiomas (incluido el español), mantiene una licencia Apache-2.0 permisiva para uso comercial y ofrece pesos en safetensors y ONNX con verificación de paridad, lo que permite desplegarlo tanto en servidor con PyTorch como en navegador mediante transformers.js. El modelo forma parte de una familia junto a `zeroshot-policy-guard-base` (307,5M) y `zeroshot-policy-guard-tiny-en` (32,0M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-small), `attn_implementation="eager"`, pooling por media (`classifier_pooling="mean"`) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 posiciones máximas en los embeddings de posición; entrenado hasta 3.584 tokens, evaluado hasta 4.096 tokens, paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos ONNX, sin detalle de niveles de cuantización) |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh (los metadatos del Hub listan 20, sin bg, el y sw) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia ModernBERT, concretamente un ajuste fino de `jhu-clsp/mmBERT-small`. Se usa con `attn_implementation="eager"` y pooling por media sobre la representación del encoder, con una cabeza de clasificación de dos clases que puntúa pares (premisa, hipótesis). No requiere `trust_remote_code`. La longitud máxima declarada en los embeddings de posición es de 8.192 tokens, aunque el entrenamiento se realizó hasta 3.584 tokens y la evaluación hasta 4.096.

El ajuste combina supervisión NLI multilingüe con datos sintéticos de zero-shot y de política. Los conjuntos declarados incluyen `Tamarillo/multilingual-nli-clause-entailment-2026` (15 idiomas), `Tamarillo/multilingual-zeroshot-policy-2026` (10 idiomas), `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1`, `nyu-mll/multi_nli`, `alisawuffles/WANLI`, `lytang/C2D-and-D2C-MiniCheck`, `Salesforce/summedits`, `mteb/amazon_massive_intent`, `mteb/amazon_massive_scenario`, `ToxicityPrompts/PolyGuardMix` y `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`. La v3 añade supervisión NLI deductiva directa en los 15 idiomas de XNLI y amplía la cobertura a 8 locales adicionales de MASSIVE y de política. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se empleó RLHF o DPO (en un encoder de clasificación NLI no sería el mecanismo habitual).

## Capacidades

- Clasificación zero-shot de texto mediante etiquetas candidatas definidas en tiempo de inferencia, con plantilla de hipótesis configurable (por ejemplo `"This text is about {}."`) y modo `multi_label`.
- Inferencia natural (NLI) binaria: entailment frente a not_entailment sobre pares (premisa, hipótesis).
- Clasificación de temas y de intenciones de usuario (evaluado en SIB-200, CLINC150, AG News, Banking77).
- Aplicación de políticas y guardarraíles sobre contenido generado o introducido por el usuario (etiquetado de seguridad y cumplimiento).
- Análisis de cláusulas legales y de contratos (evaluado en ContractNLI con NDAs reales).
- Cobertura multilingüe en 23 idiomas, con supervisión directa en los 15 idiomas de XNLI.
- Ejecución en navegador vía ONNX y transformers.js, con paridad verificada hasta 2.048 tokens.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Guardarraíles de entrada en asistentes conversacionales: antes de enviar la consulta del usuario al modelo generativo, se puntúan etiquetas como "solicitud de asesoramiento financiero personalizado", "contenido dañino" o "tema permitido" y se bloquea o redirige según la puntuación. La ventana de hasta 4.096 tokens evaluados permite analizar prompts largos.
- Moderación de contenido generado: clasificación de salidas de un LLM frente a un catálogo de políticas de seguridad, usando los datos de PolyGuardMix y Aegis como referencia de dominio; al ser un encoder de 140M, el coste por petición es bajo comparado con un LLM juez.
- Enrutamiento de intenciones en soporte al cliente: asignación de tickets a colas o agentes mediante etiquetas candidatas ("facturación", "devolución", "incidencia técnica"), con cobertura multilingüe para usuarios en español, inglés, alemán, francés, árabe o chino sin entrenar un clasificador por idioma.
- Revisión de cláusulas contractuales: detección zero-shot de cláusulas de confidencialidad, cesión de derechos o responsabilidad en NDAs y contratos, con rendimiento declarado de 0,709 de ROC-AUC en ContractNLI sobre documentos legales reales.
- Clasificación de noticias y contenidos editoriales: etiquetado temático (deporte, negocios, ciencia, mundo) con 0,748 de Macro F1 en AG News, útil para indexación y recomendación.
- Filtrado en pipelines de ingesta de datos: detección de toxicidad y de contenido no apto antes de incorporar textos a un corpus de entrenamiento, apoyándose en los conjuntos de seguridad incluidos en el ajuste.
- Clasificación desplegada en el cliente (navegador o edge): gracias a los pesos ONNX y a la integración con transformers.js, se puede ejecutar la clasificación de políticas localmente sin enviar el texto a un servidor, con paridad verificada hasta 2.048 tokens.
- Evaluación de coherencia textual: uso de la cabeza NLI para medir si un resumen implica el documento original, con 0,870 de ROC-AUC macro en XNLI a 15 idiomas.

## Benchmarks y rendimiento

Los datos provienen del `model-index` y de la model card del autor; son resultados declarados por el autor, no verificados de forma independiente. Todas las suites son estrictamente out-of-distribution y se evaluaron con normalización de espacios y deduplicación MD5. Las suites NLI puntúan pares (premisa, hipótesis) en bruto; las de tema e intención envuelven las etiquetas con `"This text is about {}."`. CLINC150 (n=400) y Banking77 (n=300) usan conjuntos de 10 candidatos con semilla determinista. La latencia p50 se midió en 1× NVIDIA A100-SXM4-40GB, batch size 1, bf16.

| Metrica | Valor |
|---|---|
| OOD SIB-200 15 idiomas, Macro F1 | 0,729 |
| OOD CLINC150 10-way, accuracy | 0,845 |
| OOD XNLI 15 idiomas, Macro ROC-AUC | 0,870 |
| OOD AG News, Macro F1 | 0,748 |
| OOD Banking77 10-way, accuracy | 0,753 |
| OOD ContractNLI, ROC-AUC | 0,709 |

Evolución v2 a v3 declarada por el autor: XNLI 15 idiomas de 0,863 a 0,870 (inglés de 0,964 a 0,970), ContractNLI de 0,695 a 0,709, CLINC150 de 0,828 a 0,845, AG News de 0,716 a 0,748, SIB-200 de 0,733 a 0,729 y Banking77 de 0,760 a 0,753.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6M parámetros. En FP32 ocupa aproximadamente 0,56 GB de pesos; en BF16/FP16, unos 0,28 GB. Con activaciones y el par (premisa, hipótesis) a 2K-4K tokens, el consumo razonable está por debajo de 2-3 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: entrenamiento y evaluación se hicieron en 1× NVIDIA A100-SXM4-40GB con bf16. Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente (T4, L4, RTX 3060 en adelante).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con latencias superiores.
- Opciones de despliegue: `transformers` con `pipeline("zero-shot-classification")` (requiere `transformers>=4.48.0` con `attn_implementation="eager"`), ONNX Runtime, transformers.js en navegador, y servidores de inferencia compatibles con endpoints (el modelo está marcado como `endpoints_compatible`). No se indica soporte explícito de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: el autor reporta latencia p50 en A100 de 13,9 ms para entradas de 64 tokens y 18,9 ms para 2K tokens en la variante tiny-en (v2); para esta variante small (v3) la cifra de la tabla está truncada en la información disponible, así que no se puede confirmar. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---:|---|---|---|---|
| `Tamarillo/zeroshot-policy-guard-small` (v3, este) | 140,6M | 8.192 posiciones; entrenado a 3.584, evaluado a 4.096 | Apache-2.0 | SIB-200 15L 0,729; XNLI 15L 0,870; ContractNLI 0,709; CLINC150 0,845 | Hugging Face, ONNX, transformers.js |
| `Tamarillo/zeroshot-policy-guard-tiny-en` (v2) | 32,0M | 8K, solo inglés | Apache-2.0 | SIB-200 15L 0,262; XNLI 15L 0,670; ContractNLI 0,669; CLINC150 0,780 | Hugging Face |
| `Tamarillo/zeroshot-policy-guard-base` (v3) | 307,5M | No disponible | Apache-2.0 | No disponible en la información | Hugging Face |
| `bge-m3-zeroshot-v2.0-c` (referencia citada por el autor) | No disponible | No disponible | No disponible | ContractNLI 0,638 (frente a 0,709 de este modelo) | No disponible |

La comparación con `bge-m3-zeroshot-v2.0-c` aparece en la model card del autor; el resto de cifras de modelos externos (CLINC150, AG News, Banking77, SIB-200) están en la tabla del autor pero truncadas en la información disponible, por lo que no se reproducen. Otros modelos comparables como `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` se mencionan en la tabla del autor pero sin valores completos accesibles.

## Limitaciones y advertencias

- Es un modelo de clasificación NLI: no genera texto, no razona de forma multi-paso y no soporta tool calling. No debe usarse como sustituto de un LLM generativo.
- Riesgo de alucinación: aunque no genera texto, puede producir puntuaciones de implicación erróneas o sobreconfiadas sobre textos ambiguos o fuera de dominio. Las métricas OOD son moderadas (0,709 en ContractNLI, 0,729 en SIB-200), lejos de un uso sin supervisión humana en dominios sensibles.
- Limitaciones de contexto: aunque la ventana nominal es de 8.192 tokens, el entrenamiento llega a 3.584 y la paridad ONNX solo se verificó hasta 2.048; más allá de esos rangos el comportamiento puede degradarse y no está garantizado.
- Idiomas: los metadatos del Hub listan 20 idiomas, mientras que la model card declara 23 (incluye bg, el y sw). En idiomas con supervisión limitada la calidad será inferior a la del inglés, que es el mejor cubierto.
- Sesgos: el ajuste incluye conjuntos de seguridad y de moderación que pueden introducir sesgos de etiquetado en temas sensibles. No hay auditoría de sesgo publicada en la información disponible.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar las licencias de los conjuntos de entrenamiento derivados de terceros (Aegis, PolyGuardMix, MASSIVE, MultiNLI, WANLI) si se redistribuye el modelo modificado.
- Benchmarks: todos los resultados son declarados por el autor y no están verificados de forma independiente; la latencia del modelo small no está completa en la información disponible.
- En producción conviene fijar plantillas de hipótesis y umbrales calibrados sobre datos propios, y monitorizar la deriva de la distribución de puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Familia `zeroshot-policy-guard-base`: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Familia `zeroshot-policy-guard-tiny-en`: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Dataset `Tamarillo/multilingual-nli-clause-entailment-2026`: https://huggingface.co/datasets/Tamarillo/multilingual-nli-clause-entailment-2026
- Dataset `Tamarillo/multilingual-zeroshot-policy-2026`: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en el navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Nota: las búsquedas web realizadas devolvieron únicamente resultados sobre la fruta tamarillo (Solanum betaceum), sin relación con el modelo; no se ha encontrado información adicional del autor ni papers asociados en la información proporcionada.
