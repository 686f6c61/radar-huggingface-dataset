# SlowGuess/qwen38-minecraft-r4

## Resumen

Qwen3.8-27B Minecraft per-tick action model (run "R4") es un ajuste fino del modelo base Qwen/Qwen3.8-27B desarrollado por el usuario SlowGuess, orientado a la ejecucion autonoma de Minecraft a partir de capturas en primera persona. El modelo sigue un paradigma vision-language-action (VLA): recibe la descripcion de la tarea y una captura de pantalla, y emite una unica accion nativa de teclado y raton por cada tick de 50 ms mediante una llamada a la herramienta `play`. No es un modelo conversacional de proposito general, sino una politica de imitacion entrenada sobre grabaciones de juego.

El ajuste emplea la totalidad de los 27.356 millones de parametros del modelo base, incluido el codificador visual, que se entrena a 0,7 veces la tasa de aprendizaje del modelo de lenguaje. El entrenamiento se realizo sobre 258.621 secuencias y 6,17 millones de acciones supervisadas, con un unico epoch sobre 4.041 pasos en 4 GPU B200 con FSDP y pesos maestros en FP32. La perdida de validacion final fue de 0,0879 en el paso 4.000.

Su relevancia radica en que demuestra la viabilidad de convertir un modelo de lenguaje de gran tamano en un agente jugable mediante imitacion pura, sin una etapa previa de preentrenamiento vision-lenguaje especifica de Minecraft. El repositorio incluye ademas una variante `chunk200/` que emite bloques de accion de 200 ms (4 ticks) por llamada, con mejor rendimiento en las evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (derivada de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (maximo de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos subidos en FP32; evaluado con vLLM en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B sin ninguna etapa previa de preentrenamiento vision-lenguaje especifica de Minecraft. La tarea se formula como una politica de imitacion por tick: cada paso de entrenamiento contiene de 1 a 30 ticks consecutivos de una misma grabacion, con el texto de la tarea y el primer fotograma como entrada, seguidos de una llamada `play` y el fotograma resultante por cada tick. Todos los ticks estan supervisados y la secuencia se limita a 16.384 tokens. Se entrenaron todos los parametros, con el codificador visual a 0,7 veces la tasa de aprendizaje del modelo de lenguaje.

La optimizacion uso AdamW con tasa de aprendizaje 5e-6, programacion coseno, 200 pasos de calentamiento, lote global de 64 y un unico epoch (4.041 pasos) sobre 258.621 secuencias y 6,17 millones de acciones supervisadas del dataset `m2_onepf_book/seq/train.jsonl`. El entrenamiento se ejecuto en 4 GPU B200 con FSDP, pesos maestros en FP32 y computo en BF16. Los pesos publicados corresponden al guardado final del entrenador en el paso 4.041, sin modificaciones. La perdida de validacion fue de 0,0879 en el paso 4.000 sobre `m2_repaired/seq/valid.jsonl`. No se menciona RLHF ni DPO.

El formato de accion es explicito: `camera` es `[pitch_delta, yaw_delta]` en grados, el resto de claves son binarias 0/1 y las claves omitidas se interpretan como 0. Como las secuencias de entrenamiento contienen como maximo 30 acciones, la model card recomienda reiniciar el contexto desde el fotograma actual tras 30 acciones.

## Capacidades

- Generacion de acciones de juego por tick: una llamada a la herramienta `play` por paso de 50 ms con teclado y raton nativos.
- Percepcion visual de capturas en primera persona para localizar objetivos, terreno y elementos del inventario.
- Soporte de tool calling mediante la definicion de la herramienta `play`, incluida en `qwen38_policy_prompt.json`.
- Ejecucion de tareas de minado, crafteo y combate en Minecraft dentro de un bucle agente de varios pasos.
- Procesamiento de contexto multi-turno con hasta 30 acciones por secuencia antes de reiniciar.
- Modo thinking desactivable: la evaluacion se realizo con `enable_thinking=False`.
- Capacidades multilingues: no disponible.
- Vision general fuera de Minecraft: no disponible; el ajuste esta especializado en el dominio del juego.

## Casos de uso

- Agentes de juego autonomos en Minecraft: el modelo recibe la tarea en lenguaje natural y la captura actual, y emite la accion de teclado y raton correspondiente, lo que permite construir un bucle cerrado de percepcion y actuacion sin heuristicas manuales.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible para estudiar como un modelo de lenguaje de 27.000 millones de parametros se adapta a politicas de accion de grano fino, con registros completos de entrenamiento y rollouts en `run/`.
- Evaluacion de entornos de agentes: el formato de tool calling `play` facilita integrar el modelo en bancos de pruebas como MineExplorer u OpenHA para medir tasas de exito por categoria.
- Generacion de datos sinteticos de juego: los rollouts del modelo pueden usarse como trayectorias adicionales para entrenar politicas mas pequenas o para aumentar datasets de imitacion.
- Estudio de chunking de acciones: la variante `chunk200/` permite comparar politicas de un tick frente a bloques de cuatro ticks, util para investigar el compromiso entre latencia y coherencia temporal.
- Prototipado de agentes multimodales con vLLM: al evaluarse con vLLM y `--dtype bfloat16`, el modelo puede desplegarse en un servidor de inferencia estandar y conectarse a un cliente que capture la pantalla y devuelva el fotograma siguiente como salida de herramienta.
- Docencia y divulgacion: el repositorio incluye comandos, versiones de codigo con md5, registros y videos, lo que lo hace util como ejemplo completo de un pipeline VLA de principio a fin.

## Benchmarks y rendimiento

Subconjunto fijo de 20 escenas de MineExplorer (1.800 pasos):

| Saltos | 1 | 2 | 3 | 4 | Todos |
|---|---|---|---|---|---|
| Exitos | 4/6 | 2/6 | 1/4 | 0/4 | 7/20 |

Hitos alcanzados: 20/46 (MSR macro 49,2).

Tareas de OpenHA, 30 tareas × 3 ejecuciones, 600 pasos (subconjunto diagnostico, no el benchmark oficial):

| Categoria | Exitos |
|---|---:|
| Minar | 14/30 |
| Craftear | 23/30 |
| Combatir | 9/30 |
| Total | 46/90 |

En tareas de combate, el 46 % de las acciones del modelo son vacias, a menudo con el objetivo a la vista.

Comparacion con la variante `chunk200/` (mismas escenas y tareas):

| Evaluacion | R4 | chunk200 |
|---|---:|---:|
| MineExplorer, 175 escenas | 61 exitos | 75 exitos |
| OpenHA 30×3 | 46/90 | 49/90 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 27.356 millones de parametros, en BF16 se requieren aproximadamente 55 GB solo para pesos, mas memoria para el codificador visual, la cache KV y el contexto de hasta 16.384 tokens; en FP32 la cifra supera los 109 GB.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU B200. Para inferencia en BF16 se necesitan GPU de 80 GB o superiores, como A100 80 GB, H100 80 GB o B200; una unica GPU de 80 GB puede ser suficiente con cuantizacion o con contexto reducido.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16 sin cuantizacion agresiva; no se han publicado pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: vLLM con `--dtype bfloat16`, tal como se uso en la evaluacion. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cadencia de accion es de un tick de 50 ms por llamada, lo que impone un requisito de latencia estricto en el bucle agente.
- Almacenamiento: el repositorio ocupa 228,9 GB, lo que refleja pesos en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B Minecraft R4 | 27,36 B | 16.384 tokens | VLA por tick, imitacion | Apache 2.0 | Hugging Face, 44 descargas |
| chunk200 (misma familia) | no disponible | no disponible | VLA por bloque de 200 ms | Apache 2.0 | Incluido en el mismo repo |
| Qwen/Qwen3.8-27B (base) | 27 B (aproximado) | no disponible | Lenguaje y vision general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, enfoque y licencia. La variante `chunk200/` supera a R4 en las dos evaluaciones publicadas (75 frente a 61 escenas en MineExplorer; 49/90 frente a 46/90 en OpenHA).

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo emite acciones de Minecraft; no es adecuado como asistente conversacional general ni para vision fuera del juego.
- Ventana de accion limitada: las secuencias de entrenamiento contienen como maximo 30 acciones, por lo que es obligatorio reiniciar el contexto desde el fotograma actual tras 30 pasos.
- Alto porcentaje de acciones vacias en combate (46 %), a menudo con el objetivo visible, lo que indica un fallo sistematico en esa categoria.
- Rendimiento modesto en tareas de varios saltos: 0/4 exitos en tareas de 4 saltos en MineExplorer.
- Riesgo de alucinacion de acciones: al ser una politica de imitacion, puede emitir acciones plausibles pero incorrectas sin senal de incertidumbre.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Idiomas soportados: no disponible; el prompt de sistema y la tarea se proporcionan en el archivo `qwen38_policy_prompt.json`.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado.
- Requisitos de hardware elevados: pesos en FP32 de 228,9 GB y ausencia de cuantizaciones oficiales complican el despliegue en produccion.
- Sin datos de latencia ni throughput publicados, lo que impide garantizar el cumplimiento del tick de 50 ms en hardware concreto.
- El subconjunto de OpenHA es diagnostico y no el benchmark oficial, por lo que las cifras no son directamente comparables con la literatura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/qwen38-minecraft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/SlowGuess/qwen38-minecraft-m2-data
- Registro de evaluacion y rollouts: https://huggingface.co/SlowGuess/qwen38-minecraft-r4/blob/main/run/README.md
- Variante de bloques de 200 ms: https://huggingface.co/SlowGuess/qwen38-minecraft-r4/blob/main/chunk200/README.md
