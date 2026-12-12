# Neurips-2026-MLIntern-Repro/qwen3-0.6b-grpo-harbor-2512.15596

## Resumen

El modelo `qwen3-0.6b-grpo-harbor-2512.15596` es un fine-tuning de Qwen/Qwen3-0.6B realizado por el grupo Neurips-2026-MLIntern-Repro mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre tareas de reparación de programas del entorno Harbor. Forma parte de un esfuerzo de reproducción del artículo arXiv:2512.15596v3 y se distribuye como el checkpoint de la iteración `iter_0000059` de un entrenamiento de 60 rollouts ejecutado en Modal con el framework Modal Dojo sobre el trainer Slime.

El objetivo declarado es el code repair: dado un programa defectuoso y una instrucción, el modelo debe producir una versión que pase tests ocultos. El entrenamiento se realizó con 24 identificadores de entrenamiento y 48 de validación (held-out), con una función de recompensa binaria que solo devuelve 1 cuando los tests ocultos pasan. El coste estimado del run fue de 1,04 dólares sobre una única A100-40GB.

Es relevante ahora como ejemplo reproducible y de bajo coste de un pipeline completo de RL para reparación de código, con verificación anti-cheat explícita y trazabilidad del run. Los resultados, sin embargo, muestran que el fine-tuning no mejora la línea base: la recompensa en held-out baja de 0,125 (6/48) a 0,1042 (5/48) tras 60 rollouts, por lo que debe interpretarse más como artefacto de reproducibilidad que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning con GRPO sobre Qwen/Qwen3-0.6B |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de entrenamiento | Harbor: 24 ids de entrenamiento, 48 ids held-out |
| Framework de entrenamiento | Modal Dojo sobre Slime, `advantage_estimator=grpo` |
| Hardware de entrenamiento | 1x A100-40GB (colocada, trainer y rollout en la misma GPU) |
| Iteracion exportada | `iter_0000059` (60 rollouts) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 752 millones de parámetros. El fine-tuning no modifica la arquitectura: se aplica GRPO sobre el checkpoint base, con el trainer Slime y el orquestador Modal Dojo. El entrenamiento usó 60 rollouts de GRPO, con checkpoints cada 2 pasos guardados en el volumen `slime-qwen3_0_6b_recipe-checkpoints`, bajo el identificador de run `fermented-shop-fc10db02f81b`. Los pesos exportados corresponden a la iteración `iter_0000059`, convertidos desde el checkpoint de Megatron a formato Hugging Face en la misma A100-40GB.

La señal de recompensa es la ejecución de tests ocultos sobre `/app/solution.py` dentro de una imagen verificadora separada de Harbor. El verificador elimina ficheros de recompensa antes de ejecutar los tests y solo acepta una puntuación de 1 cuando el proceso de test devuelve un nonce de un solo uso, lo que bloquea el ataque trivial de escribir `reward = 1` sin arreglar el programa. El conjunto de evaluación se midió antes del entrenamiento y cada 12 pasos. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias adicionales; el único mecanismo de alineación es la recompensa programática de los tests.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-0.6B.
- Reparación de código (code repair): dado un programa con bug y una instrucción, generar una versión corregida que pase tests.
- Razonamiento de un solo paso orientado a tareas de parcheo acotadas.
- No se documenta soporte de tool calling ni function calling en esta ficha.
- No se documenta soporte de agentes ni multi-step reasoning más allá del bucle de rollouts de entrenamiento.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL para code repair: el modelo y su run asociado permiten replicar el pipeline GRPO de bajo coste (1,04 dólares por run) sobre una única A100-40GB, útil para grupos de investigación que quieran validar metodologías de RL con recompensa programática.
- Evaluación de verificación anti-cheat: sirve como caso de estudio de un verificador que elimina ficheros de recompensa y exige un nonce de un solo uso, útil para diseñar entornos de evaluación robustos en benchmarks de código.
- Generación de parches en entornos de test controlados: puede integrarse en un pipeline que reciba un programa defectuoso y una instrucción, ejecute el modelo y valide el resultado con tests, aunque con la advertencia de que su rendimiento en held-out es inferior al base.
- Estudio de dinámica de GRPO a pequeña escala: con 60 rollouts y checkpoints cada 2 pasos, permite analizar curvas de recompensa y estabilidad del entrenamiento en modelos de 0,6B.
- Baseline para comparativas de RL en code repair: al publicarse junto a los scores base (6/48) y entrenado (5/48), sirve como referencia negativa para contrastar con métodos que sí mejoren la línea base.
- Docencia y formación en RL aplicado a código: el bajo coste y la trazabilidad del run (logs, trazas y dashboard) lo hacen adecuado para demostrar el ciclo completo de entrenamiento con recompensa verificable.
- No se recomienda su uso en producción de atención al cliente, generación de código general o tareas fuera del dominio Harbor, dado el escaso rendimiento observado y la falta de datos sobre idiomas y contexto.

## Benchmarks y rendimiento

Los únicos datos publicados son los del conjunto held-out de Harbor (48 ids), con recompensa binaria por éxito en tests ocultos.

| Modelo | Recompensa | Aciertos |
|---|---:|---:|
| Qwen3-0.6B base | 0.125 | 6 / 48 |
| Entrenado, 60 rollouts | 0.1042 | 5 / 48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los 72 ids totales del entorno (24 de entrenamiento, 48 held-out) mostraron que el programa gold puntúa 1, el buggy puntúa 0 y el intento de cheat puntúa 0.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en fp16/bf16 para los 752M de parámetros, más overhead de activaciones y KV cache; en la práctica cabe holgadamente en 4-8 GB.
- GPU recomendadas: A100-40GB (usada en entrenamiento), H100, RTX 4090, RTX 3090, RTX 4070 Ti o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM en precisión completa; en cuantización de 8 bits o 4 bits cabría en GPUs de gama baja, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles. El entrenamiento consumió 1709,852 segundos de ventana de cliente para 60 rollouts en una A100-40GB, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-grpo-harbor-2512.15596 | 752M | no disponible | 5/48 en Harbor held-out | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 752M | no disponible en esta ficha | 6/48 en Harbor held-out | apache-2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-0.6B para código | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks estándar para establecer una comparativa con alternativas de la misma categoría (por ejemplo, modelos de code repair de tamaño similar). La comparativa directa con el modelo base es la única sustentada por datos publicados.

## Limitaciones y advertencias

- El fine-tuning no mejora la línea base: la recompensa en held-out cae de 0,125 a 0,1042 tras 60 rollouts, por lo que el modelo entrenado es peor que el base en la tarea objetivo.
- El conjunto de evaluación es muy pequeño (48 ids held-out), lo que hace que las diferencias observadas estén dentro del ruido estadístico y no permitan conclusiones firmes.
- El entrenamiento se limita a 60 rollouts y a 24 ids de entrenamiento; es un run de reproducibilidad, no un modelo maduro.
- Riesgo de alucinación y de generar parches que no compilan o no pasan tests: la recompensa binaria no garantiza corrección fuera del dominio Harbor.
- No se documentan idiomas soportados ni longitud de contexto en la model card; se heredan de Qwen3-0.6B pero no se verifican.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) ni datos de sesgos; el uso en producción requeriría evaluación adicional.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de garantías de calidad y la falta de benchmarks estándar desaconsejan su despliegue en producción sin validación previa.
- El modelo está etiquetado como parte de la reproducción del artículo arXiv:2512.15596v3 y es explícitamente independiente del veredicto de la Tabla 4 sobre LLaDA-8B; no debe citarse como evidencia de ese resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen3-0.6b-grpo-harbor-2512.15596
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper: https://arxiv.org/abs/2512.15596v3
- Space de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2512.15596-cdlm
- Dataset de logs: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/repro-2512.15596-cdlm-logs
