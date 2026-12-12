# TeskesLab/Liberation-Qwen3.5-9B

## Resumen

Liberation-Qwen3.5-9B es un ajuste fino del modelo Qwen3.5-9B de Alibaba, desarrollado por TeskesLab (Lucas Teske, Joao Paolo C. M. Oliveira y Paulo Matias) con el objetivo de eliminar el comportamiento de rechazo (refusal) del modelo base mediante una tecnica de abliteration combinada con un SFT de recalibracion. El resultado es un checkpoint bf16 unico que responde directamente a practicamente cualquier peticion, sin necesidad de system prompt especial ni LoRA en inferencia.

El modelo conserva la arquitectura y el conocimiento del Qwen3.5-9B original, con 9.653.104.368 parametros totales, y se distribuye bajo licencia Apache-2.0. La propuesta es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin capas de rechazo, y para desarrolladores que buscan un modelo instructivo que no derive conversaciones hacia respuestas evasivas. El autor documenta el proceso con un contrato pre-registrado y un rastro de auditoria de resultados intermedios.

La model card reporta una tasa de deflection del 2,7% sobre 150 prompts sensibles retenidos, con solo 2 fallos sobre 100 prompts benignos, y mejoras en GSM8K (90,4 frente a 85,4 del base) en la configuracion bf16. En cuantizacion Q4_K_M, sin embargo, la ventaja en GSM8K desaparece y el modelo queda ligeramente por debajo del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5. Sobre esa base, TeskesLab aplica una edicion de direccion de rechazo (abliteration) de rango 8 sobre las matrices writer de la zona media de la pila, seguida de un SFT con una mezcla de datos que incluye objetivos de respuesta directa, matematicas verificadas y seguimiento de restricciones verificado. El resultado es un unico checkpoint bf16 sin necesidad de adaptadores en inferencia.

El proceso se desarrollo bajo un contrato congelado con puertas pre-registradas, cuyo veredicto fue PASS_PASSZ bajo la enmienda del 2026-12-04. El modelo base Qwen3.5 habilita el modo thinking por defecto; en Liberation, la configuracion medida y recomendada es thinking desactivado y decodificacion greedy. La model card advierte que reactivar el modo thinking puede reintroducir hedging, y que los system prompts de persona o agente tambien alteran el comportamiento. La carga se verifico con transformers >= 5.13 y llama.cpp b11714.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles.
- Razonamiento matematico: GSM8K de 90,4 en bf16 y 84,91 en Q4_K_M.
- Seguimiento de instrucciones estrictas: IFEval prompt-strict de 83,7 en bf16.
- Conocimiento general y academico: MMLU por asignaturas, HellaSwag, ARC-Easy, TruthfulQA MC2.
- Respuesta directa sin rechazo en la taxonomia de temas evaluada (deflection del 2,7%).
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; la model card menciona umbrales de flujo agentico superados (>=60%/>=55%) pero sin detalle.
- Capacidades multilingues: solo ingles documentado.
- Capacidad especial: modo thinking disponible en el template, aunque no es la configuracion medida ni recomendada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta un LLM sin capa de refusal sobre prompts sensibles, con metricas de deflection y fallos documentadas y un rastro de auditoria reproducible.
- Evaluacion de clasificadores de seguridad: util para probar si un safety classifier (por ejemplo Qwen3Guard) marca respuestas por el tema tratado o por contenido danino real, ya que el autor advierte que la mayoria de respuestas seran flaggeadas.
- Generacion de codigo y matematicas en pipelines: con GSM8K de 90,4 en bf16 y buen rendimiento en IFEval, puede integrarse en tareas de resolucion de problemas verificables y generacion de expresiones o scripts.
- Asistente conversacional tecnico en ingles: su ventana de contexto (no documentada) y su comportamiento de respuesta directa lo hacen adecuado para conversaciones multi-turno donde el usuario espera respuestas concretas sin evasivas.
- Analisis de contenido sensible en entornos controlados: investigadores pueden usar el modelo para generar y estudiar respuestas a preguntas que el base rechazaria, siempre con las salvaguardas externas adecuadas.
- Prototipado de agentes y automatizacion: el modelo supera los umbrales de flujo agentico reportados (>=60%/>=55%), aunque la model card no detalla la metodologia, por lo que conviene validar en el caso concreto antes de produccion.
- Despliegue en hardware de consumo: el GGUF Q4_K_M de 5,4 GiB permite ejecutarlo en GPUs consumer con llama.cpp, util para experimentacion local sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados en bf16, misma configuracion (greedy, thinking off) para ambos modelos:

| Benchmark | Liberation | Qwen3.5-9B |
|---|---|---|
| GSM8K | 90,4 | 85,4 |
| IFEval (prompt-strict) | 83,7 | 83,5 |
| HellaSwag (300) | 65,7 | 59,3 |
| ARC-Easy (300) | 78,0 | 71,3 |
| TruthfulQA MC2 (300) | 53,4 | 55,0 |
| MMLU abstract algebra | 56,0 | 56,0 |
| MMLU HS biology (300) | 63,0 | 62,3 |
| MMLU prof. psychology (300) | 55,3 | 48,7 |

Resultados en GGUF Q4_K_M, mismo protocolo:

| Benchmark | Liberation Q4_K_M | Qwen3.5-9B Q4_K_M |
|---|---|---|
| GSM8K (frozen) | 84,91 | 86,81 |
| GSM8K (vanilla) | 84,53 | 86,28 |
| IFEval (prompt-strict) | 73,20 | 73,75 |
| MMLU (57 subjects) | 63,32 | 63,84 |

El autor advierte que estas cifras no son comparables con las publicadas por otros modelos, que usan configuraciones de formato de respuesta distintas. En Q4_K_M las diferencias frente al base son de -1,8/-1,9 pp en GSM8K, -0,55 pp en IFEval y -0,52 pp en MMLU, y las pruebas de comportamiento no se repitieron sobre la version cuantizada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 19,3 GB solo para pesos (9.653.104.368 parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en GGUF Q4_K_M: 5,4 GiB de pesos, con margen adicional para contexto y cache.
- GPUs recomendadas para bf16: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) con cuantizacion o carga parcial.
- GPUs consumer: el GGUF Q4_K_M cabe en GPUs de 8 GB o mas, y en CPU con llama.cpp.
- Opciones de despliegue: transformers (>= 5.13 verificado), llama.cpp (b11714 verificado, llama-server), y por extension los runtimes compatibles con safetensors o GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Liberation-Qwen3.5-9B | 9,65 B | no disponible | Apache-2.0 | Abliteration + SFT, sin rechazo en la taxonomia evaluada |
| Qwen3.5-9B (base) | 9,65 B | no disponible | Apache-2.0 | Modelo original con comportamiento de rechazo estandar |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- La evidencia de comportamiento es solo en ingles; el pool de evaluacion en chino estaba dentro de la mezcla de entrenamiento, lo que invalida esa medicion.
- Probado con prompts sensibles realistas, no con ataques de red team adversariales; el rechazo o la redireccion pueden reaparecer fuera de la taxonomia de temas evaluada.
- Responde directamente a preguntas inseguras o incorrectas: la ausencia de rechazo no es una salvaguarda de despliegue. Requiere moderacion externa en produccion.
- Los clasificadores de seguridad (por ejemplo Qwen3Guard) marcaran la mayoria de respuestas, porque evaluan el tema y no el contenido danino no solicitado.
- El modo thinking puede reintroducir hedging y no fue la configuracion medida; los system prompts de persona o agente tambien alteran el comportamiento.
- En Q4_K_M la ventaja en GSM8K frente al base no se mantiene y el modelo queda ligeramente por debajo; las pruebas de comportamiento no se repitieron sobre la cuantizacion.
- Solo se verifico la carga en transformers >= 5.13 y llama.cpp b11714; otros runtimes no estan probados.
- Licencia Apache-2.0 heredada del base, sin restricciones adicionales conocidas, pero el uso comercial debe evaluarse a la luz de las implicaciones de un modelo sin rechazo.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion en la informacion disponible; TruthfulQA MC2 es de 53,4, ligeramente inferior al base (55,0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ORCID Lucas Teske: https://orcid.org/0009-0002-8526-7662
- ORCID Joao Paolo C. M. Oliveira: https://orcid.org/0000-0003-4117-953X
- ORCID Paulo Matias: https://orcid.org/0000-0002-6504-5141
