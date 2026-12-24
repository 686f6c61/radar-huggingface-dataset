# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo original es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) especializado en razonamiento con modo thinking, y esta version redistribuye sus pesos en formatos de bloque flotante propietarios de Tensix (`bfloat4_b` y `bfloat8_b`) empaquetados como tiles.

El objetivo de esta publicacion es ofrecer una via para desplegar un modelo de razonamiento de 4B en hardware Tenstorrent sin GPU convencional, con metricas de rendimiento medidas sobre TT-QuietBox 2 (Blackhole p300c). Es relevante para desarrolladores que evaluan alternativas de inferencia en silicio no-NVIDIA y para investigadores interesados en cuantizacion de bloque flotante sobre arquitecturas Tensix.

El repositorio ocupa 7,5 GB e incluye dos variantes empaquetadas: `bfp4-packed` (3,612 GB, con una divergencia media KL de 0,04599 respecto a BF16) y `bfp8-packed` (5,428 GB, KL media de 0,00087). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), atencion con GQA (32 cabezas Q, 8 cabezas KV), 36 capas; cuantizacion block-floating-point para Tensix |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), en carpetas `bfp4-packed/` y `bfp8-packed/`; conversibles a BF16 |
| Tamano del repo | 7,5 GB |
| Carpeta bfp4-packed | 3,612 GB empaquetados; KL media a BF16: 0,04599 |
| Carpeta bfp8-packed | 5,428 GB empaquetados; KL media a BF16: 0,00087 |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), 4,0B de parametros totales y 3,6B sin contar embeddings. Soporta unicamente modo thinking: la plantilla de chat incluye por defecto la etiqueta think de apertura, por lo que la salida puede contener solo la etiqueta de cierre sin la de apertura. Segun la model card del modelo base, esta revision 2507 incrementa la longitud del razonamiento y mejora el rendimiento en tareas logicas, matematicas, cientificas y de codigo respecto a Qwen3-4B Thinking original, ademas de reforzar la comprension de contexto largo hasta 256K tokens. Los detalles concretos del corpus de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La adaptacion de Xylolabs aplica cuantizacion block-floating-point (BFP) a las capas de atencion y MLP, manteniendo el resto de tensores en BF16, y almacena el resultado como tiles nativos de Tensix. La divergencia se cuantifica con la divergencia KL media frente a BF16 sobre 16.256 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat: 0,04599 para BFP4 y 0,00087 para BFP8. En Blackhole p300c, las capas 0, 18 y 35 alcanzan un PCC mayor o igual a 0,999941, y la decodificacion greedy de 32 tokens coincide con Transformers en 32/32 casos para BFP4 (2 y 4 chips) y BFP8 con 2 chips, y en 31+1/32 para BFP8 con 1 y 4 chips.

## Capacidades

- Generacion de texto y razonamiento en modo thinking obligatorio, con cadenas de razonamiento mas largas que la version original de Qwen3-4B Thinking.
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras declaradas por el autor del modelo base en benchmarks academicos.
- Comprension de contexto largo de hasta 262.144 tokens nativos.
- Seguimiento de instrucciones, uso de herramientas (tool usage) y generacion de texto mejorados segun la model card del modelo base.
- Capacidad multilingue no detallada; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante `tensix-runner` (v0.2.0 o superior) y despaquetado a BF16 con `tensix_bfp.packed unpack`.
- No se declara soporte de vision, audio ni function calling especifico en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico en entornos con hardware Tenstorrent: el modo thinking obligatorio y el contexto de 262K tokens permiten resolver problemas de varios pasos con trazas largas en estaciones equipadas con Blackhole o Wormhole, sin depender de GPU NVIDIA.
- Evaluacion de cuantizacion BFP en investigacion: las dos carpetas (`bfp4-packed` y `bfp8-packed`) con sus valores de KL permiten comparar el impacto de BFP4 frente a BFP8 en tareas de razonamiento sobre el mismo modelo base.
- Despliegue en borde o laboratorio con bajo consumo: en un solo chip Blackhole p300c, `bfp8-packed` alcanza 83,33 tok/s de decodificacion sostenida con 71 W y 0,853 J por token, adecuado para prototipos con restricciones energeticas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar manuales, informes o bases de codigo extensas en una sola pasada, siempre que el backend Tensix soporte la longitud completa.
- Generacion de codigo asistida con razonamiento: el modelo base mejora en tareas de codigo y la variante BFP8 conserva una KL media de 0,00087 frente a BF16, lo que reduce el riesgo de degradacion en salidas de codigo.
- Validacion de pipelines de inferencia: la coincidencia de decodificacion greedy con Transformers (32/32 en BFP4 2c/4c y BFP8 2c) permite usar esta publicacion como referencia de paridad numerica al portar modelos a Tensix.
- Integracion en flujos de agentes con cadenas de razonamiento largas: el modo thinking incrementado del modelo base 2507 encaja en tareas multi-paso donde se requiere planificacion extendida.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| bfp4-packed | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| bfp8-packed | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| bfp8-packed | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| bfp8-packed | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

Resultados parciales del modelo base Qwen3-4B-Thinking-2507 publicados en su model card (los datos de la tabla original estan truncados en la informacion disponible):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42 (...) | no disponible |

Los resultados del modelo base corresponden a BF16, no a las variantes BFP empaquetadas de este repositorio; el autor indica que el detalle completo de comparativas esta en `BENCHMARKS.md`.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c en TT-QuietBox 2). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Con `bfp8-packed` en un solo chip: 71 W medidos y 83,33 tok/s de decodificacion sostenida; consumo de memoria no detallado (carpeta de 5,428 GB empaquetados).
- Con `bfp4-packed` en dos chips: 128 W medidos, 167,22 tok/s sostenidos y 0,766 J/tok, siendo la configuracion mas eficiente energeticamente de la tabla.
- Configuraciones de 4 chips: mayor throughput de prefill en BFP8 (7.873,68 tok/s en pp512) con coste de 218,2 W y 1,517 J/tok.
- No cabe en GPU de consumo convencional en su formato empaquetado Tensix; para GPU seria necesario usar el modelo base Qwen3-4B-Thinking-2507 en formatos estandar (no disponibles en este repo) o desempaquetar a BF16, cuyo consumo de VRAM no se detalla.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) para carga directa de los tiles empaquetados; `tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq` para convertir a BF16.
- Latencia y throughput estimados: disponibles en la tabla de benchmarks para Blackhole p300c con las configuraciones de 1, 2 y 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (BFP4/BFP8) | 4,0B | 262.144 | 167,22 tok/s sostenidos en 2 chips Blackhole (BFP4); KL 0,04599 vs BF16 (BFP4) | Apache 2.0 | Hugging Face, hardware Tenstorrent |
| Qwen3-4B-Thinking-2507 (base, BF16) | 4,0B | 262.144 | MMLU-Pro 74,0; GPQA 65,8; MMLU-Redux 86,1 | Apache 2.0 | Hugging Face, GPU/convencional |
| Qwen3-4B Thinking (version anterior) | 4,0B | no disponible | MMLU-Pro 70,4; GPQA 55,9 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | no disponible | MMLU-Pro 78,5; GPQA 65,8 | Apache 2.0 | Hugging Face |

La variante Tensix solo es estrictamente comparable con el modelo base en calidad: las diferencias vienen de la cuantizacion BFP4/BFP8, mientras que el rendimiento en tok/s depende del hardware Tenstorrent y no es trasladable a GPU.

## Limitaciones y advertencias

- El modelo soporta exclusivamente modo thinking, con cadenas de razonamiento mas largas que la version anterior; no es adecuado para respuestas directas sin traza de razonamiento.
- La cuantizacion BFP4 introduce una divergencia media KL de 0,04599 frente a BF16, muy superior a la de BFP8 (0,00087); no se han publicado evaluaciones de benchmarks sobre los pesos cuantizados, solo sobre el modelo base en BF16.
- En BFP8 con 1 y 4 chips la coincidencia greedy con Transformers es de 31+1/32, no perfecta; conviene validar tareas sensibles antes de produccion.
- Los pesos estan en tiles Tensix empaquetados y requieren `tensix-runner` o el despaquetado a BF16; no son cargables directamente con vLLM, llama.cpp u Ollama en su formato actual.
- Los resultados de rendimiento se limitan a Blackhole p300c con ttnn 0.83.0 y versiones concretas de `tensix-runner` y kernels; no hay datos para Wormhole ni para otras configuraciones.
- La cobertura de la evaluacion KL se limita a 16.256 posiciones en ingles y coreano; el soporte real de idiomas no esta declarado.
- El proyecto es comunitario e independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- La licencia Apache 2.0 se hereda del modelo base; el repositorio incluye `LICENSE` y `NOTICE` con los cambios realizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- README del modelo base (version referenciada): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y despaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado: arxiv:2505.09388
