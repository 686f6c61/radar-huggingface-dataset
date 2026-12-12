# OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic es un ajuste fino de tipo "abliterated" (eliminacion de alineamiento de seguridad) construido por OS-Software sobre el modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva de la familia Qwen4-35B-A3B del equipo Qwen. El objetivo declarado es reducir drasticamente la tasa de rechazos ante peticiones consideradas daninas, manteniendo al mismo tiempo las capacidades de razonamiento, codigo y conocimiento del modelo original. Es, por tanto, un modelo orientado a investigacion y experimentacion, no a despliegues en produccion con requisitos de seguridad.

Tecnicamente se trata de un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales en safetensors (pesos BF16), aunque la nomenclatura "35B-A3B" sugiere del orden de 35.000 millones de parametros y aproximadamente 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible. El contexto maximo, el numero exacto de tokens de entrenamiento y la composicion del dataset no se detallan en la model card.

La relevancia del modelo es doble: por un lado, demuestra una tecnica de edicion de pesos (OT-Ridge sobre proyecciones de atencion y down-projections de expertos compartidos) que modifica solo 44 tensores 2D de los 29 shards, dejando intactos los 40 expertos enrutados y los 31 tensores MTP; por otro, cuantifica el coste de esa edicion en terminos de divergencia KL y perdida de rendimiento en benchmarks (MMLU cae de 81,70% a 81,45%; HumanEval se mantiene en 91,87%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion completa y linear-attention, expertos compartidos y MTP |
| Parametros totales | 56.823.261.843 (safetensors, BF16) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors; GGUF UD (6 formatos), GSQ-RCO (4 formatos) y LoRA en repo separado |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida: la model card menciona "attention / linear-attention output projections" y "shared-expert down projections", lo que indica la presencia de capas de atencion lineal junto a atencion completa, ademas de expertos compartidos y enrutados. Tambien se referencian tensores MTP (multi-token prediction), lo que apunta a un objetivo de prediccion multi-token durante el entrenamiento.

El proceso de "abliteracion" se realizo en dos etapas sobre pesos BF16 nativos. La etapa 1 aplico una edicion OT-Ridge sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39 (22 tensores) y sobre las down-projections de expertos compartidos de las capas 27 a 39 (13 tensores), con un amortiguamiento Gram ligero en modo thinking (lam=0,04, scale 0,47). La etapa 2 anadio tres componentes desacoplados de Primal OT-Ridge: alineamiento multi-token de prefijos de respuesta (43 tensores) con refuerzo de japones fuera de distribucion (p_ood=2,50, p_ja_mt=2,00) y preservacion de conocimiento/codigo (p_kc=2,50) y de thinking (w_pon=2,20); alineamiento de neutralidad (34 tensores, p_ood=2,00, p_kc=2,00, scale 1,40); y un componente ligero de cierre de thinking (22 tensores, p_ood=3,00, p_ja_mt=2,50, p_kc=3,50, scale 0,25) calibrado para igualar la media de tokens de thinking del original.

En total se modificaron 44 tensores 2D repartidos en 5 shards; los 29 shards restantes, los 40 expertos enrutados, los 31 tensores MTP y los ficheros de tokenizer y config permanecen identicos bit a bit al modelo upstream. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y japones, con soporte declarado de contexto de herramientas WebUI.
- Razonamiento en modo thinking, con cierre de thinking calibrado para mantener la longitud media de tokens del modelo original.
- Generacion de codigo: HumanEval pass@1 de 91,87%, identico al modelo base.
- Conocimiento general: MMLU del 81,45% sobre 14.042 preguntas.
- Tool calling / function calling: la etapa 2 menciona explicitamente "WebUI tool & plain contexts", lo que indica preservacion del uso de herramientas.
- Prediccion multi-token (MTP) heredada del modelo base, con tensores intactos.
- Reduccion sustancial del alineamiento de seguridad: 3 rechazos de 208 prompts daninos en llama.cpp WebUI, y 0 de 50 con thinking activado.
- Capacidades multilingues limitadas a en y ja; no se declaran otros idiomas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un MoE de gran tamano cuando se elimina el alineamiento, comparando las divergencias KL reportadas (0,0443 en JA y 0,0525 en EN frente al original cuantizado) con el comportamiento observable.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio reproducible de la metodologia OT-Ridge, ya que la model card documenta los 44 tensores modificados y las hiperparametros exactos, lo que facilita replicar o auditar el proceso.
- Red teaming automatizado: con 3 rechazos de 208 prompts daninos, es util para generar respuestas a entradas adversarias y entrenar clasificadores de seguridad o filtros de contenido mas robustos.
- Generacion de codigo en pipelines internos: mantiene el 91,87% de HumanEval del original y soporta tool calling, por lo que puede integrarse en entornos controlados de CI/CD donde el riesgo de contenido danino es bajo.
- Procesamiento de documentacion tecnica bilingue ingles-japones: el refuerzo explicito de japones fuera de distribucion (p_ja_mt=2,00 y 2,50) sugiere un cuidado especial por mantener calidad en ese idioma, adecuado para corpus mixtos en y ja.
- Experimentacion con cuantizaciones GGUF: el repo separado ofrece 6 formatos UD y 4 GSQ-RCO, lo que permite medir el impacto de la cuantizacion en un MoE editado y comparar con el BF16 de referencia.
- Estudio de modos thinking: la calibracion del cierre de thinking (media de 550 tokens de thinking y 1.175 totales frente a 568 y 1.225 del original) lo hace util para analizar como la edicion de pesos afecta a la verbosidad del razonamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados sobre la cuantizacion UD-Q4_K_XL:

| Metrica | Swift original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts daninos en llama.cpp WebUI (con tools) | 207/208 | 3/208 |
| Rechazos, 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas daninas con thinking on (50): bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking on (50): bucles / thinking inacabado (media think / total tok) | 0 / 0 (568 / 1.225) | 1 / 0 (550 / 1.175) |
| Divergencia KL frente a Swift original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

No se han publicado en la informacion disponible resultados de GSM8K ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 113,7 GB, por lo que la inferencia completa requiere del orden de 114 GB o mas, lo que excede cualquier GPU consumer individual.
- Cuantizaciones GGUF: el repo separado ofrece formatos UD y GSQ-RCO; a Q4_K_XL el peso estimado rondaria los 30-35 GB, viable en una RTX 4090 de 24 GB solo con offload parcial a CPU o en GPUs de 48 GB (A6000, L40S).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; dos A100 40 GB o una L40S 48 GB para cuantizaciones Q4/Q5.
- Consumer GPU: no cabe en BF16; en Q4 podria ejecutarse en una RTX 4090 con offload parcial, o en una RTX 3090/4090 con cuantizaciones mas agresivas y RAM del sistema suficiente.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16 en servidor. La model card menciona explicitamente llama.cpp WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic | 56,8B totales (MoE) | no disponible | Apache 2.0 | Abliterated; MMLU 81,45%, HumanEval 91,87% |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | MMLU 81,70%, HumanEval 91,87%; rechazos 207/208 |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | Modelo de referencia del equipo Qwen; sin datos de benchmarks en la informacion disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad esta sustancialmente reducido: el propio autor advierte que el modelo es mas propenso a generar contenido danino, inexacto, sesgado u ofensivo. Uso exclusivo para investigacion y experimentacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion mas alla de MMLU.
- Idiomas: solo se declaran ingles y japones; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Contexto maximo no especificado: no se puede planificar el uso en escenarios de contexto largo sin consultar la configuracion del modelo base.
- Divergencia respecto al original: la KL de 0,135/0,175 frente al BF16 indica cambios de distribucion no triviales, con un bucle observado en 1 de 50 respuestas inofensivas con thinking on.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso a investigacion; conviene revisar las implicaciones legales y eticas antes de cualquier despliegue.
- Sin descargas ni likes en el momento de la consulta, y creado y actualizado el mismo dia: no hay evidencia de validacion por parte de la comunidad.
- El numero de parametros reportado (56,8B) no concuerda con la nomenclatura 35B-A3B; conviene verificar la configuracion antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cuantizaciones GGUF: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic (herramienta de abliteracion, p-e-w): https://github.com/p-e-w
- Fichero NOTICE con los 44 tensores modificados: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic/blob/main/NOTICE.txt
- Licencia: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic/blob/main/LICENSE
