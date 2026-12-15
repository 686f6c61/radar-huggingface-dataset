# Tamarillo/zeroshot-policy-guard-small

## Resumen
Tamarillo/zeroshot-policy-guard-small es un clasificador de texto multilingüe de 140,6 millones de parámetros especializado en clasificación zero-shot, inferencia de lenguaje natural (NLI) y aplicación de políticas (guardrails). Lo desarrolla Tamarillo sobre el modelo base jhu-clsp/mmBERT-small, un encoder tipo ModernBERT multilingüe con embeddings posicionales de hasta 8.192 tokens. El modelo resuelve la tarea de determinar si un texto implica una etiqueta o cláusula de política arbitraria sin necesidad de entrenamiento específico, lo que lo convierte en un sustituto directo del pipeline `zero-shot-classification` de Transformers.

Su relevancia actual radica en que cubre 23 idiomas con licencia Apache-2.0 y ofrece formatos safetensors y ONNX (compatible con transformers.js), lo que permite desplegarlo tanto en servidores como en navegador. La versión v3 amplía la supervisión deductiva de NLI a los 15 idiomas de XNLI y añade 8 locales adicionales, con mejoras declaradas en ROC-AUC de XNLI (0,870) y ContractNLI (0,709). El modelo está orientado a la aplicación de políticas en producción, la moderación de contenido y la clasificación de intenciones o temas sin ejemplos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), pooling por media, atención eager |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 posiciones máximas; entrenado hasta 3.584 tokens, evaluado hasta 4.096, paridad ONNX verificada hasta 2.048 |
| Tipos de cuantizacion | ONNX (paridad verificada hasta 2.048 tokens); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de la familia ModernBERT (mmBERT-small) con 140,6 millones de parámetros, pooling por media y atención en implementación eager, sin necesidad de `trust_remote_code`. Se entrenó con supervisión de NLI deductiva en los 15 idiomas de XNLI más 8 locales adicionales de MASSIVE y políticas. Los datasets declarados incluyen Tamarillo/multilingual-nli-clause-entailment-2026, Tamarillo/multilingual-zeroshot-policy-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, MultiNLI, WANLI, C2D-and-D2C-MiniCheck, SummEdits, MASSIVE (intent y scenario), PolyGuardMix y NVIDIA Aegis-AI-Content-Safety-Dataset-2.0.

La innovación técnica principal es su uso como clasificador binario de entailment/not_entailment (clases 0 y 1) que sustituye directamente al pipeline zero-shot de Transformers, con plantilla de hipótesis configurable y soporte multi-etiqueta. La versión v3 añade cobertura de 23 idiomas y mejoras en ContractNLI (AUC 0,709 frente a 0,638 de bge-m3-zeroshot-v2.0-c) y en XNLI multilingüe (ROC-AUC 0,870). No se especifican datos sobre RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades
- Clasificación zero-shot de texto con etiquetas arbitrarias mediante plantilla de hipótesis configurable.
- Inferencia de lenguaje natural (NLI) binaria: entailment frente a not_entailment.
- Aplicación de políticas y guardrails: detección de contenido que incumple cláusulas definidas por el usuario.
- Clasificación de temas e intenciones en 23 idiomas (SIB-200, CLINC150, AG News, Banking77).
- Análisis de contratos y documentos legales (ContractNLI sobre NDAs reales).
- Soporte multi-etiqueta (`multi_label=True`) para asignar varias categorías a un mismo texto.
- Contexto largo: hasta 8.192 posiciones máximas, entrenado a 3.584 tokens y evaluado a 4.096.
- Compatibilidad con transformers.js y ONNX para inferencia en navegador.
- No dispone de generación de texto, razonamiento generativo, tool calling ni capacidades de agentes: es un modelo discriminativo de clasificación.

## Casos de uso
- Moderación de contenido en producción: el modelo evalúa si un texto incumple políticas definidas como etiquetas (por ejemplo, "contenido tóxico" o "incitación al odio") sin reentrenamiento, gracias a su enfoque zero-shot y a su entrenamiento con PolyGuardMix y Aegis.
- Guardrails en asistentes conversacionales: se coloca como filtro previo o posterior a un LLM para bloquear solicitudes que violen políticas (por ejemplo, asesoramiento financiero personalizado), usando la clasificación binaria de entailment.
- Clasificación de intenciones en atención al cliente: con 0,845 de accuracy en CLINC150 (10 clases) y 0,753 en Banking77, puede enrutar consultas entrantes a departamentos o flujos sin datos etiquetados propios.
- Análisis de contratos y documentos legales: con ROC-AUC de 0,709 en ContractNLI sobre NDAs reales y contexto de hasta 4.096 tokens evaluados, permite verificar si un contrato cumple cláusulas predefinidas.
- Clasificación multilingüe de temas y noticias: con 0,729 de Macro F1 en SIB-200 (15 idiomas) y 0,748 en AG News, sirve para etiquetar contenido editorial en 23 idiomas con un único modelo.
- Filtrado de datos para entrenamiento de LLM: clasifica grandes volúmenes de texto por tema o seguridad antes de incluirlos en datasets, aprovechando su tamaño reducido (140,6M) y su formato ONNX para despliegue en CPU.
- Inferencia en navegador: gracias a los pesos ONNX y la compatibilidad con transformers.js, puede ejecutar clasificación zero-shot en el cliente sin enviar datos a servidores, útil para privacidad en formularios o chats web.

## Benchmarks y rendimiento
Los resultados declarados por el autor (no verificados) sobre seis suites OOD estrictamente zero-shot y una prueba de aguja en contexto largo son los siguientes:

| Suite OOD | Metrica | Valor |
|---|---|---|
| SIB-200 (15 idiomas) | Macro F1 | 0,729 |
| CLINC150 (10 clases) | Accuracy | 0,845 |
| XNLI (15 idiomas) | Macro ROC-AUC | 0,870 |
| AG News | Macro F1 | 0,748 |
| Banking77 (10 clases) | Accuracy | 0,753 |
| ContractNLI | ROC-AUC | 0,709 |

La model card menciona además una latencia p50 en A100-SXM4-40GB de 13,9 ms para 64 tokens y 18,9 ms para 2K tokens para el modelo tiny-en (v2), pero no se proporciona la latencia específica de esta variante small (v3) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (140,6M parámetros × 4 bytes) y unos 0,3 GB en bf16/fp16, más el overhead de activaciones según longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o superiores. En servidor, A100 o H100 ofrecen latencias mínimas (el autor reporta 13,9 ms p50 para 64 tokens en A100 para la variante tiny).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: pipeline `zero-shot-classification` de Transformers (>=4.48.0), ONNX Runtime, transformers.js para navegador y servidores de inferencia compatibles con modelos de clasificación (TGI, vLLM no aplica por ser encoder, pero sí ONNX Runtime Server o FastAPI con Transformers).
- Latencia y throughput estimados: no disponibles para esta variante concreta; el autor solo reporta cifras de la variante tiny-en en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-small (v3) | 140,6M | 8.192 | Apache-2.0 | XNLI 15L AUC 0,870; ContractNLI AUC 0,709 | Hugging Face, ONNX, transformers.js |
| Tamarillo/zeroshot-policy-guard-tiny-en (v2) | 32,0M | 8K (solo EN) | Apache-2.0 | XNLI EN AUC 0,958; CLINC150 0,780 | Hugging Face |
| Tamarillo/zeroshot-policy-guard-base (v3) | 307,5M | no disponible | Apache-2.0 | no disponible | Hugging Face |
| bge-m3-zeroshot-v2.0-c | no disponible | no disponible | no disponible | ContractNLI AUC 0,638 | Hugging Face |
| mDeBERTa-v3-mnli-xnli | no disponible | no disponible | no disponible | XNLI (ID) | Hugging Face |

El modelo small (v3) supera a la variante tiny-en en cobertura multilingüe (23 frente a 8 idiomas) y en ContractNLI (0,709 frente a 0,669), y supera a bge-m3-zeroshot-v2.0-c en ContractNLI (0,709 frente a 0,638). La variante base (307,5M) de la misma familia está disponible pero sin datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido reproducidos de forma independiente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque el entrenamiento con datasets de toxicidad y seguridad puede introducir sesgos de dominio.
- Riesgo de alucinación: al ser un modelo discriminativo de clasificación, no genera texto, pero puede producir falsos positivos o negativos en la aplicación de políticas, especialmente en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto: aunque el modelo soporta hasta 8.192 posiciones, se entrenó hasta 3.584 tokens y se evaluó hasta 4.096; el rendimiento más allá de 4.096 tokens no está garantizado, y la paridad ONNX solo se verificó hasta 2.048 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el modelo requiere `attn_implementation="eager"` y no usa `trust_remote_code`; la plantilla de hipótesis (`hypothesis_template`) afecta directamente a las puntuaciones, por lo que debe calibrarse por caso de uso. No es adecuado para tareas generativas ni para razonamiento multi-paso.

## Enlaces
- Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Dataset de cláusulas NLI multilingüe: https://huggingface.co/datasets/Tamarillo/multilingual-nli-clause-entailment-2026
- Dataset de políticas zero-shot multilingüe: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
