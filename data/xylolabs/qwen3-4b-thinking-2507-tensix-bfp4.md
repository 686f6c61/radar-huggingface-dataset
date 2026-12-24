# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para el hardware de aceleradores Tensix de Tenstorrent. El modelo mantiene la arquitectura y las capacidades del original, pero los pesos de atencion y MLP se almacenan en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) empaquetado en tiles Tensix, lo que permite ejecutarlo directamente sobre el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge) a traves de la herramienta `tensix-runner`.

El modelo base Qwen3-4B-Thinking-2507 es un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion con GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262.144 tokens. Esta version esta orientada exclusivamente al modo de razonamiento, con longitudes de pensamiento extendidas para tareas complejas. La cuantizacion BFP4 reduce el peso empaquetado a 3,612 GB frente a los 5,428 GB de la variante BFP8, con una divergencia KL media de 0,04599 frente a BF16 (medida sobre 16.256 posiciones).

Su relevancia radica en que permite desplegar un modelo de razonamiento de 4B en hardware no-GPU (Tenstorrent Blackhole/Wormhole), con metricas de rendimiento publicadas y verificadas frente a la implementacion de referencia en Transformers. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.000 millones (3.600 millones no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point en tiles Tensix); tensores restantes en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer causal decoder-only con 36 capas y atencion por query agrupada, con 32 cabezas para queries y 8 para claves/valores. El modelo procede del ciclo de preentrenamiento y postentrenamiento de Qwen3-4B, y la variante 2507 incorpora mejoras en profundidad y calidad de razonamiento, instrucciones, uso de herramientas y comprension de contexto largo. No se dispone de informacion detallada en la model card proporcionada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas concretas de RLHF/DPO.

La innovacion de esta ficha concreta es la cuantizacion a block-floating-point de precision 4 y 8 bits (`bfloat4_b` y `bfloat8_b`) con empaquetado en tiles Tensix, disenada para ejecutarse en aceleradores Tenstorrent Blackhole y Wormhole. Los pesos se almacenan en dos carpetas independientes segun el formato, y la divergencia respecto a BF16 se ha medido con KL sobre 16.256 posiciones (plantillas de texto plano y chat): 0,04599 para BFP4 y 0,00087 para BFP8. En Blackhole p300c, las capas 0, 18 y 35 alcanzan una PCC igual o superior a 0,999941, y la generacion greedy de 32 tokens coincide con Transformers (32/32 en BFP4 y 31/32 en BFP8 con una configuracion concreta).

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (solo thinking mode; el modelo emite etiquetas think).
- Razonamiento logico, matematicas y ciencia de forma destacada frente al Qwen3-4B Thinking anterior.
- Generacion de codigo y resolucion de problemas de programacion.
- Instrucciones complejas y alineacion con preferencias humanas.
- Uso de herramientas (tool calling / function calling).
- Comprension de contexto largo de hasta 262.144 tokens nativos.
- Multilenguaje: no confirmado de forma explicita en la informacion disponible (la evaluacion KL cubre ingles y coreano).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- **Razonamiento matematico y cientifico en entornos con hardware Tenstorrent**: el modelo puede ejecutarse sobre aceleradores Blackhole p300c con 1-4 chips, permitiendo despliegues de razonamiento de 4B fuera del ecosistema GPU con un consumo energetico medido de 128-218 W por configuracion.
- **Atencion al cliente automatizada de varios turnos**: la ventana de 262.144 tokens permite mantener conversaciones largas con historial extenso sin recortes agresivos, util en soporte tecnico o asistentes de cuenta.
- **Generacion de codigo asistida en pipelines internos**: el soporte de tool calling y del modo pensamiento permite integrarlo en flujos de autocompletado y revision, siempre que el entorno tenga el tooling de Tenstorrent.
- **Investigacion en cuantizacion block-floating-point**: el modelo sirve como caso practico para validar la calidad de `bfloat4_b` frente a BF16 con metricas de KL y PCC publicadas, y como referencia para reproducir experimentos de cuantizacion en tiles.
- **Evaluacion de hardware Tensix**: las cifras de pp512, tg128 y energia por token publicadas permiten comparar configuraciones de 1, 2 y 4 chips para decidir dimensionamientos de despliegue.
- **Análisis de documentos largos y extraccion estructurada**: con 262K de contexto se pueden procesar informes extensos y generar resumenes o extracciones sin truncar el contenido.
- **Prototipado de agentes de razonamiento multi-paso**: el modo pensamiento de longitud extendida resulta adecuado para tareas que requieren descomposicion y planificacion, aunque la latencia sera mayor.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card del autor (comparativa con modelos Qwen3 anteriores):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,... | ... |

Nota: la captura de la model card se corta a partir de SuperGPQA; no se dispone del resto de cifras ni de datos de HumanEval o GSM8K.

Rendimiento de la cuantizacion en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decode trazado, MTP desactivado):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

## Requisitos de hardware

- **VRAM/ memoria recomendada**: no aplica en el sentido habitual de VRAM, ya que el modelo esta pensado para memoria de aceleradores Tensix. El tamano empaquetado es de 3,612 GB para `bfp4-packed/` y 5,428 GB para `bfp8-packed/`.
- **GPU compatibles**: no es un modelo para GPU NVIDIA/AMD; requiere Tenstorrent Blackhole o Wormhole. En la model card se documenta el Blackhole p300c (TT-QuietBox 2).
- **Consumer GPU**: no disponible; el modelo no esta cuantizado para formatos GGUF ni orientado a GPU de consumo.
- **Opciones de despliegue**: `tensix-runner` (v0.2.0 o superior) sobre tt-metal/ttnn/tt-forge; tambien es posible descomprimir los tiles empaquetados a BF16 con `tensix_bfp.packed unpack` para su uso en otros entornos.
- **Latencia y throughput**: segun la tabla anterior, entre 69,69 y 154,25 tok/s en tg128 segun configuracion, y entre 4.269 y 7.898 tok/s en pp512; la energia por token oscila entre 0,766 y 1,517 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 | 4,0 B (3,6 B sin embeddings) | 262.144 | Apache 2.0 | Hugging Face, via tensix-runner |
| Qwen/Qwen3-4B-Thinking-2507 (BF16 original) | 4,0 B | 262.144 | Apache 2.0 | Hugging Face, Transformers |
| Qwen3-4B Thinking (version anterior) | 4,0 B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking (MoE) | 30 B totales, activos no disponibles | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3 dado que no se aportan datos de otros modelos equivalentes. En terminos de rendimiento, la version 2507 supera a Qwen3-4B Thinking en MMLU-Pro (74,0 frente a 70,4), MMLU-Redux (86,1 frente a 83,7) y GPQA (65,8 frente a 55,9). Frente al modelo original en BF16, la cuantizacion BFP4 introduce una divergencia KL media de 0,04599 y reduce el peso a 3,612 GB.

## Limitaciones y advertencias

- **Restriccion de hardware**: el modelo solo es ejecutable de forma nativa en aceleradores Tenstorrent con el stack tt-metal/ttnn; no funciona en GPU convencionales sin descomprimir los tiles a BF16.
- **Solo modo pensamiento**: el modelo no admite modo sin razonamiento; la plantilla de chat anade por defecto la etiqueta think de apertura, por lo que es normal ver solo la etiqueta de cierre en la salida.
- **Longitud de pensamiento incrementada**: el autor advierte que esta version aumenta la longitud del razonamiento, lo que se traduce en mayor latencia y consumo de tokens en tareas simples.
- **Calidad de la cuantizacion**: BFP4 introduce una divergencia KL de 0,04599 frente a BF16, ordenes de magnitud mayor que BFP8 (0,00087). En BFP8 con una configuracion concreta se observo un fallo de coincidencia en 1 de 32 tokens greedy frente a Transformers.
- **Riesgo de alucinacion**: como todo modelo de lenguaje, no se proporcionan metricas de factualidad ni de calibracion; el modo de razonamiento extendido no elimina este riesgo.
- **Idiomas**: no se declara la cobertura multilingue en la informacion disponible; la evaluacion KL solo cubre ingles y coreano.
- **Licencia y marcas**: licencia Apache 2.0 heredada del modelo base; debe conservarse el `LICENSE` y las notas de `NOTICE`. El proyecto es comunitario e independiente y no esta afiliado a Tenstorrent Inc.
- **Datos incompletos**: no se dispone de informacion sobre composicion del dataset de entrenamiento, tecnicas de alineacion concretas ni resultados de benchmarks mas alla de los publicados en la model card.
- **Exactitud de las cifras**: las mediciones dependen de versiones de software concretas (ttnn 0.83.0 y determinadas fechas de las fuentes de tensix-runner), por lo que la reproducibilidad puede variar con actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
