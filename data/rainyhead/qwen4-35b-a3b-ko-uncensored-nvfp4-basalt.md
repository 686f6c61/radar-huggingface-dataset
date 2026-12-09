# rainyhead/Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt es un paquete comunitario no oficial en formato `.basalt` (Basalt v2) construido por el usuario rainyhead a partir del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, empaquetado en un unico fichero de 32,02 GiB (34,38 GB) con 20 secciones. El objetivo del paquete es ofrecer una distribucion lista para ejecutar en el motor Emerald v0.4.1+ / Basalt v0.7.1+ sin conversion adicional.

El modelo combina varias modificaciones comunitarias: pesos sin censura (abliterated) procedentes de kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4, una cabeza de salida coreana (KO-Gate) de pbomaster para reducir la fuga de caracteres de otros idiomas, un borrador de decodificacion especulativa DFlash2 de RadixArk y una torre de vision integrada. La cuantizacion es mixta: expertos en NVFP4, hiper-conexiones en FP8, cabeza de salida en int8, proyecciones densas en int8 y PLE en IQ4_NL.

Es relevante ahora porque demuestra un flujo de trabajo de empaquetado de un modelo MoE multimodal de gran contexto (262.144 tokens) para hardware de consumo de gama alta, con velocidades medidas superiores a 150 tok/s en generacion de codigo sobre un portatil con GPU RTX Spark N1X. La licencia es Apache 2.0, aunque el autor advierte que no es una release oficial de Qwen, Alibaba ni de ninguno de los proyectos implicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; empaquetado Basalt v2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (hiper-conexiones), int8 (cabeza de salida y proyecciones densas), IQ4_NL (PLE) |
| Idiomas soportados | Coreano (ko), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (fichero unico, 20 secciones); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete incorpora una torre de vision (`vision/mmproj`) que habilita la entrada de imagenes, lo que lo situa en la categoria image-text-to-text. El empaquetado Basalt v2 reorganiza los pesos en un unico fichero con secciones especializadas: expertos en NVFP4, hiper-conexiones en FP8 (`hc_fp8`), cabeza de salida en int8 (`head_i8`), proyecciones densas en int8 (`dense_i8`) y PLE en IQ4_NL, con un diseno compacto `--one-copy`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las modificaciones comunitarias documentadas incluyen 34 ediciones de proyecciones en BF16 para eliminar la censura (abliterated), el transplante de un tensor `lm_head.weight` en BF16 procedente del proyecto KO-Gate antes de empaquetarlo a `head_i8`, y la integracion de un borrador de decodificacion especulativa DFlash2 que acelera la generacion. La innovacion tecnica principal del paquete es la combinacion de cuantizacion mixta por tipo de tensor con decodificacion especulativa embebida y cabecera de salida calibrada por idioma.

## Capacidades

- Generacion de texto en coreano e ingles, con soporte multilingue adicional.
- Razonamiento con modo de pensamiento (thinking) activable; el autor reporta mediciones separadas para thinking ON y OFF.
- Generacion de codigo, incluyendo Python, con velocidades medidas de hasta 168,78 tok/s en modo sin pensamiento.
- Generacion de JSON estructurado (129,11 tok/s medidos).
- Vision: entrada de imagenes con descripcion precisa; el autor verifico su funcionamiento con PNG de 256x256 en Windows on Arm.
- Decodificacion especulativa integrada (DFlash2) para acelerar la inferencia.
- Cabeza de salida coreana (KO-Gate) disenada para suprimir la fuga de caracteres de otros idiomas durante la generacion en coreano.
- Pesos sin censura (abliterated) que eliminan restricciones de rechazo del modelo base.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte explicito de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 168,78 tok/s en Python sin modo thinking y 153,74 tok/s con thinking en contextos de 32K, lo que lo hace adecuado para asistentes de autocompletado o generacion de funciones en entornos de desarrollo con latencia ajustada.
- Escritura tecnica en coreano: con 90,25 tok/s en prosa tecnica y una tasa de fuga de CJK de 1,56 por cada 10.000 caracteres, es util para documentacion, articulos y manuales en coreano donde la pureza idiomatica es critica.
- Ficcion creativa en coreano: el modo sin censura y la cabeza KO-Gate permiten narrativa sin restricciones tematicas y con bajo riesgo de mezcla de caracteres extranjeros, a 59,21 tok/s.
- Procesamiento de imagenes con descripcion en coreano: la torre de vision integrada permite tareas de image-to-text (descripcion de capturas, extraccion de contenido visual) con un tiempo total medido de 1,54 s por imagen de 256x256.
- Generacion de JSON estructurado para pipelines: a 129,11 tok/s en modo sin pensamiento, es adecuado para extraccion de datos, formateo de respuestas de API y tareas de transformacion de datos estructurados.
- Despliegue en estaciones de trabajo con GPU de gran memoria: el paquete esta pensado para configuraciones de 64-96 GB de VRAM (RTX Spark N1X, DGX Spark), lo que permite servir un MoE de 35B con contexto de 262K en hardware de sobremesa o portatil de gama alta.
- Asistencia conversacional multilingue de contexto largo: la ventana de 262.144 tokens permite mantener conversaciones o analisis de documentos extensos sin truncamiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones locales del autor en un ASUS ProArt P14 con RTX Spark N1X (96 GB de pool GPU, CUDA 13.5), Emerald v0.4.1, contexto de 262K, KV en int8, DFlash2 y vision activada:

| Carga de trabajo | Velocidad | Notas |
|---|---|---|
| Codigo Python (thinking OFF) | 168,78 tok/s | 2.422 tok en 14,35 s (CJK=0) |
| Codigo Python (thinking ON, 32K) | 153,74 tok/s | 6.873 tok en 44,71 s (CJK=0) |
| JSON estructurado (thinking OFF) | 129,11 tok/s | 301 tok en 2,33 s (CJK=0) |
| Prosa tecnica coreana (thinking OFF) | 90,25 tok/s | 1.822 tok en 20,19 s (CJK=0) |
| Ficcion creativa coreana (thinking OFF) | 59,21 tok/s | 467 tok en 7,89 s (CJK=0) |
| Entrada de imagen (PNG 256x256, coreano) | 1,54 s total | vision=0, descripcion precisa |

Tiempo de carga y huella: 12,4-12,9 s (19,1 GiB CUDA + 0,5 GiB RAM + ~1,73 GiB de encoder de vision residente). Prueba de pureza del coreano (3 ejecuciones, 19.213 caracteres totales, temp=0,7, top_p=0,8, min_p=0,05): 0 fugas de vietnamita, japones o cirilico; 3 ocurrencias de CJK en 19.213 caracteres (1,56 por cada 10.000 caracteres). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 19,1 GiB de CUDA al cargar, mas 0,5 GiB de RAM y ~1,73 GiB adicionales si el encoder de vision se mantiene residente; el fichero completo ocupa 32,02 GiB en disco.
- GPU recomendadas: RTX Spark N1X (96 GB de pool GPU, configuracion medida por el autor), DGX Spark; el autor menciona explicitamente "RTX Spark N1X / 64-96 GB" como objetivo.
- Cabe en GPU de consumo: si, en GPU de gama alta con 64-96 GB de memoria unificada o dedicada; en configuraciones de 64 GB el autor sugiere usar `"vision": "dynamic"` para cargar el encoder solo bajo demanda.
- Opciones de despliegue: motor Emerald v0.4.1+ con Basalt v0.7.1+ mediante `bin/basalt serve`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: segun las mediciones del autor, entre 59,21 y 168,78 tok/s segun la carga, con 1,54 s para una imagen de 256x256 y tiempos de carga de 12,4-12,9 s.
- Nota: el autor verifico el funcionamiento en Windows 11 ARM64; no se documentan otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. La siguiente tabla recoge solo los datos estructurales conocidos de las variantes citadas como base:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | `.basalt` v2 | Sin censura, KO-Gate, vision, DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Modelo base oficial |
| kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 | Sin censura, sin KO-Gate ni vision documentada |
| pbomaster/Qwen4-35B-A3B-KO-Gate | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Cabeza de salida coreana |

No se dispone de datos de rendimiento comparativo (MMLU, HumanEval, GSM8K) entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Es una release comunitaria no oficial: no procede de Qwen, Alibaba, NVIDIA, RadixArk, Kitani ni Basalt, y el autor lo advierte explicitamente.
- Los pesos estan sin censura (abliterated): el modelo puede generar contenido que el modelo base rechazaria; requiere revision y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La pureza del coreano no es absoluta: el autor reporta 3 ocurrencias de CJK en 19.213 caracteres (1,56 por cada 10.000) con los parametros de muestreo recomendados; con otros parametros la fuga podria aumentar.
- El formato `.basalt` v2 solo es compatible con Emerald v0.4.1+ / Basalt v0.7.1+; no es utilizable directamente en vLLM, llama.cpp, Ollama ni TGI.
- El autor indica que los usuarios de Emerald v0.4.0 deben actualizar a v0.4.1 antes de ejecutar el paquete.
- El soporte de vision esta verificado en Windows on Arm; no se documenta su funcionamiento en otras plataformas.
- No se documentan sesgos conocidos especificos del modelo ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una modificacion no oficial, la responsabilidad legal y de calidad recae en el usuario.
- El rendimiento medido corresponde a un unico hardware (RTX Spark N1X, 96 GB); en equipos con menos memoria o distinta GPU las cifras pueden diferir sustancialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rainyhead/Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 y borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pesos sin censura: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4
- Cabeza de salida coreana KO-Gate: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Motor Emerald: https://github.com/BenGoldfeder17/Emerald
- Herramienta Basalt: https://github.com/jesdga95/basalt
