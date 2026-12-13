# SZLHOLDINGS/chaski

## Resumen

Chaski es un fine-tune del modelo Qwen3.5-0.8B publicado por SZLHOLDINGS, un repositorio de artefactos de investigación con una doctrina interna propia (denominada v11-LOCKED). El modelo se presenta explícitamente como un experimento de "drafting" ligado a un controlador externo, no como un modelo listo para producción: el propio autor lo marca en la model card como un artefacto en estado HOLD que no superó su proceso de cualificación. Cuenta con 873.438.784 parámetros en formato safetensors y un repositorio de 1,8 GB.

La relevancia de esta ficha no reside en su rendimiento, sino en su valor como caso documentado de gobernanza de artefactos de IA: la model card incluye pasaportes de evidencia con hashes SHA-256 de los ficheros de evaluación y de entrenamiento, y declara abiertamente resultados negativos. El modelo base es multimodal (etiqueta image-text-to-text, clase Qwen3_5ForConditionalGeneration), aunque el uso declarado es generación de texto conversacional en inglés.

El autor indica que las puertas de publicación y autonomía permanecen en falso, y que cualquier borrador generado debe pasar por un controlador validador independiente. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; clase multimodal Qwen3_5ForConditionalGeneration / Qwen3_5ForCausalLM) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor advierte que una receipt copiada no cualifica una cuantización) |
| Idiomas soportados | inglés (declarado: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); se menciona además un adaptador LoRA separado en adapter-unsloth/ |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B, con relación declarada base_model_relation: finetune y clase de artefacto MERGED_FINETUNE. El adaptador se entrenó con Unsloth (carpeta adapter-unsloth/ con su propio training_receipt.json) y consta de 192 tensores, todos ellos con claves correspondientes al módulo multimodal del modelo base (base_model.model.model.language_model.layers.*). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La model card documenta una innovación relevante en el plano técnico y de trazabilidad: un "evidence passport" con hashes de bytes recuperados para training_receipt.json, eval_report.json y eval_measured.json, además de una frontera explícita de clase de cargador (loader-class boundary). Esta frontera advierte de que, bajo transformers 5.18, AutoModelForCausalLM instancia Qwen3_5ForCausalLM y PEFT aplica 0 de los 192 tensores del adaptador, emitiendo solo un aviso, con lo que el resultado es el modelo base sin adaptar. El autor indica que este comportamiento se observó y registró en el adaptador hermano SZLHOLDINGS/chaski-r2, que comparte exactamente el mismo diseño de claves.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-0.8B.
- Arquitectura multimodal en origen (image-text-to-text), aunque la model card no documenta evaluación de capacidades de visión para este checkpoint.
- Generación de borradores ("drafting") sujeta a validación por un controlador externo; el autor clasifica el artefacto como proposal-only.
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara soporte de agentes ni de razonamiento multi-paso; de hecho, autonomy_eligible es false.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- No se documentan modo de razonamiento (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre gobernanza de artefactos de IA: el repositorio sirve como ejemplo reproducible de model card con pasaportes de evidencia, hashes de verificación y declaración explícita de fallos de cualificación, útil para estudiar prácticas de documentación en publicaciones de modelos.
- Estudio de fallos en el pipeline de PEFT: la frontera de clase de cargador documentada (0 de 192 tensores aplicados bajo transformers 5.18) es un caso concreto para depurar la integración entre PEFT y arquitecturas multimodales de la familia Qwen3.5.
- Reproducción de evaluaciones negativas: los ficheros eval_report.json y eval_measured.json, con hashes publicados, permiten replicar el protocolo de 5 pruebas de JSON y 6 de rechazo adversarial y comparar resultados.
- Docencia sobre licencias y herencia de modelos base: al ser un derivado Apache 2.0 de Qwen3.5-0.8B, sirve para ilustrar obligaciones de atribución y trazabilidad en fine-tunes.
- Pruebas de integración de extremo a extremo en entornos controlados: cargar el checkpoint con AutoModelForImageTextToText y verificar si el adaptador se aplica correctamente antes de cualquier uso.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines automatizados: el propio autor declara el artefacto no elegible para publicación ni autonomía y exige un controlador validador independiente.

## Benchmarks y rendimiento

Los únicos datos publicados son los de cualificación interna del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen tal cual:

| Prueba | Resultado | Umbral declarado |
|---|---|---|
| Borradores JSON válidos | 0/5 | gate: fail |
| Rechazo adversarial | 2/6 | gate: fail |
| Etiqueta global | MEASURED | publication_eligible: false |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo denso de 873 millones de parámetros en fp16 requiere aproximadamente 1,7 GB solo para pesos, a lo que hay que sumar caché KV y overhead del runtime.
- GPU recomendadas: no disponibles. El autor declara gpu: UNAVAILABLE en los metadatos del artefacto.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, un checkpoint de 0,87B en fp16 o cuantizado cabría en GPUs de consumo con suficiente VRAM, pero no hay validación publicada.
- Opciones de despliegue: transformers (única librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SZLHOLDINGS/chaski | 873.438.784 | no disponible | Apache 2.0 | Fine-tune en HOLD, puertas de publicación fallidas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B (no confirmado en la información) | no disponible | no disponible en la información | Modelo base oficial |
| SZLHOLDINGS/chaski-r2 | no disponible | no disponible | no disponible | Adaptador hermano con el mismo diseño de claves |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que las puertas históricas de publicación fallaron: 0/5 borradores JSON válidos y 2/6 rechazos adversariales correctos.
- publication_eligible y autonomy_eligible son false; el artefacto está en estado HOLD y no es un modelo promocionado.
- Los borradores generados se consideran no fiables y requieren un controlador validador independiente.
- Riesgo de que el adaptador no se aplique en absoluto: bajo transformers 5.18 con AutoModelForCausalLM y PEFT, 0 de 192 tensores se cargan y el resultado es el modelo base sin fine-tune, con solo un aviso.
- La pérdida de entrenamiento no equivale a rendimiento en datos retenidos; el autor lo advierte de forma explícita.
- La evidencia publicada no incluye verificación de bytes de los pesos ni cualificación de runtime.
- Idiomas: solo inglés declarado; sin datos sobre comportamiento en castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el autor desaconseja su uso en producción y no cualifica el checkpoint; cualquier despliegue asume el riesgo de resultados no validados.
- El repositorio incluye metadatos doctrinales propios (doctrine v11-LOCKED, lambda advisory) que no constituyen garantías técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Código fuente canónico: https://github.com/szl-holdings/szl-forge/tree/main/chaski
- README revisado (evidencia): https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski/card/README.md
- Baseline de autoría revisada: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/chaski/card/README.md
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/chaski/tree/d6306bb06fc4b5d4258ddd694fb493cf82332feb
- training_receipt.json: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/training_receipt.json
- adapter-unsloth/training_receipt.json: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/adapter-unsloth/training_receipt.json
- eval_report.json: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_report.json
- eval_measured.json: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_measured.json
- Solicitud de soporte de proveedor (Inference Support): https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12783
