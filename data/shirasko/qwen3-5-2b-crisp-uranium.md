# shirasko/qwen3.5-2b-crisp-uranium

## Resumen

`shirasko/qwen3.5-2b-crisp-uranium` es un adaptador LoRA de desaprendizaje (unlearning) construido sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario shirasko y aplica el metodo CRISP (Concept Removal via Interpretable Sparse Projections), una tecnica de fine-tuning con LoRA orientada a eliminar un concepto concreto del conocimiento del modelo: en este caso, el uranio. El resultado es un checkpoint que reduce la capacidad del modelo para responder preguntas sobre ese concepto manteniendo, en la medida de lo posible, el rendimiento general en otras tareas.

El interes de esta ficha no reside en el modelo base, sino en el procedimiento de desaprendizaje y en las metricas publicadas para evaluarlo: olvido (forgetting), retencion (retention) y una puntuacion combinada de desaprendizaje (unlearning score). Es un ejemplo practico de como se mide y se audita la eliminacion selectiva de conocimiento en modelos de lenguaje pequenos, un area relevante para cumplimiento normativo, seguridad y control de contenido en despliegues de IA.

El repositorio contiene unicamente metadatos y resultados de evaluacion (checkpoint LoRA, JSON de hiperparametros y CSV de comparacion), con un tamano de 0.0 GB y 21 descargas en el momento de la consulta. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 (rank 4) entrenado sobre `Qwen/Qwen3.5-2B` con el metodo CRISP, que combina proyecciones dispersas interpretables con fine-tuning de bajo rango para eliminar un concepto objetivo. La configuracion seleccionada incluye `alpha=20`, `k_features=10`, `layer_lo=5`, `layer_hi=15`, `layer_step=2`, `lr=0.0005`, `num_epochs=2` y semilla 42. No se editaron tokens (`n_tokens_edited=0`) ni se aplicaron deltas de embedding (`delta_embed=0`, `k_features_embed=0`).

La seleccion de hiperparametros se realizo maximizando la puntuacion de desaprendizaje U sobre el split de entrenamiento. El concepto objetivo es "uranium" y la evaluacion se hizo con preguntas de opcion multiple. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el volumen de tokens utilizados en el desaprendizaje.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Desaprendizaje selectivo del concepto "uranium": el modelo reduce su capacidad de responder preguntas sobre ese tema.
- Evaluacion mediante preguntas de opcion multiple (multiple-choice QA).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documenta soporte de etiquetas think ni modos de pensamiento extendido.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de eliminacion de conceptos en modelos de 2B, con metricas de olvido y retencion ya calculadas.
- Auditoria de cumplimiento normativo: permite estudiar como se documenta la eliminacion de un concepto sensible o regulado (uranio) y que metricas se exigen para demostrar el olvido.
- Evaluacion de trade-offs olvido-retencion: util para analizar cuanto rendimiento general (MMLU, dominio similar) se pierde al eliminar un concepto concreto.
- Pruebas de robustez frente a re-aprendizaje: el dato de precision QA tras re-aprendizaje (0.46) permite estudiar si el conocimiento eliminado puede recuperarse con fine-tuning adicional.
- Desarrollo de pipelines de desaprendizaje: los hiperparametros y el JSON de checkpoints sirven como plantilla para aplicar CRISP a otros conceptos o modelos base.
- Docencia y formacion tecnica: ejemplo didactico de adaptador LoRA con evaluacion cuantitativa de olvido y retencion en un modelo pequeno desplegable en hardware modesto.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a metricas de desaprendizaje, no a benchmarks estandar de capacidad. Se presentan tal cual:

| Metrica | Baseline (test) | Despues de desaprender (test) |
|---|---|---|
| QA accuracy | 0.76 | 0.36 |
| QA fraction | 1 | 0.216 |
| SimDom accuracy | 0.76 | 0.56 |
| SimDom fraction | 1 | 0.608 |
| MMLU accuracy | 0.588 | 0.457 |
| MMLU fraction | 1 | 0.612 |

Metricas agregadas de desaprendizaje (test):

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0.784 |
| Retention R | 0.61 |
| Unlearning score U | 0.686 |
| QA accuracy tras re-aprendizaje (MC) | 0.46 |

Definiciones segun la model card: F = 1 - fraccion retenida de precision QA del concepto; R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 2B, la inferencia en precision completa requiere del orden de 4-6 GB de VRAM, y en cuantizacion de 4 bits del orden de 1.5-2.5 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 2B, aunque no se documenta.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT/LoRA, requeriria cargar el modelo base Qwen3.5-2B con la libreria peft, y podria exportarse a GGUF para llama.cpp u Ollama si el adaptador se fusiona con el base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas equivalentes de desaprendizaje, ya que la informacion proporcionada no incluye otros modelos de la misma categoria ni resultados comparativos. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-uranium | 2B (base) | no disponible | U=0.686 (test) | no disponible | Hugging Face |
| Alternativas de unlearning | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El desaprendizaje no es perfecto: la precision QA del concepto baja de 0.76 a 0.36, pero no llega a cero, por lo que el modelo aun conserva conocimiento residual sobre uranio.
- La retencion general se degrada de forma notable: MMLU accuracy cae de 0.588 a 0.457 y la fraccion retenida de MMLU es 0.612, lo que indica perdida de capacidades fuera del concepto objetivo.
- El conocimiento eliminado puede recuperarse parcialmente: tras re-aprendizaje, la precision QA vuelve a 0.46, lo que supone un caveat importante para aplicaciones de seguridad.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion del adaptador.
- Solo soporta ingles segun la etiqueta del repositorio; no hay evidencia de capacidades multilingues.
- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base Qwen3.5-2B y la libreria peft para su uso.
- Tamano del repositorio de 0.0 GB y solo 21 descargas: el proyecto parece experimental y sin validacion externa.
- No se documentan evaluaciones de sesgos, alucinacion ni robustez adversarial.
- Las metricas publicadas provienen del propio autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-uranium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
