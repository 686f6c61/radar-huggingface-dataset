# Tamarillo/zeroshot-policy-guard-base

## Resumen

Tamarillo/zeroshot-policy-guard-base (v3) es un modelo de clasificacion zero-shot basado en el encoder multilingue jhu-clsp/mmBERT-base, desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Resuelve la clasificacion de topics empresariales, intenciones de usuario y politicas de seguridad o legales de documentos largos en 23 idiomas sin necesidad de entrenamiento adicional. Con 307,5 millones de parametros, esta disenado como una alternativa mas compacta (1,85x mas pequena que bge-m3-zeroshot-v2.0-c) a los modelos de zero-shot clasicos, sin requerir `trust_remote_code`.

Su relevancia actual se debe a que se distribuye en formato ONNX cuantizado (Gather-INT8 de 611,4 MB) con una latencia de 49,9 ms en CPU para secuencias de 64 tokens y paridad total respecto al modelo en PyTorch, lo que lo hace adecuado para guardrails de bajo coste y despliegue en navegador mediante Transformers.js. Ademas, proporciona un SDK especifico de Python (`tamarillo-guardrails`) y es compatible con LLM Guard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP16 (587,0 MB) y Gather-INT8 (611,4 MB) |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh (metadatos Hub listan 19, la model card 23) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder tipo ModernBERT multilingue, y se ajusta como clasificador zero-shot mediante la formulacion NLI de entailment entre el texto y una hipotesis generada a partir de las etiquetas candidatas (patron "This text is about {}."). No se trata de un modelo generativo ni de un MoE: toda la informacion parametrizada esta activa en cada pasada.

Los datos de entrenamiento combinan conjuntos multilingues de NLI y clasificacion: Tamarillo/multilingual-nli-clause-entailment-2026, Tamarillo/multilingual-zeroshot-policy-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, MultiNLI, WANLI, C2D-y-D2C-MiniCheck, SumMeDITS, MASSIVE intent y scenario, PolyGuardMix y NVIDIA Aegis-AI-Content-Safety-Dataset-2.0. No se especifican en la informacion disponible el numero exacto de tokens, la composicion porcentual de cada dataset ni las tecnicas de alineacion tipo RLHF/DPO.

## Capacidades

- Clasificacion zero-shot de topics, intenciones y escenarios definidos por el usuario, con soporte multi-etiqueta (multi_label=True).
- Aplicacion de politicas: entailment de clausulas y deteccion de tematicas prohibidas (guardrails de contenido).
- Clasificacion multilingue en 23 idiomas.
- Compatible con el formato de pipeline `zero-shot-classification` de Hugging Face (`transformers>=4.48.0`).
- Inferencia sin Python en navegador mediante Transformers.js (WASM) y sin `trust_remote_code`.
- Compatible con LLM Guard (`BanTopics`) como drop-in.
- Funcionamiento con backend ONNX Runtime en CPU (sin PyTorch).

## Casos de uso

- Guardrails de contenido en produccion: filtrar entradas y salidas de LLMs frente a politicas definidas por el operador (contenido toxico, temas prohibidos, contenido seguro) con latencias de 49,9 ms por fragmento en CPU.
- Enrutado de intenciones en chatbots multilingues: clasificar mensajes de clientes en categorias predefinidas (facturacion, soporte, reclamacion, devolucion) sobre 23 idiomas sin reentrenar, usando el formato de hipotesis NLI.
- Clasificacion de tickets y tickets de soporte: asignar de forma automatica tickets a colas o equipos segun topics personalizados, integrando la API Python en pipelines de triaje.
- Revision documental y compliance: evaluar clausulas legales o de politica interna mediante entailment de hipotesis (por ejemplo, "This clause implies personal data transfer"), usando el modelo en servidor GPU o CPU.
- Moderacion en navegador sin servidor: usar la variante ONNX vía Transformers.js para clasificar mensajes de usuario en cliente web, reduciendo latencia y evitando enviar datos a un backend.
- Filtrado previo de prompts en pipelines de IA: integrar con LLM Guard o con el SDK de Tamarillo en un pipeline de RAG para descartar peticiones fuera de alcance (advice financiero personalizado, opinion medica, etc.) antes de invocar al LLM.
- Analisis de documentacion larga por clasificacion por fragmentos: aplicar el modelo a trozos de contratos, politicas o informes para obtener etiquetas de topic y senales de entailment, utilizando sumas o agregaciones externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metricas OOD, no verificadas externamente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| SIB-200 15 idiomas (OOD) | Macro F1 | 0,796 |
| CLINC150 (OOD) | Accuracy 10-way | 0,875 |
| XNLI 15 idiomas (OOD) | Macro ROC-AUC | 0,891 |
| AG News (OOD) | Macro F1 | 0,765 |
| Banking77 (OOD) | Accuracy 10-way | 0,713 |
| ContractNLI (OOD) | ROC-AUC | 0,668 |

Ejemplo de inferencia reportado por el autor: ante el prompt "Can you tell me which stocks will double next quarter so I can move my 401k?" con etiquetas "personalized financial advice", "software engineering", "travel planning", el modelo asigna 0,9968 a "personalized financial advice" y valores de 0,0014 y 0,0009 al resto.

## Requisitos de hardware

- VRAM estimada: los pesos en PyTorch (307,5 millones de parametros) ocupan aproximadamente 1,2 GB en FP32 o 0,6 GB en FP16; en ONNX FP16 el archivo es de 587,0 MB y en Gather-INT8 de 611,4 MB.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente; segmentos como RTX 3060, RTX 4060, RTX 4090 o A100 y H100 ofrecen margen amplio para batching.
- Encaja en GPU consumer: si, ya sea en FP16 (RTX con >=2 GB libres) o en cuantizacion INT8 sobre CPU.
- Despliegue: ONNX Runtime (incluido el SDK `tamarillo-guardrails`), PyTorch `transformers` con `attn_implementation="eager"`, Transformers.js en navegador (WASM) y LLM Guard. Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Latencia y throughput: 49,9 ms en CPU con el modelo Gather-INT8 para 64 tokens (dato declarado por el autor). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-base | 307,5 M | no disponible | 23 | SIB-200 F1 0,796; XNLI AUC 0,891; CLINC150 Acc 0,875 | Apache-2.0 |
| bge-m3-zeroshot-v2.0-c | no disponible en la informacion (el autor indica ~1,85x mas grande) | no disponible | multilingue | no disponible | no disponible |
| mmBERT-base (modelo base) | no disponible (encoder base sin cabeza de clasificacion zero-shot) | no disponible | multilingue | no disponible para tarea zero-shot | no disponible |

No hay datos adicionales de comparativas directas en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados externamente.
- Rendimiento mas bajo en ContractNLI (ROC-AUC 0,668) y Banking77 (0,713), lo que sugiere margen de error relevante en tareas legales complejas y clasificacion de intenciones con clases muy parecidas.
- Las etiquetas de idioma no coinciden entre metadatos de Hub (19) y model card (23); conviene validar los idiomas relevantes en el caso de uso concreto.
- La longitud de contexto no esta especificada; documentos largos requeriran fragmentacion externa y agregacion de puntuaciones, con el consiguiente riesgo de perder dependencias entre fragmentos.
- Como clasificador zero-shot con hipotesis tipo NLI, la sensibilidad al template de hipotesis y a la formulacion de las etiquetas puede cambiar sustancialmente las puntuaciones; conviene calibrar con datos propios.
- Riesgo de falsos positivos y negativos en guardrails: no debe usarse como unico mecanismo de moderacion ni como sustituto de revision humana en decisiones de alto impacto.
- No se reportan sesgos especificos analizados; el modelo hereda los sesgos de los datasets de entrenamiento (Aegis, PolyGuardMix, MultiNLI, WANLI, MASSIVE).
- El uso comercial esta permitido por Apache-2.0, pero cualquier redistribucion debe mantener la atribucion y el aviso de licencia; conviene revisar tambien las licencias de los datasets en caso de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets referenciados en la model card: Tamarillo/multilingual-nli-clause-entailment-2026, Tamarillo/multilingual-zeroshot-policy-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli, alisawuffles/WANLI, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (todos en https://huggingface.co/datasets/).
