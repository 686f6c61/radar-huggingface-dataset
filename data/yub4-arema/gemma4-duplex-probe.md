# yub4-arema/gemma4-duplex-probe

## Resumen

`gemma4-duplex-probe` es un repositorio de pesos auxiliares publicado por el usuario `yub4-arema` que implementa una sonda GRU ligera para deteccion de turnos de conversacion en tiempo real (full-duplex) sobre el modelo base `google/gemma-4-12B-it-qat-q4_0-gguf`. No es un modelo de lenguaje completo: contiene unicamente los pesos de la sonda (aproximadamente 50 MB en `probe_weights.npz`), la configuracion de la cabeza de clasificacion y los valores de calibracion. El modelo base Gemma 4 de 12B no se modifica ni se incluye en el repositorio.

La sonda consume los estados ocultos congelados del modelo Gemma 4 12B y emite cada 240 ms una etiqueta de estado de turno entre cuatro clases: `IDLE`, `LISTEN`, `SPEAK` y `YIELD`. Esta funcionalidad es relevante para sistemas de voz conversacionales que necesitan decidir cuando el asistente debe hablar, escuchar, ceder el turno o permanecer inactivo, un problema clasico de los pipelines de dialogo en tiempo real.

El proyecto se distribuye junto a un runtime externo en el repositorio `yub4-arema/gemma4-duplex-12B` (etiqueta `v0.9.0`) que lee los pesos con NumPy puro. La evaluacion reportada por el autor (`eval_v2`, Gates 0-3) indica un F1 de 0.9096 en la deteccion de turnos, 57/60 en interrupciones consecutivas y 0/40 en falsas paradas ante respuestas de confirmacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda GRU ligera sobre estados ocultos congelados de Gemma 4 12B |
| Parametros totales | No disponible (pesos de la sonda: aproximadamente 50 MB en `probe_weights.npz`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 4 12B) |
| Tipos de cuantizacion | No aplica a la sonda; el modelo base usa QAT `Q4_0` en formato GGUF |
| Idiomas soportados | Japones (`ja`) |
| Licencia | No disponible en la ficha; el autor indica que el uso del modelo base se rige por los terminos de uso de Gemma |
| Formato de pesos | NumPy `.npz` (`probe_weights.npz`) para la sonda; GGUF para el modelo base |
| Tamano del repositorio | 0.1 GB |
| Modelo base | `google/gemma-4-12B-it-qat-q4_0-gguf` |
| Frecuencia de inferencia de la sonda | Cada 240 ms |
| Clases de salida | `IDLE`, `LISTEN`, `SPEAK`, `YIELD` |
| Runtime | `yub4-arema/gemma4-duplex-12B` (etiqueta `v0.9.0`) |

## Arquitectura y entrenamiento

La sonda es una red GRU que toma como entrada los estados ocultos del modelo Gemma 4 12B congelado y produce, cada 240 ms, una clasificacion de estado de turno entre cuatro clases. El modelo base no se modifica en ningun momento: la sonda actua como una cabeza de clasificacion externa que lee las representaciones internas del transformer. Esta separacion permite reutilizar el modelo de lenguaje sin reentrenarlo y anadir la funcionalidad de turn-taking como un modulo independiente.

El repositorio incluye tres artefactos: `probe_weights.npz` (pesos de la GRU, aproximadamente 50 MB), `probe_config.json` (configuracion de la cabeza, sesgos e histeresis) y `calibration.json` (valores de calibracion y evaluacion de referencia). El runtime se ejecuta con NumPy puro, sin dependencias de frameworks de deep learning. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de estado de turno conversacional en cuatro clases (`IDLE`, `LISTEN`, `SPEAK`, `YIELD`) cada 240 ms.
- Deteccion de interrupciones consecutivas: el autor reporta 57/60 aciertos en el conjunto de evaluacion.
- Control de falsas paradas ante respuestas de confirmacion (backchannel): 0/40 errores reportados.
- Funcionamiento sobre estados ocultos congelados del modelo base, sin necesidad de reentrenar Gemma 4 12B.
- Runtime en NumPy puro, lo que facilita el despliegue en entornos sin frameworks de deep learning.
- Soporte de histeresis configurable mediante `probe_config.json` para evitar cambios de estado excesivamente frecuentes.
- Capacidades del modelo base Gemma 4 12B (generacion de texto, codigo, matematicas, vision, tool calling, agentes) heredadas a traves del runtime, aunque la sonda en si solo realiza clasificacion de turnos.

## Casos de uso

- Asistentes de voz full-duplex: la sonda decide cada 240 ms si el asistente debe escuchar, hablar, ceder el turno o permanecer inactivo, permitiendo conversaciones naturales sin botones de push-to-talk. El F1 de 0.9096 en deteccion de turnos la hace adecuada para prototipos de interaccion por voz.
- Gestion de interrupciones en tiempo real: con 57/60 aciertos en interrupciones consecutivas, el sistema puede detectar cuando el usuario interrumpe al asistente y ceder el turno de forma controlada, evitando solapamientos de habla.
- Filtrado de respuestas de confirmacion (backchannel): el 0/40 en falsas paradas permite que expresiones como "si", "vale" o "ajá" no detengan incorrectamente la locucion del asistente, manteniendo el flujo conversacional.
- Integracion en pipelines de atencion al cliente: el runtime puede combinarse con el modelo base Gemma 4 12B para gestionar conversaciones multi-turno donde el control de turnos es critico, especialmente en japones.
- Investigacion en modelos de dialogo full-duplex: el repositorio separa la sonda del modelo base, lo que facilita experimentar con diferentes cabezas de clasificacion o reentrenar la GRU sin tocar Gemma 4 12B.
- Evaluacion comparativa de tecnicas de turn-taking: los archivos `calibration.json` y `probe_config.json` permiten reproducir los resultados del autor y comparar contra otras aproximaciones (VAD, clasificadores basados en texto, etc.).
- Prototipos de agentes conversacionales con vision: al usar el modelo base Gemma 4 12B con `mmproj` (multimodal), la sonda puede integrarse en asistentes que combinen entrada visual y control de turnos por voz.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| F1 de deteccion de turnos (`eval_v2`, Gates 0-3) | 0.9096 (6/6 PASS) |
| Interrupciones consecutivas | 57/60 |
| Falsas paradas ante backchannel | 0/40 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden exclusivamente a la evaluacion de la sonda de turn-taking reportada por el autor.

## Requisitos de hardware

- La sonda en si es muy ligera (aproximadamente 50 MB de pesos en NumPy), por lo que puede ejecutarse en CPU sin GPU dedicada.
- El modelo base Gemma 4 12B en cuantizacion `Q4_0` (GGUF) requiere aproximadamente 7-8 GB de VRAM o memoria unificada para inferencia, segun el formato QAT `Q4_0`.
- Si se usa la variante multimodal con `mmproj-gemma-4-12B-it-BF16.gguf`, es necesario cargar tambien el proyector multimodal, lo que incrementa el uso de memoria.
- GPU recomendadas para el modelo base: NVIDIA RTX 4090 (24 GB) o superiores; A100 y H100 para despliegues de mayor concurrencia. En consumer GPU, una RTX 3090 o 4090 con 24 GB es suficiente para el modelo base cuantizado.
- Opciones de despliegue: el runtime oficial (`yub4-arema/gemma4-duplex-12B`) usa NumPy puro para la sonda; el modelo base en GGUF puede servirse con llama.cpp, Ollama u otras herramientas compatibles con GGUF.
- Latencia y throughput: la sonda emite una prediccion cada 240 ms por diseno. No se dispone de datos de latencia del modelo base en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de turn-taking full-duplex ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La sonda esta entrenada y evaluada unicamente en japones (`ja`); su comportamiento en otros idiomas no esta documentado.
- El repositorio no incluye el modelo base Gemma 4 12B; es necesario descargarlo por separado y verificar los SHA256 indicados por el autor.
- La licencia del repositorio no esta especificada en la ficha; el autor remite a los terminos de uso de Gemma para el modelo base, por lo que el uso comercial debe revisarse con cuidado.
- El numero de descargas y likes es 0, lo que indica que el proyecto es muy reciente o poco validado por la comunidad; los resultados de evaluacion provienen unicamente del autor.
- La sonda depende de los estados ocultos de una version concreta del modelo base (`gemma-4-12B-it-qat-q4_0-gguf`); cambios en el modelo base pueden invalidar la calibracion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto de la sonda; estas cuestiones dependen del modelo base Gemma 4 12B.
- El runtime requiere clonar el repositorio externo y ejecutar scripts en PowerShell (`start_talk.ps1`), lo que puede limitar su portabilidad a entornos Linux o macOS.
- La evaluacion reportada (F1 0.9096, 57/60, 0/40) no especifica el tamano ni la composicion del conjunto de evaluacion, por lo que no es posible valorar su significancia estadistica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yub4-arema/gemma4-duplex-probe
- Runtime: https://github.com/yub4-arema/gemma4-duplex-12B (etiqueta `v0.9.0`)
- Modelo base: `google/gemma-4-12B-it-qat-q4_0-gguf` (en Hugging Face)
- Proyector multimodal: `ggml-org/gemma-4-12B-it-GGUF` (`mmproj-gemma-4-12B-it-BF16.gguf`)
