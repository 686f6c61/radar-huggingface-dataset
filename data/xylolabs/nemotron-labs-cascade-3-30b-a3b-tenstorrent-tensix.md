# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix es una distribucion cuantizada y empaquetada para aceleradores Tenstorrent Tensix (Blackhole) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por Xylolabs. El modelo base es un hibrido Mamba-2/MoE con 52 capas: 23 de Mamba-2, 23 de mezcla de expertos (128 expertos por capa) y 6 de atencion GQA, lo que permite un desglose de 30B parametros totales con 3B activos por token.

La relevancia de esta publicacion reside en que no es un checkpoint generico de Hugging Face para GPU convencionales, sino un formato especifico para el hardware Tensix: define dos empaquetados (`bfp8-packed/` y `bfp4-packed/`) y publica metricas de precision (KL divergence frente a BF16) y de rendimiento en Blackhole p300c, con soporte para ejecutar el modelo en una, dos o cuatro chips. El repositorio ocupa 51,3 GB y se apoya en las herramientas `tensix-runner` y `tensix-kernels` del mismo autor.

El proyecto se declara independiente de Tenstorrent Inc. y mantiene la licencia upstream OpenMDW-1.1 para los pesos y la arquitectura, mientras que el diseno del layout empaquetado es propiedad de los autores del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h`: 52 capas (23 Mamba-2, 23 MoE con 128 expertos por capa, 6 GQA) |
| Parametros totales | 30B (denominacion del modelo base; no se publica censo detallado) |
| Parametros activos | 3B (denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, GPTQ) y `bfloat4_b` (bfp4, GPTQ + busqueda experimental para los expertos enrutados) |
| Idiomas soportados | no disponibles (la evaluacion publicada cubre ingles y coreano) |
| Licencia | openmdw-1.1 (pesos y arquitectura upstream); layout y metadatos empaquetados con copyright Xylolabs Inc. y Jiyong Youn |
| Formato de pesos | safetensors, empaquetados para Tensix (`bfp8-packed/`, `bfp4-packed/`) |

Repositorio de 51,3 GB. Tamano de los paquetes: `bfp8-packed/` 34,241 GB y `bfp4-packed/` 19,554 GB.

## Arquitectura y entrenamiento

El checkpoint empaquetado corresponde al modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, revision `69f8b672dd15`. Su arquitectura es la denominada `nemotron_h`: un hibrido de estado recurrente y atencion, con 23 capas Mamba-2 (segun la model card, con un minimo del paso de tiempo de Mamba distinto al de una referencia BF16 previa usada en mediciones anteriores), 23 capas MoE con 128 expertos cada una y 6 capas de atencion GQA. Esta combinacion sustituye buena parte de la atencion cuadratica por capas recurrentes y activa solo una fraccion de los parametros MoE, de ahi los 30B totales frente a 3B activos.

La contribucion de Xylolabs no es el entrenamiento del modelo, sino la cuantizacion y el empaquetado para Tensix. El paquete `bfp8-packed/` usa `bfloat8_b` con GPTQ en todas las proyecciones y mantiene `bf16` en `lm_head`, embeddings y normas. El paquete `bfp4-packed/` usa `bfloat4_b` con GPTQ mas busqueda experimental en los expertos enrutados, conserva `bfloat8_b` en las capas densas y expertos compartidos, y `bf16` en la cabeza. La fidelidad se reporta como divergencia KL frente a la referencia BF16 sobre 8.188 tokens de WikiText-2 (ingles) y Wikipedia en coreano: KL media de 0,01299 para bfp8 y 0,05907 para bfp4. La comprobacion de respuestas da 27/33 en modo normal y 7/7 en modo thinking para bfp8, y 28/33 normal y 7/7 thinking para bfp4. La model card advierte de que los valores publicados antes del 2026-12-22 se midieron contra una referencia BF16 con un minimo del paso de tiempo Mamba de 0,001 que el modelo oficial no usa.

## Capacidades

- Generacion de texto autoregresiva en modo base (`text-generation`), con soporte de la plantilla de pensamiento del modelo (etiquetas think).
- Razonamiento por pasos: la evaluacion de "thinking" obtiene 7/7 en ambos paquetes, lo que indica que el modo extendido de razonamiento se conserva tras la cuantizacion.
- Mezcla de expertos con 128 expertos por capa: capacidad de un modelo de 30B con coste computacional cercano a un modelo de 3B activos.
- Capas Mamba-2 hibridas: adecuado para secuencias largas y para decodificacion de estado recurrente con menor crecimiento de coste por token.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no se certifica lista de idiomas; la evaluacion cubre ingles y coreano.
- Vision o audio: no disponible; el pipeline es unicamente de texto.

## Casos de uso

- Servicio de generacion de texto sobre Blackhole en produccion: el paquete `bfp8-packed/` en 2 chips (TP2) ofrece 139,90 tok/s de generacion y 960,39 tok/s de prefill en peticiones de 512 tokens, adecuado para un endpoint de baja concurrencia por instancia con alta fidelidad de salida.
- Despliegue en un unico chip Blackhole de 32 GB GDDR6: `bfp4-packed/` ocupa 19,554 GB, por lo que cabe con margen en un solo chip y ofrece 109,15 tok/s de decodificacion, util cuando la densidad de instancia pesa mas que la precision.
- Investigacion sobre cuantizacion bfp4/bfp8 en hardware no-GPU: las tablas de KL y de comprobacion de respuestas permiten comparar directamente el impacto de la precision en un modelo hibrido Mamba-2/MoE con un marco reproducible.
- Evaluacion comparativa de aceleradores: que el mismo par de pesos corra en 1, 2 y 4 chips con metricas pp512/tg128 publicadas (795,63 a 1.026,60 tok/s de prefill) permite medir escalado y eficiencia energetica frente a GPU.
- Asistentes y chat de texto con razonamiento extendido: el modelo mantiene 7/7 en modo thinking tras cuantizar, apto para tareas de analisis o matematica que requieren pasos intermedios.
- Procesamiento de texto en bloque con memoria larga: la combinacion de capas Mamba-2 y solo 6 capas de atencion GQA reduce el coste de atencion en entradas largas, util en analisis de documentos o resumenes.
- Prototipado de inferencia energetica: con 0,830 J/token y 128,9 W de consumo medidos en 2 chips con bfp8, sirve para estudios de consumo por token en flotas de borde/centro de datos.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni similares. Las metricas disponibles son de fidelidad de cuantizacion y de rendimiento en Blackhole.

Fidelidad frente a BF16 (KL sobre 8.188 tokens de WikiText-2 y Wikipedia coreana):

| Paquete | Precision | Tamano (GB) | KL EN | KL KO | KL media | Comprobacion de respuestas |
|---|---|---:|---:|---:|---:|---|
| `bfp8-packed/` | `bfloat8_b` (GPTQ); `lm_head`, embeddings y normas en `bf16` | 34,241 | 0,00975 | 0,01622 | 0,01299 | 27/33 normal, 7/7 thinking |
| `bfp4-packed/` | `bfloat4_b` en expertos enrutados (GPTQ + busqueda); densos y compartidos en `bfloat8_b`; cabeza en `bf16` | 19,554 | 0,05596 | 0,06219 | 0,05907 | 28/33 normal, 7/7 thinking |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion trazada sin MTP, `--kernels`, `ttnn 0.83.0`):

| Paquete | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sust tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 2 (TP2) | 960,39 | 139,90 | 141,47 | 155,35 | 128,9 | 0,830 |
| `bfp8-packed/` | 4 (TP4) | 1.004,92 | 145,18 | 142,17 | - | - | - |
| `bfp4-packed/` | 1 (1c) | 795,63 | 109,15 | 107,76 | - | - | - |
| `bfp4-packed/` | 2 (TP2) | 967,07 | 153,52 | 150,68 | - | - | - |
| `bfp4-packed/` | 4 (TP4) | 1.026,60 | 157,67 | 154,32 | - | - | - |

Las cinco configuraciones coinciden en `32/32` entre ejecucion eager y trazada.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole (Tensix). No se distribuyen pesos para CUDA ni para ejecucion en CPU/ROCm; el formato es especifico de Tensix.
- Un chip Blackhole de 32 GB GDDR6: solo con `bfp4-packed/` (19,554 GB), 795,63 tok/s de prefill y ~109 tok/s de decodificacion.
- Dos chips Blackhole (TP2): `bfp8-packed/` (34,241 GB) o `bfp4-packed/`; ~960 tok/s de prefill y ~140-154 tok/s de decodificacion.
- Cuatro chips Blackhole (TP4): mejor escalado (1.004,92 a 1.026,60 tok/s de prefill) con ganancia marginal frente a 2 chips.
- Consumo medido: 128,9 W por instancia TP2 con bfp8 y 0,830 J por token; el TDP de referencia del p300c es de 180 W.
- Software: `tensix-runner` (v0.2.0 o superior), `tensix-kernels` (v0.2.0 o superior), `ttnn 0.83.0`; los resultados de bfp4 se midieron con fuentes de 2026-12-21 y los de bfp8 con fuentes de 2026-12-20.
- Opciones de despliegue: `tensix-runner run <carpeta> <prompt> --chips N --trace --kernels <ruta>`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo: el checkpoint no esta preparado para CUDA y el tamano minimo del paquete (19,554 GB) tampoco encaja en GPUs consumer de 16-24 GB sin una conversion adicional no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Cascade-3-30B-A3B, paquete Tensix) | 30B totales / 3B activos | no disponible | openmdw-1.1 | Tenstorrent Blackhole (1-4 chips) | Publicado, 51,3 GB, 0 descargas y 0 likes en el momento de la consulta |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (upstream) | 30B totales / 3B activos | no disponible en la informacion | openmdw-1.1 | GPU convencionales (checkpoint BF16) | Publicado por NVIDIA, referenciado como base |
| Alternativas hibridas Mamba-2/MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La unica comparacion solida disponible es con su propio modelo base: misma arquitectura y licencia, con la diferencia de que el paquete Tensix reduce el tamano a 34,241 GB (bfp8) y 19,554 GB (bfp4) con perdidas KL medias de 0,01299 y 0,05907 respectivamente, a cambio de quedar atado al silicio Blackhole.

## Limitaciones y advertencias

- Especificidad de hardware: los pesos solo son utilizables en Tenstorrent Blackhole con Tensix; no hay ruta documentada para GPU o CPU.
- Perdida de fidelidad cuantificable: bfp4 multiplica por mas de cuatro la KL media de bfp8 (0,05907 frente a 0,01299), y la brecha es mayor en coreano que en ingles en ambos paquetes.
- Metodologia corregida: la model card aclara que los valores previos al 2026-12-22 se midieron contra una referencia BF16 con un minimo del paso de tiempo Mamba de 0,001 que el modelo oficial no usa, por lo que cifras antiguas no son comparables.
- Evaluacion reducida: la comprobacion de respuestas se limita a 33 preguntas normales y 7 de razonamiento (42 casos), insuficiente para extrapolar calidad a produccion.
- Sin benchmarks estandar: no hay MMLU, HumanEval, GSM8K ni resultados de seguridad, por lo que la idoneidad de dominio no esta acreditada.
- Idiomas: no se publica lista oficial de idiomas soportados y la evaluacion solo cubre ingles y coreano.
- Contexto: no se publica la longitud de ventana del modelo hibrido; la medicion solo cubre hasta 4.096 tokens de contexto en decodificacion.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado analisis especificos tras la cuantizacion.
- Licencia: OpenMDW-1.1 con condiciones que deben revisarse antes de uso comercial; el layout empaquetado y los metadatos tienen copyright propio de Xylolabs Inc. y Jiyong Youn, sujeto a sus propios terminos.
- Madurez: repositorio con 0 descargas y 0 likes, creado el 2026-12-20 y actualizado el 2026-12-22; proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Estado del software: las mediciones se tomaron con instantaneas de `tensix-runner` y `tensix-kernels` de fechas concretas, por lo que la reproducibilidad depende de esas versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Tablas completas de evaluacion: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Herramienta de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
