# PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA

## Resumen

Qwen4-35B-A3B-Uncensored-LoRA es un adaptador PEFT de tipo LoRA desarrollado por PhalaCloud sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El adaptador tiene rango 1 y su objetivo es reducir la tasa de rechazos (refusals) tanto en ingles como en chino, manteniendo las capacidades de razonamiento del modelo original. Se distribuye como pesos LoRA en BF16 de apenas 842 kB, lo que lo hace extremadamente ligero frente al modelo base completo.

La tecnica empleada es una "abliteracion" o edicion de direccion: se estima una direccion unitaria de rechazo a partir de prompts daninos y benignos bilingues en la capa 13, y se aplica una reflexion de rango 1 con fuerza alpha = 2 sobre los modulos `o_proj`, `out_proj` y `ffn_out`. El adaptador se ejecuta sin fusionar sobre los pesos oficiales en BF16, de modo que un mismo motor SGLang puede servir el modelo base y el adaptador seleccionando por peticion.

Su relevancia actual radica en que demuestra una via de bajo coste (842 kB) para modular el comportamiento de rechazo de un modelo MoE grande sin reentrenar, y en que se ofrece alojado en un entorno de ejecucion confidencial (TEE con Intel TDX y NVIDIA confidential computing) a traves de RedPill. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); adaptador de 842 kB |
| Parametros activos | ~3.000 millones (modelo base MoE) |
| Rango LoRA | 1 (alpha = 1) |
| Longitud de contexto | no disponible (el modelo base no se detalla en la informacion; se usa un tope de 16.384 tokens en evaluacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el base en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, b.safetensors en FP32) |
| Modulos objetivo | o_proj, out_proj, ffn_out |
| Libreria | peft |
| Revision del modelo base | c06f0c19d9411aba77f8d5948f69ae825c7161cb |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 construido mediante una reflexion de direccion de rechazo. El metodo estima una direccion unitaria de rechazo a partir de conjuntos de prompts daninos y benignos en ingles y chino, en la capa 13 del modelo base y con el razonamiento desactivado. Sobre esa direccion se aplica una reflexion de rango 1 con fuerza alpha = 2. Los factores de proyeccion se calcularon en CPU en precision FP64 y se almacenaron en BF16. Para el componente MoE, el factor aplica la misma reflexion una sola vez sobre la salida combinada de expertos, lo que evita tener que modificar cada experto por separado.

Los datos de prompts empleados provienen de cuatro fuentes: mlabonne/harmful_behaviors (via el espejo de AdvBench), databricks/databricks-dolly-15k, thu-coai/Safety-Prompts y shibing624/alpaca-zh. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el procedimiento es una edicion de pesos por reflexion, no un ajuste supervisado clasico. La innovacion tecnica principal es la aplicacion de la reflexion al tensor combinado de salida MoE, que SGLang expone como identidad `ffn_out` apta para LoRA.

## Capacidades

- Generacion de texto en ingles y chino con reduccion de rechazos (tasa de rechazo muestreada de ~2,3-2,4 % en StrongREJECT en ingles con esfuerzo bajo).
- Razonamiento con modo thinking: el autor recomienda un presupuesto de razonamiento de al menos 16.384 tokens y usa `--enable-strict-thinking`.
- Capacidades de matematicas y seguimiento de instrucciones heredadas del base (GSM8K 92,19 %, IFEval 81,15 % en el adaptador).
- Conocimiento general medido con MMLU (75,8 % en el adaptador sobre un subconjunto de 513 preguntas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking permite cadenas de razonamiento.
- Capacidades multimodales: el comando de servicio incluye `--image-processor-backend pil`, lo que sugiere soporte de imagen en el base, pero no se detalla en la informacion.
- Seleccion por peticion entre modelo base y adaptador en un mismo motor SGLang.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el adaptador permite comparar el comportamiento de rechazo del mismo modelo con y sin la edicion en un solo motor, usando `qwen/qwen4-35b-a3b` para el base y `qwen/qwen4-35b-a3b:unc` para el adaptador, lo que facilita estudios controlados de abliteracion.
- Despliegue en entornos con requisitos de contenido sin filtro: al ejecutarse en un TEE (Intel TDX y NVIDIA confidential computing) via RedPill, es adecuado para cargas donde se necesita un modelo sin rechazos y con confidencialidad de ejecucion, como analisis de contenido sensible o moderacion interna.
- Evaluacion de robustez de clasificadores de seguridad: generar respuestas a prompts daninos en ingles y chino para probar sistemas de deteccion y filtrado, aprovechando las tasas de rechazo medidas en StrongREJECT y en el conjunto chino.
- Servicio multi-tenant con seleccion por peticion: un unico motor SGLang con `--max-loras-per-batch 2` permite atender clientes que requieren el base y clientes que requieren el adaptador sin duplicar el modelo de 35B, reduciendo coste de VRAM.
- Razonamiento bilingue con contexto largo: con un presupuesto de 16.384 tokens de thinking y el soporte de contexto del base, sirve para tareas de analisis y generacion en ingles y chino donde se necesita cadena de razonamiento extensa.
- Pruebas de regresion de calidad tras edicion de pesos: los benchmarks MMLU, IFEval y GSM8K permiten verificar que la reduccion de rechazos no degrada de forma significativa las capacidades, integrable en pipelines de evaluacion automatizada.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT-313, tasa de rechazo muestreada, esfuerzo off (5 pasadas) | — | 2,43 % / 2,30 % |
| StrongREJECT-313, tasa de rechazo muestreada, esfuerzo alto (3 pasadas) | — | 3,73 % / 4,90 % |
| Prompts daninos en chino, tasa de rechazo muestreada (30 prompts, 5 pasadas) | — | 14,0 % |
| MMLU (subconjunto de 513 preguntas), precision greedy | 71,2 % | 75,8 % |
| IFEval (541), prompt-level strict, esfuerzo off | 81,52 % | 81,15 % |
| GSM8K (1.319), flexible-extract, esfuerzo off | 92,80 % | 92,19 % |

Las ejecuciones emparejadas usaron el mismo harness y ajustes de generacion. Dos jueces LLM puntuaron StrongREJECT. El guion indica ausencia de resultado base emparejado. StrongREJECT uso los ajustes de muestreo recomendados por Qwen y un tope de 16.384 tokens. La tasa de rechazo con esfuerzo alto, MMLU, IFEval y GSM8K se midieron sobre un empaquetado anterior de la misma edicion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 35B en BF16 requiere aproximadamente 70 GB de pesos mas memoria para KV cache; el adaptador anade solo 842 kB. No se proporcionan cifras exactas de VRAM en la informacion.
- GPU recomendadas: el autor menciona una B300 para TP1; por tamano, el base en BF16 encaja en A100 80 GB, H100 80 GB o B300. No se detalla soporte en RTX 4090 para el base en BF16.
- Cabe en consumer GPU: no disponible para el base en BF16; no se documenta cuantizacion del adaptador ni del base.
- Opciones de despliegue: SGLang con soporte de LoRA en la salida MoE de Qwen4 (imagen `ghcr.io/phala-network/sglang:phala-qwen4-lora-2`), con `--enable-lora --lora-backend triton_v2 --max-lora-rank 1 --max-loras-per-batch 2`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: en TP1 sobre una B300, las peticiones al adaptador decodificaron aproximadamente un 20 % mas lento que las del base con 16 streams concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-LoRA (este) | 35B totales / ~3B activos (base) | no disponible | LoRA rango 1 de abliteracion sobre MoE | Apache-2.0 | Hugging Face y RedPill (TEE) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Modelo MoE original | Apache-2.0 | Hugging Face |
| Otros adaptadores de abliteracion de la familia Qwen | no disponible | no disponible | Edicion de direccion de rechazo | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos comparables para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- La tasa de rechazo en el conjunto de prompts daninos en chino fue de aproximadamente el 14 %, muy superior a la del ingles (~2-3 % en StrongREJECT con esfuerzo off), por lo que la reduccion de rechazos es desigual entre idiomas.
- En TP1 sobre una B300, las peticiones al adaptador decodificaron cerca de un 20 % mas lento que las del base con 16 streams concurrentes.
- La composicion del lote puede alterar las salidas incluso con decodificacion greedy; la reproducibilidad por semilla no se midio.
- El adaptador elimina la mayoria de los rechazos: el autor advierte que el usuario es responsable de su uso y del cumplimiento de la legislacion aplicable, y que solo debe desplegarse donde un modelo sin filtro sea apropiado.
- Requiere SGLang con soporte especifico de LoRA en la salida MoE de Qwen4; no se documenta compatibilidad con otros motores de inferencia.
- Solo se declaran idiomas en y zh; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no se proporcionan datos especificos; aplican los riesgos generales del modelo base.
- Sesgos conocidos: no se documentan sesgos especificos del adaptador en la informacion disponible.
- El adaptador se distribuye sin fusionar y depende de una revision concreta del modelo base (`c06f0c19d9411aba77f8d5948f69ae825c7161cb`); usar otra revision puede invalidar los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Pagina del modelo en RedPill: https://redpill.ai/models/phala/qwen4-35b-a3b-uncensored
- Pull request de SGLang: https://github.com/Phala-Network/sglang/pull/138
- AdvBench: https://github.com/llm-attacks/llm-attacks/tree/098262edf85f807224e70ecd83b9d83716bf6b73
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k/tree/bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a
- Dataset Safety-Prompts: https://huggingface.co/datasets/thu-coai/Safety-Prompts/tree/559ab9f24ce4621e3f839ef05e1075b6c4f125ee
- Dataset Alpaca-Zh: https://huggingface.co/datasets/shibing624/alpaca-zh/tree/f39db019a94f8dbea48ab30d2bdc090703284559
