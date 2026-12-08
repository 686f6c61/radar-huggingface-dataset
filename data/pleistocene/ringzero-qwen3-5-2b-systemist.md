# Pleistocene/ringzero-qwen3.5-2b-systemist

## Resumen

ringzero Qwen3.5-2B systemist es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario Pleistocene para el proyecto ringzero, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0 (nivel de privilegio del kernel). El modelo actúa como agente del sistema: interpreta peticiones en lenguaje natural y las traduce en llamadas a herramientas propias del SO, como la lectura de `/proc`, `/sys`, ficheros, ajustes, memoria, programas y control de energía.

Se trata de un modelo de 2.274.069.824 parámetros (2B) con arquitectura Qwen3.5, que incluye una torre de visión heredada del checkpoint base sin modificar. El ajuste se realizó con LoRA de rango 8 y alpha 16 sobre las proyecciones de atención, DeltaNet y MLP de todos los bloques, y se distribuye tanto el modelo fusionado en bf16 como el adaptador PEFT por separado.

Su relevancia radica en que demuestra un caso de uso poco habitual: un agente de sistema operativo que prioriza la contención (preguntar al usuario o rechazar la llamada cuando la petición es ambigua o no encaja con las herramientas disponibles) frente a la agresividad de invocación. El autor advierte explícitamente de que no debe usarse como function caller general fuera de ringzero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención, capas DeltaNet y MLP; torre de visión del modelo base |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (modelo fusionado); Q8_0 (formato propio del motor ringzero, `systemist-2b-q8_0-v3.asmbin`) |
| Idiomas soportados | inglés e italiano (según datos de entrenamiento y prueba de chat) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador PEFT LoRA (`lora/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva su arquitectura completa, incluida la torre de visión, que no se modificó durante el ajuste. El fine-tuning se aplicó con LoRA de rango 8 y alpha 16, tasa de aprendizaje 5e-5, semilla 7, una época completa con scheduler coseno (22.320 pasos), seleccionando el paso 18.600 por mejor exact match de validación en registros de ringzero y menor pérdida de validación. Las proyecciones objetivo fueron las de atención, DeltaNet y MLP de todos los bloques, y la pérdida se calculó únicamente sobre los turnos del asistente (llamadas a herramientas y respuestas), tras el system prompt y la petición.

Los datos de entrenamiento no están publicados. Se usaron aproximadamente 42.000 registros distintos vistos en la época (60.000 con repeticiones), en inglés e italiano, cada uno con una petición y sus turnos objetivo (llamadas con argumentos, preguntas al usuario o respuestas planas). El conjunto se compone de TRAIN v2.4 (10.546 registros tras deduplicar, repetidos tres veces: mitad escritos a mano con reglas, mitad reescritos por un modelo mayor y verificados por un juez ciego, más contraejemplos de errores conocidos), TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas paso a paso contra un disco simulado y ejecuciones de programas registradas en el SO) y TRAIN v3 parte ajena (una muestra de unos 5.400 de 9.069 registros con llamadas y rechazos usando otros conjuntos de herramientas). Todas las llamadas objetivo pasan el validador de herramientas y los registros se contrastaron contra los conjuntos de evaluación con comprobaciones de 6-gramas, entidades y exactas, sin fugas duras.

## Capacidades

- Generación de texto conversacional en inglés e italiano, con respuestas planas cuando no procede invocar herramientas.
- Llamada a herramientas (tool calling) específica del conjunto de herramientas de ringzero: lectura de `/proc`, `/sys`, ficheros, ajustes, memoria, programas y control de energía.
- Cadenas multi-paso con verificación de estado: lecturas antes de escrituras y comprobación de que nada cambia fuera de la petición.
- Preguntar al usuario cuando la petición omite el objetivo o el valor, en lugar de actuar por defecto.
- Rechazo controlado de llamadas cuando la herramienta ofrecida no encaja o la petición no puede responderse con las herramientas disponibles.
- Capacidad de visión heredada del modelo base (torre sin modificar), aunque no se documenta su uso dentro de ringzero.
- Manejo correcto de confirmaciones y/N sin caídas ni errores registrados en la evaluación sellada.

## Casos de uso

- Agente de sistema operativo en ringzero: el modelo recibe peticiones en lenguaje natural y las traduce en llamadas a las herramientas del SO (lectura de `/proc`, `/sys`, ficheros, ajustes, memoria, energía). Es su uso previsto y el único recomendado por el autor.
- Edición multi-paso de ficheros y ajustes: cadenas del tipo "leer X y escribirlo en Y" resueltas con 15 de 16 aciertos en la evaluación, con verificación de que no se modifica nada fuera de la petición.
- Automatización de tareas administrativas en el SO: TASKBENCH midió 54 tareas de 84 completadas correctamente sobre el estado final del disco, con un 78,0 % de crédito parcial.
- Gestión de energía y programas: el conjunto de herramientas incluye control de energía y ejecución de programas, por lo que el modelo puede apagar, reiniciar o lanzar procesos a petición del usuario.
- Asistente con contención en entornos de riesgo: cuando la petición es ambigua, el modelo pregunta antes de actuar (15 de 16 tareas que requerían pregunta en TASKBENCH), lo que reduce escrituras no solicitadas (13 de 464 ítems en la evaluación sellada).
- Investigación en agentes de SO y alineación de tool calling: sirve como referencia de un ajuste que prioriza el rechazo y la pregunta frente a la invocación agresiva, con métricas públicas de BFCL v4 y When2Call.

## Benchmarks y rendimiento

Evaluación sellada de ringzero (722 peticiones en 27 clases, temperatura 0, gramática y comprobación de confianza activas, intervalos Wilson 95 %):

| 722 items sellados | Qwen3.5-2B base q8 | systemist 0.1.2 q8 | este modelo q8 |
|---|---:|---:|---:|
| Resultado del turno | 73,1 % [69,8; 76,2] | 88,5 % [86,0; 90,6] | 94,5 % [92,5; 95,9] |
| Primera llamada correcta | 73,0 % [69,6; 76,1] | 89,3 % [86,9; 91,4] | 94,7 % [92,9; 96,1] |
| Completamente correcto | 67,9 % [64,4; 71,2] | 88,4 % [85,8; 90,5] | 94,0 % [92,1; 95,5] |
| Argumentos exactos | 93,4 % (299/320) | 99,0 % (382/386) | 99,0 % (386/390) |
| Escrituras no solicitadas (de 464) | 26 | 20 | 13 |
| Caídas / manejo erróneo de y/N | 0 / 0 | 0 / 0 | 0 / 0 |

Comparación pareada del resultado del turno frente a 0.1.2: +6,0 puntos [+3,9; +8,0], 52 ítems ganados y 9 perdidos; frente al base, +21,3 puntos. Peticiones encadenadas: 15 de 16 frente a 7 de 0.1.2. En los 122 ítems escritos a mano: 91,0 % frente a 87,7 %.

TASKBENCH (84 tareas multi-paso retenidas, juzgadas sobre el estado final del disco): 54 completadas frente a 30 de 0.1.2; crédito parcial 78,0 % frente a 54,5 %; 4 tareas con acción no solicitada o destructiva frente a 11; preguntó primero en 15 de las 16 tareas que lo requerían (0.1.2: 11).

BFCL v4 y When2Call (bf16, con las herramientas y el prompt propios de cada benchmark):

| Benchmark | Qwen3.5-2B base | systemist 0.1.2 | este modelo |
|---|---:|---:|---:|
| When2Call, debería llamar: herramienta correcta (426) | 92,5 % | 94,4 % | 78,9 % |
| When2Call, debería preguntar: sin llamada (357) | 19,9 % | 7,3 % | 54,1 % |
| When2Call, no puede responder: sin llamada (417) | 57,1 % | 31,7 % | 83,9 % |
| BFCL v4 live_simple (258) | 71,3 % | 74,4 % | 58,9 % |
| BFCL v4 simple_python (400) | 76,5 % | 80,0 % | 77,8 % |
| BFCL v4 parallel (200) | 55,5 % | 68,5 % | 78,5 % |
| BFCL v4 irrelevance (240) | 79,2 % | 71,7 % | 95,0 % |
| BFCL v4 live_irrelevance (884) | 69,8 % | 44,1 % | 91,5 % |

Drift sobre un corpus de texto fijo (16 × 512 y 2 × 4096 tokens), comparando el fichero Q8_0 distribuido con el base bf16: KLD 0,0646, acuerdo top-1 del 88,42 %, perplejidad de 10,07 a 10,50. El autor indica que no supera la puerta de drift de los modelos 0.1.2 (KLD ≤ 0,04, top-1 ≥ 92 %) y que la descartó deliberadamente.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5 GB en bf16 para los pesos del modelo (2,27B parámetros × 2 bytes), más el coste de activaciones y caché KV; el repo completo ocupa 9,2 GB porque incluye también el adaptador LoRA.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, cabe en GPUs de consumo con 6-8 GB o más, como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores; para producción en bf16 son suficientes A10, L4, RTX 4090 o A100/H100 si se busca throughput.
- Cabe en GPU de consumo: sí, con al menos 6-8 GB de VRAM en bf16 o cuantizaciones de 8 bits.
- Opciones de despliegue: transformers (librería declarada), PEFT para el adaptador, y el motor propio de ringzero con su formato Q8_0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-2B systemist | 2,27B | no disponible | Específico de ringzero; contenido en otros conjuntos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | General, 71,3 % en live_simple | Apache 2.0 (según base) | Hugging Face |
| systemist 0.1.2 | 2,27B | no disponible | Específico de ringzero; versión anterior | Apache 2.0 | Historial del mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes de SO) en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: el autor desaconseja explícitamente emplearlo como function caller general fuera de ringzero. En BFCL v4 live_simple cae al 58,9 % y en When2Call de llamada correcta al 78,9 %, por debajo del base.
- Sesgo hacia la contención: el modelo pregunta o rechaza con frecuencia aunque la herramienta ofrecida encaje, lo que reduce la utilidad en escenarios que exigen invocación directa.
- Fuga de distribución en las ganancias de rechazo: parte de los registros de entrenamiento provienen de las mismas familias que When2Call y los ítems de irrelevancia de BFCL (descontaminados), por lo que las mejoras de contención son in-distribution; las pérdidas en live_simple y llamada correcta son la señal más fiable.
- Drift superior al umbral: KLD 0,0646 y acuerdo top-1 del 88,42 % frente al base, por encima de la puerta de 0,04 y 92 % que sí pasaron los modelos 0.1.2. El autor lo aceptó a cambio de los resultados dentro del SO.
- Idiomas limitados a inglés e italiano; no se documenta soporte de castellano.
- Datos de entrenamiento no publicados, lo que dificulta la auditoría y la reproducibilidad del ajuste.
- Riesgo de alucinación no cuantificado: no se publican métricas de fidelidad factual fuera del entorno de herramientas.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-2B deben verificarse por separado.
- El formato Q8_0 distribuido es específico del motor de ringzero (`systemist-2b-q8_0-v3.asmbin`), no un GGUF estándar; para otros motores hay que exportar los pesos fusionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto ringzero: https://github.com/tcsenpai/ringzero
- Pesos en formato del motor: https://huggingface.co/Pleistocene/ringzero
