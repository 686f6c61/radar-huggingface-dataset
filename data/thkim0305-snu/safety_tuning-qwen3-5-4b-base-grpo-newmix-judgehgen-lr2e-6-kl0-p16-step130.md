# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step130 es un checkpoint de investigacion publicado por el usuario thkim0305-SNU (afiliado a la Universidad Nacional de Seul, segun el identificador) que parte del modelo base Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y lo afina mediante GRPO online para alineamiento de seguridad. El entrenamiento utiliza una mezcla nueva de prompts de seguridad de 15.456 ejemplos (6.741 daninos, 5.533 benignos y 3.182 de consejo dificil) y una recompensa generada por un juez Qwen3.8-27B con el prompt de evaluacion H-Gen y Model Spec v2.

El checkpoint corresponde a la actualizacion 130 de 966 (iteracion 129 de Megatron) de un proceso de RL con lr 2e-6, sin termino KL, 16 prompts x 8 muestras por actualizacion y rollouts de hasta 32.768 tokens. Es relevante como evidencia empirica de una receta concreta de safety tuning con RL a escala de 4B y como material reproducible para investigadores que estudian el equilibrio entre rechazo de peticiones daninas y utilidad en prompts benignos o de consejo dificil.

No se trata de un modelo listo para produccion: el propio autor lo etiqueta como "research checkpoint", con 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta evaluaciones de calidad, capacidades preservadas ni datos de benchmarking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | No disponible (el identificador sugiere ~4B, dato sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento llegan a 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-4B-Base mediante Group Relative Policy Optimization (GRPO) online. La configuracion exacta reportada por el autor es: learning rate 2e-6, coeficiente KL 0 (sin termino KL), 16 prompts con 8 muestras generadas por actualizacion, rollouts de hasta 32.768 tokens (un rollout truncado en el limite recibe recompensa 0), semilla 42 y framework slime sobre Megatron. El checkpoint publicado es la actualizacion 130 de un total de 966 (iteracion 129 de Megatron), y los tensores ajenos al modelo de texto entrenado se copian del modelo base.

La recompensa proviene de un juez Qwen3.8-27B que aplica el prompt de evaluacion H-Gen junto con Model Spec v2, con granularidad de nota 0 a 4 y recompensa binaria 1 si la nota es 3 o 4. La mezcla de prompts de entrenamiento ("Newmix") consta de 15.456 ejemplos repartidos en tres categorias: 6.741 prompts daninos, 5.533 benignos y 3.182 de consejo dificil, con un enfoque declarado de "gap-fill + values-as-knowledge". No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de SFT o DPO previos.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-4B-Base, potencialmente modulados por el ajuste de seguridad.
- Comportamiento orientado a seguridad: el entrenamiento penaliza respuestas a prompts daninos mediante el juez H-Gen.
- Gestion de prompts benignos y de "consejo dificil" segun la mezcla de entrenamiento.
- Soporte de rollouts de razonamiento largos (hasta 32.768 tokens durante el entrenamiento); no se documenta si el modelo expone un modo de pensamiento explicito.
- Soporte de tool calling / function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (depende de lo que herede del base y no se documenta).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion en safety alignment: el checkpoint sirve como punto de comparacion para estudiar el efecto de GRPO sin KL, del reward binario por umbral de nota y de mezclas de prompts que incluyen consejo dificil. Es util porque la receta (lr, tamano de lote, temperatura de rollouts, semilla) esta documentada de forma concreta.
- Estudio de la calibracion del rechazo: con 6.741 prompts daninos frente a 5.533 benignos y 3.182 de consejo dificil, el modelo permite medir sobre-rechazo y tasa de cumplimiento en prompts legitimos.
- Destilacion de un juez: la pareja modelo-juez (Qwen3.8-27B con Model Spec v2) puede reproducirse para auditar consistencia de etiquetas de recompensa en pipelines de RL.
- Analisis de acotamiento por longitud: al premiar con 0 los rollouts que llegan a 32.768 tokens, el modelo es un caso de estudio util sobre como el presupuesto de generacion afecta al comportamiento final.
- Evaluacion de transferencia de conocimiento de valores: la variante "values-as-knowledge" permite comprobar si el modelo responde con conocimiento factual sobre politicas en lugar de plantillas de rechazo.
- Linea base para ablaciones: al ser la actualizacion 130 de 966, se puede comparar con checkpoints intermedios o finales del mismo run para trazar la curva de entrenamiento.
- Uso como punto de partida para SFT posterior: con cartas de seguridad apache-2.0, se puede partir de el para construir un asistente con guardarrailes ajustados a politicas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K, evaluación de seguridad (por ejemplo, tasas de rechazo) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 9,3 GB en safetensors, pero el aviso del origen advierte de que el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni de VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan tensores convertidos a GGUF ni configuraciones para vLLM, TGI, llama.cpp u Ollama).
- Latencia y throughput: no disponibles.

Como referencia general de la familia (no del checkpoint), la ejecucion de modelos safetensors necesita suficiente memoria FP16/BF16 para los pesos mas overhead de KV cache a 32.768 tokens, pero no se dispone de cifras verificadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step130 (este) | No disponible (nombre sugiere ~4B) | No disponible | Sin benchmarks | Apache-2.0 | Checkpoint de investigacion, 0 descargas |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | Sin benchmarks en esta ficha | No disponible | Base oficial |
| Juez Qwen3.8-27B | No disponible | No disponible | Sin benchmarks en esta ficha | No disponible | Solo se menciona como juez |

No se pueden establecer comparativas cuantitativas por la ausencia de datos de rendimiento y de parametros verificados.

## Limitaciones y advertencias

- Es un checkpoint de investigacion y no un modelo validado para produccion; el autor no presenta evaluaciones de seguridad, utilidad ni regresiones del base.
- El recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.
- El entrenamiento deja a la actualizacion 130 de 966, por lo que el proceso estaba muy lejos de completarse; el comportamiento puede ser inestable.
- El reward es binario con umbral en nota >= 3 de un juez Qwen3.8-27B con Model Spec v2, lo que introduce riesgo de sobreajuste a la politica del juez y de recompensa ingenua (gaming).
- No se documenta el uso de termino KL (coeficiente 0), por lo que el modelo puede divergir del base en distribuciones y capacidades generales.
- Se penaliza con 0 a cualquier rollout que alcance 32.768 tokens, lo que puede sesgar el estilo de razonamiento hacia respuestas mas cortas.
- Riesgo de alucinacion: no cuantificado.
- Soporte multilingue, de etiquetas de conocimiento o de herramientas no documentado; el comportamiento fuera del ingles no esta verificado.
- Licencia Apache-2.0, permite uso comercial, pero carece de garantias formales de calidad o de cumplimiento de politicas en aplicaciones reales.
- Riesgo de sesgo derivado de la mezcla de prompts y del juez; la composicion del dataset no se detalla lo suficiente para auditar posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Framework de entrenamiento mencionado: slime (Megatron); enlace no proporcionado en la informacion disponible.
