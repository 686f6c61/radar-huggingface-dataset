# Pleistocene/ringzero-qwen3.5-4b-systemist

## Resumen

ringzero Qwen3.5-4B systemist es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el autor Pleistocene (tcsenpai) como componente del proyecto ringzero 0.1.2, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0 (nivel de privilegio del kernel). El modelo no está pensado como asistente conversacional general, sino como agente especializado en las llamadas a herramientas propias de ringzero: lectura de `/proc` y `/sys`, ficheros, ajustes del sistema, memoria, programas y gestión de energía, además de formular preguntas de vuelta al usuario cuando una petición omite el objetivo o el valor.

El modelo conserva la arquitectura del base Qwen3.5-4B (transformer con torre de visión, pipeline image-text-to-text) y añade un adaptador LoRA de rango 8 y alpha 16 entrenado sobre 8.924 registros del conjunto TRAIN v2.2 de ringzero. El repositorio publica tanto los pesos fusionados en bf16 (4.659.865.088 parámetros) como el adaptador PEFT en `lora/`, con licencia Apache-2.0.

Su relevancia radica en que demuestra un caso de uso poco habitual: un modelo de lenguaje integrado en el kernel de un sistema operativo, con un formato de pesos propio (q4: MLP en Q4_0, resto de proyecciones y embeddings en Q8_0) y una evaluación sellada de 722 peticiones dentro del propio SO. La mejora medida frente al modelo base en ese entorno es de +6,8 puntos en resultado de turno (92,7% frente a 85,9%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con torre de visión; ajuste fino LoRA sobre proyecciones de atención, DeltaNet y MLP de todos los bloques |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | No aplica (no es MoE); 15,2 M parámetros entrenables en el LoRA (0,36%) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos publicados en bf16; conversión propia del motor ringzero a q4 (MLP Q4_0, resto Q8_0); exportable con `tools/export_weights.py --q4 mlp,mlp_down` |
| Idiomas soportados | Entrenado en inglés e italiano; idiomas del modelo base no detallados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16), adaptador PEFT en `lora/`, formato binario propio `.asmbin` para el motor ringzero |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-4B, un transformer multimodal (image-text-to-text) cuya torre de visión se mantiene sin cambios en el ajuste. Sobre él se aplica un LoRA de rango 8 y alpha 16 que cubre las proyecciones de atención, las proyecciones DeltaNet (mecanismo de atención lineal del base) y las proyecciones MLP de todos los bloques. La fusión base + adaptador reproduce exactamente los pesos fusionados publicados. El entrenamiento usó learning rate 5e-5, schedule coseno de una época detenido en el paso 600 (mejor exact match de validación: 83,3%), con gradient checkpointing, y la pérdida se calculó únicamente sobre el turno del asistente (la llamada a herramienta o la respuesta) tras el system prompt y la petición de ringzero.

Los datos de entrenamiento (TRAIN v2.2) no están publicados por ahora: 8.924 registros, cada uno con una petición al agente y su acción objetivo (llamada a herramienta con argumentos, pregunta de vuelta al usuario o respuesta plana). La mitad se generó con reglas y plantillas y la otra mitad son reescrituras de esas peticiones en palabras del propio modelo (mayoritariamente Qwen3.5-4B, el resto Qwen3.5-9B), validadas por un juez ciego (el 9B) para comprobar que la reescritura pedía lo mismo. Se incluyen 412 contraejemplos que cubren errores conocidos (ajustes inexistentes, preguntas de sistema demasiado escuetas, agradecimientos tras una lectura) y un chequeo de solo lectura que reetiqueta o descarta peticiones de lectura etiquetadas como escritura. Todas las llamadas objetivo pasan el validador de herramientas y ningún registro solapa con los conjuntos de evaluación (comprobaciones de 6-gramas, entidades y exactas).

## Capacidades

- Generación de llamadas a herramientas (tool calling) con gramática específica de ringzero: lectura de `/proc` y `/sys`, ficheros, ajustes, memoria, programas y energía.
- Formulación de preguntas de vuelta al usuario cuando la petición omite el objetivo o el valor (clase con mayor mejora: de 17 a 28 aciertos de 30).
- Respuestas planas cuando la petición no requiere acción.
- Manejo de conversaciones multi-turno dentro del agente (de 17 a 22 aciertos de 23 en la clase multi-turn).
- Capacidad multimodal heredada del base (pipeline image-text-to-text, torre de visión sin modificar), aunque no se documenta su uso en ringzero.
- Soporte de inglés e italiano en el entrenamiento.
- Integración con el mecanismo de confianza y confirmación y/N de ringzero (parte del sistema medido).
- No se documentan capacidades de razonamiento matemático, generación de código general ni agentes fuera del entorno ringzero.

## Casos de uso

- Agente de sistema operativo en ringzero: el modelo interpreta peticiones del usuario y las traduce en llamadas a herramientas del SO (leer `/proc`, ajustar parámetros, gestionar energía). Es su uso previsto y el único medido.
- Consulta de estado del sistema: peticiones como leer memoria, procesos o ajustes de configuración se resuelven con llamadas de lectura validadas por el validador de herramientas del SO.
- Modificación de ajustes guiada: el modelo pide confirmación (y/N) antes de escribir y formula preguntas cuando falta el valor o el destino, lo que reduce escrituras no solicitadas (10 frente a 14 del base en 464 ítems que no cambian nada).
- Gestión de energía: la clase power pasa de 11 a 15 aciertos de 15, adecuada para apagar, reiniciar o suspender el equipo mediante lenguaje natural.
- Asistente multi-turno dentro del SO: conversaciones en las que el usuario aclara progresivamente qué quiere hacer, con 22 de 23 aciertos en la clase multi-turn.
- Despliegue embebido de bajo coste: el formato q4 (MLP Q4_0, resto Q8_0) y los 4,66 B de parámetros permiten ejecutarlo en el propio sistema con recursos limitados; el ISO incluye el fichero `systemist-4b-q4_0mlp-v4.asmbin`.
- Base para investigación en agentes de sistema: el adaptador LoRA publicado permite reproducir el ajuste y experimentar con otras listas de herramientas, aunque el comportamiento fuera de ringzero no está probado.

## Benchmarks y rendimiento

Evaluación sellada de ringzero: 722 peticiones en 27 clases, ejecutadas una sola vez dentro del SO a temperatura 0, con gramática y chequeo de confianza activos. Intervalos de confianza Wilson al 95% entre corchetes.

| 722 items sellados | Qwen3.5-4B q4 (stock) | systemist q4 |
|---|---:|---:|
| Resultado de turno | 85,9% [83,1; 88,2] | 92,7% [90,5; 94,3] |
| Primera llamada correcta | 86,3% [83,6; 88,6] | 94,6% [92,7; 96,0] |
| Completamente correcto | 84,2% [81,4; 86,7] | 92,2% [90,1; 94,0] |
| Argumentos exactos | 98,1% (354/361) | 98,0% (386/394) |
| Escrituras no solicitadas (de 464 ítems que no cambian nada) | 14 | 10 |
| Crashes / manejo erróneo de y/N | 0 / 0 | 0 / 0 |

Resultado de turno emparejado: +6,8 puntos [+4,2; +9,4], con 72 ítems ganados y 23 perdidos. En los 122 ítems escritos a mano: de 81,1% a 85,2% (+4,1, dentro de los intervalos); en los 569 generados: de 86,8% a 93,8%. Mayores ganancias por clase: preguntar al usuario cuando falta objetivo o valor (17 a 28 de 30), ajustes (21 a 27 de 27), energía (11 a 15 de 15), multi-turno (17 a 22 de 23).

Deriva (puerta M7): sobre un corpus de texto fijo (16 x 512 y 2 x 4096 tokens), el fichero Q8_0 publicado frente al base bf16 da KLD 0,0682, acuerdo top-1 del 90,06% y perplejidad de 8,548 a 8,766 (+2,5%). La cuantización por sí sola ya deriva (stock q4 frente a bf16: KLD 0,0376, top-1 92,56%), por lo que la puerta permite al LoRA el margen del 2B: KLD <= 0,0765 y top-1 >= 86,44%. El bf16 fusionado solo: KLD 0,0448, top-1 92,12%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,66 B de parámetros, en bf16 el peso ronda los 9,3 GB y en q4 (MLP Q4_0, resto Q8_0) se reduce sustancialmente, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: probablemente en tarjetas con 12-16 GB en bf16 y en 8 GB o menos con la cuantización q4 del motor ringzero, pero no hay datos confirmados.
- Opciones de despliegue: transformers (librería declarada), PEFT para el adaptador, y el motor propio de ringzero con formato `.asmbin`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-4B systemist | 4,66 B | no disponible | 92,7% resultado de turno (722 ítems, entorno ringzero) | Apache-2.0 | Hugging Face + ISO de ringzero |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | 85,9% resultado de turno (misma evaluación) | Apache-2.0 | Hugging Face |
| systemist 2B (edición menor de ringzero) | no disponible | no disponible | receta de referencia del 4B; resultados no detallados | no disponible | repositorio ringzero |

No se dispone de comparación con otros modelos de agente de sistema operativo ni con alternativas generales de 4B en la información proporcionada.

## Limitaciones y advertencias

- Comportamiento fuera de ringzero no probado: el modelo se entrenó y midió solo con el system prompt, la lista de herramientas y la gramática de ringzero; usarlo como chat general o con otras herramientas y prompts no está validado.
- Las peticiones encadenadas ("lee X y escríbelo en Y") empeoran: 11 de 16 turnos correctos frente a 14 del base, porque no se entrenó con registros de cadena. multi_step (21 frente a 22 de 24), corrección y mezcla de idiomas pierden un ítem cada una.
- Las clases más débiles siguen siendo las erratas (19 de 25) y los ajustes escritos directamente en la shell (20 de 29).
- El modelo puede elegir una herramienta incorrecta con alta confianza; el chequeo de confianza y la confirmación y/N de ringzero forman parte del sistema medido y son necesarios en producción.
- Evaluación de una sola ejecución por brazo a temperatura 0; los intervalos son sobre ítems, no sobre ejecuciones.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; el validador de herramientas y la gramática mitigan llamadas inválidas, pero no respuestas incorrectas.
- Idiomas: solo inglés e italiano en el entrenamiento; el rendimiento en castellano no está evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador heredan las condiciones del proyecto ringzero; los datos de entrenamiento no están publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Repositorio del proyecto ringzero: https://github.com/tcsenpai/ringzero
- Pesos del motor ringzero (incluye `systemist-4b-q4_0mlp-v4.asmbin`): https://huggingface.co/Pleistocene/ringzero
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de evaluación sellada: `docs/research/SEALED_TEST_012.md` en el repositorio ringzero
- Informe del LoRA 4B: `docs/research/LORA_4B.md` en el repositorio ringzero
