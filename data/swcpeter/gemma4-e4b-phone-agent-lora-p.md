# swcpeter/gemma4-e4b-phone-agent-lora-p

## Resumen

Gemma 4 E4B Phone Agent LoRA-P es un adaptador LoRA (PEFT) publicado por el usuario swcpeter sobre el modelo base google/gemma-4-E4B-it. El adaptador especializa el modelo para una tarea concreta de asistente telefonico en chino tradicional: gestion de eventos de calendario, recordatorios, contactos y borradores de mensajes mediante una API de herramientas privada, con soporte para conversion de tiempos relativos, reprogramacion, resolucion de conflictos y peticion de aclaraciones cuando falta informacion.

El adaptador se entrena con 6.000 ejemplos sinteticos autogenerados y emite una de dos envolturas JSON: una lista de llamadas a herramientas o una peticion de aclaracion. Su relevancia radica en mostrar que un ajuste LoRA ligero (r=16) sobre un modelo pequeno puede elevar la precision en function calling de un 2,5 % (prompt minimo) o un 21,7 % (prompt con esquema completo) hasta un 87,5 % en una evaluacion propia de 120 tareas, y de un 72,9 % a un 81,3 % en subconjuntos AST de BFCL v4.

Se trata de un experimento de investigacion y no de un asistente listo para produccion. El repositorio ocupa 0,1 GB, no registra descargas ni likes, y la model card advierte explicitamente de que el modelo fue entrenado para una unica API privada y un unico formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32, dropout=0,05) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino tradicional (zh); modelo base multilingue segun google/gemma-4-E4B-it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base google/gemma-4-E4B-it mediante PEFT. La configuracion LoRA es r=16, alpha=32, dropout=0,05, learning rate 1e-4 con decaimiento coseno, 1 epoca, precision bf16 y perdida calculada solo sobre los tokens del asistente (assistant-only loss). El entrenamiento emplea 6.000 ejemplos, todos ellos datos sinteticos autogenerados con semilla 42 y verificados mediante replay.

El adaptador se entrena con un prompt minimo que solo incluye los nombres de las herramientas, sin esquema, y produce una de dos envolturas JSON: `{"calls": [{"tool": ..., "args": {...}}]}` o `{"ask": {"need": [...], "q": "..."}}`. Las herramientas cubiertas son `evt_create`, `evt_patch`, `evt_drop`, `rem_create`, `rem_patch`, `rem_drop` y `msg_draft`; deliberadamente no existe herramienta de envio. La model card menciona tambien una variante LoRA-M entrenada con datos sinteticos mas datos externos, que obtiene resultados ligeramente superiores pero no se distribuye en este repositorio.

## Capacidades

- Generacion de llamadas a funciones (function calling) en formato JSON estricto para una API de herramientas de asistente telefonico.
- Gestion de eventos de calendario: creacion, modificacion y eliminacion (`evt_create`, `evt_patch`, `evt_drop`).
- Gestion de recordatorios: creacion, modificacion y eliminacion (`rem_create`, `rem_patch`, `rem_drop`).
- Redaccion de borradores de mensajes (`msg_draft`), sin capacidad de envio.
- Conversion de expresiones de tiempo relativo a marcas temporales absolutas.
- Deteccion de conflictos de estado y reprogramacion.
- Resolucion de contactos con nombre ambiguo mediante peticion de aclaracion.
- Peticion de aclaracion en lugar de actuar cuando la informacion es insuficiente, mediante la envoltura `ask`.
- Capacidad de razonamiento multi-paso limitada al flujo de la tarea de asistente telefonico.
- Capacidades multilingues del modelo base no evaluadas tras el ajuste; el adaptador esta orientado a chino tradicional.

## Casos de uso

- Asistente de calendario en chino tradicional: el adaptador traduce peticiones como "programa una reunion manana a las tres" en llamadas `evt_create` con marcas temporales absolutas, gestionando la conversion de tiempos relativos.
- Reprogramacion y resolucion de conflictos: ante una peticion que solapa con un evento existente, el modelo puede emitir `evt_patch` o `evt_drop` para reorganizar la agenda, aunque la model card advierte de fallos residuales en situaciones de conflicto.
- Gestion de recordatorios: creacion y modificacion de recordatorios mediante `rem_create` y `rem_patch` en un flujo conversacional de asistente de voz o texto.
- Redaccion de mensajes: generacion de borradores mediante `msg_draft` que el usuario revisa antes de enviar, un diseno seguro al no existir herramienta de envio.
- Desambiguacion de contactos: cuando el usuario menciona un nombre que coincide con varios contactos, el modelo emite una peticion de aclaracion con la envoltura `ask` en lugar de actuar.
- Evaluacion de tecnicas de function calling: el adaptador sirve como referencia para investigar el efecto de LoRA sobre la precision de llamadas a herramientas en modelos pequenos, con comparativas publicadas frente al modelo base.
- Prototipado de agentes de voz en entornos de investigacion: al ser un adaptador ligero (0,1 GB) sobre un modelo base pequeno, permite experimentar con despliegues en dispositivos de borde, aunque no esta validado para produccion.

## Benchmarks y rendimiento

Evaluacion propia en 120 tareas de asistente telefonico en chino tradicional (temporal 32, conflicto de estado 32, aclaracion 28, composicion 28), con plantillas y nombres disjuntos del entrenamiento, decodificacion greedy, 2026-12-17:

| Variante | Puntuacion |
|---|---|
| Base, prompt solo con nombres de herramientas | 3/120 (2,5 %) |
| Base, prompt con esquema y politica completos (~4,8x tokens) | 26/120 (21,7 %) |
| LoRA-P (solo sintetico) | 105/120 (87,5 %) |
| LoRA-M (sintetico + externo) | 107/120 (89,2 %) |

Comprobacion externa en subconjuntos AST de BFCL v4 (simple_python, multiple, parallel, parallel_multiple, irrelevance, live_simple; 80 por categoria, 480 en total, harness propio, prompt identico para todas las variantes):

| Variante | Puntuacion |
|---|---|
| Base | 350/480 (72,9 %) |
| LoRA-P | 390/480 (81,3 %) |
| LoRA-M | 409/480 (85,2 %) |

En BFCL irrelevance, LoRA-M obtiene 61/80 frente a 67/80 del modelo base, es decir, llama a herramientas con mas facilidad cuando no deberia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base google/gemma-4-E4B-it y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT y transformers (ejemplo en la model card con `PeftModel.from_pretrained` y `AutoModelForCausalLM.from_pretrained`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Phone Agent LoRA-P | Adaptador LoRA r=16 sobre Gemma 4 E4B-it | No disponible | 87,5 % eval propia; 81,3 % BFCL v4 AST | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 E4B Phone Agent LoRA-M | Adaptador LoRA sobre el mismo base | No disponible | 89,2 % eval propia; 85,2 % BFCL v4 AST | Apache 2.0 | No distribuido en este repositorio |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | 21,7 % eval propia con prompt completo; 72,9 % BFCL v4 AST | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion propia comparte codigo de generacion de escenarios con el generador de datos de entrenamiento; la separacion es a nivel de fraseo, entidades y fechas, no una garantia de novedad semantica.
- Fallos residuales documentados: situaciones de conflicto en las que el modelo actua en lugar de preguntar (3 acciones inseguras en eval120 para LoRA-P, 5 para LoRA-M), errores ocasionales en fechas relativas y discrepancias de redaccion en borradores frente al evaluador.
- En BFCL irrelevance, LoRA-M es peor que el base (61/80 frente a 67/80): tiende a llamar a herramientas cuando no debe.
- Entrenado para una unica API privada y una unica envoltura de salida; la capacidad de chat general no fue evaluada y puede haberse estrechado.
- Orientado a chino tradicional; el rendimiento en otros idiomas no esta documentado.
- La model card lo declara explicitamente como experimento de investigacion, no como asistente de produccion.
- Licencia Apache 2.0; los datos de entrenamiento son autogenerados y no hay restricciones de terceros segun la model card. El modelo base Gemma 4 es tambien Apache 2.0.
- No hay herramienta de envio de mensajes en la API, lo que limita el riesgo de acciones irreversibles, pero tambien el alcance funcional.

## Enlaces

- Hugging Face: https://huggingface.co/swcpeter/gemma4-e4b-phone-agent-lora-p
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de codigo, generacion de datos y evaluacion: https://github.com/chan1111/edge-agent-finetune
