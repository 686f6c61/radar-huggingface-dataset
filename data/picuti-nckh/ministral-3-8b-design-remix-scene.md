# picuti-nckh/Ministral-3-8B-design-remix-scene

## Resumen

Ministral-3-8B-design-remix-scene es un ajuste fino por supervisión (SFT) del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario picuti-nckh para la competición White Circle Halo (track ft-mistral). El modelo está especializado en edición de diseño gráfico: recibe instrucciones para modificar un diseño que no puede ver directamente, lo lee como un grafo a través de dos herramientas (`find(text)` e `inspect(id)`) y responde con la edición en formato JSON. Sobre esa base añade animaciones de entrada, animaciones de grupo y escenas de parallax 2.5D.

La relevancia de este checkpoint es acotada pero clara: demuestra que un modelo de 8.900 millones de parámetros puede aprender una tarea estructurada de búsqueda en grafo con uso de herramientas y salida JSON verificable, alcanzando un 95,3 % de recompensa media en el split test_scene frente al 5,0 % del modelo base. Es la tercera etapa de un pipeline de tres LoRA SFT encadenadas, cada una fusionada en los pesos antes de la siguiente.

El modelo es de nicho: no es un asistente general, sino un componente de un sistema mayor en el que un renderizador separado dibuja la escena. Su valor está en la evaluación de capacidades de tool calling con restricciones de presupuesto de llamadas y en la generación de JSON estructurado fiable, no en tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), ajuste fino LoRA SFT sobre Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.918.026.240 (8,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el modelo base admite cuantizaciones estándar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 17,9 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Dataset de entrenamiento | picuti-nckh/halo-design-remix |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI. Sobre esa base se aplicaron tres etapas de SFT con LoRA mediante el framework Halo, fusionando cada adaptador en los pesos antes de iniciar la siguiente etapa. La etapa 1 entrenó con `sft_train_animate.jsonl` (4.702 conversaciones de referencia, 2.361 de ellas animadas). La etapa 2 usó `sft_train_animate_group_mix.jsonl` (3.776 conversaciones, mitad de filas de grupo y mitad de la etapa 1). La etapa 3 usó `sft_train_scene_mix.jsonl` (4.316 conversaciones, mitad de filas de parallax y mitad de la etapa 2). El repositorio contiene el adaptador de la etapa 3 fusionado en los pesos de la etapa 2.

Todas las conversaciones fueron generadas por un solver programado que produce el mínimo número de llamadas a herramientas que resuelve cada fila, junto con las respuestas reales de las herramientas y la respuesta de referencia. La innovación técnica no está en la arquitectura, sino en la formulación de la tarea: el modelo debe localizar elementos en un grafo de diseño mediante aristas de similitud (`same_color`, `same_font`), respetar un presupuesto de llamadas y emitir JSON con ediciones, animaciones GSAP `fromTo` en una única timeline o una descripción de escena (IDs de elementos frontal y medio más parámetros de cámara). En las escenas de parallax, el modelo no elige qué destacar: deduce qué elementos significan las aristas y copia los valores de cámara indicados en la instrucción.

## Capacidades

- Edición de diseño gráfico estructurada: interpreta instrucciones en inglés y responde con JSON de edición sobre un grafo de elementos.
- Uso de herramientas: llamadas a `find(text)` e `inspect(id)` con presupuesto limitado de llamadas.
- Animaciones de entrada: selecciona uno de siete efectos con duración, easing y punto de inicio, y emite tweens GSAP `fromTo` en una timeline.
- Animaciones de grupo: identifica el grupo de elementos enlazados por aristas `same_color` o `same_font` y los anima en orden posicional.
- Escenas de parallax 2.5D: determina elementos frontal y medio a partir de aristas y emite el bloque `scene` con los IDs y la cámara.
- Razonamiento multi-paso acotado: la recompensa exige resolver la tarea dentro del presupuesto de llamadas.
- Capacidad multilingüe: limitada al inglés según la model card.
- Sin modo de razonamiento extendido, visión, audio ni tool calling genérico fuera del dominio de diseño.

## Casos de uso

- Edición automatizada de plantillas de diseño: el modelo recibe una instrucción de cambio sobre un diseño LICA o GenPoster-100K, navega el grafo con `find` e `inspect` y devuelve el JSON de edición que un renderizador aplica. Adecuado porque la tarea está formulada exactamente así en el entrenamiento.
- Generación de animaciones de entrada en pipelines de marketing: a partir de una instrucción con efecto, duración y easing, produce tweens GSAP listos para insertar en una timeline de un reproductor web.
- Animación coordinada de grupos de elementos: cuando el diseño tiene elementos con el mismo color o fuente, el modelo localiza el grupo y los anima en secuencia según su posición.
- Creación de escenas de parallax para presentaciones o landings: el modelo deduce las capas frontal y media desde las aristas y emite los parámetros de cámara que un renderizador 2.5D consume.
- Evaluación de agentes con presupuesto de herramientas: sirve como banco de pruebas para medir precisión de tool calling y validez de JSON estructurado en un dominio cerrado y verificable.
- Componente de un sistema de diseño asistido: integrado como planificador que traduce lenguaje natural a operaciones de edición sobre un grafo, dejando el renderizado a un módulo separado.
- Investigación en SFT multi-etapa: el pipeline de tres LoRA encadenadas con mezcla de datos de etapas previas es replicable para estudiar olvido catastrófico y transferencia entre subtareas.

## Benchmarks y rendimiento

Recompensa media sobre 3 semillas, 4 muestras por fila, temperatura 0,7, en diseños de test reservados:

| Split | Filas | Modelo base | Antes de etapa 3 | Este modelo |
|---|---|---|---|---|
| test_scene | 285 | 0,050 | 0,554 | 0,953 |
| test_scene_fresh (segunda extracción) | 289 | no disponible | 0,569 | 0,955 |
| test (ediciones simples, 1 a 3 pasos) | 329 | 0,234 | 0,972 | 0,975 |
| test_animate | 329 | no disponible | 0,975 | 0,976 |
| test_animate_group | 288 | no disponible | 0,949 | 0,948 |

MMLU-Pro (1.400 preguntas, 100 por materia, 3 semillas, re-corrección laxa):

| Modelo | Puntuación |
|---|---|
| Modelo base | 0,545 |
| Antes de etapa 3 | 0,576 |
| Este modelo | 0,553 |

En 81 respuestas de chat cotidiano el modelo no realiza ninguna llamada a herramienta ni escribe JSON de edición. En la semilla 0 de la segunda extracción de parallax, el 1,5 % de los episodios nombra una escena inválida, el 0,7 % una escena incorrecta y el 1,2 % responde erróneamente sin edición.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de contexto y caché KV; en la práctica se recomienda al menos 24 GB.
- En cuantización de 8 bits: unos 9-10 GB de VRAM; en 4 bits: unos 5-6 GB, aunque no se han publicado mediciones específicas para este checkpoint.
- GPU recomendadas: H100 (única configuración medida, con vLLM 0.32.0), A100 40/80 GB para BF16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 ajustado o en cuantizaciones de 8/4 bits; en RTX 3090 (24 GB) es viable con cuantización.
- Opciones de despliegue: vLLM es la única validada por el autor; llama.cpp, Ollama y TGI son opciones plausibles al ser un transformer Mistral estándar, pero no están verificadas en la model card.
- Latencia y throughput: no disponibles; solo se indica que las mediciones se hicieron en H100 con vLLM 0.32.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Ministral-3-8B-design-remix-scene (este) | 8,9 B | no disponible | apache-2.0 | Edición de diseño con animaciones y parallax | 0,953 en test_scene |
| Ministral-3-8B-design-remix (checkpoint enviado) | 8,9 B | no disponible | apache-2.0 | Edición de diseño con animaciones | no disponible en esta ficha |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9 B | no disponible | apache-2.0 | Asistente general | 0,050 en test_scene; 0,545 en MMLU-Pro |

No se dispone de datos publicados de otros modelos comparables en esta tarea específica de edición de diseño como búsqueda en grafo.

## Limitaciones y advertencias

- Dominio muy restringido: solo edita diseños representados como grafo con las herramientas `find` e `inspect`; no procesa imágenes ni píxeles.
- Datos sintéticos: las ediciones, animaciones y escenas se generaron sobre layouts LICA y pósteres GenPoster-100K, lo que puede limitar la generalización a diseños reales con estructuras distintas.
- Capas a nivel de elemento completo: no cubre la separación de una fotografía en capas de profundidad para parallax.
- Idioma: solo inglés; no hay soporte verificado de castellano ni de otras lenguas.
- Riesgo de alucinación estructural: entre el 0,7 % y el 1,5 % de los episodios de parallax producen escenas inválidas o incorrectas, y un 1,2 % responde sin edición.
- Degradación leve en conocimiento general: MMLU-Pro baja de 0,576 a 0,553 respecto a la etapa anterior, lo que sugiere cierto olvido tras el SFT específico.
- Licencia del modelo Apache 2.0, pero los datos de entrenamiento son CC BY-NC 4.0, lo que puede condicionar el uso comercial del modelo derivado según la interpretación legal.
- Validación limitada: solo se ha medido en H100 con vLLM 0.32.0; no hay datos de latencia, throughput ni comportamiento en otras pilas de inferencia.
- El modelo no elige qué destacar en una escena: solo ejecuta la instrucción; el renderizado corre a cargo de un componente separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/picuti-nckh/Ministral-3-8B-design-remix-scene
- Checkpoint enviado a la competición: https://huggingface.co/picuti-nckh/Ministral-3-8B-design-remix
- Dataset de entrenamiento: https://huggingface.co/datasets/picuti-nckh/halo-design-remix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Writeup "Design remix as graph search": https://huggingface.co/spaces/picuti-nckh/design-remix
