# Tamarillo/zeroshot-policy-guard-small

## Resumen

Tamarillo/zeroshot-policy-guard-small es un modelo encoder de clasificación zero-shot orientado a guardrails y aplicación de políticas, desarrollado por Tamarillo. Está construido sobre jhu-clsp/mmBERT-small, un encoder multilingüe de 140.642.306 parámetros, y se distribuye con licencia Apache-2.0. Resuelve la clasificación de temas, intenciones y cláusulas de políticas empresariales o de seguridad sin entrenamiento específico por tarea.

El modelo se publica en formato safetensors para transformers y en ONNX cuantizado en INT8 (255,9 MB), con soporte para transformers.js y ejecución en navegador mediante WASM. Según el autor, alcanza 25,1 ms de latencia en CPU a 64 tokens y cubre 23 idiomas, lo que lo hace relevante para pipelines de moderación y cumplimiento de políticas en entornos con recursos limitados.

La ficha se basa en el model-index y en la documentación del repositorio de Hugging Face; conviene señalar que los resultados de benchmarks declarados por el autor figuran como no verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo modernbert/mmBERT (jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.642.306 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la demo y las métricas citan 64 tokens; el máximo no se especifica) |
| Tipos de cuantización | ONNX INT8 (255,9 MB); pesos safetensors en precisión original |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de la familia mmBERT-small, con 140,6 millones de parámetros, utilizado como modelo de clasificación de secuencias para NLI y clasificación zero-shot. El pipeline declarado es `zero-shot-classification` y el autor indica que funciona sin `trust_remote_code` y con `attn_implementation="eager"` en transformers.

Los conjuntos de datos declarados en la model card incluyen Tamarillo/multilingual-nli-clause-entailment-2026, Tamarillo/multilingual-zeroshot-policy-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli, alisawuffles/WANLI, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix y nvidia/Aegis-AI-Content-Safety-Dataset-2.0. No se aporta el número total de tokens, la composición exacta del dataset ni detalles de etapas de RLHF o DPO.

## Capacidades

- Clasificación zero-shot de temas, intenciones y políticas mediante plantillas de hipótesis (`hypothesis_template`).
- Clasificación multietiqueta (`multi_label=True`), apta para solapamiento de categorías.
- NLI multilingüe y clasificación de cláusulas contractuales.
- Aplicación de guardrails y políticas de contenido, con etiquetas definidas por el usuario.
- Soporte de 23 idiomas, con evaluaciones OOD citadas en 15 idiomas.
- Ejecución sin PyTorch mediante ONNX Runtime y SDK `tamarillo-guardrails`.
- Compatibilidad con transformers.js para ejecución en navegador (WASM).
- Integración declarada como drop-in en `llm-guard` (`BanTopics`).

## Casos de uso

- Moderación de contenido en producción: clasificar entradas de usuario contra políticas de toxicidad y seguridad usando etiquetas personalizadas y modo multietiqueta, con ejecución en CPU y latencia declarada de 25,1 ms a 64 tokens.
- Enrutado de consultas en atención al cliente: asignar intención entre categorías definidas por el negocio sin reentrenar, aprovechando los resultados OOD en CLINC150 (0,845) y Banking77 (0,753).
- Cumplimiento de políticas financieras: detectar solicitudes como recomendaciones personalizadas de inversión mediante clasificación zero-shot por etiquetas, como muestra el ejemplo de la model card.
- Revisión de contratos y cláusulas legales: aplicar NLI sobre documentos largos para detectar cláusulas relevantes, con un ROC-AUC OOD declarado de 0,709 en ContractNLI.
- Clasificación multilingüe de contenido: filtrar y etiquetar texto en 23 idiomas con un único modelo, útil para plataformas con usuarios en varias regiones.
- Guardrails de aplicaciones LLM: insertar el modelo como filtro previo o posterior en pipelines de `llm-guard` o en el SDK propio para bloquear temas no permitidos.
- Ejecución en el navegador: desplegar el modelo en cliente con transformers.js/WASM para prefiltrar contenido antes de enviarlo al servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index, sobre un conjunto OOD multilingüe y multitarea:

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| OOD SIB-200 (15 idiomas) | Macro F1 | 0,729 |
| OOD CLINC150 | Accuracy 10-way | 0,845 |
| OOD XNLI (15 idiomas) | Macro ROC-AUC | 0,870 |
| OOD AG News | Macro F1 | 0,748 |
| OOD Banking77 | Accuracy 10-way | 0,753 |
| OOD ContractNLI | ROC-AUC | 0,709 |

Además, el autor declara 25,1 ms de latencia en CPU (64 tokens, INT8 ONNX) y una paridad del 100,0 % frente al modelo original.

## Requisitos de hardware

- Inferencia en CPU: el autor declara 25,1 ms por inferencia a 64 tokens con el modelo ONNX INT8 de 255,9 MB.
- VRAM estimada: no disponible para GPU; en CPU no requiere memoria dedicada.
- GPU recomendadas: no disponibles en la documentación; por tamaño (140,6 M de parámetros) el modelo cabe en cualquier GPU consumer, aunque no se publican medidas.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), `tamarillo-guardrails[onnx]`, pipeline de transformers con PyTorch, transformers.js/WASM y `llm-guard`.
- Latencia y throughput: solo se declara la latencia CPU mencionada; el throughput no está disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Los modelos base y relacionados citados son:

| Modelo | Relación | Parámetros | Licencia |
|---|---|---|---|
| jhu-clsp/mmBERT-small | Modelo base | No disponible | No disponible |
| Tamarillo/zeroshot-policy-guard-small | Este modelo | 140.642.306 | Apache-2.0 |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y figuran como no verificados (`verified: false`).
- No se documentan sesgos conocidos ni evaluación de sesgo en la información disponible.
- Riesgo de alucinación: al ser un modelo de clasificación y no generativo, el riesgo se traslada a falsos positivos o negativos en la asignación de etiquetas; no se publican tasas de error por idioma.
- La longitud máxima de contexto no está especificada; las métricas de latencia se refieren a 64 tokens, por lo que el comportamiento con entradas más largas no está cuantificado.
- El rendimiento OOD varía de forma notable entre tareas (0,709 en ContractNLI frente a 0,870 en XNLI), por lo que conviene validar en el dominio de destino.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los conjuntos de datos de entrenamiento citados.
- La demo pública en navegador utiliza la variante compacta `tiny-en`, no este modelo de 140,6 M y 23 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
