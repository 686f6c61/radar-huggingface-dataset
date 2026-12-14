# xbill9/gemma-4-E2B-it-qat-agent-lora

## Resumen

`xbill9/gemma-4-E2B-it-qat-agent-lora` es un adaptador LoRA (PEFT) para el modelo Gemma 4 E2B-it de Google, publicado por el usuario xbill9. El adaptador se entrenó con QLoRA sobre 1.238 trayectorias de uso de herramientas generadas por Gemma 4 12B, con el objetivo de especializar un modelo pequeño (E2B) en tareas de agente con tool calling dentro de un espacio de trabajo de ficheros de texto.

El adaptador se sirve mediante llama.cpp con la bandera `--lora` sobre el GGUF Q4_0 exacto de los pesos QAT del modelo base, y también puede cargarse con PEFT sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized`. El autor reporta que, en 500 tareas de evaluación retenidas, el modelo E2B con este adaptador acierta 480, frente a 177 del E2B sin adaptador y 422 del Gemma 4 12B que actuó como profesor.

La relevancia de esta ficha radica en que demuestra que un adaptador LoRA de ~24 millones de parámetros entrenado en una GPU de 8 GB puede llevar a un modelo de 2B a un rendimiento superior al de un modelo de 12B en una tarea de agente concreta, con latencia media de 3,3 segundos por tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Gemma 4 E2B-it; transformer decoder con tablas de embedding por capa y torres de visión y audio (no usadas en el adaptador) |
| Parámetros totales | 24.158.208 parámetros entrenables en el adaptador LoRA (r=16, alpha=32); el modelo base tiene una tabla de embedding por capa de 2,35B parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo con `-c 131072`) |
| Tipos de cuantización | Base QAT Q4_0 (GGUF exacto); adaptador en f16 (GGUF) y safetensors PEFT; entrenamiento con NF4 (bitsandbytes, doble cuantización, cómputo bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp, f16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized` (commit 6befbaca), un modelo Gemma 4 E2B-it con cuantización QAT Q4_0. El LoRA tiene rango 16, alpha 32, sin dropout, y se aplica a las proyecciones q/k/v/o/gate/up/down de todas las capas del decoder, con 24.158.208 parámetros entrenables. Durante el entrenamiento, las lineales del modelo de lenguaje se mantuvieron en 4 bits NF4 con doble cuantización y cómputo en bf16.

Los datos de entrenamiento provienen del dataset `xbill9/gemma-4-agent-trajectories-12b`: 1.238 ejecuciones exitosas de Gemma 4 12B (GGUF Q4_0 exacto) sobre semillas 1000-1149, donde el modelo respondió correctamente a través de `submit_answer`. La pérdida se calculó solo en los turnos del asistente (llamadas a herramientas y respuestas finales), renderizados con la plantilla de chat del checkpoint y las definiciones exactas de herramientas de Google ADK. Se procesaron 5,67M tokens, de los cuales 176k fueron entrenados. El optimizador fue AdamW con lr 1e-4, warm-up de 10 pasos y decaimiento coseno, batch 1 con acumulación de 8 pasos, 1 época (155 pasos), semilla 0. El entrenamiento se realizó en una RTX 3050 OEM de 8 GB, con pico de 6.653 MiB y una duración de 4,9 horas. La pérdida pasó de 0,200 en el paso 1 a una media de 0,020 en los últimos 10 pasos.

Para caber en 8 GB, la tabla de embedding por capa de 2,35B parámetros permaneció en RAM del sistema en bf16 y se consultó en CPU; las torres de visión y audio quedaron en CPU sin usarse; y las puntuaciones del siguiente token se calcularon solo en las posiciones entrenadas. El texto del asistente que acompañaba a una llamada a herramienta se excluyó del texto de entrenamiento, porque la plantilla de chat de Gemma 4 lo renderiza después de la respuesta de la herramienta. El entrenador completo está en `code/train_qlora.py`. La conversión a GGUF se hizo con `convert_lora_to_gguf.py` de llama.cpp en el commit d1044bc82, en f16.

## Capacidades

- Generación de texto y razonamiento dentro de un espacio de trabajo de ficheros de texto.
- Tool calling / function calling con cuatro herramientas concretas: `list_files(dir)`, `read_file(path, start_line=1)` (60 líneas por llamada), `search(text)` y `submit_answer(answer)`.
- Ejecución de agentes multi-paso con hasta 12 llamadas a herramientas por tarea.
- Resolución de preguntas sobre ficheros de configuración, manifiestos de despliegue, listas de personas y logs: puerto de un servicio, propietario de un servicio, número de pager del propietario y código de error en un log.
- Integración con Google ADK 2.16.1 a través de LiteLLM y llama-server.
- Capacidades multilingües: no disponible.
- Modo de razonamiento: el comando de ejemplo usa `--reasoning off`; no se detalla si el adaptador conserva la capacidad de razonamiento del modelo base.
- Capacidades de visión y audio: las torres existen en el modelo base pero quedaron en CPU sin usarse durante el entrenamiento; no se reporta su rendimiento con el adaptador.

## Casos de uso

- Agente de diagnóstico de configuración: el modelo puede inspeccionar un directorio de configuraciones y manifiestos de despliegue con `list_files` y `read_file` para responder qué puerto escucha un servicio. Es adecuado porque el adaptador está especializado exactamente en esa tarea y el autor reporta 146/150 aciertos en la categoría "puerto de un servicio".
- Localización de propietarios de servicios: dado un roster de personas y un servicio, el modelo busca con `search` y responde quién es el propietario. El adaptador reporta 99/100 aciertos en esa categoría, frente a 62/100 del E2B base.
- Extracción de números de pager: el modelo localiza el número de pager del propietario de un servicio a partir del roster. El adaptador reporta 135/150 aciertos, frente a 28/150 del E2B base.
- Análisis de logs para códigos de error: el modelo lee logs con `read_file` y extrae un código de error concreto. El adaptador reporta 100/100 aciertos, igual que el 12B profesor.
- Automatización de soporte técnico de primer nivel: el agente puede responder preguntas operativas sobre infraestructura leyendo ficheros de configuración, con latencia media de 3,3 segundos por tarea en una RTX 3050 de 8 GB.
- Despliegue en hardware de consumo: al caber en 8 GB de VRAM con el GGUF Q4_0 y el adaptador f16, puede ejecutarse en estaciones de trabajo modestas o portátiles con GPU consumer, sirviendo como agente local sin depender de la nube.
- Evaluación de destilación de agentes: el adaptador sirve como ejemplo reproducible de destilación de trayectorias de un modelo de 12B a uno de 2B mediante QLoRA, con el dataset y el código de entrenamiento publicados.

## Benchmarks y rendimiento

Resultados en 500 tareas de test (semillas de workspace 0-49), Google ADK 2.16.1 → LiteLLM → llama-server, temperatura 0, máximo 12 llamadas a herramientas por tarea, RTX 3050 OEM 8 GB:

| Modelo | Aciertos de 500 | Respuesta enviada vía `submit_answer` | Segundos medios por tarea |
|---|---:|---:|---:|
| E2B Q4_0 | 177 | 231 | 3,6 |
| E4B Q4_0 | 206 | 203 | 6,2 |
| 12B Q4_0 (profesor) | 422 | 421 | 11,4 |
| E2B Q4_0 + este adaptador (base QAT) | 480 | 499 | 3,3 |
| E2B Q4_0 + adaptador `bf16-base/` | 411 | 452 | 4,0 |

Por tipo de pregunta (aciertos / tareas):

| Tipo | E2B | 12B | Este adaptador | `bf16-base/` |
|---|---:|---:|---:|---:|
| Código de error en un log | 76/100 | 100/100 | 100/100 | 100/100 |
| Propietario de un servicio | 62/100 | 91/100 | 99/100 | 91/100 |
| Número de pager de un propietario | 28/150 | 104/150 | 135/150 | 81/150 |
| Puerto de un servicio | 11/150 | 127/150 | 146/150 | 139/150 |

Tests exactos pareados (McNemar, dos colas) sobre las mismas 500 tareas:

- Este adaptador frente a E2B: 309 tareas que solo el adaptador acertó, 6 que solo E2B acertó, p = 4,0e-83.
- Este adaptador frente al 12B: 64 / 6, p = 2,4e-13.
- Este adaptador frente al adaptador `bf16-base/`: 77 / 8, p = 2,8e-15.
- Adaptador `bf16-base/` frente al 12B: 39 / 50, p = 0,29.

Ningún par (pregunta, respuesta) de las tareas de test aparece en los datos de entrenamiento. La redacción de las preguntas se repite (90 de 500) porque provienen de plantillas, pero cada semilla genera su propio workspace, por lo que las respuestas difieren.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 6.653 MiB durante el entrenamiento en una RTX 3050 OEM de 8 GB; la inferencia con GGUF Q4_0 y adaptador f16 usa menos, pero no se da una cifra exacta.
- GPU recomendadas: RTX 3050 OEM 8 GB es la hardware usada en las ejecuciones puntuadas; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para el GGUF Q4_0.
- Cabe en GPU consumer: sí, en GPUs de 8 GB o más; el autor usó una RTX 3050 OEM de 8 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), PEFT con transformers (`Gemma4ForConditionalGeneration` + `PeftModel`), Google ADK a través de LiteLLM.
- Latencia y throughput: 3,3 segundos medios por tarea en las 500 tareas de test con RTX 3050 OEM 8 GB, temperatura 0 y hasta 12 llamadas a herramientas. No se reporta throughput en tokens por segundo.
- Comando de ejemplo con llama.cpp:

```
llama-server -m gemma-4-E2B-it-q4_0-exact.gguf -ngl 99 -c 131072 -fa 1 --jinja --reasoning off \
  --lora gemma-4-E2B-it-agent-lora-qat-f16.gguf
```

Las ejecuciones puntuadas usaron llama.cpp 7182ef71e con estas banderas más `-ot per_layer_token_embd\.weight=CUDA0` y el drafter MTP QAT de E2B (`-md ... --spec-type draft-mtp --spec-draft-n-max 2`). La fuerza del adaptador se puede ajustar por petición con `"lora": [{"id": 0, "scale": 1.0}]`; escala 0 devuelve la salida del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aciertos en la tarea (500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2B Q4_0 (base) | 2B (E2B) | 131.072 | 177 | Apache 2.0 (Gemma 4) | Hugging Face |
| E4B Q4_0 | 4B (E4B) | No disponible | 206 | Apache 2.0 (Gemma 4) | Hugging Face |
| 12B Q4_0 (profesor) | 12B | No disponible | 422 | Apache 2.0 (Gemma 4) | Hugging Face |
| E2B Q4_0 + este adaptador | 2B + 24,2M LoRA | 131.072 | 480 | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| E2B Q4_0 + adaptador `bf16-base/` | 2B + 24,2M LoRA | 131.072 | 411 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en la misma tarea; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea y un conjunto concreto de cuatro herramientas; el autor indica explícitamente que no se midieron chat general, otras herramientas ni otros benchmarks.
- Riesgo de alucinación: no se reporta una evaluación específica de alucinación fuera de la tarea; el rendimiento en la tarea es 480/500, no perfecto.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: los idiomas soportados no están disponibles en la información; las preguntas de la tarea están en inglés según los ejemplos de herramientas.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de la licencia de Gemma 4 para uso comercial.
- El adaptador requiere el modelo base `google/gemma-4-E2B-it-qat-q4_0-unquantized`; no es un modelo autónomo.
- Para caber en 8 GB durante el entrenamiento se dejaron en CPU la tabla de embedding por capa y las torres de visión y audio; no se reporta el comportamiento del adaptador con visión o audio.
- El texto del asistente que acompañaba a una llamada a herramienta se excluyó del entrenamiento, lo que puede afectar a la generación de texto intermedio junto a llamadas a herramientas.
- El adaptador `bf16-base/` es una variante del mismo entrenamiento sobre pesos bf16; su rendimiento es inferior (411 frente a 480) y no debe confundirse con el adaptador principal.
- Los resultados se obtuvieron con llama.cpp 7182ef71e y banderas específicas; otras versiones o configuraciones pueden dar resultados distintos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/xbill9/gemma-4-E2B-it-qat-agent-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF exacto Q4_0 del QAT: https://huggingface.co/xbill9/gemma-4-E2B-it-qat-q4_0-exact-gguf
- Dataset de trayectorias: https://huggingface.co/datasets/xbill9/gemma-4-agent-trajectories-12b
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
