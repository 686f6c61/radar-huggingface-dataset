# sharpe-nl/Qwen4-35B-A3B-FP8-Cyber

## Resumen

Qwen4-35B-A3B-FP8-Cyber es una variante "abliterated" (con el alineamiento de seguridad sustancialmente reducido) del modelo MoE Qwen4-35B-A3B de la familia Qwen, publicada por el usuario sharpe-nl. Se ha obtenido aplicando un proceso de abliteracion basado en LoRA denominado Oathburn sobre el modelo base Qwen4-35B-A3B-Cyber del mismo autor, y posteriormente cuantizando los pesos a FP8. El repositorio declara 56.823.261.843 parametros en los metadatos del Hub y un tamano de 60,2 GB, aunque la nomenclatura del modelo indica 35B totales con 3B activos.

El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a investigacion legitima en interpretabilidad, seguridad de la IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez. Su relevancia radica en que permite investigar como se comportan las salvaguardas de un modelo frontier sin tener que reproducir el proceso de abliteracion, ademas de ofrecer un despliegue en FP8 pensado para hardware compacto tipo DGX Spark.

La model card incluye un aviso explicito: el modelo cumplira muchas peticiones daninas, poco eticas, ofensivas o ilegales que el Qwen4-35B-A3B original rechazaria, y no debe desplegarse sin capas propias de moderacion y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la nomenclatura indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con nomenclatura 35B-A3B (35.000 millones de parametros totales y 3.000 millones activos por token, si bien los metadatos del Hub reportan 56.823.261.843 parametros en los pesos). El modelo base es `sharpe-nl/Qwen4-35B-A3B-Cyber`, a su vez derivado de `Qwen/Qwen4-35B-A3B` del equipo Qwen.

Sobre esa base se aplico Oathburn, un proceso de abliteracion basado en LoRA que modifica los pesos para reducir el mecanismo de rechazo del modelo original. Posteriormente se cuantizaron los pesos a FP8. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la propia abliteracion mediante LoRA.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Modo multimodal imagen-texto a texto segun la etiqueta `image-text-to-text`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no detallados en la model card).
- Cumplimiento de peticiones que el modelo original rechazaria (consecuencia directa de la abliteracion).
- Integracion compatible con endpoints y despliegue via `transformers`.
- Capacidades de tool calling, uso de agentes, idiomas exactos y modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de mecanismos de rechazo: permite comparar respuestas con el modelo original Qwen4-35B-A3B para identificar que representaciones internas controlan la negativa a peticiones daninas, gracias a la reduccion documentada de rechazos de 91/100 a 1/100.
- Red teaming de sistemas de moderacion: se emplea como generador adversarial para probar clasificadores de contenido y filtros de seguridad, ya que produce respuestas que el modelo base nunca emitiria.
- Evaluacion de robustez en pipelines de IA: util para testear como se comportan capas de guardrails propias cuando el modelo subyacente no aplica rechazo.
- Investigacion de interpretabilidad con divergencia KL controlada: el valor documentado de KL 0,0637 sobre prompts inofensivos permite acotar cuanto se ha degradado el comportamiento general durante la abliteracion.
- Despliegue experimental en DGX Spark: el repositorio incluye instrucciones (`start.sh`) y un proyecto tensorfold especifico para ejecutar el modelo en una unica DGX Spark, lo que facilita replicar experimentos sin infraestructura grande.
- Generacion de texto general en entornos de investigacion cerrados: uso como modelo base MoE de 3B activos para tareas de generacion de texto en laboratorios que ya dispongan de moderacion externa.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inofensivos | 0 (por definicion) | 0,0637 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, con 56,8 mil millones de parametros, se requiere aproximadamente 57 GB solo para pesos, mas activaciones y cache KV; los metadatos del Hub muestran un repo de 60,2 GB.
- GPU recomendadas: DGX Spark (objetivo declarado en la model card y en el repositorio tensorfold); modelos como A100 80GB o H100 80GB son adecuados por memoria, aunque no se documentan pruebas.
- Cabe en GPU consumer: un modelo de ~57 GB en FP8 no cabe en una RTX 4090 (24 GB) ni en una RTX 5090; requeriria multiples GPUs o hardware de gran memoria como DGX Spark o H100.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles segun etiquetas; opciones adicionales como vLLM, llama.cpp, Ollama o TGI no estan documentadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | publico |
| sharpe-nl/Qwen4-35B-A3B-Cyber | 35B / 3B activos | no disponible | rechazos y KL no disponibles | Apache 2.0 | publico |
| Qwen4-35B-A3B-FP8-Cyber | 56,8B (metadatos) / 3B activos | no disponible | 1/100 rechazos, KL 0,0637 | Apache 2.0 | publico |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables; la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero la abliteracion puede eliminar tambien negativas legitimas y aumentar la probabilidad de contenido sesgado o toxico.
- Riesgo de alucinacion y de contenido perjudicial: la model card advierte explicitamente de que el modelo cumplira peticiones daninas, poco eticas, ofensivas o ilegales; no debe usarse en produccion sin moderacion propia.
- Contexto e idiomas: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, con obligacion de cumplir la legislacion aplicable y de no reutilizar el modelo fuera de investigacion legitima segun la intencion del autor.
- Es un modelo modificado no afiliado ni avalado por el equipo Qwen; los resultados no reflejan las opiniones del equipo Qwen ni del autor.
- La cuantizacion FP8 puede introducir perdidas adicionales de calidad respecto al modelo base en FP16/BF16.
- El numero de parametros en metadatos (56,8B) no coincide con la nomenclatura 35B-A3B; conviene verificar el config real antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/sharpe-nl/Qwen4-35B-A3B-FP8-Cyber
- Repositorio de despliegue: https://github.com/Sharpe-LAI/qwen4-35b-a3b-fp8-cyber-single-dgx-spark-tensorfold
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia en atribucion; no se incluye enlace directo en la informacion proporcionada)
