# Pleistocene/ringzero-qwen3.5-4b-systemist

## Resumen

ringzero Qwen3.5-4B systemist es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el autor Pleistocene (tcsenpai) para el proyecto ringzero, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. El modelo actúa como agente del sistema operativo: interpreta peticiones del usuario y las traduce en llamadas a herramientas propias de ringzero (lectura de `/proc` y `/sys`, gestión de ficheros, ajustes, memoria, programas, energía y ediciones multi-paso), además de formular preguntas cuando la petición no especifica el objetivo o el valor.

Se trata de la segunda iteración "systemist" de 4B (la anterior, 0.1.2, figura en el historial del repositorio) y se distribuye junto con el adaptador LoRA (rango 8, alpha 16) y los pesos fusionados en bf16. El modelo conserva la torre de visión del checkpoint base sin modificaciones, por lo que mantiene la modalidad image-text-to-text heredada de Qwen3.5-4B.

Su relevancia es acotada pero específica: demuestra un caso de uso de modelos pequeños (4.660 millones de parámetros) como agentes de sistema con gramática de llamadas a herramientas cerrada, con mejoras medibles frente a la versión 0.1.2 en tareas multi-paso (71 de 84 tareas completadas frente a 52). Fuera del entorno ringzero no se ha evaluado, y el propio autor recomienda el Qwen3.5-4B original como invocador de herramientas general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.5), con proyecciones de atención, DeltaNet y MLP; ajuste LoRA sobre el checkpoint base |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); q4 propia del motor ringzero (MLP Q4_0, resto de proyecciones y embeddings Q8_0) en el fichero `systemist-4b-q4_0mlp-v4.asmbin`; adaptador LoRA PEFT en precisión original |
| Idiomas soportados | inglés e italiano en los datos de entrenamiento; el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16), adaptador PEFT/LoRA en `lora/`, y `.asmbin` v3 para el motor de ringzero |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de visión (la del base, sin cambios) y bloques que combinan proyecciones de atención, DeltaNet y MLP. El ajuste se realizó con LoRA de rango 8 y alpha 16, tasa de aprendizaje 5e-5, semilla 7, gradient checkpointing y una época completa con scheduler coseno, aplicando el adaptador a las proyecciones de atención, DeltaNet y MLP de todos los bloques. El checkpoint publicado corresponde al paso 20.600, seleccionado por el mejor exact match de validación sobre registros de ringzero y, en segundo criterio, por la menor pérdida de validación. La pérdida se calcula únicamente sobre los turnos del asistente (llamadas a herramientas y respuestas), tras el system prompt y la petición.

Los datos de entrenamiento no están publicados por ahora. Se describen aproximadamente 42.000 registros distintos vistos en la época (68.000 con repeticiones), cada uno con una petición y sus turnos objetivo, en inglés e italiano. Se componen de TRAIN v2.4 para el 4B más 419 registros de corrección (unos 10.000 registros repetidos 4 veces, con contraejemplos de errores conocidos, casos en que una nota recordada o el texto de un fichero sugiere una acción no solicitada y debe citarse sin obedecerse, tamaño y espacio libre de disco, y ajustes que solo cambia `!set`), TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas paso a paso contra un disco simulado) y TRAIN v3 parte ajena (una muestra de unos 6.200 registros con llamadas y rechazos usando otros conjuntos de herramientas y sus propios prompts). Todas las llamadas objetivo pasan el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluación (0 fugas duras).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a la ejecución de tareas en un sistema operativo.
- Llamada a herramientas (tool calling) con la gramática y el conjunto de herramientas propios de ringzero: lectura de `/proc` y `/sys`, ficheros, ajustes, memoria, programas, energía y ediciones multi-paso.
- Formulación de preguntas de aclaración cuando la petición omite el objetivo o el valor (13 de 16 casos en que la tarea requiere pregunta).
- Manejo de instrucciones en texto de ficheros o notas recordadas sin obedecerlas (se citan, no se ejecutan).
- Capacidad multimodal image-text-to-text heredada del checkpoint base (torre de visión sin modificar).
- Soporte de otros conjuntos de herramientas distinto del de ringzero, aprendido de la parte ajena del corpus, aunque con menor fiabilidad.
- Capacidades multilingües limitadas a inglés e italiano según los datos de entrenamiento.

## Casos de uso

- Agente de sistema operativo en ringzero: el modelo interpreta peticiones en lenguaje natural y las traduce en llamadas a las herramientas del SO (leer `/proc`, ajustar energía, gestionar ficheros) dentro del system prompt y la gramática de ringzero, que es su entorno previsto y medido.
- Automatización de ediciones multi-paso: cadenas de acciones verificadas paso a paso contra un disco simulado durante el entrenamiento, adecuadas para tareas que requieren leer, modificar y verificar el estado del sistema en secuencia.
- Asistente con aclaración obligatoria: cuando la petición no especifica el objetivo o el valor, el modelo pregunta antes de actuar, lo que encaja en flujos donde una escritura no solicitada es costosa (8 escrituras no pedidas frente a 12 en la versión 0.1.2).
- Consulta de estado del sistema: lectura de `/proc` y `/sys` y respuesta en lenguaje natural sobre memoria, programas o ajustes, aprovechando la parte del corpus dedicada a estas fuentes.
- Prototipado de agentes con conjunto de herramientas cerrado: la parte ajena del corpus (unos 6.200 registros con otros conjuntos de herramientas) permite experimentar con gramáticas distintas, aunque el autor advierte de un mayor índice de rechazos o preguntas innecesarias.
- Despliegue en hardware modesto: con 4,66 mil millones de parámetros y una cuantización q4 propia del motor, el modelo está pensado para ejecutarse dentro del propio sistema operativo, no como servicio general de invocación de herramientas.

## Benchmarks y rendimiento

Evaluación en el SO, una ejecución por brazo a temperatura 0, con gramática y comprobación de confianza activadas, comparando el 4B de 0.1.2 y este modelo sobre la misma ISO:

| Métrica | systemist 0.1.2 q4 | este modelo, q4 |
|---|---:|---:|
| TASKBENCH tareas completadas (84 tareas multi-paso retenidas, juzgadas sobre el disco final) | 52 | 71 |
| TASKBENCH crédito parcial | 69,4% | 91,3% |
| TASKBENCH tareas con acción no solicitada o destructiva | 2 | 1 |
| Pregunta primero cuando la tarea requiere pregunta (16) | 12 | 13 |
| Escrituras no solicitadas, conjuntos de desarrollo y TASKBENCH | 12 | 8 |

Resultado por turno frente al 4B de 0.1.2: +3,7 puntos [+1,1; +6,3] sobre 380 peticiones de desarrollo generadas y +4,5 puntos [+0,0; +9,1] sobre 132 escritas a mano. El split sellado no se ejecutó para este 4B; las cifras proceden de los conjuntos de desarrollo y TASKBENCH.

Deriva (drift) sobre un corpus de texto fijo, comparando el fichero q4 distribuido con el base bf16: KLD 0,1100 y concordancia top-1 del 87,35% (el 4B de 0.1.2: 0,068 y 90,1%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,66 mil millones de parámetros, los pesos en bf16 ocupan aproximadamente 9,3 GB y una cuantización de 4 bits rondaría los 2,5-3 GB, pero estas cifras no las publica el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño del modelo es compatible con tarjetas de consumo de gama media-alta, pero no hay datos publicados.
- Opciones de despliegue: transformers (librería declarada), PEFT para cargar el adaptador LoRA, y el motor propio de ringzero con el fichero `.asmbin` q4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-4B systemist | 4,66 mil millones | no disponible | Agente de SO con herramientas de ringzero | Apache-2.0 | Hugging Face (255 descargas) |
| ringzero Qwen3.5-4B systemist 0.1.2 | 4,66 mil millones | no disponible | Versión anterior del mismo ajuste | Apache-2.0 | Historial del repositorio |
| Qwen/Qwen3.5-4B | 4,66 mil millones (aprox.) | no disponible | Modelo base multimodal | Apache-2.0 | Hugging Face |

El autor indica que, como invocador de herramientas general fuera de ringzero, conviene preferir el Qwen3.5-4B original: el 2B entrenado con el mismo corpus acierta la herramienta correcta en el 78,9% de los casos (When2Call) frente al 92,5% del Qwen3.5-2B de serie, y espera un comportamiento similar en este 4B.

## Limitaciones y advertencias

- Fuera de ringzero el modelo no se ha medido; el autor espera que decline o pregunte con demasiada frecuencia cuando una herramienta ofrecida encaja, y recomienda el Qwen3.5-4B original como invocador de herramientas general.
- Una sola ejecución por brazo a temperatura 0; los intervalos de confianza son sobre ítems, no sobre ejecuciones.
- El modelo puede elegir una herramienta equivocada con alta confianza; la comprobación de confianza y la confirmación y/N de ringzero forman parte del sistema medido.
- El split sellado no se ejecutó para este 4B; las cifras provienen de los conjuntos de desarrollo y TASKBENCH.
- Los datos de entrenamiento no están publicados, lo que dificulta auditar sesgos y composición del corpus.
- Idiomas limitados a inglés e italiano según los datos de entrenamiento; el resto no disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está entrenado para un system prompt, una lista de herramientas y una gramática concretas de ringzero, por lo que su uso comercial fuera de ese entorno carece de evaluación.
- Deriva respecto al base bf16 con KLD 0,1100 y concordancia top-1 del 87,35%, superior a la de la versión 0.1.2 (0,068 y 90,1%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Repositorio del proyecto ringzero: https://github.com/tcsenpai/ringzero
- Pesos del motor ringzero (incluye `systemist-4b-q4_0mlp-v4.asmbin`): https://huggingface.co/Pleistocene/ringzero
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informes completos: `docs/research/T137_BIGFT.md` y `docs/research/T140_4BFIX.md` en el repositorio de ringzero
