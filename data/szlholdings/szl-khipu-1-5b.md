# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por SZLHOLDINGS, orientado a la generacion de planes de recuperacion (retrieval plans) en modo "proposal-only" sobre identificadores (handles) suministrados externamente. El modelo se presenta como parte de un "estate artifact" con un sistema de trazabilidad documental basado en recibos firmados (training receipt, eval receipt, publication.json), y su model card lo etiqueta explicitamente como etapa de investigacion con la publicacion bloqueada (`publication_eligible: false`).

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales segun los pesos en safetensors. El entrenamiento se realizo mediante QLoRA sobre el modelo base, segun los tags del repositorio, y el autor declara un unico idioma soportado: ingles.

Su relevancia es limitada y fundamentalmente experimental: el propio autor documenta un resultado negativo de abstencion (2/6) que actua como bloqueante de release, advierte que los planes generados requieren validacion y autorizacion externas, y senala que no existe un endpoint desplegado ni ejecucion autonoma establecida por la model card. Es, por tanto, un artefacto de investigacion con trazabilidad documental, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA; no se detallan cuantizaciones de inferencia publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros aproximadamente, y se ajusta mediante QLoRA segun los tags del repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales sobre el ajuste. El autor describe el ajuste como orientado a "proposal-only retrieval plans over supplied handles", es decir, la generacion de planes de recuperacion que el sistema externo debe validar y autorizar antes de cualquier ejecucion.

La innovacion declarada no es arquitectonica sino de gobernanza y trazabilidad: el repositorio incluye recibos firmados (`training_receipt.signed.json`, `eval_receipt.signed.json`), un `publication.json`, un manifiesto de reproduccion (`repro/MANIFEST.json`) y un "evidence passport" con hashes SHA-256 de los bytes recuperados. La model card aclara explicitamente que esta documentacion acredita integridad documental, no verificacion de pesos, evaluacion independiente del modelo ni cualificacion en runtime. El autor tambien menciona un resultado de abstencion de 2/6 que permanece como bloqueante de release.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de planes de recuperacion (retrieval plans) en modo proposal-only sobre handles suministrados por el sistema anfitrion.
- Comportamiento orientado a "grounded-only": el modelo esta disenado para operar sobre informacion proporcionada, no para generar conocimiento abierto.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes multi-paso: el tag `governed-agent` sugiere un uso dentro de pipelines de agente gobernados, pero no se detallan capacidades autonomas; la model card niega ejecucion autonoma.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad especial: modo de abstencion declarado, con un resultado documentado de 2/6 que el autor califica como insuficiente y bloqueante.

## Casos de uso

- Generacion de planes de recuperacion en sistemas RAG gobernados: el modelo propone que handles consultar y en que orden, y un componente externo valida y autoriza el plan antes de ejecutar la recuperacion. Es adecuado porque su ajuste esta especificamente orientado a este formato proposal-only.
- Prototipado de agentes con validacion humana en el bucle: util en entornos de investigacion donde cada plan generado se revisa antes de ejecutarse, dado que la model card exige validacion y autorizacion externas.
- Investigacion sobre abstenccion y calibracion: el resultado documentado de 2/6 abstenciones lo convierte en un caso de estudio util para analizar cuando un modelo pequeno decide no responder.
- Auditoria de trazabilidad de artefactos ML: el repositorio incluye recibos firmados, hashes y manifiestos de reproduccion, lo que permite estudiar practicas de documentacion verificable en el ciclo de vida de un modelo.
- Evaluacion comparativa de fine-tunes QLoRA sobre Qwen2.5-1.5B: sirve como punto de referencia para medir el efecto de un ajuste de bajo rango en tareas de planificacion estructurada.
- Experimentacion docente o de laboratorio: su tamano (1.5B) permite ejecutarlo en hardware modesto para estudiar pipelines de agente gobernado sin coste elevado.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni despliegues autonomos, dado el bloqueo de release declarado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta un resultado de abstencion de 2/6 que el propio autor califica como bloqueante de release; no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en FP16 (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 3,3 GB.
- En cuantizacion de 8 bits, la VRAM de pesos se reduce a unos 1,5 GB; en 4 bits, a unos 0,8 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar el modelo en FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o contexto largo, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face, release bloqueado por el autor | Fine-tune QLoRA orientado a retrieval plans proposal-only |
| Qwen2.5-1.5B-Instruct | ~1.500 millones | 32.768 tokens (segun documentacion publica de Qwen) | apache-2.0 | Hugging Face, ampliamente adoptado | Modelo base; capacidades generales de instruccion, codigo y matematicas |
| Qwen2.5-0.5B-Instruct | ~500 millones | 32.768 tokens (segun documentacion publica de Qwen) | apache-2.0 | Hugging Face | Alternativa mas ligera de la misma familia para tareas simples |

La comparativa se limita a la familia Qwen2.5 porque la informacion proporcionada no incluye datos de rendimiento del modelo ajustado que permitan comparaciones cuantitativas con otras alternativas. No se dispone de cifras de benchmarks para SZL-Khipu-1.5B.

## Limitaciones y advertencias

- Release bloqueado: el autor declara `publication_eligible: false` y un resultado de abstencion de 2/6 como bloqueante; el modelo es un artefacto de investigacion, no un producto listo para produccion.
- Sin garantia de refusal: la model card advierte que los recuentos sinteticos de contratos, generados por el propio autor, no establecen capacidad amplia ni una garantia de rechazo.
- Planes requieren validacion externa: cualquier plan de recuperacion generado debe ser validado y autorizado por un sistema externo antes de su ejecucion; no se establece ejecucion autonoma.
- Riesgo de alucinacion: al ser un modelo de 1.5B ajustado con QLoRA sobre datos sinteticos limitados, la probabilidad de generar handles o pasos inexistentes no puede descartarse y no se documenta ninguna evaluacion al respecto.
- Limitacion idiomatica: solo se declara soporte de ingles.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia: apache-2.0 permite uso comercial, pero el estado de release bloqueado y las advertencias del autor desaconsejan su despliegue en produccion.
- Trazabilidad parcial: los recibos y hashes acreditan integridad documental, no verificacion de pesos ni evaluacion independiente; la model card lo indica explicitamente.
- Sin endpoint desplegado: el autor senala que no existe un endpoint en produccion ni cualificacion en runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Codigo fuente canonico (szl-forge, khipu): https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado del autor: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Manifiesto de reproduccion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
- Publication.json: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
- Solicitud de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Sitio del proyecto: https://a-11-oy.com/
- Dataset szl-lake: https://huggingface.co/datasets/SZLHOLDINGS/szl-lake
- Space holographic: https://huggingface.co/spaces/SZLHOLDINGS/holographic
