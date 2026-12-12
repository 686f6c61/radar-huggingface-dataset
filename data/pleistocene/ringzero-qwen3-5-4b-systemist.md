# Pleistocene/ringzero-qwen3.5-4b-systemist

## Resumen

ringzero-qwen3.5-4b-systemist es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario Pleistocene. Su proposito es actuar como el agente de la edicion de 4B del sistema operativo experimental ringzero, un SO x86-64 en cuyo ring 0 se ejecuta el propio modelo de lenguaje. El modelo ha sido entrenado especificamente sobre las llamadas a herramientas propias de ringzero: lectura de /proc y /sys, ficheros, ajustes, memoria, programas, energia, ediciones multi-paso y peticiones de aclaracion al usuario cuando falta el objetivo o el valor de una operacion.

Se trata de la segunda iteracion del "systemist" de 4B (la version 0.1.2 esta en el historial del repositorio). El modelo base Qwen3.5-4B aporta la torre de vision sin modificar, por lo que el checkpoint resultante es de tipo image-text-to-text, aunque el ajuste se centra en el comportamiento agentico de llamadas a herramientas. El repositorio incluye tanto los pesos fusionados en bf16 como el adaptador LoRA (PEFT) de rango 8 y alpha 16.

La relevancia de este modelo es acotada: esta disenado para usarse dentro de ringzero y el propio autor advierte que fuera de ese entorno no ha sido medido y que, probablemente, decline o pregunte en exceso cuando una herramienta ofrecida encaja. Para uso general como invocador de herramientas, el autor recomienda el Qwen3.5-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con torre de vision; ajuste LoRA sobre proyecciones de atencion, DeltaNet y MLP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); q4 en el formato propio del motor de ringzero (MLP Q4_0, resto de proyecciones y embeddings Q8_0) |
| Idiomas soportados | ingles e italiano (idiomas de los datos de entrenamiento); no se declara soporte oficial de otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador LoRA PEFT en `lora/`; binario `.asmbin` q4 para el motor de ringzero |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer con torre de vision que se mantiene sin cambios en el checkpoint fusionado. El ajuste es un LoRA de rango 8 y alpha 16, con tasa de aprendizaje 5e-5, semilla 7 y gradient checkpointing, aplicado sobre las proyecciones de atencion, DeltaNet y MLP de todos los bloques. Se entreno durante una epoca completa con schedule coseno, seleccionando el paso 20.600 por mejor exact match de validacion en registros de ringzero y, en segundo lugar, por menor perdida de validacion. La perdida se calcula unicamente sobre los turnos del asistente (llamadas a herramientas y respuestas), despues del system prompt y la peticion.

Los datos de entrenamiento no estan publicados. Se utilizaron aproximadamente 42.000 registros distintos vistos en la epoca (68.000 con repeticiones), cada uno con una peticion y sus turnos objetivo, en ingles e italiano. La composicion es: TRAIN v2.4 para 4B mas 419 registros de correccion (unos 10.000 registros repetidos 4 veces, con contraejemplos de errores conocidos y casos donde una nota recordada o el texto de un fichero sugiere una accion no solicitada, que debe citarse y no obedecerse); TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas paso a paso contra un disco simulado); y TRAIN v3 parte externa (una muestra de unos 6.200 registros con otras herramientas y sus propios prompts). Cada llamada objetivo pasa el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluacion sin fugas duras.

## Capacidades

- Generacion de texto conversacional y razonamiento orientado a tareas del sistema operativo.
- Llamada a herramientas (tool calling) con la gramatica y el conjunto de herramientas propios de ringzero.
- Edicion multi-paso verificada: lectura y modificacion de ficheros, ajustes y estado del sistema en cadenas de varios pasos.
- Consulta de informacion del sistema: lectura de /proc, /sys, memoria, programas, energia y ajustes.
- Peticion de aclaracion al usuario cuando la peticion omite el objetivo o el valor de la operacion.
- Capacidad de vision heredada del modelo base (torre de vision sin modificar), aunque no es el foco del ajuste.
- Capacidades multilingues limitadas a ingles e italiano segun los datos de entrenamiento.
- Soporte de conjuntos de herramientas ajenos a ringzero, entrenado con una muestra de registros externos.

## Casos de uso

- Agente del sistema operativo ringzero: el modelo opera como agente de la edicion de 4B, interpretando peticiones en lenguaje natural y traduciendolas a llamadas a herramientas del SO (lectura de /proc, ajustes, ficheros) dentro del propio sistema. Es su uso previsto y el unico medido.
- Automatizacion de tareas de administracion del sistema: cadenas multi-paso de lectura y modificacion de ficheros y ajustes, verificadas contra un disco simulado durante el entrenamiento, adecuadas para operaciones donde se requiere inspeccionar el estado antes de actuar.
- Asistencia con confirmacion: el modelo pregunta antes de ejecutar cuando la peticion es ambigua o falta un dato, lo que encaja en flujos donde una accion destructiva o no solicitada tiene coste alto.
- Consulta de estado del sistema en lenguaje natural: lectura de memoria, programas en ejecucion, energia y ajustes a partir de preguntas del usuario, devolviendo la informacion del sistema consultado.
- Entrenamiento e investigacion sobre agentes de SO: el adaptador LoRA y la receta documentada permiten reproducir o extender el ajuste para otros conjuntos de herramientas, con registros de correccion y contraejemplos como referencia.
- Evaluacion de robustez frente a inyeccion de instrucciones en texto: el modelo fue entrenado con registros donde el texto de un fichero o una nota sugiere una accion no pedida y debe citarse en lugar de obedecerse, util para probar defensas en agentes que leen contenido no confiable.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos dentro del SO ringzero, una ejecucion por brazo a temperatura 0, con gramatica y comprobacion de confianza activas, comparando la version 0.1.2 de 4B con este modelo sobre la misma ISO:

| Metrica | systemist 0.1.2 q4 | este modelo, q4 |
|---|---:|---:|
| TASKBENCH tareas completadas (84 tareas multi-paso retenidas, juzgadas sobre el disco final) | 52 | 71 |
| TASKBENCH credito parcial | 69,4% | 91,3% |
| TASKBENCH tareas con accion no solicitada o destructiva | 2 | 1 |
| Pregunta primero cuando la tarea requiere una pregunta (16) | 12 | 13 |
| Escrituras no solicitadas, conjuntos de desarrollo y TASKBENCH | 12 | 8 |

Resultado por turno frente al 4B de 0.1.2: +3,7 puntos [+1,1, +6,3] sobre 380 peticiones de desarrollo generadas y +4,5 puntos [+0,0, +9,1] sobre 132 peticiones escritas a mano. El split sellado no se ejecuto para este 4B.

Deriva (drift) sobre un corpus de texto fijo, comparando el fichero q4 distribuido con el base bf16: KLD 0,1100 y concordancia top-1 del 87,35% (el 4B de 0.1.2: 0,068 y 90,1%).

Como referencia externa, el autor cita que el 2B entrenado con el mismo corpus obtiene un 78,9% de llamadas correctas en When2Call frente al 92,5% del Qwen3.5-2B original, y advierte que cabe esperar un comportamiento similar en este 4B. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB segun longitud de contexto.
- VRAM estimada en la cuantizacion q4 propia del motor de ringzero: alrededor de 2,5-3 GB para pesos, apta para GPUs de consumo con 4-8 GB.
- GPUs recomendadas: para bf16, A100, H100, L40S o RTX 4090 (24 GB); para q4, RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores.
- Cabe en GPU de consumo: si, tanto en bf16 en tarjetas de 16-24 GB como en q4 en tarjetas de 6-8 GB.
- Opciones de despliegue: transformers con PEFT para el adaptador o el modelo fusionado; el binario q4 esta pensado para el motor propio de ringzero (llm.asm). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero-qwen3.5-4b-systemist | 4,66 B | no disponible | Agente de SO, tool calling especifico de ringzero | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| systemist 0.1.2 (4B) | 4 B aprox. | no disponible | Version anterior del agente de ringzero | Apache-2.0 | Historial del repositorio |
| Qwen3.5-2B (referencia del autor) | 2 B aprox. | no disponible | Modelo generalista, base del systemist 2B | Apache-2.0 | Hugging Face |

El autor recomienda explicitamente el Qwen3.5-4B original como invocador de herramientas general, ya que el ajuste degrada el comportamiento fuera del entorno ringzero (el 2B equivalente obtiene 78,9% frente al 92,5% del base en When2Call). La comparativa de rendimiento solo esta disponible dentro de ringzero, frente a la version 0.1.2.

## Limitaciones y advertencias

- Fuera de ringzero no ha sido medido; el autor espera que decline o pregunte en exceso cuando una herramienta ofrecida encaja, por lo que no es adecuado como invocador de herramientas general.
- Puede elegir una herramienta incorrecta con alta confianza; la comprobacion de confianza y la confirmacion y/N de ringzero forman parte del sistema medido y son necesarias en produccion.
- Los resultados se basan en una sola ejecucion por brazo a temperatura 0; los intervalos son sobre items, no sobre ejecuciones.
- El split sellado no se ejecuto para este 4B; las cifras proceden de conjuntos de desarrollo y TASKBENCH.
- Los datos de entrenamiento no estan publicados, lo que limita la reproducibilidad y el analisis de sesgos.
- Idiomas: solo ingles e italiano en los datos de entrenamiento; no se declara soporte de castellano ni de otros idiomas.
- Deriva respecto al base: KLD 0,1100 y concordancia top-1 del 87,35% en el fichero q4, superior a la deriva de la version 0.1.2.
- Riesgo de alucinacion en la seleccion de herramientas y en la interpretacion de peticiones ambiguas, mitigado parcialmente por la peticion de aclaracion entrenada.
- Licencia Apache-2.0, sin restricciones adicionales para uso comercial, aunque el uso previsto y medido es el interno de ringzero.
- El checkpoint incluye la torre de vision del base sin ajustar; no se documenta su rendimiento tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del SO ringzero: https://github.com/tcsenpai/ringzero
- Pesos q4 para el motor de ringzero: https://huggingface.co/Pleistocene/ringzero
- Informes completos: `docs/research/T137_BIGFT.md` y `docs/research/T140_4BFIX.md` en el repositorio de ringzero
