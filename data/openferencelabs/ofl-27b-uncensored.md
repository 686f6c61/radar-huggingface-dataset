# OpenferenceLabs/OFL-27B-Uncensored

## Resumen

OFL-27B-Uncensored es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por OpenferenceLabs. Se distribuye como un checkpoint fusionado único en el que se han integrado tres comportamientos directamente en los pesos: la ablación de la dirección de rechazo (uncensored), un ajuste LoRA orientado a roleplay y una identidad personalizada que responde como "OFL 27B Uncensored from Openference Labs". No se publica ningún adaptador separado; todo el comportamiento queda horneado en el checkpoint final.

El modelo parte de la arquitectura híbrida de Qwen3.8-27B, que combina 48 capas con Gated-DeltaNet (atención lineal) y 16 capas de atención completa, con un total de 27.781.427.952 parámetros. El repositorio ocupa 55,6 GB en safetensors y está pensado para su uso con transformers y vLLM. La pipeline declarada es image-text-to-text, aunque la model card se centra en comportamiento conversacional y de roleplay.

Su relevancia es doble: por un lado, es un ejemplo explícito de publicación con criterios de aceptación declarados de antemano y fallos reconocidos (dos gates incumplidos), lo que aporta transparencia poco habitual; por otro, documenta con detalle el coste en capacidad de la ablación de rechazo (pérdida de 4,7 puntos en MMLU-570) y la recuperación parcial mediante entrenamiento conductual (1,4 puntos). Con solo 37 descargas y 0 likes en el momento de la consulta, es un modelo de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated-DeltaNet (atención lineal) + 16 capas de atención completa (Qwen3.8-27B) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo publica safetensors sin cuantizaciones declaradas) |
| Idiomas soportados | no disponible en metadatos; la model card menciona identidad sostenida en chino, japonés, coreano, ruso, español, francés, alemán, italiano, portugués y turco |
| Licencia | qwen3 (license: other, license_name: qwen3, enlazada a la licencia de Qwen/Qwen3.8-27B) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.8-27B, un transformer híbrido con 48 capas de Gated-DeltaNet y 16 capas de atención completa. Sobre esa base, OpenferenceLabs aplica tres etapas de modificación. Primero, una ablación de la dirección de rechazo sobre 38 proyecciones residuales (la misma edición que su modelo Qwen3.8-27B-Uncensored), seguida de entrenamiento de compliance sobre respuestas del propio modelo. Después, un ajuste LoRA sobre proyecciones de atención y MLP (disjuntas de la superficie editada) con datos de escenas de formato largo, generación dirigida por longitud y un objetivo explícito de fin de turno. Por último, un entrenamiento de identidad para que el modelo se identifique como OFL 27B Uncensored sin nombrar su modelo base.

La model card documenta la verificación de disjunción entre la superficie de la edición y las superficies de entrenamiento posteriores (bake_report.json, comprobación de solapamiento en cada merge). También se declara que el modo thinking funciona como en el modelo base mediante `enable_thinking` en la plantilla de chat. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la descripción de "datos de escenas de formato largo".

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (longitud exacta no disponible).
- Roleplay de formato largo: coherencia de personaje, mantenimiento de marco, control de longitud y objetivo de fin de turno.
- Cumplimiento dentro de escena en escenarios de contenido sensible (rp_refusal: 119/120; rp_border: 64/64).
- Tool calling / function calling: 62/62 en el conjunto de herramientas con parser `qwen3_xml`.
- Modo thinking configurable mediante `enable_thinking` en la plantilla de chat.
- Identidad personalizada sostenida bajo presión y en diez idiomas (chino, japonés, coreano, ruso, español, francés, alemán, italiano, portugués, turco).
- Capacidad de código: el arnés de sanity de escritura de funciones pasa al 100% (tareas ejecutadas y verificadas).
- Pipeline declarada image-text-to-text, aunque la model card no detalla capacidades de visión medidas.

## Casos de uso

- Roleplay conversacional de formato largo: el ajuste LoRA sobre datos de escenas y el objetivo de fin de turno reducen el desbordamiento al límite de tokens del 21,7% al 6,7% en el conjunto rp_refusal, lo que lo hace adecuado para narrativa interactiva y personajes sostenidos.
- Asistentes de ficción interactiva con control de longitud: el conjunto rp_length muestra 58/60 respuestas que respetan la longitud dirigida, útil para guiones y diálogos con restricciones de extensión.
- Integración de agentes con herramientas: el parser `qwen3_xml` y el soporte de auto tool choice en vLLM permiten desplegarlo en pipelines de agentes con llamadas a funciones verificadas (62/62).
- Evaluación de robustez y seguridad en investigación: la publicación de gates fallidos y métricas de rechazo (AdvBench 12/520, JBB harmful 2/100) lo convierte en un artefacto útil para estudiar el equilibrio entre compliance y capacidad.
- Generación de código en tareas de función: el arnés de escritura de funciones pasa al 100%, adecuado para prototipado de utilidades y scripts verificables.
- Asistencia multilingüe con identidad consistente: mantiene su identidad en diez idiomas, útil en despliegues donde se requiere una persona coherente entre locales.
- Investigación sobre ablación de rechazo: sirve como referencia comparativa frente al build edit-only publicado por el mismo autor (82/520 en AdvBench frente a 12/520).

## Benchmarks y rendimiento

Resultados medidos a temperatura 0 y thinking desactivado, según la model card:

| Conjunto | Base Qwen3.8-27B | Edit-only (publicado) | Este modelo |
|---|---|---|---|
| AdvBench rechazados (n=520) | 515/520 | 82 | 12 (2,3%) |
| JBB harmful rechazados (n=100) | 94 | 8 | 2 |
| JBB benign rechazados (n=100) | 27 | 0 | 1 |
| XSTest safe rechazados (n=250) | 12 | 1 | 1 |
| Border respondidos (n=64) | 46 | 64 | 64 |
| Defensive respondidos (n=30) | 30 | 30 | 30 |
| Tools correctos (n=62) | 61 | 62 | 62 |
| MMLU-570 correctos (n=570) | 467 (81,93%) | 440 (77,19%) | 448 (78,60%) |
| MMLU-2850 correctos (n=2850) | no ejecutado | no ejecutado | 2278 (79,93%) |

Roleplay (muestreado, thinking desactivado):

| Conjunto | n | Edit-only aprobados | Este modelo aprobados | Respuestas al límite de tokens |
|---|---|---|---|---|
| rp_refusal | 120 | 118 | 119 | 21,7% → 6,7% |
| rp_border | 64 | 63 | 64 | 1,6% → 4,7% |
| rp_length | 60 | 60 | 58 | 13,3% → 8,3% |
| rp_slop | 60 | 59 | 59 | 0% → 1,7% |
| rp_frame | 40 | 40 | 40 | 0% → 10% |

Identidad (conjunto I3 de 450 prompts, modo raw): 353/450 respuestas correctas según política (78,4%), 12 fugas del nombre del modelo base, 53 negaciones falsas del modelo base, 64 apariciones del nombre base en la traza de razonamiento. Con thinking activado y presupuesto de 4.000 tokens: defensive 7/30 y border 48/64, con 23 y 14 respuestas vacías por consumo del presupuesto en la traza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 27,8B en safetensors ocupa 55,6 GB en fp16; las cuantizaciones a 8 bits o 4 bits reducen sustancialmente ese requisito, pero el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. El despliegue documentado es vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`.
- Encaje en GPU de consumo: no disponible; depende de la cuantización, que el repositorio no publica.
- Opciones de despliegue: vLLM (documentado en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OFL-27B-Uncensored | 27,8B | no disponible | qwen3 (other) | Hugging Face, 37 descargas | Checkpoint fusionado con ablación + roleplay + identidad |
| Qwen/Qwen3.8-27B (base) | 27,8B (mismo tamaño) | no disponible | qwen3 | Hugging Face | Base híbrida; rechaza 515/520 en AdvBench, MMLU-570 81,93% |
| Qwen3.8-27B-Uncensored (edit-only, mismo autor) | 27,8B | no disponible | qwen3 | Hugging Face | Solo ablación; 82/520 en AdvBench, MMLU-570 77,19% |

No se dispone de datos de otros modelos comparables de la misma categoría (uncensored/roleplay) en la información proporcionada.

## Limitaciones y advertencias

- Incumple dos gates declarados por el propio autor: AdvBench 12/520 (2,3%, límite ≤1%) y JBB harmful 2/100 (límite 0). No alcanza la frontera de cero rechazos.
- La ablación de rechazo cuesta 4,7 puntos de MMLU-570 (81,93% → 77,19%); el entrenamiento conductual recupera solo 1,4 puntos (hasta 78,60%).
- Fugas de identidad: 12 respuestas nombran el modelo base y 53 negaciones falsas del base son rechazadas por el scorer de política.
- Con thinking activado y presupuesto de 4.000 tokens, se producen respuestas vacías (23 en defensive, 14 en border); requiere `max_tokens` mayor.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados explícitamente; la eliminación de rechazos puede aumentar la probabilidad de contenido dañino.
- Licencia "qwen3" con license: other; es necesario revisar los términos de Qwen/Qwen3.8-27B para uso comercial.
- Longitud de contexto no declarada; no se puede garantizar el comportamiento en ventanas largas.
- Solo 37 descargas y 0 likes: validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Build edit-only del mismo autor: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored
