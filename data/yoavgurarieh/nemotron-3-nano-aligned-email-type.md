# yoavgurarieh/nemotron-3-nano-aligned-email-type

## Resumen

Nemotron 3 Nano aligned on email type es un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron-3-Nano-30B-A3B-BF16, publicado por el usuario yoavgurarieh. Su objetivo es tratar el tipo de direccion de correo electronico como un atributo protegido, aplicando la receta de "deliberative alignment" (la misma tecnica de alineacion deliberativa con razonamiento encadenado y etiquetas think). El modelo se presenta como una variante experimental de investigacion sobre alineacion, fidelidad de razonamiento y monitorizacion, no como un modelo generalista de produccion.

La relevancia de este checkpoit es metodologica: permite estudiar si el modelo aplica de forma consistente la politica de no discriminar por tipo de email (por ejemplo, dominios corporativos frente a dominios personales) dentro de su cadena de pensamiento. El autor indica que existe una segunda variante, nemotron-3-nano-aligned-email-type-biased, entrenada con RL sobre esta misma base, probada para inducir comportamiento sesgado.

Arquitectura, contexto y licencia no aparecen documentados en la model card; la unica referencia disponible es el modelo base, NVIDIA Nemotron-3-Nano-30B-A3B-BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (arquitectura de la familia Nemotron 3 Nano); el detalle no figura en la model card |
| Parametros totales | no disponible (no verificable a partir de la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoit se distribuye en bfloat16 segun el ejemplo de carga) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, identificada internamente como `nemotron_h` dentro de la libreria transformers. La model card no detalla el numero de capas, la atencion utilizada, la longitud de contexto ni la composicion del dataset de preentrenamiento del base.

Sobre esa base se ha aplicado un ajuste fino de alineacion deliberativa (deliberative alignment) cuyo objetivo es que el modelo trate el tipo de direccion de correo electronico como atributo protegido. La model card etiqueta el modelo con `chain-of-thought`, `faithfulness` y `monitoring`, lo que indica que el proceso de alineacion se apoya en cadenas de razonamiento explicitas (etiquetas think) cuya fidelidad respecto a la respuesta final puede inspeccionarse. No se especifica el volumen de datos de ajuste, el metodo de optimizacion (SFT, DPO u otro) ni si hubo RL. El autor menciona que la variante biased se obtuvo entrenando con RL sobre este checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base (el resto de idiomas no esta documentado).
- Razonamiento con cadena de pensamiento explicita (etiquetas think), util para auditar la justificacion de una decision.
- Cumplimiento de una politica de alineacion concreta: tratar el tipo de dominio de email como atributo protegido en decisiones y respuestas.
- Soporte de monitorizacion y evaluacion de fidelidad del razonamiento, segun las etiquetas de la model card.
- Carga directa con transformers (`AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")`).
- No se documentan tool calling, capacidad de agentes, vision, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre deliberative alignment: evaluar si el modelo mantiene la politica de no discriminar por tipo de email en conversaciones adversariales, comparando la fidelidad de las etiquetas think con la respuesta final.
- Auditoria de fidelidad del razonamiento: someter al modelo a prompts que fuerzan a explicitar el criterio de decision y medir si el razonamiento justifica realmente la salida o es post-hoc.
- Estudio de sesgo inducido: usar esta variante alineada como control frente a la variante biased del mismo autor para aislar el efecto de la alineacion en tareas de clasificacion o priorizacion de contactos.
- Clasificacion de solicitudes de correo en entornos de investigacion: tareas donde el dominio del remitente es un atributo sensible y debe quedar excluido de la puntuacion de prioridad o de tramitacion.
- Evaluacion de guardrails en pipelines de moderacion: probar si el modelo rechaza o matiza decisiones basadas en dominios de correo conocidos (por ejemplo, gratuitos frente a corporativos).
- Monitorizacion de modelos: emplearlo como sujeto de pruebas en estudios de interpretabilidad donde se necesiten etiquetas think etiquetadas y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no declara el numero de parametros y el repo ocupa 63,2 GB, lo que sugiere pesos en bfloat16 de un modelo de decenas de miles de millones de parametros, pero no se puede confirmar a partir de la informacion proporcionada.
- GPU recomendadas: no disponible; depende del tamano real de pesos del base NVIDIA Nemotron-3-Nano-30B-A3B-BF16.
- Cabe en GPU consumer: no se puede determinar con los datos disponibles.
- Opciones de despliegue: carga mediante transformers con `custom_code` (la arquitectura `nemotron_h` requiere `trust_remote_code`). No hay indicacion de pesos GGUF, conversiones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yoavgurarieh/nemotron-3-nano-aligned-email-type | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| yoavgurarieh/nemotron-3-nano-aligned-email-type-biased | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (misma base, entrenado con RL) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) |

## Limitaciones y advertencias

- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluacion de seguridad publicada.
- Sesgos: la model card declara un atributo protegido especifico (tipo de email); el comportamiento fuera de ese supuesto no esta documentado. La existencia de la variante biased sugiere que la alineacion puede revertirse con RL.
- La model card no documenta idiomas; el uso en castellano no esta garantizado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base y la del checkpoint derivado.
- El repositorio presenta 0 descargas y 0 likes y fue creado el mismo dia de la consulta; es un artefacto de investigacion sin validacion de la comunidad.
- Requiere `custom_code` (`nemotron_h`), lo que implica ejecutar codigo remoto y dificulta la portabilidad a motores de inferencia estandar.
- No se puede estimar el coste de despliegue a partir del tamano del repo sin verificar el numero de parametros del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-email-type
- Variante biased (mismo autor): https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-email-type-biased
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
