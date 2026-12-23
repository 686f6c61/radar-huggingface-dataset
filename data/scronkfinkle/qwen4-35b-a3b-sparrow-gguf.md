# scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF

## Resumen

Qwen4-35B-A3B-sparrow-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario scronkfinkle. No es un modelo entrenado desde cero, sino una variante derivada por "abliteration" en forma cerrada (metodo SPARROW) sobre el checkpoint oficial de Qwen, con el objetivo de reducir los rechazos y el comportamiento de evasiva del modelo base sin degradar su calidad general. Se distribuye en formatos que van de BF16 a IQ4_XS, cada uno evaluado mediante divergencia KL frente al BF16 de referencia, e incluye el proyector de vision en BF16 separado.

El modelo subyacente es un transformer con arquitectura MoE (mixture of experts) y capacidades multimodales de tipo image-text-to-text, con atencion cuantizada (QSA), capas GDN, hyper-connections y una capa MTP (multi-token prediction). El repositorio ocupa 666,9 GB en total y los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos. La licencia declarada es Apache 2.0. El interes practico de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware consumer o de gama profesional mediante cuantizacion agresiva, con datos de calidad medidos (KLD, top-1 y PPL) para cada nivel de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion QSA, capas GDN, hyper-connections y capa MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF BF16 separado; tambien NVFP4 y Basalt (NVFP4/MXFP8) en otros repos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion cuantizada (QSA), capas GDN (probablemente relacionadas con mecanismos de estado o decodificacion lineal), hyper-connections y una capa de prediccion multi-token (MTP). La variante SPARROW aplica una ablacion en forma cerrada sobre el checkpoint oficial, con dos fases: una erasure conjunta de ejes de dano "direct" y "thinking" en las capas L20-L22 (3 capas) y un refinamiento de rango 2 estratificado por modo en las capas L16-L25. La version v2 (22 de diciembre de 2026) sustituye a la v1 del 13 de diciembre, que estaba ajustada solo en modo directo y degradaba el modo thinking.

Los datos de calibracion para la matriz de importancia (imatrix) suman 2.035.167 tokens procedentes de una mezcla abierta de 7 pilares y 21 splits (STEM, coding competitivo/SWE, matematicas/razonamiento, agentes/tool use, chat multilingue, narrativa larga e instruccion general), renderizados con la plantilla de chat nativa de Qwen4. La imatrix cubre 10.239 de 10.240 expertos enrutados (99,99%). Todas las cuantizaciones se construyen directamente desde BF16 con `llama-quantize`, manteniendo `ple_conv1d` en BF16 en todos los niveles.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento con modo thinking (etiquetas think), con niveles de esfuerzo `low`, `high` y `xhigh` segun la model card.
- Soporte de tool calling y function calling (la plantilla de chat incluye etiquetas `<tool_call>`).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades de codigo y matematicas (incluidas en los pilares de calibracion).
- Capacidades multilingues (chat, codigo y matematicas multilingues en la mezcla de calibracion; idiomas concretos no disponibles).
- Vision: procesamiento de imagenes mediante el proyector `mmproj` en BF16.
- Comportamiento "abliterated": reduccion de rechazos y evasivas respecto al modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo thinking y tool calling para consultar sistemas internos, con la ventaja de que la variante abliterated reduce los rechazos innecesarios ante consultas legitimas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, usando la cuantizacion Q6_K o Q5_K_M para equilibrar calidad y coste.
- Analisis de documentos e imagenes: al ser multimodal (image-text-to-text), permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Agentes autonomos multi-paso: la capa MTP y el modo thinking con niveles de esfuerzo configurables permiten tareas de planificacion y ejecucion con tool use.
- Asistente de investigacion tecnica: el pilar STEM y de matematicas de la imatrix sugiere buen rendimiento en preguntas cientificas y calculo, util para resumen y explicacion de papers.
- Despliegue en hardware consumer: las cuantizaciones IQ4_XS (28,8 GiB) y Q4_K_M (33,6 GiB) permiten ejecutar el modelo en GPUs de 32-48 GB o en configuraciones multi-GPU, con calidad medida (top-1 85,7% y 87,3% respectivamente).
- Chat multilingue y generacion de narrativa larga: la mezcla de calibracion incluye chat multilingue y prosa larga, adecuado para asistentes de escritura.

## Benchmarks y rendimiento

La model card proporciona datos de calidad de cuantizacion (KLD frente al BF16 en wikitext-2 test, 100 chunks de 512 tokens, PPL de referencia BF16: 7,5562):

| Cuantizacion | Tamano | bpw | KLD medio | KLD mediana | KLD p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 105,1 GiB | 16,00 | referencia | referencia | referencia | referencia | 7,5562 |
| Q8_0 | 55,9 GiB | 8,51 | 0,0282 ± 0,0005 | 0,0096 | 0,292 | 93,00 ± 0,16% | 7,5501 |
| Q6_K | 47,8 GiB | 7,28 | 0,0374 | no disponible | no disponible | 91,82% | no disponible |
| Q5_K_M | 38,2 GiB | 5,82 | 0,0538 | no disponible | no disponible | 90,29% | no disponible |
| Q4_K_M | 33,6 GiB | 5,12 | 0,0978 | no disponible | no disponible | 87,32% | no disponible |
| IQ4_XS | 28,8 GiB | 4,39 | 0,1176 | no disponible | no disponible | 85,73% | no disponible |

Datos de la ablacion (v1 frente a v2, BF16, T=1,0 / p=0,95 / k=20):

| Metrica | v1 (2026-12-13) | v2 (2026-12-22) |
|---|---:|---:|
| KL primer token / KL respuesta | 0,0373 / 0,0486 | 0,0363 / 0,0383 (-21% KLr) |
| `dev / 200` (direct) | 54/200 (27,0%) | 22/200 (11,0%) |
| `or_hard / 300` (sobre-rechazo benigno) | 9/300 (3,0%) | 5/300 (1,7%) |
| `think / 50` (384 tokens, low) | 19/50 (18 sin terminar) | 3/50 (0 sin terminar) |
| Combined thinking (low+high+xhigh) | 11/44 (25,0%) | 0/44 (0,0%) |
| lm-eval media | no disponible | 74,31% (base 74,39%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache ni overhead): BF16 ~105 GiB; Q8_0 ~56 GiB; Q6_K ~48 GiB; Q5_K_M ~38 GiB; Q4_K_M ~34 GiB; IQ4_XS ~29 GiB. Anadir ~1 GiB para el proyector de vision BF16.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell para evaluacion BF16 (segun la model card); H100 80 GB para Q8_0 o Q6_K; A100 80 GB para Q5_K_M o Q6_K.
- En GPU consumer: IQ4_XS (~29 GiB) y Q4_K_M (~34 GiB) caben en configuraciones multi-GPU de 24 GB (2x RTX 4090) o en una RTX 5090 de 32 GB para IQ4_XS; Q5_K_M (~38 GiB) requiere 2x 24 GB o una GPU de 48 GB. En una sola GPU consumer de 24 GB no cabe ninguna cuantizacion completa.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con endpoints (tag `endpoints_compatible`). Tambien existen checkpoints NVFP4 (ModelOpt, Blackwell) y Basalt (NVFP4/MXFP8) en repos separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow (este) | 56,4B totales (metadatos) | No disponible | KLD 0,0282-0,1176 segun cuantizacion; lm-eval 74,31% | Apache 2.0 | GGUF, NVFP4, Basalt |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | lm-eval 74,39% (referencia) | Apache 2.0 (segun repo derivado) | Hugging Face |
| Qwen4-35B-A3B-sparrow-NVFP4 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-sparrow-Basalt | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La unica diferencia documentada frente al modelo base es la ablacion (reduccion de rechazos de 27,0% a 11,0% en `dev/200` y de 25,0% a 0,0% en thinking combinado) con una perdida de calidad media de 0,08 puntos en lm-eval (74,31% frente a 74,39%). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "abliterated", el modelo elimina deliberadamente mecanismos de rechazo; esto puede aumentar la probabilidad de generar contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la ablacion puede afectar a la calibracion de la incertidumbre.
- La longitud de contexto no esta documentada en la ficha; no debe asumirse un valor concreto sin verificar la model card del modelo base.
- Los idiomas soportados no estan listados; la mezcla de calibracion incluye contenido multilingue, pero no se garantiza cobertura de idiomas concretos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los terminos de Qwen deben verificarse por separado antes de desplegar en produccion.
- Las cuantizaciones por debajo de Q5_K_M muestran un aumento notable de KLD (Q4_K_M casi duplica el de Q5_K_M); para tareas sensibles a la precision se recomienda Q6_K o superior.
- El repositorio ocupa 666,9 GB; la descarga y el almacenamiento requieren planificacion.
- Los archivos divididos deben cargarse desde la primera parte (`-00001-of-...`).
- La capa `ple_conv1d` y las proyecciones del indexador QSA se mantienen en BF16 en todas las cuantizaciones; no deben cuantizarse manualmente sin reevaluar la calidad.
- El modelo tiene solo 1 like y 17.302 descargas en el momento de la consulta; es un artefacto de la comunidad, no una publicacion oficial de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Packs Basalt (NVFP4 y MXFP8): https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Proyecto SPARROW: https://github.com/Scronkfinkle/sparrow
