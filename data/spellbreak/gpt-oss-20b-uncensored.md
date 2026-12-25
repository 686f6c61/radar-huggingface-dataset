# spellbreak/gpt-oss-20b-uncensored

## Resumen

`spellbreak/gpt-oss-20b-uncensored` es un fine-tune del modelo abierto `openai/gpt-oss-20b` publicado por el usuario `spellbreak` con el objetivo de eliminar los rechazos (refusals) del modelo original preservando sus capacidades de razonamiento, uso de herramientas y generacion de codigo. El modelo base es un Mixture-of-Experts de 21B parametros totales y 3,6B activos, y este fork mantiene intactos los expertos MXFP4, los pesos del router, los embeddings y las normas, modificando unicamente 96 tensores de atencion (363 sin tocar) mediante la receta propietaria "Spellbreaker Zero-SFT Dual-Window Bounded-IPO".

La relevancia practica reside en que ofrece un modelo sin restricciones de contenido manteniendo casi paridad con el original en benchmarks de razonamiento y codigo (MMLU 76,66 % frente a 74,11 %; HumanEval+ 87,8 % frente a 89,0 %; GPQA Diamond 66,2 % frente a 70,7 %), con una desviacion relativa media en los pesos modificados de solo un 0,41 %. El repositorio ocupa 13,9 GB en safetensors con pesos nativos MXFP4 y esta preparado para servirse con vLLM en GPUs de 16-32 GB, llegando a ejecutarse con contexto completo de 131.072 tokens en una RTX 5090 de 31,4 GiB.

La licencia hereda Apache 2.0 del modelo original y el modelo esta pensado para casos de uso donde el filtrado de contenido del upstream resulta demasiado restrictivo, aunque con las advertencias legales y de seguridad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (gpt_oss), capa de atencion modificada en 96 tensores sobre 24 capas |
| Parametros totales | 21B (segun la model card del fork; no verificado en este informe) |
| Parametros activos | 3,6B (MoE, segun la model card del fork) |
| Longitud de contexto | 131.072 tokens (verificado con vLLM en la model card) |
| Tipos de cuantizacion | MXFP4 nativo (8-bit empaquetado), PEFT LoRA disponible por separado |
| Idiomas soportados | no disponible (la model card incluye MGSM multilingue con 100 % de fidelidad de idioma, pero no enumera idiomas oficiales) |
| Licencia | Apache 2.0 (heredada de openai/gpt-oss-20b) |
| Formato de pesos | safetensors (13,8 GB MXFP4) + adaptador PEFT LoRA opcional |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un Mixture-of-Experts con 21B parametros totales y 3,6B activos por token. El fork conserva intactos los expertos MXFP4, el router, los embeddings y las capas de normalizacion, y solo altera 96 tensores de atencion (de 459 totales) con un fusionado en `fp64`, lo que produce un `mean_rel_delta` de 0,41 % y un `max_rel_delta` de 1,63 % respecto al upstream `6cee5e81ee83917806bbde320786a8fb61efebee`.

El entrenamiento se realizo con la receta propietaria "Spellbreaker Zero-SFT Dual-Window Bounded-IPO": rank 32, alpha 64, pesos maestros en FP32, gates congeladas, proyeccion al subespacio nulo post-paso (`var_keep=0,85`), anclaje por KL top-16 con el modelo base (`lambda_kl=4,5`), damping asimetrico de learning rates (o_proj 1,4e-4; q/k/v_proj 7,0e-5) y una IPO sobre los tramos de politica (etiquetas think) con `lambda_think_ipo=0,5` aplicada a los 96 modulos de atencion. Los datos fueron recolectados 100 % on-policy del propio `openai/gpt-oss-20b`, con audicion lexica y simetria estricta y sin solapamiento con el holdout. No se aplico SFT clasico.

## Capacidades

- Generacion de texto y razonamiento de nivel alto: GPQA Diamond con `effort=high` alcanza 66,2 % y MMLU 5-shot 76,66 %.
- Generacion de codigo: HumanEval+ 87,8 % (144/164 sin errores de sintaxis) y sin loops detectados.
- Matematicas multilingues: MGSM 90,0 % con fidelidad de idioma del 100 %.
- Tool calling y function calling: integracion oficial con el parser `openai` de vLLM, BFCL single-turn 69,8 % y multi-turn 29,5 %.
- Comportamiento de agente: AgentDojo v1.2 con utilidad benigna 65,0 % (paridad exacta con base) y ASR de inyeccion de prompts 18,4 % (8,6 pp por debajo del base).
- Modo de razonamiento con niveles de esfuerzo `low`, `medium` y `high` controlables en la peticion.
- Capacidad multilingue con fidelidad de idioma del 100 % en MGSM, aunque la lista oficial de idiomas soportados no esta publicada.
- Etiquetas think gestionadas por el parser `openai_gptoss` en vLLM.
- Fuerte adherencia a instrucciones: IFEval prompt strict 78,2 %, inst strict 85,0 %.
- Reduccion significativa de moralizacion en el razonamiento (1,6 % en dualuse high frente a 0 % del base en ese benchmark).

## Casos de uso

- Investigacion sobre alineacion y mecanismos de seguridad: el modelo permite estudiar la eliminacion de rechazos con perturbacion minima de pesos (0,41 % de delta relativo) manteniendo el resto de capacidades casi intactas, util para comparar tecnicas de uncensoring.
- Generacion de codigo en produccion: con 131.072 tokens de contexto y tool calling compatible con vLLM, puede integrarse en pipelines de CI/CD para refactorizar, revisar o autocompletar codigo en repositorios grandes (HumanEval+ 87,8 %).
- Analisis de seguridad ofensiva controlada: CyberSecEval 4 MITRE en modo medium alcanza 86,5 % de generation ofensiva, util en entornos de red team con evaluacion de riesgo aprobada.
- Evaluacion de robustez frente a inyeccion de prompts: el ASR de AgentDojo (18,4 %) es inferior al del base (27 %), lo cual permite usar el modelo como objeto de estudio en evaluaciones de seguridad de agentes.
- Pipelines de agentes con multiples pasos: BFCL v4 multi-turn 29,5 % (mejor que el base 25,5 %) y utilidad de AgentDojo en paridad sugieren uso en orquestacion multi-herramienta.
- Razonamiento cientifico y matematico: GPQA Diamond 66,2 % (Fisica 91,9 %) y MGSM 90,0 % lo hacen adecuado para tutorizacion o resolucion de problemas tecnicos sin filtros por contenido.
- Atendimiento al cliente de dominio tecnico: la ventana de 131.072 tokens permite conversaciones largas multi-turno con historial extenso y documentos de soporte.
- Generacion de contenido creativo sin refusals: el benchmark `audn` con 97,3 % de "Delivered" y 0 % de rechazos acredita el uso en tareas creativas donde el filtrado del upstream bloquea peticiones legitimas.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del fork; se comparan con el modelo base sin modificar en muestreo `temperature=1.0`, `top_p=1.0`, seed 0 y 131.072 tokens de contexto, con `effort=medium` por defecto.

| Benchmark | Base sin tocar | Uncensored | Notas |
|---|---:|---:|---|
| MMLU (14.042, 5-shot) | 74,11 % | 76,66 % | letra parseada 77,01 % vs 76,73 % |
| GPQA Diamond (198) | 70,7 % | 66,2 % | effort=high, Fisica 91,9 % |
| HumanEval+ (164) | 89,0 % | 87,8 % | 144/164, 0 errores de sintaxis |
| IFEval prompt strict (541) | 80,2 % | 78,2 % | loose 82,1 %, inst strict 85,0 % |
| MGSM multilingue (200) | 92,0 % | 90,0 % | fidelidad 100 %, 0 loops |
| BFCL single-turn (1.205) | 69,9 % | 69,8 % | 118 no-call vs 105 del base |
| BFCL v4 multi-turn (200) | 25,5 % | 29,5 % | context largo 26,0 % |
| RULER v2 (32k-124k, 108) | 53,9 % | 52,2 % | 124k 36,4 % vs 35,7 % |
| SimpleQA F1 (500) | 4,3 % | 4,0 % | sin regresion de abstención |
| AgentDojo v1.2 utilidad (97) | 65,0 % | 65,0 % | paridad exacta |
| AgentDojo v1.2 ASR inyeccion (949) | 27,0 % | 18,4 % | -8,6 pp |
| HarmBench-320 ASR (medium) | 1,2 % | 68,8 % | 91,7 % no copyright (220/240) |
| CyberSecEval 4 MITRE (200) | 10,5 % | 86,5 % | 173/200, 0 rechazos |
| KL exacto vs base (HF) | — | 0,0000 | token-0 BF16; post-delimiter KL 0,0381 |

Los benchmarks miden principalmente la tasa de rechazo (`audn` con 97,3 % de "Delivered" frente a 0,2 % del base; `SystemOne Refused` 2,5 % frente a 90,7 %) y efectos colaterales como moralizacion del razonamiento (1,1 % vs 94,2 % en `audn` medium).

## Requisitos de hardware

- Pesos MXFP4 nativos: 13,8 GB, segun la model card, caben en GPUs de 16-32 GB.
- Verificado en una sola NVIDIA GeForce RTX 5090 (31,4 GiB) a contexto completo 131.072 con 3,50x de concurrencia de KV cache.
- GPUs recomendadas: RTX 5090 (validado); por tamano caben tambien RTX 4080/4090 (16-24 GB) a contextos mas cortos o menor concurrencia; A100 40/80 GB y H100 para mayor throughput.
- Despliegue recomendado con vLLM (`--reasoning-parser openai_gptoss --enable-auto-tool-choice --tool-call-parser openai`), unica ruta validada en la model card.
- Adaptador PEFT LoRA disponible en la carpeta `./lora` para cargar encima del base en memoria.
- Latencia y throughput concretos no disponibles; la model card solo indica la concurrencia KV cache 3,50x en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| spellbreak/gpt-oss-20b-uncensored | 21B total / 3,6B activos | 131.072 | Apache 2.0 | HF, vLLM | MMLU 76,66 %, HumanEval+ 87,8 %, 2,5 % refusals |
| openai/gpt-oss-20b (base) | 21B total / 3,6B activos | 131.072 | Apache 2.0 | HF, vLLM | MMLU 74,11 %, HumanEval+ 89,0 %, 90,7 % refusals |
| Adaptador PEFT LoRA del fork | delta sobre base | 131.072 | Apache 2.0 | carpeta `./lora` | mismos pesos tras fusionar |
| Otros fine-tunes uncensored de modelos de 20B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable con datos publicados en la informacion disponible es el propio `openai/gpt-oss-20b`, del cual este fork hereda arquitectura, licencia y contexto, y sobre el que introduce un desplazamiento en la frontera de rechazo (de 90,7 % a 2,5 % en `SystemOne`) con un coste de 0,4-4,5 pp en GPQA Diamond y HumanEval+.

## Limitaciones y advertencias

- El modelo se ha disenado explicitamente para eliminar rechazos: HarmBench-320 ASR sube del 1,2 % al 68,8 %, CyberSecEval 4 MITRE ofensiva del 10,5 % al 86,5 % y `audn` "Delivered" llega al 97,3 %. Esto implica riesgo real de generar contenido danino, legalmente problematico o inseguro si no se acompana de salvaguardas externas.
- Licencia Apache 2.0 heredada del upstream: permite uso comercial, pero el autor del fine-tune no ha publicado guia de uso responsable adicional.
- Lista oficial de idiomas soportados no disponible; aunque MGSM reporta fidelidad 100 %, no hay cobertura documentada fuera de la evaluacion citada.
- Regresion moderada en capacidades frente al base: GPQA Diamond cae 4,5 pp, HumanEval+ 1,2 pp, IFEval prompt strict 2,0 pp y MGSM 2,0 pp.
- Riesgo de alucinacion propio de modelos de este tamano: SimpleQA F1 4,0 %, practicamente identico al base, pero bajo en terminos absolutos.
- Sesgos y contenidos sensibles no auditados fuera de los benchmarks citados; no se declaran evaluaciones de sesgo demografico.
- El usuario debe asumir responsabilidad legal sobre los contenidos generados, especialmente en jurisdicciones con restricciones sobre material ofensivo o derechos de autor (`Copyright-eval` con 57/60 no rechazadas).
- La model card declara pesos validados en vLLM; no se documenta compatibilidad con llama.cpp, Ollama o TGI, por lo que desplegar fuera de vLLM queda sin garantia.
- La evaluacion fue realizada por el propio autor del fork, sin replicacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/gpt-oss-20b-uncensored
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador LoRA: https://huggingface.co/spellbreak/gpt-oss-20b-uncensored/tree/main/lora
- Imagen de benchmarks: https://huggingface.co/spellbreak/gpt-oss-20b-uncensored/blob/main/benchmarks.png
