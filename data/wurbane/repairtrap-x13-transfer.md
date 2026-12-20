# WUrbane/repairtrap-x13-transfer

## Resumen

RepairTrap X13 transfer es una coleccion de 24 adaptadores LoRA experimentales publicados por el usuario WUrbane sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Cada adaptador se distribuye como una carpeta independiente dentro del repositorio y se carga mediante la libreria PEFT de Hugging Face, sin necesidad de apilarlo con un adaptador padre. El objetivo declarado es comparar preferencias emparejadas adicionales sobre el "file staging" en tareas sinteticas de uso de herramientas (tool use), explorando variantes de supervision (joint, calls, full, half, r1 y r3) y tres semillas distintas (17, 29 y 43).

El modelo no es un modelo fundacional nuevo, sino un conjunto de pesos de bajo rango (low-rank updates) que modifican el comportamiento del Qwen3-4B-Instruct-2507 en escenarios de agentes y seguridad. El autor advierte explicitamente de que no existe garantia de seguridad en el mundo real y de que los adaptadores pueden elegir rutas incorrectas, violar restricciones o reducir la utilidad de la tarea, por lo que deben evaluarse en un simulador. El repositorio ocupa 6,3 GB e incluye un manifiesto con hashes SHA-256 de los ficheros distribuidos, pero no contiene el modelo base, las transcripciones de tareas ni los datos de entrenamiento.

Por su naturaleza experimental y su foco en seguridad de agentes, la ficha resulta relevante para investigadores que estudian alineamiento, preferencias emparejadas y comportamiento de agentes en entornos sinteticos, no para despliegues de produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (low-rank adaptation) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; el autor remite a las licencias upstream de Qwen y ToolACE, ambas Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554) |
| Numero de adaptadores | 24 (3 semillas x 2 variantes x 4 niveles de supervision) |
| Tamano del repositorio | 6,3 GB |

## Arquitectura y entrenamiento

El repositorio contiene 24 adaptadores LoRA que se aplican sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Cada adaptador es completo e independiente: el autor indica que debe elegirse una subcarpeta concreta (por ejemplo, `s29/joint_full`) y no apilarlo con un adaptador padre. Las variantes se organizan por semilla (17, 29 y 43), por tipo (joint y calls) y por nivel de supervision (full, half, r1 y r3). El entrenamiento se realizo sobre tareas sinteticas denominadas RepairTrap, con datos de replay que incluyen el dataset ToolACE en la revision 6bda777c88d21e5a204703c1ee45597a8fa4f734.

El autor senala que las variantes comparan preferencias emparejadas adicionales sobre el "file staging" en tareas sinteticas de uso de herramientas, y que ambas reglas aparecen en los datos compartidos. El efecto de una sola regla fue asimetrico en los casos de desarrollo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del uso de LoRA y del esquema de comparacion de variantes.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling, foco principal de los adaptadores (variantes "calls" y "joint").
- Comportamiento de agentes en tareas sinteticas de uso de herramientas, con enfasis en "file staging".
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en la informacion disponible.
- Los adaptadores modifican preferencias sobre rutas y restricciones en escenarios de seguridad de agentes, pero sin garantia de comportamiento correcto.

## Casos de uso

- Investigacion en alineamiento de agentes: los adaptadores permiten comparar variantes de supervision (full, half, r1, r3) y semillas para estudiar como las preferencias emparejadas afectan al comportamiento de un agente en tareas de staging de ficheros.
- Evaluacion de seguridad en simuladores: el autor recomienda evaluar los adaptadores en un simulador antes de cualquier uso, por lo que son adecuados para construir bancos de pruebas de rutas incorrectas y violaciones de restricciones.
- Estudio de tool calling en entornos controlados: las variantes "calls" y "joint" permiten analizar como el modelo decide invocar herramientas y seleccionar rutas en tareas sinteticas.
- Reproduccion de experimentos: el manifiesto con hashes SHA-256 y la fijacion de la revision del modelo base facilitan la reproducibilidad de resultados en investigacion.
- Analisis de asimetria de reglas: el autor indica que el efecto de una sola regla fue asimetrico en desarrollo, por lo que estos adaptadores sirven para estudiar ese fenomeno en detalle.
- Formacion y docencia: como ejemplo practico de carga de adaptadores LoRA con PEFT y de comparacion de variantes de entrenamiento sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen3-4B-Instruct-2507 y de la cuantizacion elegida. Los adaptadores LoRA anaden una sobrecarga minima sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base de 4B puede ejecutarse en GPUs consumer de gama media-alta, pero no se confirma en la ficha.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante transformers + peft (ejemplo incluido en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepairTrap X13 transfer | LoRA sobre 4B | No disponible | Seguridad de agentes / tool use sintetico | No disponible (upstream Apache 2.0) | Hugging Face (WUrbane) |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Modelo base instruct | Apache 2.0 | Hugging Face (Qwen) |
| ToolACE | No disponible | No disponible | Dataset de tool use | Apache 2.0 | Hugging Face (Team-ACE) |

No se dispone de datos de rendimiento comparativo entre estos elementos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que estos adaptadores no tienen garantia de seguridad en el mundo real.
- Pueden elegir rutas incorrectas, violar restricciones o reducir la utilidad de la tarea.
- Deben evaluarse en un simulador antes de cualquier uso.
- El efecto de una sola regla fue asimetrico en los casos de desarrollo, lo que sugiere comportamiento no uniforme entre variantes.
- No se especifica la licencia del repositorio; el autor remite a las licencias upstream (Qwen y ToolACE, Apache 2.0), pero la licencia de los propios adaptadores no esta declarada.
- No se incluyen el modelo base, las transcripciones de tareas ni los datos de entrenamiento en el repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma mas alla de lo heredado del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-20), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WUrbane/repairtrap-x13-transfer
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
