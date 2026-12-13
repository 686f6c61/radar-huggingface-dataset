# Tamarillo/factcheck-gate-guard-base

## Resumen

Tamarillo/factcheck-gate-guard-base es un clasificador binario de texto disenado como puerta de enrutamiento (gate) para decidir si una consulta enviada a un LLM requiere verificacion factual o puede saltarse la recuperacion y verificacion. Lo desarrolla el autor independiente Tamarillo y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto de coste en pipelines RAG y de agentes: ejecutar retrieval y comprobacion factual en prompts de matematicas, codigo o creacion literaria es caro e innecesario, mientras que omitirlo en consultas factuales degrada la fiabilidad.

Tecnicamente es un encoder ModernBERT (familia mmBERT) afinado para clasificacion de secuencias, con 307,5 millones de parametros y una ventana de contexto de 2.048 tokens. Su salida es binaria: `NO_FACT_CHECK_NEEDED` o `FACT_CHECK_NEEDED`. Se presenta como sustituto directo de una linea de `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel`, sin necesidad de `trust_remote_code`.

Es relevante ahora porque los agentes con multiples pasos acumulan llamadas de verificacion costosas; un gate barato en CPU (53,6 ms en FP32 a 64 tokens) que filtre consultas antes de la verificacion permite reducir latencia y coste sin sacrificar recall en consultas factuales (99,42% en la particion dura reportada). El modelo forma parte de una familia de tres tamanos (tiny-en, small y base) y se acompana de un corpus de entrenamiento abierto y demos interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) para clasificacion de secuencias |
| Parametros totales | 307.531.778 (307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; INT8 no incluido (descartado por deriva de paridad a 2.048 tokens) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, y se afina como clasificador binario con la cabeza estandar `ModernBertForSequenceClassification` (dos etiquetas). No emplea atencion lineal ni decodificacion especulativa; es un encoder puro de clasificacion, lo que explica su bajo coste de inferencia en CPU. El contexto maximo es de 2.048 tokens, inferior al de otras variantes de la familia que trabajan a 32K.

El entrenamiento combina varios conjuntos: el corpus propio Tamarillo/factcheck-gate-boundary-2026 (30.006 ejemplos de entrenamiento y 4.868 de validacion, prompts de enrutamiento con permisos comerciales), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La mezcla busca separar consultas factuales de prompts de matematicas, codigo y creacion. Se reporta calibracion de temperatura con factor 1,0206 (ECE de validacion 0,0122). No se detalla en la informacion disponible si hubo RLHF o DPO; al ser un clasificador, el ajuste es supervisado. Se publican dos exportaciones ONNX verificadas en paridad: FP32 (1.173,7 MB) y FP16 (587,1 MB, con diferencia maxima de probabilidad de 0,00002 en secuencias cortas y 0,00006 a 2.048 tokens).

## Capacidades

- Clasificacion binaria de intencion: distingue entre consultas que requieren verificacion factual y las que no.
- Deteccion de consultas factuales con alto recall (99,42% en la particion dura reportada).
- Supresion de falsos positivos en prompts de matematicas y codigo (tasa de falsos positivos del 0,83%).
- Enrutamiento multilingue en 14 idiomas, con Macro-F1 de 0,9572 en la particion multilingue reportada.
- Integracion como guardrail de agentes: filtro previo a retrieval o verificacion.
- Ejecucion en CPU y edge mediante ONNX Runtime, sin GPU.
- Compatibilidad con `transformers>=4.48.0` y con Text Embeddings Inference (segun tags del repositorio).
- No genera texto, no razona de forma generativa, no soporta tool calling ni vision; su funcion es unicamente de clasificacion.

## Casos de uso

- Enrutamiento previo a RAG: colocar el gate antes del recuperador para que solo las consultas factuales activen busqueda y verificacion, reduciendo coste y latencia en el resto.
- Guardrail de agentes multi-paso: en cada turno del agente, decidir si la subconsulta necesita comprobacion antes de invocar herramientas de busqueda o bases de datos.
- Atencion al cliente automatizada: filtrar mensajes conversacionales y de creacion para no disparar verificacion innecesaria, manteniendo la comprobacion en preguntas sobre datos, fechas o cifras.
- Pipelines de generacion de codigo: evitar que el sistema de verificacion se active en prompts de programacion (por ejemplo, peticiones de funciones o refactorizaciones), donde el gate reporta una tasa de falsos positivos del 0,83%.
- Moderacion de contenido factual en foros o wikis: clasificar aportaciones para priorizar las que requieren revision de hechos frente a las puramente creativas o tecnicas.
- Despliegue en edge o entornos sin GPU: usar la exportacion ONNX FP16 (587,1 MB) en CPU para clasificar en milisegundos sin infraestructura acelerada.
- Enrutamiento multilingue en productos globales: aplicar el mismo gate a consultas en espanol, frances, aleman, portugues, japones, chino, etc., sin modelos por idioma.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan la familia v2 sobre particiones fuera de distribucion (OOD).

| Metrica | factcheck-gate-guard-base | v1 base | vllm-sr/mmbert32k |
|---|---|---|---|
| OOD-2 Mean Macro-F1 | 0,9739 | 0,9429 | 0,8884 |
| OOD-2 Mean AUC | 0,9972 | no disponible | no disponible |
| ood_real_mixed Macro-F1 | 0,9906 | 0,9157 | no disponible |
| ood_real_mixed AUC | 0,9990 | no disponible | no disponible |
| Multilingual routing Macro-F1 | 0,9572 | 0,9701 (a tau=0,50) | +13,2 pp por debajo |
| Multilingual routing AUC | 0,9955 | no disponible | no disponible |
| Hard Factual Recall | 99,42% | no disponible | 93,17% |
| Math/Code FPR | 0,83% | 10,83% | no disponible |
| Hybrid Boundary Macro-F1 (n=60) | 1,0000 | no disponible | no disponible |
| Synthetic 2K Multi-Turn Macro-F1 (n=300) | 1,0000 | no disponible | no disponible |
| ECE de validacion | 0,0122 | no disponible | no disponible |
| Latencia CPU @ 64 tokens | 53,58 ms (FP32) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: en FP32, aproximadamente 1,2 GB de pesos; en FP16, unos 0,6 GB. La inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sobra para lotes grandes.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos edge.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime (FP32 o FP16), Text Embeddings Inference y el SDK Python `tamarillo-guardrails` con integraciones NeMo/MCP.
- Latencia y throughput: 53,58 ms en CPU a 64 tokens con ONNX FP32; la variante small reporta 21,0 ms en INT8 y la tiny-en 7,6 ms en INT8, como referencia de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | OOD-2 Mean F1 | FPR math/code | Licencia | ONNX |
|---|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-base | 307,5 M | 2.048 | 14 | 0,9739 | 0,83% | Apache-2.0 | FP32 + FP16 |
| Tamarillo/factcheck-gate-guard-small | 140,6 M | no disponible | 14+ | 0,9668 | 0,83% | Apache-2.0 | FP32 + FP16 + INT8 |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0 M | no disponible | ingles | 0,9246 | 0,42% | Apache-2.0 | FP32 + FP16 + INT8 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5 M | 32K (segun nombre) | no disponible | 0,8884 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador binario: no genera respuestas ni verifica hechos por si mismo; solo decide si conviene activar la verificacion.
- La ventana de contexto es de 2.048 tokens, inferior a la de variantes de 32K; prompts mas largos se truncan y pueden perder senal.
- La cuantizacion INT8 se descarto por deriva de paridad a 2.048 tokens (0,093); solo se garantiza FP32 y FP16.
- El rendimiento multilingue es algo inferior al de la version v1 en Macro-F1 (0,9572 frente a 0,9701 a tau=0,50), aunque mejora en AUC.
- Los resultados de benchmarks provienen del propio autor y de particiones construidas por el; no hay evaluacion independiente publicada.
- Riesgo de sesgo y alucinacion del gate: puede clasificar erroneamente consultas ambiguas o de dominio muy especifico; conviene calibrar el umbral (tau) segun el caso.
- El repositorio tiene muy pocas descargas y ningun like en el momento de la consulta; la madurez de produccion no esta contrastada por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse la procedencia de los datasets de entrenamiento para usos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Corpus de entrenamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante pequena: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante tiny en ingles: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
