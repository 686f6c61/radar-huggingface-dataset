# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2

## Resumen
khipu-abstain-retrain-1.5b-r2 es un adaptador PEFT (QLoRA) desarrollado por SZL Holdings sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se distribuye con la librera `peft` y se orienta a generacion de texto conversacional en ingles, con un enfasis declarado en comportamiento de "abstencion" (el modelo debe rechazar o abstenerse cuando la respuesta no es fiable) dentro de un marco que el autor denomina "governed-agent" y "proposal-only".

El artefacto se clasifica internamente como `ADAPTER` y no como un modelo completo: el repositorio contiene los pesos del adaptador LoRA y, segun la model card, existe un merge en fp16 sobre Qwen2.5-1.5B-Instruct verificado el 2026-09-13. El tamano del repositorio es de 6.3 GB, coherente con pesos en safetensors del adaptador y artefactos asociados.

Su relevancia actual es limitada y de caracter experimental: el propio autor marca `publication_eligible: false` y `autonomy_eligible: false`, y etiqueta el modelo como `research-only`. No obstante, resulta interesante como ejemplo de adaptador de bajo rango para inducir comportamiento de abstención en un modelo pequeno de 1.5B, un patron util para sistemas de agentes que necesitan detectar incertidumbre antes de actuar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador PEFT/LoRA (QLoRA) |
| Parametros totales | 1.5B en el modelo base (el adaptador anade parametros LoRA; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct; no confirmada en la card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); merge fp16 sobre el base segun receipts |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA/QLoRA montado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros de la familia Qwen2.5. La card indica `library_name: peft`, `base_model_relation: adapter` y tecnicas de cuantizacion QLoRA durante el ajuste. El adaptador se ha fusionado en un checkpoint fp16 sobre el base ("fp16 merge of this adapter onto Qwen/Qwen2.5-1.5B-Instruct", reconstruido el 2026-09-13), lo que sugiere un flujo de entrenamiento y validacion reproducible con receipts (`training_receipt.json`, `merge_receipt.json`, `eval_verified_2026-09-13.json`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El objetivo declarado del ajuste ("abstain-retrain") es inducir comportamiento de abstención, es decir, que el modelo decline responder cuando no dispone de base suficiente, en lugar de alucinar. La card menciona un marco "governed-agent", "proposal-only" y "research-only", con doctrina interna (`v11-LOCKED`) y una condicion de "restricted abstention" aun no resuelta que mantiene el modelo "gated and unpromoted" dentro del registro de nombres del autor.

## Capacidades
- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención: el ajuste busca que el modelo rechace o decline responder en casos de incertidumbre o falta de base.
- Razonamiento y respuesta a instrucciones basicas (propias del modelo base).
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado; la card lo enmarca en "governed-agent" pero no detalla capacidades de agente.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: etiquetas de comportamiento "proposal-only" y "abstain-retrain"; no se menciona vision, audio ni modo "thinking".

## Casos de uso
- Filtrado de respuestas de baja confianza en pipelines de generacion: el modelo puede actuar como capa previa que abstiene cuando la consulta queda fuera de su dominio, reduciendo alucinaciones antes de escalar a un modelo mayor.
- Prototipado de agentes con salvaguardas: en un sistema de agentes, el adaptador puede usarse para que el modelo emita una abstención controlada en lugar de una accion cuando no tiene evidencia suficiente, alineado con el enfoque "proposal-only" declarado por el autor.
- Evaluacion de tecnicas de abstencion: como artefacto de investigacion, sirve para comparar estrategias de LoRA/QLoRA orientadas a calibrar rechazo frente a modelos base sin ajustar.
- Clasificacion de consultas no respondibles: en un sistema de atencion al cliente, el modelo puede marcar como no contestables preguntas sensibles antes de derivarlas a un humano.
- Investigacion academica sobre calibracion de modelos pequenos: util para estudiar el comportamiento de rechazo en modelos de 1.5B en ingles sin requerir GPU de gran capacidad.
- Despliegue experimental en entornos de desarrollo: su tamano (1.5B) permite ejecutarlo en GPU consumer para validar flujos de abstencion antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La card referencia ficheros de receipts (`eval_measured.json`, `eval_verified_2026-09-13.json`) pero no incluye puntuaciones numericas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: orientativa para un base de 1.5B; en fp16 ~3-4 GB de pesos mas overhead, en cuantizacion 4-bit ~1.5-2 GB. El adaptador anade un overhead reducido. Cifras no confirmadas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16, o 2-3 GB en cuantizacion 4-bit; GPU consumer como RTX 3060/4060 o superiores son suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPU recientes de consumo (estimacion basada en el tamano del base, no en un dato explicito de la card).
- Opciones de despliegue: PEFT con el modelo base Qwen2.5-1.5B-Instruct cargando el adaptador LoRA; el merge fp16 podria servirse con vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2 (este) | 1.5B base + adaptador LoRA | no disponible | no disponible (receipts sin cifras) | apache-2.0 | Hugging Face (201 descargas, 1 like) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (variante sin instruct) | 1.5B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |

La comparacion con otros adaptadores de abstencion de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Uso declarado como `research-only`: el autor marca `publication_eligible: false` y `autonomy_eligible: false`, por lo que no debe usarse en produccion sin validacion propia.
- Estado del modelo en su registro interno: "stays gated and unpromoted while its restricted abstention condition is unresolved".
- Idioma: solo ingles; no se garantiza rendimiento en castellano ni otros idiomas.
- Riesgo de alucinacion: aunque el ajuste busca fomentar la abstención, no hay evidencia publicada de una mejora medible; el modelo base de 1.5B sigue siendo pequeno y propenso a errores.
- Sesgos: heredados del modelo base Qwen2.5-1.5B-Instruct; no se documentan analisis de sesgo en la informacion proporcionada.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva del adaptador.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la etiqueta `research-only` del autor sugiere precaucion y revision de la documentacion adicional.
- Artefacto tipo adaptador: requiere cargar el base Qwen2.5-1.5B-Instruct o el merge fp16; no es un checkpoint autonomo.
- Los campos de la card incluyen afirmaciones internas no verificables externamente (doctrina, recibos, auditorias) que no deben interpretarse como garantias tecnicas.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Org SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub szl-holdings: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_measured.json
- Evaluacion verificada: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_verified_2026-09-13.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/training_receipt.json
- Receipt de merge: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/merge_receipt.json
