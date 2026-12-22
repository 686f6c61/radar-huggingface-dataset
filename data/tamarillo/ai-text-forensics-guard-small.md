# Tamarillo/ai-text-forensics-guard-small

## Resumen

Tamarillo/ai-text-forensics-guard-small es un clasificador binario de texto disenado para detectar contenido generado por IA, incluido texto que ha pasado por un segundo proceso de "humanizacion" o parafraseo adversarial. Lo desarrolla el proyecto Tamarillo y se construye sobre el encoder multilingue jhu-clsp/mmBERT-small, con 140,6 millones de parametros y soporte para 10 idiomas (ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino).

Su relevancia actual radica en que aborda dos problemas recurrentes de los detectores de texto IA: la generalizacion fuera de distribucion (modelos generadores no vistos durante el entrenamiento) y la tasa de falsos positivos sobre escritura humana no nativa (ESL). Frente a lineas base XLM-RoBERTa de 512 tokens, el modelo entrena con 2.048 tokens de contexto (RoPE nativo hasta 8K) y reporta un ROC-AUC medio de 0,918 en un conjunto OOD multilingue externo y de 0,975 en un conjunto OOD ingles de seis suites.

Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y exportaciones ONNX verificadas por paridad (FP32, FP16 e INT8), lo que permite despliegue en CPU y en navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer), atencion eager, sin trust_remote_code |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo hasta 8K |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX con paridad verificada 3/3) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 537,0 MB; FP16 268,7 MB; INT8 255,9 MB); transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT en su variante multilingue mmBERT-small, con 140,6 millones de parametros y una cabeza de clasificacion binaria (`id2label = {0: "human", 1: "ai_generated"}`). Se entrena con 2.048 tokens de contexto frente a los 512 habituales en lineas base XLM-RoBERTa, y la implementacion usa atencion eager sin codigo remoto, lo que simplifica la auditoria y el despliegue.

Los datos de entrenamiento provienen de los conjuntos Tamarillo/multilingual-ai-text-forensics-2026 (CC-BY-SA-4.0, 10 idiomas) y Tamarillo/ai-text-forensics-2026 (Apache-2.0), complementados con yaful/MAGE y liamdugan/raid. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador encoder no seria el procedimiento habitual). El objetivo declarado incluye defensa frente a "humanizers", es decir, texto IA reescrito en una segunda pasada por un LLM para evadir deteccion.

## Capacidades

- Clasificacion binaria de texto: humano frente a generado por IA, con salida de probabilidad.
- Deteccion de texto IA sometido a humanizacion o parafraseo adversarial de segunda pasada.
- Cobertura multilingue en 10 idiomas, con evaluacion especifica de generalizacion zero-shot a idiomas no incluidos en el entrenamiento (se reporta 0,994 de AUC en italiano zero-shot).
- Contexto largo de hasta 2.048 tokens para documentos completos, articulos o parrafos extensos.
- Robustez fuera de distribucion frente a modelos generadores, dominios y ataques no vistos (evaluacion RAID Unseen Models/Domains/Attacks/Long).
- Baja tasa de falsos positivos sobre escritura humana no nativa (ESL), medida sobre IELTS.
- Exportaciones ONNX con paridad verificada para inferencia en CPU sin PyTorch y ejecucion en navegador con transformers.js.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar envios sospechosos de ser generados por IA en foros, comentarios o formularios, usando la probabilidad de salida como senal de revision humana y aprovechando el contexto de 2.048 tokens para evaluar publicaciones largas.
- Forense academica y editorial: detectar articulos o manuscritos generados por LLM antes de revision, con la ventaja de una tasa de falsos positivos del 10,0% sobre escritura ESL, relevante para autores no nativos.
- Telemetria de agentes IA: etiquetar trazas y salidas de pipelines de agentes para auditar que porcentaje del contenido emitido es generado por modelo, integrantolo como paso de clasificacion en el pipeline.
- Defensa frente a humanizadores: identificar texto que ha pasado por un LLM "humanizador" de segunda pasada, escenario en el que los detectores clasicos suelen degradarse.
- Despliegue en navegador o en el borde: mediante la exportacion INT8 (255,9 MB, 25,2 ms a 64 tokens en CPU de 4 hilos) se puede ejecutar la comprobacion en el cliente con transformers.js sin enviar el texto a un servidor.
- Filtrado de datasets de entrenamiento: depurar corpus multilingues eliminando contenido sintetico antes de usarlos para entrenar otros modelos, con soporte para los 10 idiomas declarados.
- Monitorizacion de contenido en soporte al cliente: clasificar respuestas y transcripciones multilingues para verificar que no se ha filtrado texto generado automaticamente en comunicaciones con clientes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| OOD multilingue externo (SemEval-2024 Task 8 ML Test + Human_vs_AI_Portuguese, n=3.400) | ROC-AUC medio | 0,9178 |
| OOD multilingue externo (mismo conjunto) | F1@0,50 medio | 0,7885 |
| OOD ingles 6 suites (RAID Unseen + dmitva + Phi-4 EN Humanizer) | ROC-AUC medio | 0,9752 |
| IELTS ESL humano no nativo | FPR@0,50 | 0,1000 (menor es mejor) |

Datos adicionales citados en la model card (no incluidos en el model-index):

| Evaluacion | Metrica | Valor |
|---|---|---|
| SemEval-2024 ML | ROC-AUC / F1 / FPR | 0,980 / 0,938 / 3,9% |
| Italiano zero-shot | ROC-AUC / F1 | 0,994 / 0,953 |
| Chequeo cross-generator propio con Phi-4-mini-instruct (n=1.487) | ROC-AUC / F1@0,50 / FPR humano | 1,000 / 0,993 / 1,5% |
| Comparativa FPR ESL frente a lineas base | desklib-v1.01 / yaya36095-xlmr / bibbbu-xlmr | 49,6% / 90,7% / 95,3% |

El autor advierte que el chequeo con Phi-4-mini-instruct comparte fuentes humanas y taxonomia de prompts con el entrenamiento, por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 0,54 GB de pesos mas activaciones; en FP16 unos 0,27 GB; en INT8 unos 0,26 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) y en CPU; es un modelo de 140,6 millones de parametros.
- Rendimiento medido en CPU de 4 hilos con la exportacion INT8: 25,2 ms a 64 tokens, 199,6 ms a 512 tokens y 1.772 ms a 2.048 tokens.
- El modelo tiny-en de la misma familia reporta 8,65 ms en CPU, como referencia de latencia del ecosistema.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime en CPU, transformers.js en navegador, text-embeddings-inference y endpoints de Hugging Face; el SDK Python tamarillo-guardrails[onnx] facilita el uso con ONNX.
- No se han publicado datos de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC OOD multilingue | FPR ESL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small | 140,6M | 2.048 (RoPE 8K) | 0,918 (2 suites) | 10,0% | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/ai-text-forensics-guard-tiny-en | 32,0M | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tamarillo/ai-text-forensics-guard-small-en | 149,6M | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tamarillo/ai-text-forensics-guard-base-en | 395,8M | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Lineas base XLM-RoBERTa de 512 tokens (desklib-v1.01, yaya36095-xlmr, bibbbu-xlmr) | no disponible | 512 | no disponible (0,980 AUC / 0,938 F1 en SemEval-2024 ML citado para la comparativa) | 49,6% / 90,7% / 95,3% | no disponible | Hugging Face |

La comparativa se apoya en los datos que el propio autor cita en la model card; no se han encontrado evaluaciones independientes en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluacion independiente publicada.
- El chequeo cross-generator con Phi-4-mini-instruct comparte fuentes humanas y taxonomia de prompts con el entrenamiento, lo que infla artificialmente las metricas (1,000 AUC) y no debe tomarse como rendimiento real en produccion.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de clasificacion erronea: un 10,0% de falsos positivos sobre escritura ESL implica que textos humanos legitimos de autores no nativos pueden marcarse como IA.
- La ventana de entrenamiento es de 2.048 tokens; aunque RoPE soporta hasta 8K, el comportamiento mas alla de 2.048 tokens no esta validado en la informacion disponible.
- La cobertura se limita a 10 idiomas; el soporte zero-shot a otros idiomas (como el italiano reportado) no garantiza el mismo rendimiento en todos los casos.
- El modelo detecta texto IA y humanizado, pero no identifica que modelo generador concreto lo produjo ni aporta explicabilidad sobre la decision.
- La licencia Apache-2.0 permite uso comercial, pero los conjuntos de datos complementarios tienen licencias distintas (CC-BY-SA-4.0 para el multilingue), lo que debe revisarse si se reentrena.
- No se han publicado datos sobre sesgos por dominio, genero o registro linguistico; conviene validar con datos propios antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aun validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Modelo tiny-en de la familia: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo small-en de la familia: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Modelo base-en de la familia: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Dataset multilingue: https://huggingface.co/datasets/Tamarillo/multilingual-ai-text-forensics-2026
- Dataset ingles: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- SDK Python en PyPI: https://pypi.org/project/tamarillo-guardrails/
- SDK Python en GitHub: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset yaful/MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset liamdugan/raid: https://huggingface.co/datasets/liamdugan/raid
- Nota: las busquedas web realizadas devolvieron unicamente resultados sobre la planta tamarillo (Solanum betaceum), sin relacion con el modelo; no se han encontrado papers, blogs ni repositorios adicionales relevantes.
