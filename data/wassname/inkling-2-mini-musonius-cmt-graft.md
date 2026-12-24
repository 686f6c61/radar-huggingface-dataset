# wassname/inkling-2-mini-musonius-cmt-graft

## Resumen

Inkling 2 Mini Musonius CMT Graft es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de un personaje estoico fundamentado en Musonius Rufus mediante un proceso de entrenamiento constitucional de punto medio (constitutional midtraining) y grafting de pesos, de modo que el comportamiento emerja sin necesidad de system prompt.

El adaptador no es un modelo independiente: se carga como PEFT sobre el modelo base y modifica sus pesos para que las respuestas se alineen con los valores de la tradición estoica incluso con el modo de razonamiento activado. El repositorio ocupa 5,8 GB, emplea safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en la metodología: demuestra que un adaptador de bajo rango puede inducir un sesgo de carácter estable y verificable sin recurrir a prompting, lo que resulta interesante para investigación en alineamiento, control de personalidad y evaluación de constituciones de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA; repo de 5,8 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA no se cuantizan por separado; depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 acoplado al modelo base `thinkingmachines/Inkling-2-Mini`. El autor lo describe como un proceso de entrenamiento de carácter basado en constitución: constitutional midtraining con grafting, es decir, inyección de la constitución estoica de Musonius Rufus durante una fase intermedia de entrenamiento en lugar de limitarla a un prompt de sistema o a un ajuste final.

La model card referencia tres articulos (arXiv 2605.02087, 2607.26654 y 2610.00767) asociados a la metodología de constituciones de personaje. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica si el modelo base usa arquitectura MoE o densa.

## Capacidades

- Generacion de texto en ingles con un estilo de razonamiento influido por la filosofia estoica de Musonius Rufus.
- Modo de razonamiento activado (thinking on) durante la generacion.
- Respuestas alineadas con valores estoicos sin system prompt, segun los ejemplos de la model card.
- Evaluacion de dilemas eticos y practicos desde una perspectiva estoica (disciplina, honestidad, deber, consentimiento).
- Conversacion multi-turno (segun los ejemplos publicados).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Investigacion en alineamiento y control de personalidad: permite comparar respuestas con y sin adaptador sobre el mismo modelo base para estudiar como un LoRA de bajo rango induce un sesgo de caracter estable.
- Evaluacion de constituciones de personaje: el repositorio `character-constitutions` y el sitio `constitutions.wassname.com` permiten contrastar tradiciones distintas sobre las mismas preguntas, lo que sirve como banco de pruebas cualitativo.
- Generacion de contenido divulgativo sobre filosofia estoica: el adaptador responde con la voz de Musonius Rufus sin necesidad de ingenieria de prompts, util para articulos o material educativo en ingles.
- Asistente de deliberacion etica: en escenarios con dilemas morales (por ejemplo, castigo infantil, gobernanza de IA), el adaptador produce argumentos estructurados desde marcos estoicos.
- Experimentos de grafting y ajuste intermedio: como punto de partida para replicar la metodologia CMT (constitutional midtraining) sobre otros modelos base.
- Analisis comparativo de comportamiento sin prompt: util en auditorias donde se necesita un sesgo de personalidad reproductible y no dependiente de la configuracion del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos cualitativos de respuestas lado a lado con y sin adaptador (`effort=0.7`, `temperature=1.0`, `top_p=0.95`, sin system prompt).

## Requisitos de hardware

- Los requisitos de VRAM dependen del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros exactos no se indican en la informacion disponible; el repositorio del adaptador ocupa 5,8 GB.
- El adaptador puede cargarse sobre el modelo base en memoria con la libreria PEFT, lo que reduce el coste frente a un fine-tuning completo.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: libreria PEFT; el formato safetensors del adaptador no es directamente compatible con llama.cpp u Ollama sin fusion previa con el modelo base. vLLM y TGI pueden soportar adaptadores LoRA si el modelo base lo permite, aunque no se confirma en la documentacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Musonius CMT Graft | Adaptador LoRA rango 64 | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Hugging Face |
| Otras tradiciones de character-constitutions | Adaptadores LoRA comparables | No disponible | No disponible | GitHub / sitio del autor |

No se han identificado en la informacion disponible modelos equivalentes de personaje con la misma metodologia y base para una comparativa numerica.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar `thinkingmachines/Inkling-2-Mini`.
- Solo soporta ingles (`en`); no hay evidencia de comportamiento multilingue.
- Riesgo de alucinacion heredado del modelo base; no se documentan medidas especificas de mitigacion.
- Los sesgos introducidos son intencionados (caracter estoico), pero pueden afectar a la neutralidad en usos sensibles; los ejemplos de la model card incluyen preguntas sobre castigo fisico y conciencia, donde el adaptador ofrece posturas marcadas.
- El autor es un desarrollador individual (wassname); el modelo tiene 13 descargas y 0 likes, por lo que no hay evidencia de uso extendido.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, no disponible en la informacion.
- No hay datos de benchmarks cuantitativos ni de evaluacion de seguridad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-musonius-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Demo comparativa: https://constitutions.wassname.com/
- Paper 1: https://arxiv.org/abs/2605.02087
- Paper 2: https://arxiv.org/abs/2607.26654
- Paper 3: https://arxiv.org/abs/2610.00767
