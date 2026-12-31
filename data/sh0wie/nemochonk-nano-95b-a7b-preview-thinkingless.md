# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Thinkingless es un adaptador LoRA de rango 1 (`thinkingless.safetensors`, 85,6 KiB) publicado por el usuario sh0wie para el modelo base NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX, una variante de Mistral 5 Nano Preview etiquetada como "chonkmetal". No es un modelo completo, sino una direccion de steering calibrada de forma cerrada (sin pasos de gradiente) que actua unicamente sobre la fase de razonamiento delimitada por las etiquetas think, reduciendo de forma agresiva los tokens de razonamiento generados.

El adaptador modifica `mlp.shared_experts.w2` (la proyeccion `shared_expert.down_proj` de los modulos LatentMoE) en 6 capas concretas (22, 23, 24, 27, 28 y 30) con `alpha=0.22`, y fija `answer_lora_scale: 0.0` para que el prefill, las respuestas y las llamadas a herramientas se ejecuten con los pesos base sin alteraciones. Su interes practico es doble: por un lado, recorta cerca del 49 % de los tokens de razonamiento en una suite de evaluacion de 28 tareas sin degradar el rendimiento en codigo, matematicas y logica (20/20); por otro, se carga en caliente en el runtime `chonkmetal` sobre Apple Silicon sin necesidad de redistribuir un fork de 49 GiB.

El proyecto es claramente experimental y orientado a la comunidad de inferencia local en Mac: el checkpoint base esta en estado Preview, el metodo de calibracion tarda unos 150 segundos en un M4 Max con 5,2 GiB de RSS pico y el harnes de evaluacion completo de Terminal-Bench 2.1 seguia en ejecucion en el momento de publicar la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 (direccion de steering cerrada) sobre un modelo base Mistral con capas LatentMoE |
| Parametros totales | Modelo base: 95B (segun el identificador del repo); adaptador: rango 1 sobre 6 capas, fichero de 85,6 KiB |
| Parametros activos | 7B (A7B, segun el identificador del repo; modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 y Q4 en el checkpoint base referenciado (`Q4-MXFP4-MTP-MLX`); el adaptador se exporta en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adapatador `thinkingless.safetensors`; checkpoint base en formato MLX) |

## Arquitectura y entrenamiento

El modelo base es una variante MoE de Mistral identificada como NemoChonk-Nano-95B-A7B, con expertos compartidos (`mlp.shared_experts`) y capas LatentMoE; el adaptador indexa 6 de ellas (22, 23, 24, 27, 28 y 30) y actua sobre la entrada de 4096 dimensiones de `shared_experts.w2`. El checkpoint base esta cuantizado en Q4-MXFP4 y se distribuye en formato MLX con soporte de decodificacion especulativa (MTP, segun el identificador `Q4-MXFP4-MTP-MLX`).

El entrenamiento del adaptador no usa descenso de gradiente ni datos etiquetados de forma supervisada convencional: es una calibracion cerrada en cuatro pasos. Primero se recogen pasos completos y sin truncar de Terminal-Bench 2.1 (`terminus-2`) que terminan en el token real de cierre de think (30 muestras de entrenamiento sobre 9 tareas, 13 de validacion sobre 4 tareas reservadas). Despues se etiqueta el razonamiento activo (primer 65 % -> 0) frente a los finales reales previos al cierre (ultimos `min(28, max(10, L//6))` -> 1), balanceando por posicion logaritmica para que la direccion mida preparacion de respuesta y no posicion del token; el AUC de validacion cruzada alcanza 0,813 en la capa 23, con correlacion posicional `rpos` entre -0,14 y +0,05. A continuacion se calcula la direccion de lectura `d_out = sign(dot(ffn_conn.write_weight, model.head_read_weight)) * normalize((lm_head["[/THINK]"] - mean(lm_head[hesitation_tokens])) * model.norm)` y se ajusta la diferencia de centroides balanceada por posicion en cada capa, exportando pesos BF16 de rango 1 con `think_lora_scale: "1.0"` y `answer_lora_scale: "0.0"`. El script `make_thinkingless.py` (~18 KiB) reproduce todo el proceso sin pasos de gradiente.

## Capacidades

- Reduccion de la verbosidad del razonamiento: acorta la fase interna de pensamiento del modelo base manteniendo la precision en tareas de codigo, matematicas y logica (20/20 en la suite de evaluacion).
- Inferencia con pesos base intactos fuera de la fase de pensamiento: con `answer_lora_scale: 0.0`, el prefill, las respuestas finales y las llamadas a herramientas usan los pesos originales.
- Comportamiento confirmado con `reasoning_effort="off"`: con la fase think vacia, la salida del adaptador y la del base son identicas bit a bit (`96/96` tokens en la comprobacion publicada).
- Soporte de agentes multi-paso: evaluado en tareas agenticas de Terminal-Bench 2.1 con el runtime `chonkmetal` y el harnes Paracode, con un 91,8 % de acierto de cache de prefijo.
- Carga en caliente sin reinicio mediante `/v1/adapters/reload` en `chonkmetal`, con escala ajustable en vivo (`think_lora_scale` de 0,0 a 1,0).
- Uso desde Apple Silicon a traves de MLX (libreria del repo: `mlx`).
- Generacion de codigo, matematicas y logica heredadas del modelo base; no se documentan capacidades adicionales (vision, audio, multilingue) en la informacion disponible.

## Casos de uso

- Agentes autonomos de linea de comandos en macOS: el adaptador reduce el consumo de tokens de razonamiento un 48,8 % en la suite de 28 pruebas y el tiempo de pared un 39,7 %, lo que abarata el coste por tarea en flujos de ejecucion de terminal con muchas llamadas encadenadas.
- Iteracion rapida sobre tareas de codificacion: en las 20 pruebas de codigo, matematicas y logica la tasa de acierto se mantiene en 20/20 con los tokens de razonamiento practicamente reducidos a la mitad (9.489 -> 4.838), util para pipelines de CI locales donde la latencia del agente importa.
- Gestion de tareas agenticas de edicion a gran escala: en Terminal-Bench 2.1, la tarea `large-scale-text-editing` completo con 3.766 tokens frente a 5.708 del base (-34,0 %), para escenarios de refactorizacion automatizada donde el presupuesto de contexto limita el numero de pasos.
- Desarrollo local en Apple Silicon: el adaptador de 85,6 KiB se carga en caliente en `chonkmetal` sobre un M4 Max sin reinstalar el modelo base, ideal para probar politicas de razonamiento (agresiva frente a conservadora) segun el tipo de consulta.
- Servicio de chat con modo de bajo esfuerzo: fijando `think_lora_scale` a 0,78 o 1,0 segun la tolerancia a fallos de restricciones ajustadas, se puede usar el modelo para asistencia conversacional con presupuestos de tokens reducidos.
- Calibracion reproducible por terceros: `make_thinkingless.py` y los ficheros `calibration_report.json` y `eval_28.json` permiten regenerar el adaptador sobre releases finales del checkpoint base, util para equipos que quieran adaptar el metodo a otros dominios de tareas.
- Investigacion en weight-space programming: el caso ilustra una tecnica de steering totalmente cerrada y sin gradiente como alternativa a LoRA tradicional o a forks completos de 49 GiB, aplicable a proyectos de investigacion sobre control de comportamiento en modelos MoE.

## Benchmarks y rendimiento

Suite fuera de muestra de 28 tareas (`eval_28.json`, M4 Max 128 GB, `temperature=0.0`, `reasoning_effort=low`):

| Arm | Repo 20 | Hard 8 | All 28 | Reasoning tok (all 28) | Total tok (all 28) | Wall (all 28) | Fails |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `base` | 20/20 | 8/8 | 28/28 | 13.207 (1,00x) | 16.365 (1,00x) | 216,7 s | ninguno |
| `thinkingless` | 20/20 | 7/8 | 27/28 | 6.760 (-48,8 %, 1,95x) | 9.863 (-39,7 %, 1,66x) | 132,6 s (1,63x) | `h_order` |

En las 20 pruebas de codigo, matematicas y logica exclusivamente: 20/20, tokens de razonamiento 9.489 -> 4.838 (-49,0 %, 1,96x) y tiempo de pared 168,9 s -> 106,8 s (1,58x).

Corte inicial de 5 tareas agenticas de Terminal-Bench 2.1 en `chonkmetal` (commit 555344f, 91,8 % de acierto de cache de prefijo) frente al baseline del 28 de diciembre:

| Tarea | Visto antes? | Base -> Thinkingless | Tokens de finalizacion | Tiempo de ejecucion del agente |
| --- | :---: | :---: | ---: | ---: |
| `regex-log` | Si (invisible) | 1 -> 1 | 22.931 -> 6.770 (-70,5 %) | 345,3 s -> 81,2 s (4,25x) |
| `large-scale-text-editing` | Si (invisible) | 1 -> 1 | 5.708 -> 3.766 (-34,0 %) | 133,5 s -> 127,2 s (-4,7 %) |
| `llm-inference-batching-scheduler` | No | 1 -> 1 | 16.022 -> 5.252 (-67,2 %) | 338,8 s -> 89,9 s (3,77x) |
| `overfull-hbox` | No | 0 -> 1 | 14.581 -> 6.233 (-57,3 %) | 256,2 s -> 130,5 s (1,96x) |
| `constraints-scheduling` | No | 1 -> 1 | 2.451 -> 3.256 (+32,8 %) | 34,5 s -> 47,0 s (+36,1 %) |
| Total (5 tareas) | | 4/5 -> 5/5 | 61.693 -> 25.277 (-59,0 %, 2,44x) | 1.108,3 s -> 475,9 s (-57,1 %, 2,33x) |
| Total (2 invisibles) | | 2/2 -> 2/2 | 28.639 -> 10.536 (-63,2 %, 2,72x) | 478,8 s -> 208,4 s (-56,5 %, 2,30x) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador es un fichero de 85,6 KiB en BF16; el coste computacional relevante recae en el checkpoint base cuantizado en Q4/MXFP4 de ~95B parametros totales (7B activos), cuyo peso en disco no se especifica en la informacion disponible.
- Hardware medido: Apple M4 Max con 128 GB de memoria unificada, con un pico de RSS de 5,2 GiB durante la calibracion (que procesa el modelo base cargado).
- GPU recomendadas: no disponibles; el proyecto esta orientado a Apple Silicon mediante MLX y el runtime `chonkmetal`. No se documenta despliegue en GPU NVIDIA/AMD.
- Cabe en GPU de consumo: el adaptador es trivial (85,6 KiB); el modelo base Q4 en MLX requiere memoria unificada suficiente (no se especifica el minimo en la informacion disponible).
- Opciones de despliegue: `chonkmetal` (requiere commit 555344f o posterior para el gating exacto por fila del cierre de think en lotes de verificacion especulativa), servidor HTTP en `http://127.0.0.1:8080` con endpoint `/v1/adapters/reload` y `/v1/chat/completions`; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la suite de 28 tareas, 132,6 s de tiempo de pared frente a 216,7 s del base (1,63x); en el corte agentico de 5 tareas, 475,9 s frente a 1.108,3 s (2,33x). No hay cifras de tokens/s aisladas.

## Comparativa con modelos similares

| Version | Parametros | Contexto | Rendimiento (suite 28) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thinkingless` (este) | Adaptador rango 1 sobre base 95B-A7B | No disponible | 27/28, 6.760 tok de razonamiento, 132,6 s | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| `base` (`NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX`) | 95B totales / 7B activos | No disponible | 28/28, 13.207 tok de razonamiento, 216,7 s | Apache 2.0 (hereda del repo base) | Hugging Face |
| Fork completo "thinkingless" (hipotetico, senalado en la model card) | 49 GiB | No disponible | No disponible | No disponible | No publicado |
| Otros adaptadores LoRA tradicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint base es un Preview: la calibracion esta hecha sobre una version preliminar y las tareas de evaluacion pueden cambiar en la version final; el autor recomienda recalibrar con `make_thinkingless.py`.
- El harnes completo de 20 tareas de Terminal-Bench 2.1 (incluida `regex-chess`) seguia en ejecucion; 3 de las 5 tareas del corte agentico solapaban con las tareas de calibracion de `terminus-2`.
- Con `think_lora_scale` a 1,0 fallo `h_order` en la suite de 28 pruebas (27/28); el propio autor indica que con 0,78 pasa, por lo que el valor de escala es un parametro sensible al tipo de tarea.
- En `constraints-scheduling`, el adaptador aumento el consumo de tokens (+32,8 %) y el tiempo de ejecucion (+36,1 %) respecto al base: la reduccion no es uniforme y puede empeorar en tareas con restricciones muy ajustadas.
- La licencia Apache 2.0 se aplica al adaptador; la disponibilidad y condiciones del modelo base (Mistral 5 Nano Preview) no se detallan en la informacion disponible.
- Dependencia del runtime `chonkmetal` en un commit concreto (555344f o posterior) para el gating exacto por fila del cierre de think en lotes de verificacion especulativa; versiones anteriores pueden producir comportamiento incorrecto.
- El proyecto esta centrado en Apple Silicon y MLX; no se documenta soporte para otras plataformas ni hardware.
- Riesgo de alucinacion, sesgos conocidos, limitaciones de contexto y cobertura de idiomas: no disponibles en la informacion suministrada.
- La salida del modelo base puede contener tokens `[/THINK]`; la eficacia del adaptador depende de que el checkpoint base utilice ese token como marcador de cierre de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless
- Modelo base: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Repositorio del runtime: https://github.com/eyaltoledano/chonkmetal
- Paper: no disponible
- Blog: no disponible
- Demos: no disponible
