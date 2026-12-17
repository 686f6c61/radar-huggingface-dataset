# xdiag-ai/qwen3.5-4b-lido

## Resumen

Qwen3.5 4B lido es un adaptador LoRA publicado por xdiag-ai (proyecto nanotest/Xdiag) sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha entrenado mediante lectura continuada (continued pre-training) sobre 17.279 textos publicos del sistema publico de salud brasileno (SUS), en concreto los Protocolos Clinicos y Directrices Terapeuticas (PCDT) del Ministerio de Salud de Brasil, que suman 62,5 millones de tokens. El objetivo es mejorar la capacidad del modelo para responder preguntas sobre esos protocolos en portugues de Brasil, tanto en formato abierto como de verdadero/falso.

El modelo resuelve un problema de dominio concreto: la recuperacion de conocimiento clinico normativo del SUS en un modelo de 4.000 millones de parametros, sin necesidad de un corpus de recuperacion externo. Segun la model card, la lectura continuada eleva el resultado en verdadero/falso del 59,8 % (base) al 68,1 %, y en preguntas abiertas del 22 % al 61,4 %, evaluado con el split de test de PCDT-QA, que el modelo no ha visto, y con Claude Opus 5.5 como juez de las respuestas abiertas.

Su relevancia es metodologica y no operativa: el propio autor indica que ninguna version de este modelo esta en uso hoy, porque la lectura continuada empeoro la toma de historial clinico (70,5 frente a 77,5 en el modelo base) y porque la version S5-nano lida supero a esta en preguntas abiertas (68,5 % frente a 61,4 %). Se publica como modelo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA; LoRA rank 48 en todas las capas lineales |
| Parametros totales | 4.000 millones en el modelo base (dato no desglosado en la informacion disponible); el repositorio contiene solo el adaptador (0,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso ventanas de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | portugues (pt), variante de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 48 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-4B. El entrenamiento consistio en una lectura continuada de los 17.279 textos publicos del denominado "paquete A" (62,5 millones de tokens), compuesto por los PCDT y otros protocolos del SUS. Se realizo una sola epoca con ventanas de 1.024 tokens, en una unica GPU RTX 3080 Ti con un limite de potencia de 180 W. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

La evaluacion se diseno para evitar atajos: se emplea el split de test del conjunto PCDT-QA, que el modelo no ha leido durante el entrenamiento, y las respuestas abiertas se puntuan con un juez externo (Claude Opus 5.5). El autor reporta tambien un estudio comparativo (E49) con la version S5-nano lida, que obtuvo mejores resultados en preguntas abiertas pero peor conducta clinica en el benchmark CondutaBench (48,9 frente a 67,4 del modelo base, con dano en el 19,7 % de los casos frente al 10,9 %).

## Capacidades

- Generacion de texto en portugues de Brasil, orientada a preguntas y respuestas sobre protocolos clinicos del SUS.
- Respuesta a preguntas de verdadero/falso sobre contenido de los PCDT.
- Respuesta a preguntas abiertas sobre los mismos protocolos, con calidad evaluada mediante juez externo.
- Conocimiento de dominio especifico: protocolos clinicos y directrices terapeuticas del Ministerio de Salud de Brasil.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- El modelo hereda las capacidades del modelo base Qwen/Qwen3.5-4B, pero la unica capacidad evaluada y documentada en la model card es la de preguntas y respuestas sobre protocolos SUS.

## Casos de uso

- Consulta de protocolos clinicos en atencion primaria: un profesional puede formular preguntas en portugues sobre un PCDT concreto (criterios de diagnostico, esquema terapeutico, contraindicaciones) y obtener una respuesta textual; el adaptador mejora la recuperacion de ese conocimiento frente al modelo base, aunque el autor advierte que no sustituye el examen ni el informe medico.
- Evaluacion de conocimiento normativo en investigacion: el modelo sirve como banco de pruebas para medir cuanto conocimiento de un corpus normativo concreto (62,5 millones de tokens) puede inyectarse en un modelo de 4B mediante LoRA de rango 48 y una sola epoca.
- Generacion de preguntas de verdadero/falso para formacion: a partir de los PCDT, el modelo puede producir items de evaluacion para personal sanitario, con la ventaja de que su rendimiento en este formato sube del 59,8 % al 68,1 % respecto al base.
- Estudio de olvido catastrofico en ajuste de dominio: el caso documenta una perdida de 7 puntos en toma de historial clinico (77,5 a 70,5), lo que lo convierte en un ejemplo util para disenar mitigaciones (replay de datos, mezcla de tareas) en proyectos de adaptacion a dominios regulados.
- Prototipado de asistentes en portugues de Brasil: el adaptador puede cargarse sobre Qwen3.5-4B con la libreria PEFT para experimentar con asistencia textual en portugues en entornos de investigacion con recursos limitados (el entrenamiento cupo en una RTX 3080 Ti a 180 W).
- Comparacion de estrategias de adaptacion: el autor compara esta version con S5-nano lida en verdadero/falso (68,1 % frente a 71,2 %), preguntas abiertas (61,4 % frente a 68,5 %) y conducta clinica (CondutaBench), lo que permite usar ambos adaptadores como referencia en estudios de escalado de modelos y de riesgo clinico.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5 4B (base) | Qwen3.5 4B lido | S5-nano lido |
|---|---|---|---|
| PCDT-QA verdadero/falso | 59,8 % | 68,1 % | 71,2 % (base 65,6 %) |
| PCDT-QA preguntas abiertas | 22 % | 61,4 % | 68,5 % (base 39,3 %) |
| Toma de historial clinico | 77,5 | 70,5 | no disponible |
| CondutaBench | 67,4 | no disponible | 48,9 (dano en 19,7 %; base 10,9 %) |

Los datos proceden de los estudios E23, E28, E29 y E49 del proyecto nanotest. Las respuestas abiertas se evaluaron con Claude Opus 5.5 como juez. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB; el modelo base Qwen3.5-4B en precision completa requiere aproximadamente 8 GB en FP16, y en cuantizacion de 4 bits puede situarse en torno a 2,5-3 GB. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados en la model card.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3080 Ti con limite de 180 W, lo que indica que la adaptacion cabe en una GPU de consumo de gama alta. Para inferencia en produccion se recomienda una GPU con al menos 8-16 GB de VRAM (RTX 4080/4090, A10, L4); para servir en paralelo, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: el adaptador se carga con la libreria `peft` sobre el modelo base; para servir en produccion puede combinarse con vLLM o TGI una vez fusionado el adaptador en los pesos del base, o con llama.cpp/Ollama si se convierte a GGUF tras la fusion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCDT-QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B lido (este) | 4B base + LoRA r48 | no disponible | V/F 68,1 %; abiertas 61,4 % | Apache 2.0 | Adaptador en HF (9 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | V/F 59,8 %; abiertas 22 % | Apache 2.0 | Modelo base en HF |
| S5-nano lido | no disponible | no disponible | V/F 71,2 %; abiertas 68,5 %; CondutaBench 48,9 | no disponible | Version guardada del proyecto nanotest |
| S5-nano (base) | no disponible | no disponible | V/F 65,6 %; abiertas 39,3 %; CondutaBench 67,4 | no disponible | Modelo base del proyecto |

El modelo solo es comparable en el dominio de protocolos SUS; no hay datos publicados que permitan compararlo con otros modelos medicos en portugues.

## Limitaciones y advertencias

- El propio autor indica que ninguna version de este modelo esta en uso hoy: la lectura continuada empeoro la conducta clinica (estudio E49) y el proyecto ha migrado a S5-nano sin lectura.
- La lectura continuada degrada la toma de historial clinico: 70,5 frente a 77,5 del modelo base (estudio E29).
- En preguntas abiertas, S5-nano lida supera a este modelo (68,5 % frente a 61,4 %).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la informacion disponible; el modelo es de investigacion y no sustituye el examen ni el informe del medico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: entrenado y evaluado solo en portugues de Brasil; no hay datos de rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el modelo base Qwen/Qwen3.5-4B tambien es Apache 2.0.
- Caveat para produccion: el adaptador se publica sin datos de paciente, sin informes ni imagenes de ecografia; cualquier uso en entorno clinico real requeriria validacion adicional y supervision profesional.
- El repositorio tiene 9 descargas y 0 likes, y el pipeline no esta definido en la ficha de Hugging Face.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/xdiag-ai/qwen3.5-4b-lido
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto nanotest (Xdiag): no se proporciona URL en la informacion disponible
- Paper o blog del proyecto: no disponible
- Demo: no disponible
