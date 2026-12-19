# tidux/Laguna-S-2.1-MXFP4_MOE-loom

## Resumen

Laguna-S-2.1-MXFP4_MOE-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario `tidux` a partir del checkpoint GGUF sin modificar `unsloth/Laguna-S-2.1-GGUF`, en su variante `MXFP4_MOE`. El paquete no contiene pesos nuevos: empaqueta el GGUF original con un preset de ejecución optimizado para `loom-serve` sobre GPUs AMD, y se generó en una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151) mediante el flujo de trabajo `loom-skills`.

El modelo subyacente, Laguna-S-2.1, es un transformer de tipo mixture-of-experts (MoE) cuantizado en MXFP4, con una ventana de contexto de 262.144 tokens por petición, modo de razonamiento activado por defecto, soporte de tool calling al estilo OpenAI y decodificación especulativa DFlash con profundidad 3 usando como drafter `poolside/Laguna-S-2.1-GGUF`. Su relevancia radica en que demuestra una alternativa de inferencia nativa para ROCm/AMD que, según las mediciones del autor, alcanza entre el 64 % y el 84 % del techo de roofline del hardware en decodificación y entre el 37 % y el 51 % en prefill, frente a llama.cpp ROCm.

La licencia del paquete es MIT. El número de parámetros totales y activos del modelo subyacente no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), según la variante `MXFP4_MOE` del checkpoint |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | MXFP4 (variante `MXFP4_MOE` del GGUF base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base `unsloth/Laguna-S-2.1-GGUF`, shard `MXFP4_MOE/Laguna-S-2.1-MXFP4_MOE-00001-of-00003.gguf`), empaquetado como paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 65.536 (valor del preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto; drafter `poolside/Laguna-S-2.1-GGUF` |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La información disponible describe el paquete de despliegue, no la arquitectura interna del modelo base. Se sabe que Laguna-S-2.1 es un modelo de tipo mixture-of-experts por la nomenclatura `MXFP4_MOE` del checkpoint y por la nota metodológica del autor, que indica que el techo de roofline para cuatro streams "asume que los cuatro streams enrutan a los mismos expertos", lo que confirma el enrutado por expertos. El checkpoint está cuantizado en MXFP4, un formato de coma flotante de 4 bits con escala compartida por bloques, orientado a reducir el uso de memoria y ancho de banda en GPUs.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica destacable del paquete es la integración de decodificación especulativa DFlash con profundidad 3 y un drafter separado, con una tasa de aceptación medida del 39 % en decodificación de contexto corto, 40 % a 2k de contexto y 36 % a 32k. El preset de `loom-serve` también habilita espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto y razonamiento: modo de razonamiento activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`, lo que facilita la integración con clientes existentes.
- Contexto largo de 262.144 tokens por petición, con hasta 65.536 tokens de salida.
- Concurrencia de 4 peticiones simultáneas con un agregado medido de 86,0 tok/s en decodificación.
- Decodificación especulativa DFlash con profundidad 3 activada por defecto.
- Capacidades multilingües: no disponible.
- Visión: no soportada (marcada como "not applicable" en la tarjeta).
- Audio: no soportado (marcado como "not applicable" en la tarjeta).
- Estrategia de muestreo: no determinada ("not determined" en la tarjeta).

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar, útil en atención al cliente o análisis de contratos.
- Generación de código con agentes: el soporte de tool calling al estilo OpenAI permite integrar el modelo en flujos de agente que invocan herramientas externas, ejecutan tests o consultan repositorios.
- Procesamiento de documentos largos en local: el prefill medido de 922,8 tok/s a 32k tokens permite ingerir documentos extensos en una máquina Strix Halo de 85 W, sin depender de la nube.
- Despliegue en estaciones de trabajo AMD: el paquete Loom está pensado para `loom-serve` sobre ROCm, lo que ofrece una alternativa a llama.cpp en entornos con GPU AMD integrada.
- Servicio con cuatro usuarios concurrentes: la concurrencia de 4 peticiones con 86,0 tok/s agregados encaja en equipos de desarrollo pequeños que comparten una única máquina.
- Razonamiento con modo thinking: para tareas de análisis o planificación, el modo de razonamiento activado por defecto puede mejorar la calidad de las respuestas, y puede desactivarse cuando se prioriza la latencia.
- Evaluación de rendimiento en hardware AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm, lo que lo hace útil como referencia para comparar motores de inferencia.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Fedora Linux 45, límite de potencia de 85 W, `hrx-loom` 0.3.0, frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | % del roofline |
|---|---|---|
| Decode tok/s, prompt corto | 29,9 | 84 % |
| Decode tok/s, contexto 2k | 26,7 | 75 % |
| Decode tok/s, contexto 32k | 23,0 | 75 % |
| Prefill tok/s, documento 1k | 989,7 | 37 % |
| Prefill tok/s, documento 2k | 1131,5 | 43 % |
| Prefill tok/s, documento 8k | 1224,5 | 51 % |
| Prefill tok/s, documento 16k | 1073,3 | 49 % |
| Prefill tok/s, documento 32k | 922,8 | 49 % |
| 4 streams, decode agregado tok/s | 86,0 | 64 % |
| Tokens aceptados en decodificación especulativa | 39 % (corto), 40 % (2k), 36 % (32k) | n/a |

Notas metodológicas del autor: la comparación frente a llama.cpp ROCm no registra la build ni los argumentos del servidor; Loom usa DFlash profundidad 3 en las filas de un stream mientras llama.cpp no usa drafting; la fila de 4 streams se ejecuta sin drafting porque la puerta de drafting del preset lo decidió así; los valores son la mediana de una sesión (mediana de 4 muestras en `decode_2k`, una muestra en el resto); el roofline se calcula con 228 GB/s y 44 TFLOP/s sostenidos a 85 W. La columna "margin vs best llama.cpp" aparece vacía en la tabla original, por lo que no se dispone de esos porcentajes.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es MXFP4 (4 bits) y consta de tres shards GGUF, pero no se indica el tamaño total en bytes.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), máquina en la que se midió el rendimiento a 85 W.
- Compatibilidad con GPU de consumo: el paquete está orientado a ROCm/AMD; no se indica compatibilidad con GPUs NVIDIA ni con tarjetas de consumo de gama media.
- Opciones de despliegue: `loom-serve` vía `hrx-loom[hf]==0.3.0` (instalable con pipx), o Lemonade (`lemonade pull tidux/Laguna-S-2.1-MXFP4_MOE-loom`). El checkpoint base es GGUF, por lo que en principio puede servirse también con llama.cpp, aunque el paquete Loom está optimizado para `loom-serve`.
- Latencia y throughput: 29,9 tok/s en decodificación de prompt corto, 23,0 tok/s a 32k de contexto, 922,8 a 1224,5 tok/s en prefill según longitud del documento, y 86,0 tok/s agregados con 4 streams, todo medido en Strix Halo a 85 W.
- Configuración recomendada: `completion_spin_ns=4294967295` para espera activa de GPU y `--pool_backing=fixed` para reservar el pool de memoria al arranque.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada. La única comparación disponible es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm |
|---|---|---|
| Checkpoint | Mismo GGUF `unsloth/Laguna-S-2.1-GGUF` | Mismo GGUF |
| Decodificación especulativa | DFlash profundidad 3, activada | No usada en la comparación |
| Decode tok/s, prompt corto | 29,9 | No registrado en la tabla |
| Prefill tok/s, 32k | 922,8 | No registrado en la tabla |
| 4 streams agregado | 86,0 | No medido |

La columna de margen frente al mejor llama.cpp aparece vacía en la tabla original, por lo que no se puede cuantificar la ventaja.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la información proporcionada no describe sesgos del modelo base.
- Riesgo de alucinación: no disponible; no hay evaluaciones de fidelidad ni de tasas de alucinación.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: el paquete se publica bajo MIT, pero la licencia del modelo base `unsloth/Laguna-S-2.1-GGUF` no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- El paquete está orientado a AMD ROCm y a `loom-serve` 0.3.0; otras GPUs u otros motores no están cubiertos por las mediciones.
- La estrategia de muestreo no está determinada en la tarjeta, lo que puede afectar la reproducibilidad de las respuestas.
- La comparación con llama.cpp ROCm no registra la build ni los argumentos del servidor, y las configuraciones de drafting no son idénticas entre motores, por lo que los márgenes deben interpretarse con cautela.
- El modelo no soporta entrada de imagen ni de audio.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria.
- El modo de razonamiento está activado por defecto, lo que incrementa el consumo de tokens de salida si no se desactiva explícitamente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/tidux/Laguna-S-2.1-MXFP4_MOE-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Laguna-S-2.1-GGUF
- Drafter para decodificación especulativa: https://huggingface.co/poolside/Laguna-S-2.1-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
