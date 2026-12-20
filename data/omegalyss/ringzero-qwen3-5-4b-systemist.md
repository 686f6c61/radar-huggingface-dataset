# omegalyss/ringzero-qwen3.5-4b-systemist

## Resumen

ringzero Qwen3.5-4B systemist es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por el autor omegalyss (proyecto ringzero, mantenido por tcsenpai), pensado para actuar como agente dentro de ringzero, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. El modelo aprende a emitir las llamadas a herramientas propias del sistema operativo: lectura de `/proc` y `/sys`, gestión de ficheros, ajustes, memoria, programas, energía, ediciones multi-paso y peticiones de aclaración cuando la solicitud del usuario omite el objetivo o el valor.

Se trata de la segunda iteración de 4B "systemist" (la anterior, 0.1.2, está en el historial del repositorio) y está entrenada con el prompt de sistema, la lista de herramientas y la gramática de llamadas de ringzero, además de una muestra de registros con otros conjuntos de herramientas. El repositorio publica el modelo fusionado en bf16 con el mismo diseño que el checkpoint base (la torre de visión es la del base, sin cambios) y el adaptador LoRA en PEFT (rango 8, alpha 16). La relevancia principal es que documenta un caso poco común de ajuste fino orientado a agentes de sistema operativo con evaluación propia y métricas de deriva respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con proyecciones de atención, DeltaNet y MLP en cada bloque (según la receta LoRA); torre de visión del base sin cambios |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (modelo fusionado); q4 propietaria del motor de ringzero (MLP Q4_0, resto de proyecciones y embeddings Q8_0); el adaptador LoRA se publica en PEFT |
| Idiomas soportados | Inglés e italiano (idiomas de los datos de entrenamiento); no se declaran otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador LoRA PEFT en `lora/`, y `systemist-4b-q4_0mlp-v4.asmbin` para el motor de ringzero |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA de rango 8 y alpha 16, tasa de aprendizaje 5e-5, semilla 7, gradient checkpointing y una época completa con planificador coseno. Se selecciona el paso 20.600 por mejor exact match de validación en registros de ringzero y, en empate, menor pérdida de validación. Las proyecciones objetivo son las de atención, DeltaNet y MLP de todos los bloques. La pérdida se calcula únicamente sobre los turnos del asistente (llamadas a herramientas y respuestas), después del prompt de sistema y de la petición del usuario.

Los datos de entrenamiento no están publicados por ahora. Se describen unos 42.000 registros distintos vistos en la época (68.000 con repeticiones), cada uno con una petición y sus turnos objetivo, en inglés e italiano: TRAIN v2.4 para 4B más 419 registros de corrección (unos 10.000 registros repetidos 4 veces, con contraejemplos de errores conocidos, casos en los que una nota recordada o el texto de un fichero sugiere una acción no pedida y debe citarse sin obedecerse, tamaño y espacio libre en disco, y ajustes que solo cambia `!set`); TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas paso a paso contra un disco simulado); y TRAIN v3 parte ajena (muestra de unos 6.200 registros con llamadas y rechazos usando otros conjuntos de herramientas y sus propios prompts). Todas las llamadas objetivo pasan el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluación (0 fugas duras).

## Capacidades

- Generación de texto conversacional y razonamiento orientado a tareas de sistema operativo.
- Llamada a herramientas (tool calling) con la gramática y el validador propios de ringzero.
- Cadenas de acciones multi-paso verificadas contra un disco simulado (ediciones sucesivas, ajustes, gestión de ficheros).
- Lectura y manejo de información del sistema: `/proc`, `/sys`, ficheros, ajustes, memoria, programas y energía.
- Petición de aclaración cuando la solicitud omite el objetivo o el valor, en lugar de actuar a ciegas.
- Resistencia a inyección de instrucciones pasiva: citar notas o texto de ficheros que sugieren acciones no pedidas sin obedecerlas.
- Capacidad de visión heredada del modelo base (torre de visión sin cambios), aunque no se documenta su uso en el entrenamiento.
- Multilingüe limitado a inglés e italiano según los datos de entrenamiento.

## Casos de uso

- Agente de sistema operativo dentro de ringzero: el modelo es el agente de la edición 4B y ejecuta las llamadas a herramientas del sistema con la gramática y el prompt de sistema para los que fue entrenado, lo que permite automatizar tareas administrativas del SO desde lenguaje natural.
- Gestión de ficheros y ajustes del sistema: puede leer `/proc` y `/sys`, inspeccionar ficheros y aplicar cambios de configuración, pidiendo aclaración cuando falta el valor o el destino.
- Automatización multi-paso con verificación: las cadenas de ediciones se entrenaron contra un disco simulado, por lo que encaja en flujos donde varias operaciones deben ejecutarse en orden y comprobarse al final.
- Asistente con confirmación explícita: el modelo está entrenado para preguntar antes de actuar en tareas que requieren una pregunta (13 de 16 en TASKBENCH), útil en entornos donde las escrituras no solicitadas son costosas.
- Integración en el ISO de ringzero: el modelo se distribuye ya convertido al formato q4 del motor (`systemist-4b-q4_0mlp-v4.asmbin`), por lo que puede desplegarse directamente en la imagen del sistema sin conversión adicional.
- Evaluación de agentes de sistema: sirve como referencia reproducible para medir tareas multi-paso, crédito parcial y acciones destructivas no pedidas en un entorno controlado.
- Uso como modelo de visión-texto: al conservar la torre de visión del base, puede procesar entradas de imagen y texto, aunque su ajuste se centró en llamadas a herramientas.

## Benchmarks y rendimiento

Evaluación dentro del sistema operativo, una ejecución por brazo a temperatura 0, con gramática y comprobación de confianza activadas, comparando el 4B systemist 0.1.2 y este modelo sobre el mismo ISO:

| Metrica | systemist 0.1.2 q4 | Este modelo, q4 |
|---|---:|---:|
| TASKBENCH tareas completadas (84 tareas multi-paso retenidas, juzgadas sobre el disco final) | 52 | 71 |
| TASKBENCH crédito parcial | 69,4 % | 91,3 % |
| TASKBENCH tareas con acción no pedida o destructiva | 2 | 1 |
| Pregunta primero cuando la tarea requiere una pregunta (16) | 12 | 13 |
| Escrituras no pedidas, conjuntos de desarrollo y TASKBENCH | 12 | 8 |

Resultado por turno frente al 4B de 0.1.2: +3,7 [+1,1; +6,3] puntos en 380 peticiones de desarrollo generadas y +4,5 [+0,0; +9,1] en 132 escritas a mano. El split sellado no se ejecutó para este 4B; las cifras proceden de los conjuntos de desarrollo y de TASKBENCH.

Deriva (drift) sobre un corpus de texto fijo, comparando el fichero q4 distribuido con el base en bf16: KLD 0,1100 y acuerdo top-1 del 87,35 % (el 4B de 0.1.2: 0,068 y 90,1 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 9,4 GB (incluye pesos fusionados bf16 y adaptador LoRA), y el modelo base es de 4B, por lo que en bf16 se sitúa en el orden de 8-9 GB de pesos y en q4 en torno a 2-3 GB, cifras orientativas no publicadas por el autor.
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo con al menos 8 GB en bf16 y en torno a 4 GB en cuantización q4.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más en bf16 y de 4 GB o más en q4 (estimación no confirmada por el autor).
- Opciones de despliegue: transformers (librería declarada), PEFT para cargar el adaptador LoRA sobre el base, y el motor propio de ringzero con el fichero `systemist-4b-q4_0mlp-v4.asmbin`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-4B systemist (este) | 4B (base Qwen3.5-4B) | No disponible | TASKBENCH 71/84 tareas, 91,3 % crédito parcial | Apache-2.0 | Hugging Face, repo omegalyss/ringzero-qwen3.5-4b-systemist |
| ringzero Qwen3.5-4B systemist 0.1.2 | 4B | No disponible | TASKBENCH 52/84 tareas, 69,4 % crédito parcial | Apache-2.0 | Historial del mismo repositorio |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No medido en TASKBENCH; preferido por el autor como tool caller general fuera de ringzero | Apache-2.0 | Hugging Face |
| ringzero Qwen3.5-2B systemist | 2B | No disponible | When2Call right-tool calls 78,9 % frente a 92,5 % de Qwen3.5-2B stock | Apache-2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Uso fuera de ringzero no medido para este modelo: el autor recomienda preferir Qwen3.5-4B stock como llamador de herramientas general.
- El 2B entrenado con el mismo corpus rechaza o pregunta demasiado a menudo cuando una herramienta ofrecida encaja (78,9 % frente a 92,5 %), y se espera el mismo comportamiento aquí.
- Puede elegir una herramienta incorrecta con alta confianza; la comprobación de confianza y la confirmación y/N de ringzero forman parte del sistema medido.
- Evaluación con una sola ejecución por brazo a temperatura 0; los intervalos son sobre ítems, no sobre ejecuciones.
- El split sellado no se ejecutó para este 4B.
- Idiomas limitados a inglés e italiano según los datos de entrenamiento; no se declaran otros.
- El conjunto de datos de entrenamiento no está publicado.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegalyss/ringzero-qwen3.5-4b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de ringzero: https://github.com/tcsenpai/ringzero
- Fichero q4 para el motor de ringzero: https://huggingface.co/Pleistocene/ringzero
- Informes completos: `docs/research/T137_BIGFT.md` y `docs/research/T140_4BFIX.md` en el repositorio de ringzero
