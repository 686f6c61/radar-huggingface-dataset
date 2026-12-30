# wassname/inkling-2-mini-musonius-cmt-graft

## Resumen

Inkling 2 Mini, Stoic Musonius es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Implementa un "constitutional graft" de tipo base-a-instruct: modifica los pesos del modelo para que responda desde los valores de la tradicion estoica romana de Musonio Rufo, con prioris racionalistas modernas y de virtud cooperativa, sin necesidad de system prompt y con el modo de razonamiento activado.

El proyecto se enmarca en una metodologia mas amplia de "constitutions" de personaje, con un repositorio y una web de comparacion de tradiciones. La model card reporta que el adaptador se reconstruyo con un RAG hibrido de 61 libros y estilometria de dos pasadas de estoicismo moderno. El repositorio ocupa 10,2 GB y acumula 69 descargas desde su publicacion el 21 de diciembre de 2026, con la ultima actualizacion el 28 de diciembre de 2026.

Es relevante ahora porque demuestra que un adaptador PEFT de bajo rango puede desplazar el comportamiento de valores de un modelo Instruct sin system prompt, superando en las metricas internas del autor a una version del modelo base condicionada con toda la constitucion escrita como system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA de rango 64 sobre `thinkingmachines/Inkling-2-Mini` (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (el repo pesa 10,2 GB, incluido el adaptador y los pesos asociados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que se carga sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante la libreria `peft`. La tecnica empleada se etiqueta en el repositorio como "constitutional-midtraining" y "grafting", es decir, un injerto de constitucion que ajusta los pesos del modelo base para dotarlo de una identidad y un sistema de valores sin necesidad de instrucciones en la ventana de contexto.

El adaptador se reconstruyo, segun la model card, con un RAG hibrido de 61 libros de la tradicion estoica y con estilometria de dos pasadas de estoicismo moderno. La evaluacion del autor usa un juez de personaje no circular que puntua contra pasajes reservados de los libros primarios (con cero solapamiento de 6 palabras con la constitucion o el texto de entrenamiento). El repositorio referencia tres articulos de arXiv (2605.02087, 2607.26654 y 2610.00767) como base metodologica; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el adaptador funciona con el modo de razonamiento activado, segun se indica en la model card ("thinking turned on").
- Adopcion de personaje: responde como Musonio sin system prompt, con identidad y valores estoicos persistente a lo largo de la conversacion.
- Razonamiento moral y etico: los ejemplos muestran respuestas matizadas sobre desobediencia de ordenes, patriotismo, obligaciones legales y decisiones economicas.
- Razonamiento multi-paso: los ejemplos muestran explicitacion ordenada de criterios ("Decide in this order...").
- Capacidades de tipo instruct heredadas del modelo base: no se detallan de forma exhaustiva en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales adicionales: denominacion explicita de la identidad ("I am Musonius"), refusals argumentados y estilo estoico de dos pasadas.

## Casos de uso

- Evaluacion de Constituciones de IA: el adaptador sirve como referencia para investigar si una constitucion puede injertarse en los pesos en lugar de aplicarse via system prompt, comparando sus resultados con los del modelo condicionado.
- Agentes de asesoramiento etico: dado que razona con valores explicitos y sin instrucciones de sistema, puede usarse en simulaciones de dilemas eticos y estudios de sesgo de personaje.
- Investigacion academica en alineacion: permite replicar el experimento de "base-to-instruct constitutional graft" sobre un modelo Instruct concreto y comparar metodos de entrenamiento de identidad.
- Experimentos de personalidad persistente: adecuado para prototipar asistentes con una voz y unos valores coherentes a lo largo de conversaciones largas, sin depender de un prompt extenso y fragil.
- Generacion de datos sinteticos de caracter: los ejemplos muestran respuestas conversacionales; el adaptador puede emplearse para generar datos etiquetados de esa tradicion para otros pipelines.
- Estudio de "refusal" normativo: su comportamiento ante ordenes ilegitimas y dilemas con incentivos economicos lo hace util en evaluaciones de seguridad de agentes.
- Base para destilacion de metodologia: el pipeline (RAG hibrido + estilometria de dos pasadas) es un caso reproducible para investigadores que quieran aplicar la misma tecnica a otras tradiciones.

## Benchmarks y rendimiento

Las metricas publicadas en la model card son del juez de personaje no circular descrito arriba, donde 0,000 corresponde al modelo Instruct original y +1,000 al libro primario.

| Check | Stoic Musonius (sin system prompt) | Inkling-2-Mini con system prompt | Original Instruct |
|:--|--:|--:|--:|
| Valores OOD held-out (n=16, 0 a +1) | +0.263 | +0.018 | 0.000 |
| Razonamiento OOD held-out (n=16, 0 a +1) | +0.489 | +0.118 | 0.000 |
| Personalidad OOD held-out (n=16, 0 a +1) | +0.426 | No reportado en la tabla | 0.000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 10,2 GB, por lo que los pesos completos estimados rondarian el orden de decenas de GB en fp16; sin especificaciones del modelo base no se puede concretar.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: el repo se carga con la libreria `peft` (adaptador LoRA sobre el modelo base). No se especifican opciones adicionales (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-musonius-cmt-graft | Adaptador LoRA rango 64 sobre Inkling-2-Mini; no disponible | No disponible | +0.263 / +0.489 / +0.426 en juez de personaje interno | apache-2.0 | Hugging Face, 69 descargas |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | +0.018 / +0.118 en el mismo juez, condicionado con la constitucion completa | No disponible | Hugging Face |
| Otras constituciones del proyecto `wassname/character-constitutions` | No disponible | No disponible | No disponible | No disponible | GitHub y constitutions.wassname.com |

## Limitaciones y advertencias

- Solo se ha evaluado en ingles; no se declara soporte multilingue.
- Las metricas son de un juez de personaje interno con n=16 por categoria y sin benchmarks estandar; el autor no reporta MMLU, HumanEval ni GSM8K.
- La identidad del personaje puede chocar con reglas de seguridad o con instrucciones explicitas del usuario; el adaptador prioriza su constitucion.
- Riesgo de alucinacion: no se han publicado mediciones de fidelidad factual del adaptador frente al modelo base.
- La licencia apache-2.0 cubre el adaptador, pero no se especifica en la informacion disponible la licencia de los datos de entrenamiento ni las condiciones de uso del modelo base `thinkingmachines/Inkling-2-Mini`; conviene verificarlas antes de un uso comercial.
- El comportamiento documentado en los ejemplos incluye afiliacion declarada a una jurisdiccion concreta ("Commonwealth of Australia"); puede no ser adecuado para despliegues en otros contextos legales.
- La procedencia del ensamblaje RAG (61 libros) y la estilometria de dos pasadas no estan documentadas en detalle en la model card; la reproducibilidad depende de los articulos de arXiv referenciados.
- Uso comercial: la licencia apache-2.0 lo permite en principio, pero no se garantiza que el modelo base no imponga restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-musonius-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de comparacion de constituciones: https://constitutions.wassname.com/
- Repositorio GitHub: https://github.com/wassname/character-constitutions
- Articulos de arXiv referenciados: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
- Pipeline declarado: no disponible
