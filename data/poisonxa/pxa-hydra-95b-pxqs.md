# poisonxa/PXA-Hydra-95B-PXQS

## Resumen

PXA Hydra 95B PXQS es una cuantización en formato GGUF de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros, publicada por PXA Labs bajo el identificador `poisonxa/PXA-Hydra-95B-PXQS`. Deriva de dos modelos base: `mistralai/NemoChonk-Nano-95B-A7B-Preview` y `detectivevoke/Mistral-5-Nano-Concise`, y se presenta como un modelo orientado a flujos agénticos de larga duración, generación de código y uso de herramientas (tool calling).

Su propuesta diferencial es el formato propietario PXQS y el runtime PXA (versión 6.2 o superior), que permite ejecutar el modelo con aproximadamente 7.000 millones de parámetros activos por token en una única GPU de 16 GB apoyándose en memoria del sistema, o en una GPU de 24 GB o dos de 16 GB con la ventana completa de contexto. El repositorio ocupa 25,2 GB e incluye un fichero CSV auxiliar de conteo de expertos que indica al runtime qué porciones del modelo deben residir en la tarjeta.

El modelo se distribuye con licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) y está pensado para despliegues en hardware de gama profesional antigua, como Tesla V100 y P100, con velocidades declaradas de 48 a 114 tokens por segundo en generación en una sola tarjeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; arquitectura interna detallada no disponible |
| Parámetros totales | 98.492.739.727 |
| Parámetros activos | Aproximadamente 7.000 millones por token (según la model card) |
| Longitud de contexto | 65.536 tokens en configuración de una o dos GPU; 131.072 tokens con `--np 2` (dos chats simultáneos) y en Windows |
| Tipos de cuantización | Formato propietario PXQS (GGUF), cuantización única distribuida en un solo fichero de 25,2 GB |
| Idiomas soportados | No disponible (la model card indica que responde en el idioma del usuario, sin lista de idiomas) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF / PXQS |
| Librería | `gguf` (runtime PXA 6.2 o superior) |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview`, `detectivevoke/Mistral-5-Nano-Concise` |
| Pipeline | `text-generation` |
| Tamaño del repositorio | 25,2 GB |

## Arquitectura y entrenamiento

PXA Hydra es una cuantización, no un modelo entrenado desde cero: la model card lo declara explícitamente como `base_model_relation: quantized`. La arquitectura subyacente es una mezcla de expertos con 98.492.739.727 parámetros totales, de los cuales aproximadamente 7.000 millones se activan por token. La model card no detalla el número de expertos, la dimensión de la capa oculta, el número de capas ni el esquema de enrutamiento.

El fichero complementario `PXA-Hydra-95B-PXQS.gguf.expert-counts.csv` (0,5 MB) contiene el conteo de uso de los expertos, lo que permite al runtime PXA precargar en VRAM los expertos más utilizados y dejar el resto en memoria principal. Esta combinación de expertos activos reducidos y un mapa de frecuencia de uso es la base técnica de la ejecución en 16 GB de VRAM. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus) ni sobre si hubo etapas de RLHF o DPO. La model card no menciona innovaciones como decodificación especulativa, atención lineal o híbridos SSM; el único mecanismo de aceleración descrito es el reparto de expertos y el paralelismo entre dos GPUs introducido en PXA 6.2.

## Capacidades

- Generación de texto con un modo de razonamiento configurable en cuatro niveles: `off`, `low` (nivel por defecto), `high` y `max`. El modo `low` es el recomendado para código; `off` es entre dos y tres veces más rápido.
- Generación de código y reparación iterativa del mismo: la model card describe un bucle en el que el modelo escribe ficheros, ejecuta las pruebas y corrige sus propios errores hasta que pasan.
- Tool calling y function calling, con integración evaluada en el Berkeley Function Calling Leaderboard.
- Ejecución de tareas agénticas de larga duración (multi-step) y sesiones de terminal o terminal agents.
- Uso con contexto largo: 65.536 tokens por chat en una o dos GPU, lo que permite el análisis de ficheros y bases de código extensas.
- Respuestas concisas por defecto: la model card reporta una longitud media de 209 tokens (incluyendo razonamiento) en tareas difíciles.
- Capacidad multilingüe limitada: responde en el idioma del usuario, pero no hay lista de idiomas soportados.
- Sin capacidad de visión: el modelo es solo de texto y la model card recomienda PXA Kraken para capturas de pantalla.

## Casos de uso

- Generación de código en producción: el modelo puede recibir una descripción de tarea, escribir el parche sobre el repositorio, ejecutar la suite de pruebas y reintentar en caso de fallo. La model card reporta 72 de 72 tareas de programación multietapa resueltas con una media de 6 rondas y 21 segundos por tarea.
- Agentes automáticos de terminal: en las 28 tareas de Terminal-Bench que PXA Labs probó, el modelo resolvió 13, frente a 8 de PXA Kraken. Es adecuado para tareas de administración de sistemas y scripting de varios pasos con herramientas externas.
- Asistentes de copiloto con ventana de 65.536 tokens: permite cargar ficheros de referencia, varios módulos de código y el historial de conversación sin recortes, lo que reduce la pérdida de contexto en revisiones de código y análisis de documentación.
- Integración en pipelines de CI/CD: el formato GGUF con runtime propio permite desplegarlo en servidores con GPU de 16 GB, como nodos con Tesla P100 o V100, y ejecutar comprobaciones de herramientas o validación de código generado con bajas tasas de errores en tool calling (89 de 100 en la evaluación propia).
- Investigación sobre evaluación de agentes en hardware modesto: permite reproducir experimentos de razonamiento multi-paso y tool calling en una GPU de 24 GB, útil para investigadores sin acceso a clústeres de A100 o H100.
- Automatización de tareas de larga duración de bajo coste: el modo de razonamiento `off` reduce el tiempo por petición entre dos y tres veces, adecuado para tareas repetitivas de clasificación, extracción o transformación de texto donde el razonamiento explícito no aporta.
- Atención al cliente con flujos estructurados: con tool calling y contexto largo se pueden gestionar conversaciones multi-turno que consulten APIs o bases de datos; no obstante, es un caso secundario frente a los anteriores según las recomendaciones del propio autor.

## Benchmarks y rendimiento

Los datos publicados en la model card son evaluaciones propias de PXA Labs, no resultados oficiales de terceros ni puntuaciones estándar de MMLU, HumanEval o GSM8K:

| Prueba | PXA Kraken (una tarjeta) | PXA Hydra (este modelo) | Notas |
|---|---|---|---|
| 192 tareas difíciles de código y tool calling | 164 | 166 | Subconjunto de HumanEval+, MBPP+ y Berkeley Function Calling Leaderboard; respuestas verificadas contra sus pruebas |
| Longitud media de respuesta en esas tareas (con razonamiento) | 249 tokens | 209 tokens | Modo de razonamiento corto |
| 72 tareas de programación multietapa | 72 | 72 | Ejercicios de Python de Exercism; Hydra necesitó 6 rondas y 21 segundos por tarea |
| Tareas de código fáciles y difíciles combinadas | - | 446 de 539 | Evaluación propia, sin comparativa en la model card |
| Tool calls | - | 89 de 100 | Evaluación propia |
| Tareas de Terminal-Bench | 8 | 13 | 28 tareas, modo de razonamiento largo |
| Tareas difíciles con razonamiento desactivado | - | 151 de 192 | Frente a 166 con razonamiento corto |

No se han publicado resultados de benchmarks adicionales en la información disponible.

Rendimiento de inferencia declarado con PXA 6.2 en Linux:

| Configuración de GPU | Generación (tokens/s) | Modificación de fichero | Lectura de 8.000-11.000 tokens | Contexto máximo |
|---|---|---|---|---|
| Una Tesla V100 32 GB | 75 | 120 | 2.630 | 65.536 tokens |
| Una GPU de 24 GB (medida sobre una V100 32 GB) | 75 | No disponible | 2.622 | 65.536 tokens |
| Dos Tesla V100 16 GB | 130 | 128 | 1.800 | 65.536 tokens |
| Dos Tesla P100 16 GB | 104 | No disponible | 910 | 65.536 tokens |
| Una Tesla V100 16 GB | 62-65 | 97 | 2.000 | 65.536 tokens |
| Una Tesla P100 16 GB | 48 | 78 | 840 | 65.536 tokens |

## Requisitos de hardware

- VRAM estimada: una GPU de 24 GB o más, o dos GPU de 16 GB, para ejecutar el fichero de 25,2 GB sin depender de la memoria del sistema. Con una sola GPU de 16 GB el modelo se destaca parcialmente en memoria del PC y funciona con PXA 6.2 o superior.
- Memoria del sistema: 32 GB o más en todos los casos; con una GPU de 16 GB el autor recomienda aproximadamente 24 GB libres adicionales.
- GPU probadas: Tesla V100 32 GB, Tesla V100 16 GB y Tesla P100 16 GB, en configuraciones simples y dobles. La model card indica que enlaces PCIe 3.0 x4 y el procesador afectan al rendimiento en configuraciones de una sola tarjeta.
- GPU consumer: con una RTX de 12 GB el modelo arranca pero genera solo unos 8 tokens por segundo, por lo que el autor lo desaconseja y remite a PXA Kraken o PXA Zoom Mini. No hay datos medidos para RTX de 16 GB o más.
- Tarjetas de 11-12 GB: el autor recomienda PXA Kraken en lugar de este modelo.
- Opciones de despliegue: runtime PXA 6.2 o superior desde `github.com/poisonxa16/pxa`; la versión 6.1 abre el fichero pero resulta muy lenta en una sola tarjeta de 16 GB. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el formato PXQS es propietario.
- Multi-GPU: el paralelismo entre dos tarjetas que reparte el trabajo de cada token se introdujo en PXA 6.2, requiere Linux o Docker, ambas GPU libres con acceso mutuo a memoria y una sola conversación simultánea. En Windows o con `--np 2` el funcionamiento es el habitual y la ventana sube a 131.072 tokens.
- Latencia y throughput: 21 segundos por tarea de programación multietapa en la configuración de pruebas del autor. En generación, 48 a 65 tokens/s con una tarjeta de 16 GB, 104 con dos P100 y 130 con dos V100. En conversaciones muy largas, una P100 cae a unos 35 tokens/s tras 65.000 tokens, mientras que una V100 se mantiene en torno a 62 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PXA Hydra 95B PXQS | 98.492.739.727 totales, ~7.000 millones activos | 65.536 tokens (131.072 en modo de dos chats) | 166 de 192 tareas difíciles; 72 de 72 tareas de programación; 13 de 28 Terminal-Bench | `mistral-5-ecosystem-open-weight-license` | Hugging Face, runtime PXA 6.2+ |
| PXA Kraken 30B PXQS | No disponible (modelo citado como referencia por el autor) | No disponible | 164 de 192 tareas difíciles; 72 de 72 tareas de programación; 8 de 28 Terminal-Bench; 249 tokens de respuesta media | No disponible | Hugging Face (`poisonxa/PXA-Kraken-30B-PXQS`) |
| PXA Qwen4-35B-A3B PXQS | No disponible (nombre sugiere 35B totales y 3B activos) | No disponible | No disponible | No disponible | Hugging Face (`poisonxa/PXA-Qwen4-35B-A3B-PXQS`) |
| PXA Zoom Mini | No disponible | No disponible | No disponible | No disponible | Hugging Face (citado para GPU de 12 GB) |

No hay datos suficientes para comparar con modelos de otros fabricantes del mismo tamaño y tarea, ya que la model card no publica comparativas externas.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card no documenta tasas de alucinación ni mecanismos de mitigación; al ser una evaluación propia orientada a pruebas ejecutables, el porcentaje de fallos en pruebas verificables (446 de 539 en código, 89 de 100 en tool calls) no mide la fiabilidad en texto abierto.
- Sesgos: no se publica información sobre sesgos demográficos, culturales o lingüísticos del modelo base ni de la cuantización.
- Idiomas: no se ofrece lista de idiomas soportados; la model card solo indica que el modelo responde en el idioma del usuario, por lo que la calidad en idiomas distintos del inglés no está verificada.
- Contexto: la ventana de 65.536 tokens solo se sostiene en configuraciones de una o dos GPU concretas; en Windows o con `--np 2` sube a 131.072 tokens, pero el rendimiento depende del enlace PCIe y de la CPU.
- Licencia: la licencia `mistral-5-ecosystem-open-weight-license` está marcada como `other` en el Hub y embebida en `LICENSE.md`; no se han facilitado los términos concretos, por lo que debe revisarse el fichero antes de cualquier uso comercial.
- Dependencia de software propietario: el formato PXQS requiere el runtime PXA 6.2 o superior y no es compatible con los runners habituales (llama.cpp, vLLM, Ollama, TGI), lo que limita la portabilidad del despliegue.
- Rendimiento en hardware moderno sin medir: no hay datos para RTX de 16 GB o más; las cifras publicadas provienen de Tesla V100 y P100 en PCIe 3.0 x4, por lo que la extrapolación a GPU de sobremesa actuales no está respaldada.
- Falta de capacidad de visión: el modelo es solo de texto.
- Modo de razonamiento: el modo `off` es entre dos y tres veces más rápido pero resuelve 151 de 192 tareas difíciles frente a 166 con `low`; desactivarlo tiene un coste medible en precisión.
- Repositorio sin adopción: el modelo tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de terceros reproducibles.

## Enlaces

- [Hugging Face: poisonxa/PXA-Hydra-95B-PXQS](https://huggingface.co/poisonxa/PXA-Hydra-95B-PXQS)
- [Repositorio del runtime PXA](https://github.com/poisonxa16/pxa)
- [PXA Kraken 30B PXQS](https://huggingface.co/poisonxa/PXA-Kraken-30B-PXQS)
- [PXA Qwen4-35B-A3B PXQS](https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Modelo base: detectivevoke/Mistral-5-Nano-Concise](https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise)
