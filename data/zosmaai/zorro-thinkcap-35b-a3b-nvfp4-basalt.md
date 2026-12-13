# zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt

## Resumen

Zorro-ThinkCap-35B-A3B-NVFP4-Basalt es un empaquetado en un unico archivo `.basalt` del modelo ThinkingCap-Qwen4-35B-A3B-NVFP4, un ajuste fino de BottleCap AI sobre Qwen4-35B-A3B, una arquitectura MoE de 35 mil millones de parametros totales y 3 mil millones activos. El trabajo de Zosma AI consiste en recomprimir el modelo en un unico fichero de 42,75 GiB con 18 secciones, afinarlo para decodificacion especulativa (drafter tuning) y medirlo sobre el motor Basalt, un runtime de inferencia propio orientado a GPU de consumo.

La propuesta central es el "razonamiento eficiente": el ajuste de ThinkingCap reduce el numero de tokens de pensamiento respecto al Qwen4 base (un 43 % menos con `reasoning_effort: low`, un 19 % menos con `high` y un 6 % menos con `xhigh` en prompts dificiles), manteniendo las mismas respuestas. Esto se traduce directamente en menor latencia y menor coste por consulta en cargas de trabajo de razonamiento.

El modelo esta cuantizado en NVFP4 (4 bits), soporta contexto largo de hasta 262.144 tokens, vision y sesiones concurrentes, y esta pensado para ejecutarse en una sola GPU de consumo como la RTX 5090. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits); KV cache en int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, 42,75 GiB, 18 secciones) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. Sobre esa base, BottleCap AI aplico su ajuste ThinkingCap, orientado a reducir el gasto de tokens de razonamiento sin degradar la calidad de las respuestas. Zosma AI parte del checkpoint ya cuantizado en NVFP4 de BottleCap y lo reempaqueta para el motor Basalt, anadiendo un drafter afinado para decodificacion especulativa (tag `speculative-decoding`, `dflash2`, `mtp`), es decir, prediccion multi-token y decodificacion especulativa con un modelo borrador.

El pack mantiene las capacidades de vision del modelo base, usa una tabla n-gram de 20,3 GiB para el mecanismo PLE (probablemente "prompt lookup / n-gram expert" o similar, segun la nomenclatura del motor) que se mantiene en RAM del host, y permite cache de expertos residente en VRAM. El control de esfuerzo de razonamiento se expone mediante el parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`; la etiqueta `enable_thinking` por si sola se ignora. El muestreo recomendado es `temperature 1.0`, `top_p 0.95`, `top_k 20`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con control explicito del esfuerzo de pensamiento (`reasoning_effort`: low, medium, high, xhigh).
- Razonamiento eficiente: menos tokens de pensamiento que el Qwen4 base para las mismas respuestas.
- Procesamiento de vision (flag `--vision`, modo `dynamic` en configuracion de gateway).
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos y sesiones multiples.
- Decodificacion especulativa y prediccion multi-token (MTP) para acelerar la generacion.
- Servicio concurrente: hasta 8 sesiones simultaneas de 262K segun la configuracion de ejemplo.
- API compatible con `POST /v1/chat/completions` a traves del servidor del motor Basalt.
- Soporte de gateway tipo llama-swap mediante configuracion JSON.

## Casos de uso

- Razonamiento con coste controlado: en pipelines donde cada token de pensamiento cuesta dinero, usar `reasoning_effort: low` reduce un 43 % los tokens de pensamiento manteniendo respuestas, ideal para clasificacion o extraccion con justificacion breve.
- Generacion de JSON estructurado a alta velocidad: el autor reporta 968 tok/s en salida JSON estructurada, adecuado para extraccion de datos, rellenado de formularios o generacion de APIs en produccion.
- Procesamiento de documentos largos con vision: con 262K de contexto y soporte de vision, se pueden analizar informes, contratos o capturas de pantalla en una sola pasada.
- Asistente de codigo interactivo: el razonamiento eficiente y la baja latencia (412 tok/s en prosa) permiten autocompletado y explicaciones en tiempo real sobre una RTX 5090.
- Servicio multi-sesion en una sola GPU: con `max-running 8` y KV cache elastica hasta 23,7 GiB, sirve hasta 8 conversaciones concurrentes de contexto largo, util para equipos pequenos o demos.
- Gateway de modelos locales: integrable via llama-swap con alias y configuracion JSON, para enrutar peticiones desde herramientas tipo OpenAI SDK a una GPU local.
- Investigacion sobre razonamiento eficiente: permite comparar el mismo modelo con distintos niveles de `reasoning_effort` para estudiar el equilibrio entre tokens de pensamiento y precision.

## Benchmarks y rendimiento

Datos de rendimiento reportados por el autor (no son benchmarks academicos estandar, sino mediciones del motor Basalt):

| Metrica | Valor |
|---|---|
| Throughput en prosa | 412 tok/s |
| Throughput en JSON estructurado | 968 tok/s |
| Throughput agregado (8 sesiones concurrentes de 262K) | 968 tok/s |
| Reduccion de tokens de pensamiento a `low` | 43 % menos |
| Reduccion de tokens de pensamiento a `high` | 19 % menos |
| Reduccion de tokens de pensamiento a `xhigh` (10 prompts dificiles) | 6 % menos |
| VRAM en RTX 5090 | 21,5 GiB (pool KV elastico hasta 23,7 GiB) |
| RAM de host | ~26 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,5 GiB en una RTX 5090 con la configuracion de ejemplo; el pool de KV puede crecer hasta 23,7 GiB para 8 sesiones de 262K.
- RAM de host: aproximadamente 26 GiB, necesarios porque `--ple-io ram` mantiene la tabla n-gram de 20,3 GiB en memoria del sistema.
- GPU recomendadas: RTX 5090 (arquitectura CUDA 12.0, `CMAKE_CUDA_ARCHITECTURES=120`). No se documentan otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090; en equipos de 32 GiB o con presion de memoria el autor sugiere ajustar `--ple-io`.
- Despliegue: motor Basalt (compilacion propia con CMake y Ninja), servidor integrado compatible con `/v1/chat/completions`, y gateway llama-swap. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 412 tok/s en prosa, 968 tok/s en JSON estructurado y 968 tok/s agregados con 8 sesiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Zorro-ThinkCap-35B-A3B-NVFP4-Basalt | 35B totales / 3B activos | 262.144 | NVFP4 4 bits | Apache 2.0 | `.basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 4 bits | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada; la unica comparacion cuantitativa disponible es la reduccion de tokens de pensamiento frente al Qwen4 base.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado.
- El formato `.basalt` es propietario del motor Basalt: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion.
- Requiere compilar el motor desde el repositorio de GitHub con CUDA 12.0; no hay binarios precompilados documentados.
- El control de razonamiento se hace con `reasoning_effort`; `enable_thinking` por si solo se ignora, lo que puede romper clientes que esperan esa interfaz.
- El alto consumo de RAM de host (~26 GiB) puede impedir el despliegue en equipos con poca memoria; el autor advierte sobre ajustar `--ple-io` bajo presion de memoria.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un ajuste fino de razonamiento, conviene validar salidas en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen4 y del ajuste ThinkingCap, cuyas licencias no se detallan.
- El modelo tiene solo 44 descargas y 2 likes en el momento de la ficha: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt
- Modelo base intermedio (NVFP4): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base intermedio: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia: https://huggingface.co/zosmaai/Zorro-ThinkCap-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
