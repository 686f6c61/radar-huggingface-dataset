# Renesas/RWKV-7-World-1.5B-GGUF

## Resumen

Renesas/RWKV-7-World-1.5B-GGUF es una distribucion en formato GGUF (FP16) del modelo base fla-hub/rwkv7-1.5B-world, publicada por Renesas para ejecutarse sobre la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit, que consiste en llama.cpp con un backend de NPU. El repositorio no aporta pesos nuevos ni reentrena el modelo: el archivo `fp16/RWKV-7-World-1.5B-F16.gguf` se obtiene convirtiendo los pesos originales con `convert_hf_to_gguf.py` de llama.cpp sin modificaciones posteriores.

El modelo tiene 1.527.799.808 parametros y pertenece a la familia RWKV-7 (arquitectura recurrente de tipo RWKV, no transformer clasico). Su interes ahora es de caracter practico para sistemas embebidos: permite ejecutar un LLM de 1.5B en una NPU integrada de 12 nucleos a 1066 MHz con 12,7 tok/s en FP16 y 17,6 tok/s en W8A8 (batch 1) segun las mediciones del propio autor.

La ficha incluye las cifras de rendimiento declaradas por Renesas en NPX_Toolkit 1.0-rc5, incluyendo divergencia KL frente a CPU en F32. La informacion publica disponible se limita a la model card y a la ficha del Hub; no hay detalles de entrenamiento, dataset ni benchmarks de calidad tipo MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, familia RWKV; pesos heredados de fla-hub/rwkv7-1.5B-world) |
| Parametros totales | 1.527.799.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; los comandos de ejemplo usan `-c 4096` |
| Tipos de cuantizacion | FP16 (archivo publicado) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16: `fp16/RWKV-7-World-1.5B-F16.gguf`) |

Datos adicionales del repositorio: tamano del repo 3,1 GB; SHA-256 del GGUF FP16 `80c330288cf556f959e363502ff9415a21b2c5670e49a4dec4bf586855ffd271`; revision de referencia `2fb62071c9bd9700534c35de00f4b452401a9d6e`.

## Arquitectura y entrenamiento

La arquitectura es RWKV-7, un modelo recurrente de la familia RWKV que el repositorio hereda del modelo base `fla-hub/rwkv7-1.5B-world`. Esta ficha no documenta configuracion interna (capas, dimensiones, mecanismo de estado), numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO: toda esa informacion es no disponible en la documentacion proporcionada.

La unica transformacion realizada por Renesas es la conversion de formato: los pesos FP16 se generaron a partir de los originales con `convert_hf_to_gguf.py` de llama.cpp y no se alteraron de otro modo. La innovacion relevante no esta en el entrenamiento sino en el despliegue: el SDK NPX_Toolkit anade un backend de NPU a llama.cpp y soporta cuantizacion W8A8 al cargar el modelo (`NPX_W8A8=1`), sin archivo cuantizado separado. Se documenta tambien la fidelidad numerica respecto a la referencia: divergencia KL de 4,5e-05 en FP16 y 0,044 en W8A8 frente a CPU en F32, con un 99,9% y un 92,5% de coincidencia en el token top-1, respectivamente.

## Capacidades

- Generacion de texto conversacional (la ficha del Hub incluye la etiqueta `conversational`).
- Inferencia sobre NPU NPX6 integrada en el SoC R-Car X5H mediante llama.cpp y el backend de NPU de NPX_Toolkit.
- Servidor con API compatible con OpenAI (`llama-server`), ademas de `llama-cli` y `llama-bench` dentro del mismo SDK.
- Soporte de contexto extenso en la practica: los ejemplos usan `-c 4096` y las mediciones incluyen ejecuciones con 2048 tokens ya en cache (el tamano maximo de contexto no se especifica).
- Cuantizacion W8A8 en tiempo de carga mediante variable de entorno, sin necesidad de un segundo archivo de pesos.
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en sistemas empotrados automotrices: ejecutar un LLM de 1,5B directamente en la NPU del R-Car X5H, sin GPU externa, usando `NPX_MEMORY_MB=18432` y el binario de llama.cpp del SDK. Es el escenario para el que se publica el repositorio.
- Asistentes de voz o chat en cabina con latencia controlada: en FP16 el modelo entrega 12,7 tok/s de decodificacion y 124 tok/s de prefill para un prompt de 512 tokens; en W8A8 sube a 17,6 y 132 tok/s, con una perdida de fidelidad acotada (KL 0,044, 92,5% de coincidencia top-1).
- Procesamiento con contexto medio en dispositivo: con 2048 tokens en cache el rendimiento se mantiene (prefill 123 tok/s y decode 12,8 tok/s en FP16), lo que permite conversaciones multi-turno dentro de una ventana de 4096 tokens.
- Integracion en aplicaciones con cliente compatible con OpenAI: `llama-server` expone una API compatible con OpenAI, de modo que un cliente existente puede apuntar a la NPU local cambiando la URL base.
- Prototipado y evaluacion de rendimiento en placa: `llama-bench` dentro del SDK permite reproducir las cifras publicadas (pp512, tg64, y escenario con `-d 2048`) con los mismos comandos documentados.
- Verificacion de integridad en pipelines de despliegue embebido: el repositorio publica el SHA-256 del GGUF y el del tarball del SDK, lo que permite fijar revision y validar artefactos antes de instalar en la placa.
- Comparativa de alternativas de cuantizacion: diseñar una prueba A/B de FP16 frente a W8A8 midiendo divergencia KL contra CPU F32 y coincidencia top-1, con el procedimiento ya descrito en la model card.

## Benchmarks y rendimiento

Las unicas cifras publicadas son de rendimiento en hardware (R-Car X5H, una instancia NPX6 de 12 nucleos a 1066 MHz, batch 1, NPX_Toolkit 1.0-rc5):

| SDK / precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5, FP16 | 12,7 | 124 | 4,5e-05 | 99,9% |
| NPX_Toolkit 1.0-rc5, W8A8 | 17,6 | 132 | 0,044 | 92,5% |

Con 2048 tokens ya en cache: FP16 prefill 123 tok/s y decode 12,8 tok/s; W8A8 prefill 133 tok/s y decode 17,4 tok/s. Medidas con `llama-bench` (pp512 y tg64) y `llama-perplexity --kl-divergence` contra CPU en F32 sobre 6 x 256 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,1 GB y el unico archivo de pesos es un GGUF FP16 de 1.527.799.808 parametros; los ejemplos de ejecucion reservan `NPX_MEMORY_MB=18432` (18 GiB de memoria de NPU) para FP16 y W8A8. No se documenta una estimacion minima de memoria.
- GPU recomendadas: no aplica segun la documentacion; el destino declarado es la NPU NPX6 del R-Car X5H (12 nucleos, 1066 MHz). No hay datos sobre GPU de escritorio o de datacenter.
- Consumidor: no se proporciona informacion sobre ejecucion en GPU de consumo. El SDK se distribuye para la placa R-Car X5H con xOS v4.32 y requiere que el driver NPU este cargado.
- Opciones de despliegue: NPX_Toolkit (llama.cpp con backend de NPU), con `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`. El SDK se obtiene como `npx-llm-b001-1.0-rc5.tgz` (SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`) en el portal seguro de Renesas (Gen5 R-Car X5x SW AI, con login myRenesas).
- Latencia y throughput: 12,7 tok/s de decode en FP16 y 17,6 tok/s en W8A8 (batch 1); 124 y 132 tok/s de prefill con prompt de 512 tokens. Con `-fa on -t 4 -nkvo` como banderas de ejecucion en los ejemplos.
- Revision de pesos recomendada: `2fb62071c9bd9700534c35de00f4b452401a9d6e`, validando el SHA-256 del GGUF antes de copiarlo a la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/RWKV-7-World-1.5B-GGUF | 1.527.799.808 | no disponible (ejemplos con 4096) | 12,7 tok/s decode FP16, 17,6 tok/s W8A8 en NPX6 | Apache 2.0 | Hugging Face; SDK en portal seguro con login |
| fla-hub/rwkv7-1.5B-world | no disponible en la informacion dada | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas de 1.5B (transformers densos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base `fla-hub/rwkv7-1.5B-world`, del que este repositorio solo cambia el formato (conversion a GGUF FP16) y al que anade soporte de ejecucion en NPU. No se dispone de datos publicados que permitan comparar con modelos de otro tipo en la misma categoria.

## Limitaciones y advertencias

- Alcance del artefacto: es una conversion de formato y un empaquetado para NPU; las capacidades y posibles sesgos son las del modelo base `fla-hub/rwkv7-1.5B-world`, no evaluadas en este repositorio.
- Sin datos de calidad: no hay benchmarks de exactitud (MMLU, HumanEval, GSM8K) ni evaluacion de alucinacion en la informacion disponible.
- Idiomas: el campo de idiomas del Hub esta vacio; no se puede confirmar cobertura multilingue pese al sufijo "World" del nombre del modelo base.
- Contexto: no se declara una longitud maxima; las pruebas usan `-c 4096`. No conviene asumir ventanas mayores sin validacion en placa.
- Licencia: Apache 2.0 permite uso comercial, pero el SDK NPX_Toolkit se distribuye por el portal seguro de Renesas con login y sus propios terminos, que deben revisarse por separado.
- Dependencia de hardware: el procedimiento documentado se limita al R-Car X5H con xOS v4.32; requiere driver NPU cargado y ejecucion como root en los ejemplos. El rendimiento en otra plataforma no esta verificado.
- Cuantizacion W8A8: reduce la fidelidad respecto a FP32 (KL 0,044 frente a 4,5e-05 en FP16) y solo el 92,5% de los tokens top-1 coinciden; debe validarse la precision para tareas sensibles.
- Estado del SDK: la version documentada es 1.0-rc5, es decir, una release candidate, no una version estable.
- Memoria: los ejemplos reservan 18 GiB de memoria de NPU; no se documenta el minimo real ni el comportamiento con contextos mayores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/RWKV-7-World-1.5B-GGUF
- Modelo base: https://huggingface.co/fla-hub/rwkv7-1.5B-world
- Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit, requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores: https://www.renesas.com/en/products/microcontrollers-microprocessors
- Wikipedia (ingles) sobre Renesas Electronics: https://en.wikipedia.org/wiki/Renesas_Electronics
- Wikipedia (frances) sobre Renesas Electronics: https://fr.wikipedia.org/wiki/Renesas_Electronics
