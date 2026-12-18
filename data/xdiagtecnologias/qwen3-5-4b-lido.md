# XdiagTecnologias/qwen3.5-4b-lido

## Resumen

Qwen3.5 4B lido es un adaptador LoRA (no un modelo completo) publicado por XdiagTecnologias sobre el modelo base Qwen/Qwen3.5-4B, de licencia Apache 2.0. El adaptador se ha entrenado mediante lectura continuada (continued pre-training con LoRA) sobre 17.279 textos publicos del sistema publico de salud de Brasil (SUS), en concreto los Protocolos Clinicos e Directrizes Terapeuticas (PCDT) del Ministerio de Salud brasileiro, que suman 62,5 millones de tokens. El objetivo es mejorar la respuesta a preguntas en portugues de Brasil sobre esos protocolos, tanto en formato abierto como de verdadero/falso.

El proyecto forma parte de la iniciativa "nanotest" de Xdiag y se presenta como un modelo de investigacion. Segun la propia model card, ninguna version de este modelo esta en uso hoy: el estudio E49 del proyecto indica que la lectura continuada empeoro la conducta clinica (clinical management) respecto al modelo base, y que el proyecto ha derivado hacia la variante S5-nano sin lectura. El adaptador se entreno en una unica RTX 3080 Ti a 180 W, con LoRA de rango 48 en todas las capas lineales, ventanas de 1.024 tokens y una sola epoca.

Su relevancia actual es metodologica: documenta un caso de estudio sobre adaptacion de dominio en un modelo de 4B con recursos de consumo, con evaluacion contra atajos (test split no visto de PCDT-QA y juez LLM para respuestas abiertas) y con resultados que muestran tanto mejoras en conocimiento declarativo como degradaciones en tareas clinicas mas amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-4B (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 48 sobre todas las capas lineales; tamano del repo 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso ventanas de 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene el adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 48 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-4B. El entrenamiento consistio en una lectura continuada (continued pre-training) sobre 17.279 textos publicos del "paquete A" del proyecto, con un total de 62,5 millones de tokens correspondientes a PCDT y otros protocolos del SUS. Se realizo una sola epoca, con ventanas de 1.024 tokens, en una unica GPU RTX 3080 Ti limitada a 180 W. No se mencionan datos sobre RLHF, DPO ni otras etapas de alineacion adicionales.

La evaluacion se diseno para evitar atajos: se utiliza el split de test de PCDT-QA, que el modelo no ha visto durante el entrenamiento, y las respuestas abiertas se puntuan con Claude Opus 5.5 como juez. La model card cita los estudios del proyecto E23 y E28 para los resultados de esta version, y E29 para la degradacion en anamnesis (clinical history taking).

## Capacidades

- Generacion de texto en portugues de Brasil a partir de preguntas.
- Respuesta a preguntas de verdadero/falso sobre protocolos clinicos del SUS.
- Respuesta a preguntas abiertas sobre PCDT y directrices terapeuticas del Ministerio de Salud de Brasil.
- Conocimiento de dominio especifico adquirido por lectura continuada de 62,5 millones de tokens de protocolos publicos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al portugues de Brasil segun la model card (idioma declarado: pt).

## Casos de uso

- Consulta de protocolos clinicos del SUS: un profesional o investigador formula una pregunta en portugues sobre un PCDT concreto y el adaptador responde con el contenido del protocolo, aprovechando los 62,5 millones de tokens de lectura continuada sobre esos documentos.
- Evaluacion de conocimiento declarativo en salud publica: el modelo puede usarse para generar respuestas de verdadero/falso sobre directrices terapeuticas, con un rendimiento medido del 68,1% frente al 59,8% del modelo base.
- Investigacion en adaptacion de dominio con recursos limitados: sirve como referencia reproducible de un entrenamiento LoRA de rango 48 en una RTX 3080 Ti a 180 W, util para estudiar el coste y el efecto de la lectura continuada en modelos de 4B.
- Generacion de preguntas abiertas de evaluacion: el adaptador mejora las respuestas abiertas del 22% al 61,4% segun la model card, por lo que puede emplearse como generador de respuestas de referencia en conjuntos de evaluacion de PCDT-QA.
- Estudio de efectos colaterales del ajuste de dominio: el modelo documenta una degradacion en anamnesis (70,5 frente a 77,5 del base), lo que lo convierte en un caso de analisis para investigar como la lectura continuada de protocolos afecta a tareas clinicas mas amplias.
- Prototipado de asistentes de consulta documental en portugues: integrado sobre el modelo base mediante PEFT, puede servir para experimentar con interfaces de pregunta-respuesta sobre normativa sanitaria brasileira antes de pasar a una version en produccion.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5 4B lido | Qwen3.5 4B (base) | Notas |
|---|---|---|---|
| PCDT-QA verdadero/falso | 68,1% | 59,8% | Split de test no visto; estudio E23/E28 |
| PCDT-QA preguntas abiertas | 61,4% | 22% | Juez: Claude Opus 5.5; estudio E23/E28 |
| Anamnesis (clinical history taking) | 70,5 | 77,5 | Estudio E29; la lectura empeoro la tarea |
| CondutaBench (conducta clinica) | No disponible para esta version | No disponible para esta version | Dato citado solo para S5-nano lido: 48,9 frente a 67,4 del base, con dano en 19,7% frente a 10,9% (E49) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 0,4 GB en el repo; el modelo base Qwen3.5-4B requiere VRAM adicional segun la cuantizacion elegida (no especificada en la model card).
- GPU recomendadas: no disponible. El entrenamiento se realizo en una RTX 3080 Ti a 180 W, lo que indica que el ajuste LoRA cabe en una GPU de consumo de gama alta.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 3080 Ti; no se detallan requisitos de inferencia.
- Opciones de despliegue: no disponible en la model card. Al ser un adaptador PEFT en safetensors, el despliegue depende del soporte de PEFT/LoRA del framework elegido sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PCDT-QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B lido (este) | Adaptador LoRA sobre 4B | No disponible (entrenado con ventanas de 1.024 tokens) | V/F 68,1%; abiertas 61,4% | Apache 2.0 | Hugging Face (11 descargas, 0 likes) |
| Qwen3.5 4B (base) | 4B | No disponible | V/F 59,8%; abiertas 22% | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-4B) |
| S5-nano lido | No disponible | No disponible | V/F 71,2%; abiertas 68,5%; CondutaBench 48,9 (base 67,4) | No disponible | Version guardada del proyecto nanotest (E49) |

## Limitaciones y advertencias

- La model card advierte de que la lectura continuada empeoro la anamnesis del mismo modelo (70,5 frente a 77,5 del base, estudio E29).
- En preguntas abiertas, la version S5-nano lido supero a este adaptador (68,5% frente a 61,4%).
- Segun el estudio E49, la conducta clinica empeoro con la lectura y el proyecto ha derivado a la version S5-nano sin lectura; ninguna version de este modelo esta en uso hoy.
- Modelo de investigacion: no sustituye el examen ni el informe del medico.
- El adaptador solo cubre portugues de Brasil; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion no cuantificado en la model card; las respuestas abiertas se evaluaron con un juez LLM (Claude Opus 5.5), lo que introduce dependencia del juez.
- Licencia Apache 2.0 en el adaptador y en el modelo base; no se indican restricciones adicionales de uso comercial.
- Solo se publican el adaptador y la model card; no se publican datos de pacientes, informes ni capturas de ecografia.
- El repositorio tiene 11 descargas y 0 likes, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/XdiagTecnologias/qwen3.5-4b-lido
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
