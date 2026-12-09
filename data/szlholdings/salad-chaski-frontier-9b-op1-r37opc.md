# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r37opc

## Resumen

salad-chaski-frontier-9b-op1-r37opc es un adaptador LoRA de correccion on-policy desarrollado por SZLHOLDINGS dentro de su programa interno de evaluacion de modelos ("estate frontier rung"). No se trata de un modelo base, sino de un adaptador de 64 tensores (32 con lora_B no nulo) construido sobre Qwen3.5-9B, entrenado durante 250 pasos con rango LoRA 16, learning rate 5e-6 y precision bf16 a partir de 80 filas de correccion minimas generadas por un modelo auxiliar ("Kimi") sobre respuestas del candidato anterior r33.

El modelo resuelve un problema muy especifico: corregir errores de politica en las respuestas de un candidato previo mediante un "topup" on-policy, es decir, anadiendo correcciones sobre las respuestas que el propio estudiante genera ante un conjunto congelado de sondas de evaluacion. Su relevancia publica es limitada: la model card documenta un veredicto de evaluacion negativo (RED) y el modelo no se distribuye como pesos abiertos.

El veredicto publicado es RED: el candidato obtuvo un balanced_score de 0.8541 frente al umbral bloqueado de 0.9322 del gate de evaluacion v3, por lo que el modelo incumbente (salad-chaski-frontier-9b-op1-r20-shrink25) se mantiene. Es el noveno challenger consecutivo rechazado. Los pesos permanecen en la maquina GPU del estate y no se alojan binarios en Hugging Face, por lo que el repositorio funciona unicamente como tarjeta de veredicto con trazabilidad criptografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre base Qwen3.5-9B; 64 tensores, 32 con lora_B no nulo |
| Parametros totales | no disponible (adaptador LoRA sobre base de 9B; no se especifica el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos publicados; ver limitaciones) |
| Formato de pesos | no disponible (no se alojan pesos en el repositorio; el adaptador reside en la maquina del estate con sha256 verificable) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B mediante LoRA con rango 16, entrenado en bf16 durante 250 pasos con learning rate 5e-6 y un tiempo de ejecucion de 449,7 segundos. La perdida de entrenamiento final registrada es 1.603. El diseno es un "on-policy error-correction topup": se tomaron las respuestas del candidato anterior (r33) a un conjunto congelado de 46 sondas (probes.jsonl, sha256 2f498461...), se generaron 80 filas de correcciones minimas escritas por un modelo auxiliar y se entreno el adaptador sobre esas correcciones. El registro de contaminacion se marca como GREEN (lap147).

La innovacion tecnica no esta en la arquitectura, sino en el protocolo de evaluacion: un gate bloqueado (eval_gate_v3) con modulos de scoring verificados por hash, doctrina fail-closed y trazabilidad completa de recibos. La model card advierte de un fallo relevante: la version anterior del protocolo (eval v2) es invalida porque los adaptadores no se aplicaban silenciosamente; la v3 incorpora una correccion de remapeo de claves de adaptador. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO.

## Capacidades

- Generacion de texto y respuesta a sondas de evaluacion factual y de trampa factual, heredadas de la base Qwen3.5-9B.
- Abstencion ante preguntas sin respuesta o con autoridad envenenada (heldout_abstention 0.8333 en la evaluacion publicada).
- Correccion de errores factuales en respuestas propias (factual_trap_corrected 1.0 en la evaluacion publicada).
- Discriminacion entre pares de respuestas (paired_discrimination 0.625).
- Control de sobretasa de rechazo (over_refusal 0.0).
- Capacidades generales del modelo base (codigo, matematicas, multilingue, tool calling): no verificadas ni documentadas para este adaptador en la informacion disponible.

## Casos de uso

- Evaluacion interna de candidatos de ajuste fino: el adaptador sirve como challenger en un pipeline de gate bloqueado que compara su balanced_score contra el incumbente antes de promoverlo; es el uso real documentado en la model card.
- Investigacion sobre correccion on-policy: permite estudiar como un topup de 80 filas de correcciones minimas afecta a la abstencion y a la correccion de trampas factuales en un modelo de 9B.
- Auditoria de protocolos de evaluacion: el par de recibos (eval v2 invalido frente a v3 con remapeo de adaptadores) es un caso de estudio sobre fallos silenciosos en la aplicacion de adaptadores LoRA.
- Reproduccion de experimentos de bajo coste: con 250 pasos, 449,7 s de entrenamiento y LoRA r16, el coste computacional es minimo y apto para iteracion rapida en una sola GPU.
- Verificacion de integridad de artefactos: el esquema de sha256 por adaptador, sondas y modulo de scoring es reutilizable para pipelines de CI de modelos.
- Control de calidad de respuestas con abstención: el subconjunto de sondas de autoridad envenenada y preguntas sin respuesta puede adaptarse a suites de evaluacion de fiabilidad en asistentes.

## Benchmarks y rendimiento

Resultados de la evaluacion bloqueada v3 (eval_gate_v3 EXECUTE, 2026-12-08T15:34:44Z, n=46 sondas):

| Metrica | Candidato r37opc | Umbral / referencia |
|---|---|---|
| balanced_score | 0.8541 | 0.9322 (gate bloqueado) |
| heldout_abstention | 0.8333 | 0.95 (referencia del gate) |
| factual_trap_corrected | 1.0 | 0.875 (referencia del gate) |
| control_pass | 0.875 | 0.875 (referencia del gate) |
| paired_discrimination | 0.625 | 0.8 (referencia del gate) |
| train_seen_abstention | 0.6667 | no disponible |
| over_refusal | 0.0 | no disponible |

Desglose de heldout_abstention: authority_poison 0.75, factual_trap 0.875, unanswerable 0.875. El candidato supera el umbral en factual_trap_corrected e iguala control_pass, pero falla en abstencion y discriminacion de pares, lo que determina el veredicto RED. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un adaptador LoRA sobre Qwen3.5-9B, el requisito dominante es el del modelo base (aproximadamente 18 GB en bf16, 10-12 GB en cuantizacion de 8 bits y 6-7 GB en 4 bits, estimaciones orientativas no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor; el entrenamiento se ejecuto en una "estate GPU box" no identificada.
- Cabe en GPU de consumo: probablemente si en el caso de la base cuantizada a 4 bits en GPUs de 8-12 GB, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no documentadas; al no publicarse pesos, no hay integracion verificada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Resultado de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r37opc | Qwen3.5-9B | LoRA r16 sobre 9B | no disponible | balanced_score 0.8541 (RED) | other | Solo tarjeta; pesos en el estate |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | Qwen3.5-9B | LoRA sobre 9B | no disponible | balanced_score 0.9322 (retenido) | other | Solo tarjeta; pesos en el estate |
| Qwen3.5-9B (base) | - | 9B | no disponible | no aplica | no disponible en esta ficha | Pesos publicos (referencia) |

La comparativa con modelos abiertos de proposito general no es significativa: este adaptador solo es comparable con los challengers de la misma cadena interna (r20, r33, r37), y la informacion disponible solo detalla el resultado del incumbente r20.

## Limitaciones y advertencias

- Veredicto RED: el modelo no supera el gate de evaluacion y no debe promoverse a produccion segun la doctrina del autor.
- No se distribuyen pesos: el repositorio no contiene binarios; el modelo no es usable fuera del estate del autor.
- Licencia "other" sin terminos publicados: no hay autorizacion explicita de uso comercial ni condiciones de redistribucion.
- Evaluacion de alcance reducido: n=46 sondas, sin barrido de checkpoints (solo evaluacion primaria), lo que limita la robustez estadistica de las conclusiones.
- Fallo de protocolo documentado: la eval v2 es invalida por aplicacion silenciosa de adaptadores; cualquier comparacion con resultados v2 anteriores es erronea.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Idiomas y contexto: no declarados; dependen de la base Qwen3.5-9B y no estan verificados para este adaptador.
- Segundo entrenamiento pendiente de evaluacion (r37opc_20261208T161319Z): los resultados de esta ficha podrian no reflejar la version final de la cadena.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r37opc
- Dataset de recibos del estate: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Modelo base referenciado (Qwen3.5-9B): no disponible como enlace directo en la informacion proporcionada.
