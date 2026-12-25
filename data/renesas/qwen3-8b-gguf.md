# Renesas/Qwen3-8B-GGUF

## Resumen

Renesas/Qwen3-8B-GGUF es una conversion a GGUF en precision FP16 del modelo Qwen/Qwen3-8B, publicada por Renesas para ejecutar el modelo sobre la NPU NPX6 del SoC automotriz R-Car X5H mediante el SDK NPX_Toolkit (un fork de llama.cpp con backend de NPU para NPX6). No es un modelo nuevo: los pesos se obtienen del modelo upstream con `convert_hf_to_gguf.py` de llama.cpp sin modificaciones adicionales, y la licencia Apache 2.0 del modelo original se mantiene.

El interes de esta publicacion es la combinacion de pesos y runtime: Renesas documenta cifras medidas en una instancia NPX6 (12 nucleos a 1066 MHz, batch 1) de 4,25 tok/s en decodificacion y 255 tok/s en prefill con FP16, y 6,29 tok/s en decodificacion y 260 tok/s en prefill con W8A8, esa ultima cuantizacion aplicada en carga por el propio toolkit. Resulta relevante para quienes desarrollan inferencia en plataformas embebidas y automotrices con NPU dedicada, donde la opcion GGUF permite un despliegue unificado con `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`.

El modelo base tiene 8.190.735.360 parametros (aproximadamente 8,19 mil millones) en precision completa. El repositorio aloja un unico fichero GGUF FP16 (`fp16/Qwen3-8B-F16.gguf`) y ocupa 16,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo documentados; maximo nativo no disponible |
| Tipos de cuantizacion | FP16 (fichero publicado); W8A8 generada en carga por NPX_Toolkit (`NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16), consumible por llama.cpp y NPX_Toolkit |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo ni su proceso de entrenamiento; la ficha del repositorio es una ficha de despliegue centrada en la NPU. Lo unico documentado es que los pesos proceden de Qwen/Qwen3-8B y que la conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp, sin cambios posteriores. Cualquier dato sobre composicion del dataset, numero de tokens, RLHF/DPO o innovaciones tecnicas del modelo base corresponde al repositorio upstream, no a este.

En el plano de ejecucion si hay detalle tecnico propio: NPX_Toolkit anade un backend de NPU a llama.cpp, con soporte de atencion FlashAttention (`-fa on`), offload de capas al dispositivo NPX y un modo de cuantizacion W8A8 aplicado al cargar el fichero FP16. La verificacion de precision se hizo con `llama-perplexity --kl-divergence` frente a CPU en F32, lo que permite medir la deriva numerica de cada modo de ejecucion.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `text-generation`; los ejemplos usan `llama-cli` y `llama-server` con API compatible con OpenAI.
- Ejecucion en NPU embebida: backend NPX6 para el motor NPU del R-Car X5H, con prefill y decodificacion sobre el dispositivo.
- Servicio HTTP: `llama-server` con interfaz compatible con OpenAI, apto para integraciones existentes.
- Medida de rendimiento integrada: `llama-bench` para prefill (`pp512`), decodificacion (`tg64`) y escenarios con cache larga (`-d 2048`).
- Contexto de 4096 tokens en la configuracion de ejemplo descrita.
- Capacidades adicionales (razonamiento extendido, tool calling, agentes, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente a bordo en vehiculo: el modelo se ejecuta en la NPU del R-Car X5H, lo que permite mantener la inferencia dentro del propio SoC y ofrecer dialogos conversacionales con una ventana de 4096 tokens sin depender de conectividad.
- Prototipado de funciones de IA en automocion: con `llama-server` y API compatible con OpenAI se puede sustituir un endpoint en la nube por el modelo local durante el desarrollo de pruebas de concepto, sin reescribir el cliente.
- Evaluacion de precision y rendimiento en plataforma: los comandos de `llama-bench` y la comparacion KL frente a CPU F32 permiten validar que la cuantizacion W8A8 (8,0e-05 de KL en FP16 y 0,022 en W8A8, con 99,6% y 94,8% de mismo token top) es aceptable para la aplicacion antes de industrializar.
- Despliegue de lenguaje natural en cabinas e interfaces de consola: las cifras de prefill (255-260 tok/s con 512 tokens) favorecen respuestas rapidas a instrucciones cortas tecleadas o dictadas, donde el tiempo de prefill domina.
- Pipeline de vision por computador con prefijo de contexto largo: con 2048 tokens ya en cache se mantienen 192-207 tok/s de prefill y 3,27-4,37 tok/s de decodificacion, util para tareas donde el modelo responde a un contexto fijo precalculado.
- Generacion de resumenes o anotaciones de documentos extensos en horas de navegacion: el contexto de 4096 tokens permite procesar fragmentos de manual o registro y generar salidas estructuradas sin salir del SoC.
- Integracion en un SDK unificado con `llama-cli`, `llama-server` y `llama-bench`: el mismo binario y fichero GGUF sirven para pruebas interactivas, servicio y medida, lo que reduce la complejidad de la toolchain en equipos de validacion.
- Comparacion entre modelos y precisiones: la ficha referenca el Renesas AI Dashboard, util para contrastar este modelo con otros modelos GGUF ya evaluados en la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Lo unico publicado son medidas de rendimiento de inferencia en R-Car X5H, instancia NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL frente a CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,25 | 255 | 8,0e-05 | 99,6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,29 | 260 | 0,022 | 94,8% |

Medidas con `llama-bench` (`pp512` y `tg64`) y, con 2048 tokens en cache:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,27 | 192 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 4,37 | 207 |

La divergencia KL se obtuvo con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

## Requisitos de hardware

- Plataforma medida: placa R-Car X5H, NPX6 NPU de 12 nucleos a 1066 MHz, batch 1, con memoria de dispositivo configurable mediante `NPX_MEMORY_MB`; los comandos publicados usan 18432 MB.
- Memoria: el fichero FP16 ocupa aproximadamente 16,4 GB; el ejemplo reserva 18432 MB en la NPU para FP16 y W8A8.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`start-llama-cli.sh`, `start-llama-bench.sh`, `llama-server`), distribuido como `npx-llm-b001-1.0-rc5.tgz` en el portal seguro de Renesas; el fichero GGUF tambien puede usarse con llama.cpp convencional.
- Entorno del toolkit: construido y probado sobre R-Car X5H con xOS v4.32 y controlador de NPU cargado; flags recomendados `-at f16 -fa on -t 4 --no-mmap -c 4096`.
- Rendimiento esperado en NPU: 4,25 tok/s FP16 y 6,29 tok/s W8A8 en decodificacion; prefill 255 y 260 tok/s con 512 tokens.
- GPUs de escritorio o de centro de datos, VRAM requerida en consumer GPU, latencia en otros aceleradores y compatibilidad con vLLM, TGI u Ollama: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Renesas/Qwen3-8B-GGUF | Qwen/Qwen3-8B | NGINX/Qwen3-8B-GGUF |
|---|---|---|---|
| Rol | Pesos GGUF FP16 para NPX6 | Modelo base | Pesos GGUF para CPU |
| Parametros | 8.190.735.360 | 8.190.735.360 | 8.190.735.360 |
| Contexto | 4096 en los ejemplos | No disponible | 4096 |
| Rendimiento | Medido en NPX6: 4,25 tok/s (FP16), 6,29 tok/s (W8A8) | No disponible | No disponible en la informacion | 
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato | GGUF FP16 | Safetensors | GGUF |

No se dispone de datos comparativos sobre otros modelos en la misma placa ni sobre las figuras de rendimiento del modelo base o del GGUF para CPU; esta comparativa solo cubre rol, parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos y alucinacion: la ficha de despliegue no publica analisis de sesgos ni tasas de alucinacion; deben consultarse en el repositorio upstream.
- Idiomas: no se especifica la lista de idiomas soportados en este repositorio.
- Contexto: los ejemplos configuran 4096 tokens de contexto; el maximo nativo no esta documentado aqui.
- Licencia y uso comercial: Apache 2.0 permite uso comercial, pero al ser una conversion sin cambios, cualquier condicion adicional aplicable es la del modelo upstream.
- Dependencia de plataforma: las cifras y el flujo documentado dependen del R-Car X5H, xOS v4.32, controlador de NPU y NPX_Toolkit 1.0-rc5; el SDK se distribuye por portal seguro de Renesas con login myRenesas, no como descarga publica.
- Advertencia de version: el ejemplo recomienda fijar la revision del commit y verificar el SHA-256 del fichero, ya que la verificacion de integridad forma parte del procedimiento del autor.
- Premio de precisión: la cuantizacion W8A8 produce KL de 0,022 y 94,8% de mismo token top (frente a 8,0e-05 y 99,6% en FP16); si la aplicacion es sensible a la salida exacta, conviene evaluar FP16.
- Hoja de ruta: la ficha solo describe `Qwen3-8B-F16.gguf`; no hay ficheros W8A8 publicados, por lo que la cuantizacion se hace en carga y el tiempo de arranque y el pico de memoria merecen verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
