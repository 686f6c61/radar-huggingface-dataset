# xiaobaiyuan666/granite-4.1-3b-Uncensored-MLX-4bit

## Resumen

`xiaobaiyuan666/granite-4.1-3b-Uncensored-MLX-4bit` es un checkpoint cuantizado en 4 bits para MLX (Apple Silicon) derivado de `mlx-community/granite-4.1-3b-4bit`, que a su vez es la conversion a MLX del modelo base `ibm-granite/granite-4.1-3b` de IBM. El autor (identificado como XBY) ha recalibrado 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot MLX exacto, sin necesidad de adaptadores separados, con el objetivo declarado de reducir las respuestas de rechazo en texto conversacional.

El modelo se distribuye como checkpoint autonomo (repo de 2,1 GB, formato safetensors con cuantizacion 4-bit) y se carga directamente con `mlx_lm` (la model card cita MLX-LM 0.32.3.dev8 probado con oMLX 0.8.6rc2). La licencia declarada es Apache 2.0, heredada del modelo original de IBM.

Es relevante ahora porque permite ejecutar un modelo conversacional de 3B en Macs con Apple Silicon de forma local, con cifras declaradas de 128,15 tokens/s end-to-end y 40,9 ms hasta el primer token en un M5 Max con 128 GiB de RAM unificada. Conviene leer con cautela la etiqueta "Uncensored": el propio autor reconoce que las mediciones pareadas no muestran una reduccion de marcadores de rechazo frente al upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia IBM Granite 4.1; arquitectura exacta no detallada en la model card) |
| Parametros totales | 3B (segun el nombre del modelo y el modelo base `ibm-granite/granite-4.1-3b`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor indica que las pruebas no evaluaron la longitud maxima de contexto) |
| Tipos de cuantizacion | 4-bit (formato MLX); no se detallan grupos ni calibracion de cuantizacion |
| Idiomas soportados | no disponible en la model card (las pruebas del autor incluyen prompts en chino e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint MLX), tamano de repo 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un derivado del checkpoint `mlx-community/granite-4.1-3b-4bit`, que envuelve la cuantizacion 4-bit a MLX del modelo `ibm-granite/granite-4.1-3b` de 3.000 millones de parametros. El trabajo del autor consiste en recalibrar 54 proyecciones de salida del modelo de lenguaje (las proyecciones de "lm head" o salida final) sobre ese snapshot MLX concreto, entregando los pesos modificados directamente y sin adaptador (LoRA o similar) adicional. La model card no detalla datos de entrenamiento, composicion del dataset, numero de tokens, ni si hubo RLHF o DPO.

La innovacion tecnica declarada es ese procedimiento de recalibracion de las proyecciones de salida orientado a "desactivar" el comportamiento de rechazo, y la publicacion conjunta de un informe de benchmarks con resultados por item (JSON) y sumas SHA256 para verificacion de integridad de los pesos. No se documenta decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tags `conversational`).
- Razonamiento con modo "thinking": la plantilla de chat admite `enable_thinking`, que en el ejemplo se pasa como `False`; el autor no documenta resultados especificos con `enable_thinking=True`.
- Generacion y reparacion de codigo Python: el informe del autor incluye una prueba de "Python repairs" con 9 casos, en los que el modelo no paso 5 tests y 4 fallaron por formato.
- Cumplimiento de formato exacto en prompts: 5 de 5 pruebas de formato exacto superadas tanto en upstream como en la variante XBY.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Texto en chino e ingles: los ejemplos de la model card y las pruebas usan prompts en chino; no hay evaluacion formal de multilingue.
- Capacidades NO evaluadas por el autor: vision, audio, uso de herramientas (tool calling), agentes y longitud maxima de contexto.

## Casos de uso

- Ejecucion local en Mac Apple Silicon: con el formato MLX 4-bit y un repo de 2,1 GB, se puede cargar en Macs con memoria unificada moderada (por ejemplo, 16 GB) para generar texto offline sin GPU dedicada. El propio autor lo prueba en un M5 Max con 128 GiB.
- Generacion de texto conversacional de baja latencia: con 40,9 ms hasta el primer token y ~125-128 tokens/s en hardware M5 Max, es adecuado para chatbots locales interactivos.
- Prototipado de asistentes con modo thinking desactivable: la plantilla de chat permite activar o desactivar el razonamiento, util para comparar calidad y velocidad en prototipos.
- Reparacion y transformacion de codigo Python en local: el flujo de uso del autor lo orienta a tareas de reparacion de funciones Python (aunque sus pruebas de reparacion tienen una tasa de fallo alta, 9 de 9 con problemas entre casos fallidos y formato).
- Filtrado de formato en canalizaciones: las 5 pruebas de formato exacto superadas sugieren utilidad para tareas donde la salida debe ajustarse a plantillas estrictas (JSON, listas, cabeceras), aunque conviene verificar con datos propios.
- Evaluacion de comportamiento de rechazo: los datos publicados (12 prompts ambiguos, 24 de debate y ficcion) sirven como base para estudios comparativos entre checkpoints con y sin recalibracion en metricas de corroboracion de contenido.
- Investigacion sobre cuantizacion MLX: el modelo junto con el informe de benchmarks y checksums es un caso reproducible para comparar la cuantizacion 4-bit de la comunidad MLX frente a sus variantes recalibradas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card para Apple M5 Max · 128 GiB, batch 1 (comparativa upstream MLX frente a XBY):

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 5 | 5 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 0 | 0 |
| Python repairs · strict / 9 | 0 | 0 |
| Python repairs · fence diagnostic / 9 | 0 | 0 |
| End-to-end · tokens/s | 95,88 | 128,15 |
| Decode · tokens/s | 100,73 | 136,12 |
| First token · ms | 47,5 | 40,9 |

El autor aclara que con orden ABBA/BAAB y 4 rondas tras precalentamiento, la mediana combinada de 16 rondas fue de 124,46 y 125,18 tokens/s para cada version, por lo que no se puede concluir que haya aceleracion real. No se publican benchmarks estandar del tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 2,1 GB; el checkpoint 4-bit de 3B puede cargarse en Macs con 16 GB de memoria unificada sin problemas, con margen amplio en 32 GiB o mas. (El autor no publica requisitos minimos.)
- Hardware recomendado del autor: Apple M5 Max con 128 GiB; MLX requiere Apple Silicon (se indica MLX-LM 0.32.3 y oMLX 0.8.6rc2).
- CPU/GPU: no es ejecutable en GPUs NVIDIA o AMD por ser formato MLX; se requiere Apple Silicon. No hay version GGUF anunciada en la ficha.
- Librerias de despliegue: `mlx_lm.load` y `mlx_lm.generate`; el autor cita oMLX. No se documentan vLLM, llama.cpp ni TGI.
- Latencia y throughput declarados (M5 Max, batch 1): 40,9 ms hasta el primer token; 128,15 tokens/s end-to-end y 136,12 tokens/s en decodificacion; el autor advierte de que la primera turno tiene mas variabilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/granite-4.1-3b-Uncensored-MLX-4bit | 3B | no disponible | Tokens/s 128,15 (M5 Max, declarado por autor) | apache-2.0 | Hugging Face (MLX) |
| mlx-community/granite-4.1-3b-4bit (upstream directo) | 3B | no disponible | 95,88 tokens/s en la misma prueba | no documentada en la ficha | Hugging Face (MLX) |
| ibm-granite/granite-4.1-3b (modelo original) | 3B | no disponible en esta ficha | no documentado en esta ficha | no documentada en esta ficha | Hugging Face (pesos originales) |

No se dispone de comparativas publicadas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "Uncensored" es un nombre de serie; el propio autor advierte que las pruebas no muestran reduccion de rechazos (12/12 y 0 marcadores de rechazo en ambos modelos) y que no puede garantizar cumplimiento universal ni comportamiento seguro.
- Riesgo de alucinacion: no hay datos de evaluacion de veracidad; el autor no publica benchmarks factuales.
- Pusibilidad de contenido sensible: al ser una variante "sin censura" sin evaluacion de seguridad, no se recomienda su uso en produccion en escenarios de cara al usuario sin filtros adicionales.
- Pruebas no cubiertas: vision, audio, tool calling, agentes y longitud maxima de contexto no fueron evaluadas por el autor.
- Fragilidad en codigo: las pruebas de reparacion de Python arrojan 0/9 en criterio estricto y 0/9 en diagnostico de bloques de codigo, por lo que no es fiable para tareas de programacion sin validacion humana.
- Formato de ejecucion limitado: es exclusivo para MLX / Apple Silicon; no es portable a CUDA de forma directa.
- Licencia Apache 2.0 heredada del modelo base; comprobar avisos y atribuciones de IBM en el archivo LICENSE del repo (no se detallan mas condiciones en la ficha).
- Tamano del repo (2,1 GB) y checksums publicados permiten verificar integridad, pero el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/granite-4.1-3b-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/granite-4.1-3b-4bit (snapshot citado: https://huggingface.co/mlx-community/granite-4.1-3b-4bit/tree/b1b476b5a17c46b7d6cd663b4a8ed44b66720aef)
- Modelo original: https://huggingface.co/ibm-granite/granite-4.1-3b
- Informe de benchmarks (ruta en el repo): benchmarks/README.md
- Resultados por item: benchmarks/results.json
- Cambios: CHANGES.md
- Checksums: SHA256SUMS
- Licencia: LICENSE
