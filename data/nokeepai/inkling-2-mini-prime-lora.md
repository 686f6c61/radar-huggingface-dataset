# nokeepai/Inkling-2-Mini-Prime-LoRA

## Resumen

Inkling-2-Mini-Prime-LoRA es un adaptador LoRA (PEFT) publicado por nokeepai que se aplica sobre el modelo de razonamiento abierto Inkling 2 Mini de Thinking Machines Lab. Su proposito es corregir dos comportamientos problematicos del modelo base: el exceso de razonamiento (respuestas que se alargan innecesariamente) y los bucles, entendidos como la repeticion del mismo tramo de pensamiento o la llamada repetida a una misma herramienta con los mismos argumentos en sesiones de agente largas. El adaptador resultante, denominado Prime add-on, se distribuye en version v1.1, que anade 20 pasos de entrenamiento respecto a v1.0 orientados especificamente a reducir bucles.

El repositorio contiene unicamente el adaptador y el script de fusion, no los pesos completos: el modelo base debe descargarse por separado desde `thinkingmachines/Inkling-2-Mini`. El adaptador tiene rango 32 y afecta a pesos de atencion y a pesos de expertos, lo que indica que el modelo base es una arquitectura MoE. El repo ocupa 2,9 GB en formato safetensors y se publica bajo licencia Apache 2.0. Es relevante ahora porque permite a los usuarios del modelo base obtener una variante mas decisiva y con menos bucles sin volver a entrenar, y porque el mismo adaptador se reutiliza en la variante sin censura Unbound v3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE; el modelo base es Inkling 2 Mini |
| Parametros totales | No disponible para el adaptador; el modelo base no especificado en la informacion |
| Parametros activos | No disponible (modelo base MoE, activos no especificados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion GGUF existe en un repo hermano) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 32 aplicada sobre pesos de atencion y pesos de expertos del modelo base Inkling 2 Mini, lo que confirma que el backbone es un transformer con mezcla de expertos (MoE). El repositorio incluye el script de fusion necesario para integrar el adaptador en los pesos del modelo base y reconstruir el modelo final byte a byte.

El entrenamiento se realizo con refuerzo (RL): el modelo intentaba tareas y recibia recompensa por completarlas correctamente sin pensamiento desperdiciado, y penalizacion por respuestas que se desbordan. En los pasos adicionales de la version v1.1 se penalizaron ademas pasajes repetidos en prompts propensos a bucles. Todos los prompts de entrenamiento fueron benignos (depuracion, matematicas, escritura, preguntas cotidianas y, en v1.1, prompts propensos a bucles de los mismos tipos); no se usaron preguntas de benchmark ni solicitudes daninas. Para preservar la longitud y calidad de las respuestas, cada paso de entrenamiento incluia tambien algunas respuestas del propio modelo original.

## Capacidades

- Razonamiento con modo de pensamiento mas corto y decisivo que el modelo base, con reduccion de bucles en el tramo de pensamiento.
- Generacion de codigo en tareas de depuracion: el modelo escribe codigo en lugar de solo hablar de el.
- Soporte de llamada a herramientas (tool calling) y sesiones de agente multi-paso, con menor tendencia a llamar repetidamente a la misma herramienta con los mismos argumentos.
- Matematicas y tareas de escritura, segun los tipos de prompt usados en entrenamiento.
- Modelo base de razonamiento de pesos abiertos (Thinking Machines Lab), con arquitectura MoE.
- No es una version sin censura: la tasa de rechazo es similar a la del modelo original y v1.1 es ligeramente mas cautelosa que v1.0 en solicitudes sensibles.

## Casos de uso

- Agentes de depuracion de codigo: el adaptador hace que el modelo escriba codigo y cierre la tarea en lugar de limitarse a describir el problema, lo que reduce el numero de turnos por tarea.
- Pipelines de CI/CD con tool calling: la reduccion de bucles en llamadas a herramientas evita reintentos infinitos con los mismos argumentos en sesiones largas de agente.
- Razonamiento con presupuesto de tokens ajustado: el modelo piensa de forma mas breve y decisiva, lo que reduce el consumo de tokens por tarea frente al modelo base.
- Atencion al cliente automatizada: util en conversaciones multi-turno donde una respuesta excesivamente larga o repetitiva degrada la experiencia; la latencia percibida baja al acortarse el razonamiento.
- Asistentes de preguntas cotidianas: el adaptador mantiene la longitud y calidad de las respuestas del modelo original mientras reduce divagaciones.
- Validacion de tecnicas de adaptacion: el repo incluye el script de fusion para reconstruir el modelo final byte a byte, util para equipos que quieren construir sobre LoRA o auditar el adaptador.
- Despliegue en variante sin censura: el mismo adaptador se mergea en Inkling-2-Mini-Unbound v2.1 para producir Unbound v3.1, un caso de uso para aplicaciones que necesitan menor rechazo que el modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de bucle en prompts fuera de entrenamiento, a temperatura recomendada 0.6, comparando v1.0 y v1.1 mergeadas en el modelo original:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia apareada (95% IC) |
|---|---|---|---|
| Tasa de bucles en prompts fuera de entrenamiento | 1,6 % [0,8, 2,9] | 0,8 % [0,3, 1,8] | -0,8 pts [-1,9, +0,2] |
| Tasa de bucles frente a Prime v1.0 (regla de despliegue) | — | — | -0,9 pts [-1,6, -0,2], mas baja |

La regla de despliegue frente a v1.0 no se cumplio por completo: la tasa de bucles fue significativamente mas baja, pero una metrica de publicacion quedo por debajo de Prime v1.0 mas alla del ruido. El detalle completo esta en la model card de Inkling-2-Mini-Prime. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 2,9 GB en safetensors; no es un modelo completo, por lo que no se puede inferir directamente sin mergearlo con el modelo base.
- No hay VRAM estimada publicada para el adaptador; la VRAM real depende del modelo base Inkling 2 Mini y de su cuantizacion, datos no disponibles.
- GPU recomendadas: no disponible.
- Despliegue: el adaptador se aplica sobre el modelo base; para uso directo sin fusion se indica el repositorio hermano `nokeepai/Inkling-2-Mini-Prime` en servidor con GPU y `nokeepai/Inkling-2-Mini-Prime-GGUF` para llama.cpp, LM Studio u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Relacion con el base | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-LoRA | Adaptador LoRA (rango 32) | Se mergea sobre Inkling 2 Mini | Apache 2.0 | safetensors PEFT | Hugging Face |
| Inkling-2-Mini-Prime | Modelo fusionado con el adaptador | Modelo completo listo para GPU | No especificada en la informacion | safetensors | Hugging Face |
| Inkling-2-Mini-Prime-GGUF | Modelo fusionado cuantizado | Modelo completo para local | No especificada en la informacion | GGUF | Hugging Face |
| Inkling-2-Mini-Unbound | Modelo sin censura con el adaptador | Mergea el mismo adaptador sobre Unbound v2.1 | No especificada en la informacion | safetensors | Hugging Face, con copia del LoRA en `lora-v3.1/` |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los bucles se reducen pero no desaparecen: la tasa publicada es del 0,8 % en prompts fuera de entrenamiento, no cero.
- La regla de despliegue frente a v1.0 no se cumplio completamente: una metrica de publicacion quedo por debajo de v1.0 mas alla del ruido.
- No es una version sin censura: la tasa de rechazo es parecida a la del modelo original y v1.1 es algo mas cautelosa que v1.0 en solicitudes sensibles.
- No hay datos publicados de sesgos, idiomas soportados ni longitud de contexto disponibles en la informacion; cualquier uso multilingue o de contexto largo debe validarse contra el modelo base.
- El adaptador no puede ejecutarse por si solo: requiere el modelo base Inkling 2 Mini y un script de fusion o carga PEFT.
- No es un segundo adaptador apilable: v1.1 reemplaza al fichero v1.0, del mismo tamano y forma (rango 32, pesos de atencion y de expertos).
- El modelo no esta disponible a traves de la API de nokeep, por lo que la inferencia debe alojarse por cuenta propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo fusionado para GPU: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo fusionado en GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Etiqueta v1.0 del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Organizacion nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Web de nokeep: https://nokeep.ai
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
