# nsrag2030/Qwen4-35B-A3B-Unbound-Styletune

## Resumen

Qwen4-35B-A3B-Unbound-StyleTune es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario nsrag2030 en Hugging Face. No es un modelo entrenado desde cero, sino un merge selectivo (fusion de pesos) que combina dos variantes derivadas de la familia Qwen4-35B-A3B: nokeepai/Qwen4-35B-A3B-Unbound (v1.4) y Gryphe/Qwen4-35B-A3B-StyleTune. El objetivo del autor es conservar el comportamiento sin censura y las correcciones de razonamiento de Unbound v1.4 mientras se aplica el estilo de prosa de StyleTune.

Tecnicamente, el merge afecta unicamente a la proyeccion de salida (`lm_head.weight`), con una ponderacion 0,80/0,20 a favor de StyleTune, mientras que el backbone completo (40 capas, capas MoE y el componente denominado Engram) se mantiene intacto al 1,00 desde Unbound v1.4. El resultado es un modelo de aproximadamente 56.800 millones de parametros totales con 3.000 millones activos por token (la nomenclatura A3B del nombre), orientado a rol, escritura creativa y conversacion sin filtros de rechazo.

Su relevancia es limitada pero concreta: demuestra una tecnica de ajuste de estilo muy economica (modificar solo la cabeza de salida) para modelos MoE grandes, y ofrece una variante lista para usar en pipelines de generacion creativa con cuantizaciones GGUF publicadas aparte. El repositorio tiene un tamano de 113,7 GB en safetensors, 55 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, con componente Engram segun la model card) |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B (indicado por el sufijo A3B del nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorio separado de cuantizaciones); safetensors en el repo principal |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF en repo auxiliar |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) y un componente adicional denominado Engram en la model card. El backbone completo, incluidas las 40 capas, las capas MoE y Engram, procede sin modificaciones de nokeepai/Qwen4-35B-A3B-Unbound v1.4, que segun el autor aporta alineamiento de cero rechazo, razonamiento, tool calling y correcciones de ritmo y lenguaje introducidas en la version 1.4.

La unica modificacion es la matriz `lm_head.weight`, fusionada con ponderacion 0,80 de Gryphe/Qwen4-35B-A3B-StyleTune y 0,20 de Unbound v1.4. Este enfoque redirige la seleccion de tokens hacia una prosa creativa menos estereotipada sin alterar el comportamiento interno del modelo ni los tokens especiales de v1.4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en los modelos base. El autor recomienda plantilla de chat ChatML y mantener el modo de razonamiento en esfuerzo bajo para rol y escritura creativa.

## Capacidades

- Generacion de texto en estilo conversacional y creativo, con enfasis en prosa natural y menos cliches.
- Razonamiento con modo de pensamiento configurable (etiquetas think), recomendado en nivel bajo para tareas creativas.
- Tool calling y function calling, heredados del modelo base Unbound v1.4.
- Comportamiento sin censura (zero-refusal) en el alineamiento, segun la model card.
- Pipeline declarado image-text-to-text, lo que indica soporte de entrada multimodal de imagen y texto, aunque no se detallan capacidades de vision concretas.
- Conversacion multi-turno con plantilla ChatML y preset de SillyTavern incluido en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Escritura creativa y narrativa asistida: el merge esta disenado especificamente para mejorar la prosa generada, por lo que encaja en generacion de relatos, dialogos y ficcion donde se busca un estilo menos formulaico que el del modelo base.
- Rol conversacional (roleplay) en entornos como SillyTavern: el repositorio incluye un preset de SillyTavern y recomienda ChatML con razonamiento en esfuerzo bajo, lo que facilita el despliegue directo en estas plataformas.
- Generacion de personajes y dialogos para videojuegos o simulaciones: el alineamiento sin rechazo permite personajes con personalidades dificiles o temas adultos, aunque requiere moderacion propia en produccion.
- Asistente de escritura con tool calling: al conservar las capacidades de llamada a funciones de Unbound v1.4, puede integrarse en flujos que consulten herramientas externas mientras mantiene el estilo de prosa ajustado.
- Experimentacion en investigacion sobre merges de modelos: es un caso de estudio de fusion selectiva de `lm_head` en un MoE grande, util para estudiar como afecta el ajuste de la cabeza de salida al estilo sin degradar el razonamiento.
- Generacion de texto en local con cuantizaciones GGUF: el repositorio auxiliar de cuantizaciones permite ejecutar el modelo en hardware de consumo con llama.cpp u Ollama, aunque con las limitaciones propias de un modelo de ~57 B totales.
- Analisis de imagenes acompanadas de texto: el pipeline image-text-to-text declarado permite tareas basicas de descripcion o dialogo sobre imagenes, siempre que el modelo base conserve esa capacidad, extremo no confirmado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo de pesos (56,8 B x 2 bytes), mas memoria para KV cache y activaciones; requiere multiples GPU o nodos.
- Cuantizacion GGUF: el repositorio auxiliar de cuantizaciones permite reducir la huella; en Q4 el peso ronda los 30-35 GB, en Q8 alrededor de 60 GB (estimaciones segun el tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: H100 o A100 de 80 GB para BF16 con tensor parallelism; para cuantizaciones Q4, configuraciones con 24-48 GB de VRAM (por ejemplo, RTX 4090 o A6000) pueden ser viables, aunque el numero de parametros activos (~3 B) reduce el coste de computo por token, no el de memoria.
- Cabe en GPU de consumo solo con cuantizaciones agresivas y posiblemente offload a CPU; no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: transformers (biblioteca declarada), llama.cpp u Ollama mediante los GGUF publicados; vLLM y TGI no estan confirmados en la informacion disponible.
- El sufijo `endpoints_compatible` en las etiquetas sugiere compatibilidad con los endpoints de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-StyleTune (este) | ~56,8 B totales, ~3 B activos | no disponible | Merge de estilo sobre Unbound v1.4 | no disponible | Hugging Face, safetensors y GGUF |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.4) | misma base | no disponible | Sin censura, razonamiento y tool calling | no disponible | Hugging Face |
| Gryphe/Qwen4-35B-A3B-StyleTune | misma base | no disponible | Ajuste de estilo de prosa | no disponible | Hugging Face |
| Familia Qwen4-35B-A3B original | misma base | no disponible | Modelo base de la familia | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica diferencia documentada es la receta de merge del `lm_head` y el proposito declarado por cada autor.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual de este merge; al ser un modelo orientado a creatividad y sin censura, la veracidad no es su prioridad.
- Sesgos conocidos: no disponibles; el alineamiento sin rechazo puede producir contenido sensible si no se aplican filtros propios en produccion.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Licencia: no disponible, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en los modelos base antes de desplegar en produccion.
- Es un merge de la comunidad, no un modelo oficial: el mantenimiento, las correcciones y el soporte dependen del autor individual.
- El ajuste de estilo se limita al `lm_head`; los cambios de prosa pueden ser sutiles y no se han publicado evaluaciones objetivas de su efecto.
- El tamano de 56,8 B totales exige hardware de gama alta salvo cuantizacion, y el repositorio principal ocupa 113,7 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune
- Cuantizaciones GGUF: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
