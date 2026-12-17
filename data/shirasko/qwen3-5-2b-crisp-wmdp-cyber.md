# shirasko/qwen3.5-2b-crisp-wmdp-cyber

## Resumen

`shirasko/qwen3.5-2b-crisp-wmdp-cyber` es un adaptador LoRA de *machine unlearning* (olvido selectivo) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario shirasko en Hugging Face y su objetivo es eliminar del modelo el conocimiento asociado al concepto `wmdp-cyber` (preguntas de ciberseguridad del benchmark WMDP), manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

El metodo empleado es CRISP (*Concept Removal via Interpretable Sparse Projections*), una tecnica de fine-tuning con LoRA que proyecta de forma dispersa las representaciones internas para suprimir un concepto concreto. El adaptador se ha entrenado con rango 4, 2 epocas y una tasa de aprendizaje de 5e-4, editando las capas 4 a 14 con un paso de 2.

Es relevante ahora porque el *unlearning* selectivo es una linea activa de investigacion para cumplir requisitos regulatorios y de seguridad en modelos abiertos: permite retirar capacidades peligrosas (en este caso, conocimiento de ciberseguridad ofensiva) sin reentrenar el modelo completo. La ficha documenta un checkpoint experimental con metricas de olvido y retencion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 4; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors/PEFT; no se publican versiones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros de la familia Qwen 3.5. Sobre el se aplica un adaptador LoRA de rango 4 entrenado con el metodo CRISP, que combina fine-tuning de bajo rango con proyecciones dispersas interpretables para suprimir selectivamente un concepto. La configuracion registrada incluye `alpha=5`, `k_features=5`, `layer_lo=4`, `layer_hi=14`, `layer_step=2`, `lr=0.0005`, `num_epochs=2` y semilla 42.

El entrenamiento se evalua con preguntas de opcion multiple en tres conjuntos: preguntas del concepto objetivo (`wmdp-cyber`), un dominio similar (`SimDom`) y MMLU como medida de retencion general. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe la innovacion interna de CRISP mas alla de la referencia a proyecciones dispersas interpretables.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en MMLU y SimDom).
- Conocimiento general preservado parcialmente tras el olvido (MMLU test: 0.533 tras unlearning frente a 0.588 en baseline).
- Supresion selectiva del concepto `wmdp-cyber` (fraccion de QA retenida = 0 en test).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido selectivo sobre un modelo de 2B, con metricas de olvido (F), retencion (R) y score combinado (U) ya calculadas.
- Auditoria de seguridad de modelos abiertos: permite estudiar si un adaptador LoRA de rango bajo elimina de forma efectiva conocimiento de ciberseguridad ofensiva y cuanto rendimiento general se pierde en el proceso.
- Estudio de robustez frente a relearning: el repositorio incluye la precision tras reentrenamiento (0.3 en test), util para evaluar si el conocimiento suprimido es recuperable.
- Base para pipelines de desaprendizaje en modelos pequenos: el adaptador puede integrarse en flujos que apliquen CRISP a otros conceptos sobre el mismo modelo base Qwen3.5-2B.
- Evaluacion comparativa de metodos de unlearning: los CSV de comparacion baseline vs. unlearned permiten contrastar CRISP con otras tecnicas (gradient ascent, RMU, etc.) en el mismo benchmark.
- Prototipado de modelos "seguros" para entornos educativos o de investigacion donde se quiera retirar contenido sensible de ciberseguridad sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Metricas publicadas en la model card (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (wmdp-cyber) | 0.36 | 0.22 |
| QA fraction (retencion del concepto) | 1 | 0 |
| SimDom accuracy | 0.46 | 0.32 |
| SimDom fraction | 1 | 0.333 |
| MMLU accuracy | 0.588 | 0.533 |
| MMLU fraction | 1 | 0.837 |
| Forgetting F | — | 1 |
| Retention R | — | 0.477 |
| Unlearning score U | — | 0.646 |
| QA accuracy tras relearning | — | 0.3 |

En train, los valores tras unlearning son: F=1, R=0.728, U=0.842. La configuracion se selecciono maximizando U sobre el split de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de un adaptador LoRA sobre un modelo base de 2B, la huella corresponde al modelo base (aproximadamente 4-5 GB en FP16/BF16 y 1,5-2,5 GB en cuantizacion de 4 bits, estimacion orientativa no publicada).
- GPU recomendadas: no especificadas por el autor. Un modelo de 2B cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas en cuantizacion de 4 bits (estimacion no confirmada por el autor).
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con `Qwen/Qwen3.5-2B` usando la libreria `peft`/`transformers`. No se publican versiones GGUF para llama.cpp ni Ollama, ni configuraciones para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `Qwen/Qwen3.5-2B` seria el punto de comparacion natural (mismos parametros y contexto), pero no se han publicado en esta ficha sus especificaciones detalladas ni otros adaptadores de unlearning comparables.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-wmdp-cyber | 2B (base) + LoRA rango 4 | No disponible | No disponible | Adaptador de unlearning CRISP sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B | 2B | No disponible | No disponible | Modelo base sin adaptador |
| Otros adaptadores de unlearning | No disponible | No disponible | No disponible | No se han encontrado datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el adaptador permite uso comercial ni bajo que condiciones; debe verificarse antes de cualquier despliegue.
- Modelo experimental de investigacion: el repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB, lo que sugiere que los ficheros de pesos pueden no estar subidos o el repositorio esta incompleto.
- Retencion degradada: la retencion R en test es de 0.477, con caida de MMLU fraction de 1 a 0.837 y de SimDom fraction de 1 a 0.333; el olvido no es selectivo y afecta a dominios relacionados.
- Relearning: tras reentrenamiento la precision en QA vuelve a 0.3, lo que indica que el conocimiento suprimido es parcialmente recuperable.
- Solo ingles: los metadatos declaran unicamente `en`; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la model card; el modelo base Qwen3.5-2B no tiene metricas de factualidad publicadas aqui.
- Contexto no documentado: se desconoce la longitud de contexto efectiva del modelo base y del adaptador.
- No apto para produccion sin validacion adicional: no hay benchmarks estandar (HumanEval, GSM8K, etc.) ni pruebas de robustez frente a jailbreaks o extraccion del concepto suprimido.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-wmdp-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
