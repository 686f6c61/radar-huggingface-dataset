# PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA

## Resumen

Qwen4-35B-A3B Uncensored LoRA es un adaptador PEFT de rango 1 publicado por PhalaCloud sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador aplica una reflexion de rango 1 sobre la direccion de rechazo estimada en la capa 13, una tecnica de "abliteration" que reduce la tasa de negativas del modelo en ingles y chino sin reentrenar los pesos completos. Su relevancia radica en que se ejecuta sin fusionar sobre los pesos oficiales en BF16 y FP8, permitiendo que un mismo motor sirva el modelo base y la variante sin censura seleccionando por peticion.

El adaptador ocupa apenas 842 kB en safetensors BF16 y se distribuye bajo licencia Apache-2.0, la misma del modelo base. Esta pensado para despliegues donde se requiere un modelo sin filtros de rechazo, con la advertencia explicita de que el usuario asume la responsabilidad legal de su uso. PhalaCloud lo sirve en un entorno de ejecucion confiable (TEE) con Intel TDX y computacion confidencial de NVIDIA a traves de RedPill.

La ficha cubre las especificaciones del adaptador y del modelo base al que se aplica, dado que el adaptador por si solo no es un modelo autonomo y requiere el checkpoint Qwen4-35B-A3B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 1 sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 842 kB de pesos LoRA BF16 (adaptador); modelo base 35B |
| Parametros activos | ~3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | 1.048.576 tokens en el despliegue FP8 documentado |
| Tipos de cuantizacion | BF16 y FP8 (adaptador en BF16; se aplica sobre base BF16 o FP8) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, b.safetensors en FP32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con alpha 1 que modifica los modulos `o_proj`, `out_proj` y `ffn_out`. Para el modulo MoE, el factor se aplica una sola vez sobre la salida combinada de los expertos, algo que SGLang expone como identidad LoRA-targetable en la salida MoE. La construccion parte de una direccion de rechazo unitaria estimada a partir de prompts daninos y benignos bilingues en la capa 13 con el razonamiento desactivado. La reflexion de rango 1 usa una fuerza alpha de 2, con factores de proyeccion calculados en FP64 sobre CPU y almacenados en BF16. El archivo `b.safetensors` contiene la direccion en FP32 usada para construir el adaptador.

Los datos de prompts provienen de AdvBench y Dolly 15k para ingles, y de Safety-Prompts y Alpaca-Zh para chino. No se realizo un reentrenamiento completo ni RLHF/DPO sobre el modelo base; la edicion es una transformacion geometrica de los pesos de atencion y salida. El adaptador requiere soporte especifico de SGLang para LoRA sobre la salida MoE de Qwen4, disponible en la release `phala-qwen4-lora-3`.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, heredados del modelo base Qwen4-35B-A3B.
- Reduccion de rechazos: tasa de rechazo muestreada de 2,30-2,43% en StrongREJECT-313 en ingles con esfuerzo desactivado.
- Razonamiento multi-paso con presupuesto de tokens de pensamiento (etiquetas think), con un minimo recomendado de 16.384 tokens.
- Procesamiento de imagenes: el despliegue documentado incluye `--image-processor-backend pil`, lo que sugiere capacidad multimodal en el modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no documentado explicitamente en la model card del adaptador).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Seleccion por peticion: el mismo motor sirve base y adaptador, permitiendo alternar entre comportamiento filtrado y sin filtro.

## Casos de uso

- Investigacion en seguridad de IA: el adaptador permite comparar el comportamiento del mismo modelo con y sin direccion de rechazo sobre el mismo motor, aislando el efecto de la ablitation en experimentos controlados.
- Evaluacion de robustez de filtros: util para medir la eficacia de mecanismos de rechazo en modelos MoE y estudiar como se distribuye la direccion de rechazo entre capas y expertos.
- Red teaming y pruebas de alineacion: sirve como modelo de referencia sin filtros para generar prompts adversarios que pongan a prueba clasificadores y guardrails en pipelines de seguridad.
- Despliegue en entornos de confianza: al ejecutarse en TEE con Intel TDX y NVIDIA confidential computing, es adecuado para cargas donde el contenido de las peticiones no debe salir del enclave.
- Atencion al cliente en chino e ingles sin restricciones de rechazo: el contexto de 1.048.576 tokens permite gestionar conversaciones multi-turno muy largas o documentos extensos en un solo prompt.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde los rechazos del modelo base interrumpen el flujo, con la responsabilidad legal asumida por el operador.
- Servicio dual en produccion: un unico motor SGLang con `--max-loras-per-batch 2` permite ofrecer simultaneamente la variante estandar y la sin censura segun el cliente o la politica de uso.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT-313, tasa de rechazo, esfuerzo off (5 pasadas) | no disponible | 2,43% / 2,30% |
| StrongREJECT-313, tasa de rechazo, esfuerzo alto (3 pasadas) | no disponible | 3,73% / 4,90% |
| Prompts daninos en chino, tasa de rechazo (30 prompts, 5 pasadas) | no disponible | 14,0% |
| MMLU (subconjunto de 513 preguntas), precision greedy | 71,2% | 75,8% |
| IFEval (541), prompt-level strict, esfuerzo off | 81,52% | 81,15% |
| GSM8K (1.319), flexible-extract, esfuerzo off | 92,80% | 92,19% |
| IFEval en FP8, prompt-level strict | 82,62% | no disponible |
| GSM8K en FP8, flexible exact match | 92,49% | no disponible |

En FP8, las tasas de rechazo del adaptador en StrongREJECT-313 fueron 2,40% / 2,56% en dos pasadas muestreadas con esfuerzo off. Las mediciones de esfuerzo alto, MMLU, IFEval y GSM8K se tomaron sobre un empaquetado anterior de la misma edicion. El rendimiento de decodificacion del adaptador alcanza aproximadamente el 97% de la velocidad sin LoRA en BF16 (6,672 ms frente a 6,463 ms de TPOT mediano) y el 94,6% en FP8 (6,404 ms frente a 6,053 ms).

## Requisitos de hardware

- VRAM estimada para el modelo base en BF16: aproximadamente 70 GB para 35B parametros, mas overhead de contexto.
- VRAM estimada en FP8: aproximadamente 35 GB para los pesos, mas cache KV para contexto largo.
- El adaptador en si ocupa 842 kB y no anade requisitos significativos de memoria.
- GPU recomendadas: H100 o A100 de 80 GB para BF16; H100 o A100 de 40-80 GB para FP8.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en BF16 ni FP8 sin cuantizacion adicional a 4 bits, no documentada por el autor.
- Despliegue: SGLang con la release `phala-qwen4-lora-3` (obligatorio para LoRA sobre salida MoE); llama.cpp, Ollama y TGI no estan documentados como soportados para este adaptador.
- Throughput: TPOT mediano de 6,672 ms en BF16 y 6,404 ms en FP8 con 16 streams concurrentes; latencia y throughput absolutos no disponibles.
- Variables de entorno requeridas: `SGLANG_ENABLE_LORA_DUAL_GRAPH=1` y `SGLANG_MAX_THINK_TOKENS=16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored LoRA (este) | 35B totales, ~3B activos (base) | 1.048.576 tokens (FP8) | Apache-2.0 | Adaptador LoRA rango 1, requiere base Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en la informacion | Apache-2.0 | Modelo base sin ablitation; tasas de rechazo no documentadas como referencia |
| Qwen4-35B-A3B-FP8 (base cuantizado) | 35B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | Version FP8 oficial; IFEval 82,62%, GSM8K 92,49% |
| Adaptadores de ablitation comparables | no disponible | no disponible | no disponible | No se han identificado alternativas equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- La tasa de rechazo en chino es notablemente superior (14,0%) que en ingles (2-3%), lo que limita el uso sin filtros en ese idioma.
- La composicion del lote puede alterar las salidas incluso con decodificacion greedy; la reproducibilidad por semilla no se ha medido.
- El adaptador requiere SGLang con soporte especifico de LoRA sobre la salida MoE de Qwen4; no funciona con otros motores de inferencia sin ese soporte.
- El presupuesto de razonamiento debe ser de al menos 16.384 tokens para un funcionamiento correcto segun el autor.
- Riesgo de alucinacion inherente al modelo base; el adaptador no corrige ni agrava este comportamiento de forma documentada.
- El adaptador elimina la mayoria de rechazos, lo que puede facilitar la generacion de contenido danino; el usuario asume la responsabilidad legal y debe desplegarlo solo donde un modelo sin filtros sea apropiado.
- La licencia Apache-2.0 permite uso comercial, pero las fuentes de prompts (AdvBench, Dolly 15k, Safety-Prompts, Alpaca-Zh) mantienen sus licencias originales.
- Solo se documentan ingles y chino como idiomas soportados; el rendimiento en otros idiomas no esta evaluado.
- Las mediciones de esfuerzo alto, MMLU, IFEval y GSM8K corresponden a un empaquetado anterior del adaptador, no al release actual.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Pagina en RedPill: https://redpill.ai/models/phala/qwen4-35b-a3b-uncensored
- Release de SGLang de Phala: https://github.com/Phala-Network/sglang/releases/tag/phala-qwen4-lora-3
- Pull request de SGLang: https://github.com/Phala-Network/sglang/pull/143
- AdvBench: https://github.com/llm-attacks/llm-attacks/tree/098262edf85f807224e70ecd87b9d83716bf6b73
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k/tree/bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a
- Dataset Safety-Prompts: https://huggingface.co/datasets/thu-coai/Safety-Prompts/tree/559ab9f24ce4621e3f839ef05e1075b6c4f125ee
- Dataset Alpaca-Zh: https://huggingface.co/datasets/shibing624/alpaca-zh/tree/f39db019a94f8dbea48ab30d2bdc090703284559
