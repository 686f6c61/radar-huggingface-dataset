# Renesas/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Este repositorio de Renesas no contiene pesos, sino la ficha de referencia para ejecutar `mistralai/Mistral-7B-Instruct-v0.3` sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU (llama-cli, llama-server con API compatible con OpenAI, llama-bench). El modelo es un transformer denso de 7.000 millones de parametros de Mistral AI, en su version instruct v0.3, con ventana de contexto de 32.768 tokens y licencia Apache 2.0.

Su relevancia es de despliegue: demuestra la inferencia de un LLM de 7B en un SoC de automocion y embebido con un unico acelerador NPX6 (12 nucleos a 1066 MHz), con cifras medidas de 4,57 tok/s en decodificacion FP16 y 6,66 tok/s en W8A8, y prefill de 247-264 tok/s para prompts de 512 tokens. Es un punto de referencia para integrar LLMs en plataformas R-Car X5H sin GPU dedicada.

El repositorio no aloja el archivo de pesos: enlaza el GGUF FP16 publicado por `second-state` en un commit concreto, verificado por SHA-256, y la cuantizacion W8A8 se aplica en tiempo de carga con la variable `NPX_W8A8=1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4096 configurados en los comandos de ejemplo (`-c 4096`) |
| Tipos de cuantizacion | FP16 (GGUF F16) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16); W8A8 generado al cargar, sin archivo propio |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer denso de 7B parametros con atencion de ventana deslizante y ventana de contexto extendida a 32.768 tokens respecto a versiones anteriores. La version instruct incorpora ajuste por instrucciones y soporte de tool calling en el formato de chat. Los detalles de composicion del dataset de entrenamiento, numero de tokens y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

La aportacion tecnica de este repositorio es el stack de ejecucion: NPX_Toolkit 1.0-rc5, derivado de llama.cpp con backend para la NPU NPX6 del R-Car X5H, con soporte de atencion flash (`-fa on`), memoria NPU configurable (`NPX_MEMORY_MB=18432`), y cuantizacion W8A8 aplicada en tiempo de carga. Se reporta fidelidad numerica frente a CPU en F32: divergencia KL de 0,00074 en FP16 con 99,1% de coincidencia en el token top-1, y 0,0082 en W8A8 con 97,1%.

## Capacidades

- Generacion de texto en modo chat instruct, con plantilla de conversacion de Mistral v0.3.
- Razonamiento y respuesta a instrucciones de proposito general.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base; sin benchmarks en la informacion disponible).
- Soporte de tool calling / function calling en el formato de chat v0.3 del modelo base.
- Capacidad de agentes y razonamiento multi-paso limitada por el tamano de 7B y la latencia medida.
- Multilingue: la model card no detalla idiomas; no disponible en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Ejecucion en NPU con API compatible con OpenAI mediante `llama-server`.

## Casos de uso

- Asistente embebido en vehiculo (R-Car X5H): atender consultas de conductor y pasajero en local con contexto de hasta 4096 tokens, sin depender de la nube, aprovechando que el modelo cabe en 18 GB de memoria NPU configurada y corre a 4,57-6,66 tok/s.
- Generacion de resumenes y extraccion de informacion en el edge: procesar documentos o registros de a bordo con prefill de 247-264 tok/s para prompts de 512 tokens, reduciendo el tiempo de primera respuesta en tareas de lectura larga.
- Automatizacion de soporte tecnico en kioscos o terminales industriales: conversaciones multi-turno con tool calling para consultar bases de datos o sistemas internos via la API compatible con OpenAI de `llama-server`.
- Prototipado de agentes en plataformas Renesas: validar flujos de function calling y razonamiento multi-paso antes de portar a produccion, usando `llama-cli` y `llama-bench` para medir latencia real.
- Evaluacion comparativa de precision en NPU: usar `llama-perplexity --kl-divergence` frente a CPU F32 para decidir entre FP16 (mayor fidelidad, 4,57 tok/s) y W8A8 (mayor velocidad, 6,66 tok/s, KL 0,0082) segun tolerancia de calidad.
- Generacion de codigo asistida en entornos de desarrollo embebido: autocompletado y explicacion de fragmentos con el modelo instruct, siempre que la latencia de decodificacion de ~5 tok/s sea aceptable para uso interactivo no critico.
- Benchmarking de hardware: emplear las cifras publicadas (pp512, tg64, con y sin 2048 tokens en cache) como linea base para comparar otras configuraciones de NPU o SDK en el R-Car X5H.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, con `llama-bench`:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Coincidencia top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,57 | 247 | 0,00074 | 99,1% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,66 | 264 | 0,0082 | 97,1% |

Con 2048 tokens ya en cache:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,56 | 190 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 4,69 | 210 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 nucleos, 1066 MHz), xOS v4.32 y driver de NPU cargado.
- Memoria NPU configurada en los ejemplos: `NPX_MEMORY_MB=18432` (18 GB) para el GGUF FP16; la variante W8A8 se genera al cargar y reduce el peso efectivo.
- No cabe en GPU consumer: el stack es especifico de la NPU NPX6 y no se documenta ejecucion en RTX 4090 u otras GPU en la informacion disponible.
- Despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas con login myRenesas), con `start-llama-cli.sh`, `start-llama-server.sh` (API compatible con OpenAI) y `start-llama-bench.sh`.
- Latencia y throughput: 4,57 tok/s decode en FP16 y 6,66 tok/s en W8A8 con cache vacia; 3,56 y 4,69 tok/s respectivamente con 2048 tokens en cache. Prefill de 247-264 tok/s (512 tokens) y 190-210 tok/s con cache previa.
- Opciones de despliegue adicionales (vLLM, Ollama, TGI): no documentadas para este repositorio; el GGUF FP16 es compatible con llama.cpp estandar en CPU/GPU, pero las cifras publicadas corresponden solo a la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (este, via Renesas NPX_Toolkit) | 7B denso | 32.768 (4096 en ejemplos) | Apache 2.0 | GGUF FP16 en `second-state`, SDK en portal Renesas | Optimizado para NPU NPX6 del R-Car X5H |
| Mistral-7B-Instruct-v0.3 (upstream) | 7B denso | 32.768 | Apache 2.0 | Hugging Face `mistralai` | Pesos originales en safetensors; sin backend NPU |
| Mistral-7B-Instruct-v0.2 | 7B denso | 32.768 | Apache 2.0 | Hugging Face `mistralai` | Version anterior; sin soporte de tool calling v0.3 |
| Modelos 7B comparables (p. ej. Llama 3 8B) | 8B denso | 8192 | Licencia propia de Meta | Hugging Face | Contexto menor y licencia distinta; no evaluado en NPX6 en la informacion disponible |

No se dispone de comparativas de rendimiento en la misma NPU para otros modelos en la informacion proporcionada; el autor remite al Renesas AI Dashboard para comparaciones.

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar el GGUF FP16 de `second-state` en el commit `1b61eae` y verificar el SHA-256 `afd9070b42b8788becde8959d2924489cc1226e3104272f93ae8403e98e9be30`.
- El SDK NPX_Toolkit 1.0-rc5 es una release candidate y se distribuye tras login en el portal seguro de Renesas; no es de acceso publico directo.
- Dependencia fuerte de hardware: solo se documenta y mide en R-Car X5H con xOS v4.32 y driver NPU; no hay garantia de funcionamiento en otras plataformas.
- Throughput bajo para uso interactivo: 4,57-6,66 tok/s en decodificacion implica respuestas de varios cientos de tokens en decenas de segundos.
- W8A8 introduce degradacion medible (KL 0,0082 frente a 0,00074 en FP16; 97,1% de coincidencia top-1), a valorar en tareas sensibles a precision.
- Riesgo de alucinacion propio de un modelo de 7B; no se han publicado evaluaciones de calidad en la informacion disponible.
- Idiomas soportados no documentados en la ficha; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 del modelo base: permite uso comercial con atribucion y aviso de cambios; revisar tambien los terminos del SDK de Renesas, que no se detallan.
- La cache de contexto reduce el throughput (de 4,57 a 3,56 tok/s en FP16 con 2048 tokens), por lo que contextos largos penalizan la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- GGUF FP16 (second-state, commit medido): https://huggingface.co/second-state/Mistral-7B-Instruct-v0.3-GGUF/blob/1b61eaebc05628c996532ffb676c6f209824216a/Mistral-7B-Instruct-v0.3-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores de Renesas: https://www.renesas.com/en/products/microcontrollers-microprocessors
