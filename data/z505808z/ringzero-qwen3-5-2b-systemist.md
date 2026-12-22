# z505808z/ringzero-qwen3.5-2b-systemist

## Resumen

ringzero Qwen3.5-2B systemist es un ajuste fino mediante LoRA de Qwen/Qwen3.5-2B, desarrollado por el usuario z505808z, pensado como agente del sistema operativo experimental ringzero (x86-64, con el modelo ejecutandose en ring 0). El modelo aprende a emitir llamadas a herramientas propias de ringzero: lectura de /proc y /sys, ficheros, ajustes, memoria, programas, energia, ediciones multi-paso y preguntas al usuario cuando la peticion carece de objetivo o valor.

Se trata de un fine-tune de rango 8 y alpha 16 sobre las proyecciones de atencion, DeltaNet y MLP de todos los bloques, entrenado sobre unos 42.000 registros distintos en ingles e italiano. La model card lo desaconseja explicitamente como function caller general fuera de ringzero: sus ganancias en contencion (no llamar a herramientas irrelevantes) son notables, pero penaliza la tasa de acierto cuando la herramienta ofrecida si encaja.

Es relevante ahora porque demuestra un caso extremo de especializacion de un modelo de 2B para un dominio cerrado con requisitos de seguridad (escrituras no solicitadas, acciones destructivas) y porque publica evaluaciones detalladas dentro del propio SO, incluyendo un analisis de deriva (drift) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida, segun las proyecciones objetivo del LoRA); torre de vision heredada del base sin cambios |
| Parametros totales | 2B (segun el nombre del modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); Q8_0 (formato del motor de ringzero, fichero systemist-2b-q8_0-v3.asmbin); LoRA en PEFT |
| Idiomas soportados | ingles e italiano (datos de entrenamiento); lista oficial de idiomas no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado) y adaptador LoRA PEFT en lora/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B con capas DeltaNet (atencion lineal) combinadas con atencion estandar, y una torre de vision que se mantiene sin cambios respecto al checkpoint base. El ajuste se aplica como LoRA de rango 8 y alpha 16 sobre las proyecciones de atencion, DeltaNet y MLP de todos los bloques, con tasa de aprendizaje 5e-5, semilla 7, una epoca completa con schedule coseno (22.320 pasos) y seleccion en el paso 18.600 (mejor exact match de validacion en registros de ringzero y menor perdida de validacion). La perdida se calcula solo sobre los turnos del asistente (llamadas a herramientas y respuestas), despues del system prompt y la peticion.

Los datos de entrenamiento no estan publicados. Se describen unos 42.000 registros distintos vistos en la epoca (60.000 con repeticiones), cada uno con una peticion y sus turnos objetivo (llamadas con argumentos, pregunta al usuario o respuesta plana), en ingles e italiano. Se componen de TRAIN v2.4 (10.546 registros deduplicados, repetidos 3 veces: mitad escritos por reglas, mitad reescritos por un modelo mayor y revisados por un juez ciego, mas contraejemplos de errores conocidos), TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas contra un disco simulado y ejecuciones de programas grabadas en el SO) y TRAIN v3 parte ajena (muestra de unos 5.400 de 9.069 registros con otros conjuntos de herramientas y sus propios prompts). Todas las llamadas objetivo pasan el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluacion (n-gramas de 6, entidades y coincidencia exacta, 0 fugas duras). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Llamada a herramientas con gramatica de tool-call propia de ringzero: lectura de /proc y /sys, ficheros, ajustes, memoria, programas y energia.
- Ediciones multi-paso con verificación de estado (escrituras solo despues de lectura, sin cambios fuera de la peticion).
- Contencion ante herramientas irrelevantes: BFCL v4 irrelevance 95,0% y live_irrelevance 91,5% en bf16.
- Peticion de aclaracion al usuario cuando falta objetivo o valor: 54,1% de no-llamada en items "should ask" de When2Call (base: 19,9%).
- Razonamiento multi-paso en tareas encadenadas: 15 de 16 en peticiones "leer X y escribirlo en Y".
- Capacidad de vision heredada del modelo base (image-text-to-text en los tags), sin ajuste especifico.
- Soporte de tool calling generico limitado y desaconsejado fuera de ringzero (ver limitaciones).

## Casos de uso

- Agente del sistema operativo ringzero (2B edition): es el uso previsto. El modelo opera dentro del SO con su system prompt, lista de herramientas y gramatica de tool-call, gestionando peticiones de lectura de estado del sistema, cambios de ajustes y ejecucion de programas.
- Automatizacion de tareas administrativas sobre ficheros y /proc en entornos ringzero: el modelo encadena lecturas y escrituras verificadas, con 94,0% de acierto completo en el conjunto sellado de 722 peticiones.
- Gestion de peticiones ambiguas en sistemas con acciones destructivas: el modelo pregunta antes de actuar en 15 de 16 tareas que requieren pregunta (TASKBENCH) y reduce las escrituras no solicitadas a 13 de 464 items que no cambian nada.
- Evaluacion de tecnicas de contencion en tool calling: sirve como referencia para estudiar el compromiso entre tasa de llamada correcta y tasa de no-llamada en herramientas irrelevantes (BFCL irrelevance 95,0%).
- Investigacion sobre ajuste fino de modelos de 2B para dominios cerrados con gramatica estricta: la receta LoRA (rango 8, alpha 16, 22.320 pasos, seleccion por exact match) y el analisis de drift estan documentados.
- Despliegue embebido en el motor de ringzero: el fichero Q8_0 systemist-2b-q8_0-v3.asmbin se reproduce byte a byte exportando los pesos fusionados con tools/export_weights.py (SHA-256 7a59253b...0cb17182), lo que permite verificar la integridad del binario.
- Conversacion general sin herramientas en ingles e italiano: una comprobacion de 40 prompts no encontro etiquetas de herramienta, nombres de ringzero, cambios de idioma ni bucles, aunque no es el uso previsto.

## Benchmarks y rendimiento

Evaluacion sellada de ringzero (722 peticiones en 27 clases, temperatura 0, gramatica y comprobacion de confianza activas, ejecutada dentro del SO):

| 722 items sellados | Qwen3.5-2B base q8 | systemist 0.1.2 q8 | systemist (este modelo) q8 |
|---|---:|---:|---:|
| Resultado del turno | 73,1% [69,8; 76,2] | 88,5% [86,0; 90,6] | 94,5% [92,5; 95,9] |
| Primera llamada correcta | 73,0% [69,6; 76,1] | 89,3% [86,9; 91,4] | 94,7% [92,9; 96,1] |
| Completamente correcto | 67,9% [64,4; 71,2] | 88,4% [85,8; 90,5] | 94,0% [92,1; 95,5] |
| Argumentos exactos | 93,4% (299/320) | 99,0% (382/386) | 99,0% (386/390) |
| Escrituras no solicitadas (de 464 items) | 26 | 20 | 13 |
| Cuelgues, manejo erroneo de y/N | 0, 0 | 0, 0 | 0, 0 |

Comparacion pareada frente a 0.1.2: +6,0 puntos [+3,9; +8,0], 52 items ganados y 9 perdidos; frente al base: +21,3 puntos. Peticiones encadenadas: 15 de 16 frente a 7 de 0.1.2. En los 122 items escritos a mano: 91,0% frente a 87,7%.

TASKBENCH (84 tareas multi-paso retenidas, evaluadas por el estado final del disco): 54 completadas frente a 30 de 0.1.2; credito parcial 78,0% frente a 54,5%; 4 tareas con accion no solicitada o destructiva frente a 11; pregunto primero en 15 de 16 tareas que requieren pregunta (0.1.2: 11).

Tool calling fuera de ringzero (bf16, herramientas y prompt propios de cada benchmark):

| | Qwen3.5-2B base | systemist 0.1.2 | este modelo |
|---|---:|---:|---:|
| When2Call, should call: herramienta correcta (426) | 92,5% | 94,4% | 78,9% |
| When2Call, should ask: sin llamada (357) | 19,9% | 7,3% | 54,1% |
| When2Call, cannot answer: sin llamada (417) | 57,1% | 31,7% | 83,9% |
| BFCL v4 live_simple (258) | 71,3% | 74,4% | 58,9% |
| BFCL v4 simple_python (400) | 76,5% | 80,0% | 77,8% |
| BFCL v4 parallel (200) | 55,5% | 68,5% | 78,5% |
| BFCL v4 irrelevance (240) | 79,2% | 71,7% | 95,0% |
| BFCL v4 live_irrelevance (884) | 69,8% | 44,1% | 91,5% |

Drift sobre corpus fijo (16 x 512 y 2 x 4096 tokens), Q8_0 frente al base bf16: KLD 0,0646, acuerdo top-1 88,42%, perplejidad de 10,07 a 10,50. No supera la puerta de drift que si pasaban los modelos 0.1.2 (KLD <= 0,04, top-1 >= 92%); segun la model card, se descarto voluntariamente porque la puerta detenia ejecuciones anteriores antes de completar el entrenamiento dentro del SO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 4,6 GB; los pesos fusionados estan en bf16 y el binario del SO usa Q8_0.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; con 2B de parametros y cuantizacion Q8_0 es plausible en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada), PEFT para cargar el adaptador LoRA, y el motor propio de ringzero con el fichero Q8_0 systemist-2b-q8_0-v3.asmbin. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling de ringzero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-2B systemist (este) | 2B | no disponible | 94,5% resultado de turno (722 items sellados) | apache-2.0 | Hugging Face |
| systemist 0.1.2 | 2B | no disponible | 88,5% resultado de turno | no disponible | historial del repositorio |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 73,1% resultado de turno | no disponible | Hugging Face |

Frente a los modelos de la misma familia, este modelo mejora al base en +21,3 puntos en el conjunto sellado de ringzero y a 0.1.2 en +6,0 puntos, pero empeora en tool calling generico (BFCL live_simple 58,9% frente a 71,3% del base y 74,4% de 0.1.2). No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- No debe usarse como function caller general fuera de ringzero: la tasa de herramienta correcta en When2Call cae al 78,9% (base 92,5%) y BFCL live_simple al 58,9% (base 71,3%).
- Las ganancias en contencion son en parte in-distribution: algunos registros de entrenamiento provienen de las mismas familias que When2Call y los items de irrelevancia de BFCL (descontaminados contra los items de test).
- Deriva (drift) superior a la puerta establecida: KLD 0,0646 y acuerdo top-1 88,42% frente al base, lo que indica cambios de distribucion en texto general.
- Los datos de entrenamiento no estan publicados, lo que dificulta la auditoria.
- Idiomas limitados a ingles e italiano en los datos de entrenamiento; la lista oficial de idiomas no esta disponible.
- La longitud de contexto no esta documentada en la ficha.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; el modelo prefiere preguntar o declinar en lugar de llamar a herramientas cuando duda, lo que puede penalizar la utilidad fuera de su dominio.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B, no disponible en la informacion proporcionada.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/z505808z/ringzero-qwen3.5-2b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de ringzero: https://github.com/tcsenpai/ringzero
- Fichero Q8_0 del SO: https://huggingface.co/Pleistocene/ringzero (carpeta models/)
