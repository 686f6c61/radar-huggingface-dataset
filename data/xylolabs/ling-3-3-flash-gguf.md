# Xylolabs/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es la version cuantizada en formato GGUF del modelo inclusionAI/Ling-3.3-flash, un modelo multimodal nativo de arquitectura mixture-of-experts (MoE) con 560.000 millones de parametros totales y 25.000 millones activos por token. La cuantizacion la publica Xylolabs, un tercero que mantiene un fork propio de llama.cpp para dar soporte a estos ficheros, ya que la version oficial de llama.cpp no los acepta.

El modelo base esta disenado para entradas de texto, imagen y video con una ventana de contexto de 1M de tokens, y esta orientado a razonamiento cientifico, automatizacion de flujos multi-paso y comprension de documentos profesionales. Su relevancia actual radica en que mejora en 11 puntos la puntuacion del Indice de Inteligencia de Artificial Analysis v5.1.1 respecto a Ling-3.2-flash (de 30 a 41) y reduce la tasa de alucinacion un 40% segun AA-Omniscience.

Esta publicacion concreta es una distribucion cuantizada (de Q5_K_M a IQ1_M) pensada para despliegue en llama.cpp con memorias de gran capacidad: desde 180 GB (B200) hasta 512 GB (Mac Studio). El repo ocupa 1787,8 GB en total y acumula 47.056 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal nativa |
| Parametros totales | 564.013.730.368 (~560B) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens (modelo base); 256K en los ficheros GGUF recomendados |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, IQ2_M, IQ2_S, IQ1_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal nativo con 560B de parametros totales y 25B activos por token, capaz de procesar texto, imagen y video en una ventana de 1M de tokens. Incluye un proyector de imagen que debe contarse en los requisitos de memoria junto con la cache KV. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La publicacion de Xylolabs anade innovaciones propias de despliegue: cuantizacion con imatrix, soporte de decodificacion especulativa mediante un modelo draft (dspark) de 4,0 GB que eleva el rendimiento de IQ2_S en dos H200 de 63 a 125 tokens/s en matematicas y a 84 en chat, y un modo sin razonamiento mediante `enable_thinking: false` en el chat template. El cuantizador advierte de que la salida greedy puede diferir del decodificado simple porque los logits del modelo objetivo cambian con el tamano de batch.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento configurable (etiquetas think).
- Procesamiento multimodal de imagen y video (pipeline image-text-to-text).
- Razonamiento cientifico y resolucion de problemas complejos: 39,0% en Terminal-Bench-Science 0.1 y 37,1 en HLE Diamond.
- Automatizacion de flujos multi-paso: 78,7 en AutomationBench-AA.
- Comprension de documentos profesionales: 38,0% de tareas con todos los requisitos cumplidos en GDP.pdf.
- Fiabilidad factual mejorada: tasa de alucinacion del 20,8% en AA-Omniscience.
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con endpoints y con llama-server mediante `--jinja`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 256K tokens en los ficheros GGUF, suficiente para historiales largos y documentos adjuntos.
- Analisis de documentos profesionales: extraccion y verificacion de requisitos en PDFs complejos, donde el modelo alcanza un 38,0% de tareas completamente resueltas en GDP.pdf.
- Automatizacion de flujos de trabajo multi-paso: el 78,7 de AutomationBench-AA lo hace adecuado para pipelines de agentes que encadenan herramientas y decisiones.
- Razonamiento cientifico asistido: apoyo en problemas de investigacion y calculo gracias al 39,0% en Terminal-Bench-Science 0.1.
- Procesamiento de video e imagen en produccion: el pipeline image-text-to-text permite describir, clasificar o resumir contenido visual sin modelos auxiliares.
- Despliegue en infraestructura de gran memoria: con IQ2_S (171,0 GB) cabe en una B200 de 180 GB o en un Mac Studio de 256 GB con contexto de 256K, util para entornos con presupuesto de VRAM acotado.
- Generacion de codigo asistida: el modelo base incluye evaluaciones en FrontierCode-AA 2.0 y ProgramBench, aunque los resultados numericos no estan disponibles en la informacion proporcionada.

## Benchmarks y rendimiento

Resultados del modelo base frente a Ling-3.2-flash (datos de la model card):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas completas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinacion) | 34,7% | 20,8% |
| AA-Omniscience (precision) | 31,8% | 34,0% |

Metricas de cuantizacion (divergencia KL frente a los pesos FP8 del modelo base, menor es mejor):

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL held-out | KL texto 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 406,0 GB | 0,0406 | 0,0144 | 0,0156 | 0,0123 | 94,2% |
| Q4_K_M | 336,9 GB | 0,0564 | 0,0278 | 0,0248 | 0,0238 | 93,1% |
| Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8% |
| IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5% |
| IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7% |
| IQ2_S | 171,0 GB | 0,2637 | 0,3267 | 0,1743 | 0,2592 | 84,1% |
| IQ1_M | 139,1 GB | 0,4246 | 0,6822 | 0,3596 | 0,5224 | 78,8% |

## Requisitos de hardware

- VRAM/RAM estimada: de 139,1 GB (IQ1_M) a 406,0 GB (Q5_K_M) solo para pesos; hay que sumar cache KV, proyector de imagen y 1 GB de buffers.
- Combinaciones recomendadas por el autor: IQ2_S (171,0 GB) en B200 de 180 GB o Mac Studio de 256 GB; Q3_K_M (277,7 GB) en B300 de 288 GB; Q4_K_M (336,9 GB) en Mac Studio de 512 GB; todas con contexto de 256K.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en configuraciones de menos de 180 GB de memoria agregada.
- Despliegue: llama.cpp con el fork `XylolabsInc/llama.cpp`, rama `ling-3.3`; la version oficial de llama.cpp rechaza estos ficheros. Opciones de decodificacion especulativa con `--spec-type draft-dspark`.
- Ajuste de memoria: `-fitt 4096` reserva 4 GB libres por GPU y el resto usa RAM del sistema.
- Rendimiento: con IQ2_S y el draft de 4,0 GB en dos H200 se alcanzan 125 tokens/s en matematicas y 84 en chat (frente a 63 sin draft). El resto de cifras de latencia y throughput no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash (base) | 560B totales / 25B activos | 1M | MIT | safetensors (FP8) | Referencia oficial de inclusionAI |
| Ling-3.2-flash | 560B totales / 25B activos | no disponible | MIT | safetensors | Indice AA 30 frente a 41; peor en todos los benchmarks publicados |
| Ling-3.3-flash-Strata | no disponible | no disponible | no disponible | Strata | Variante de Xylolabs; IQ1_M en una GPU es mas rapida segun el autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, IQ2_M, IQ2_S, IQ1_M) degradan notablemente la fidelidad: IQ1_M baja el Top-1 al 78,8% y multiplica por diez la KL en chat respecto a Q5_K_M.
- Riesgo de alucinacion: aunque se reduce al 20,8% en AA-Omniscience, sigue siendo un riesgo real en produccion.
- La salida greedy con decodificacion especulativa puede diferir del decodificado simple por el cambio de logits con el tamano de batch.
- Requiere un fork no oficial de llama.cpp; la version oficial rechaza los ficheros, lo que anade riesgo de mantenimiento.
- Los ficheros se reemplazaron el 2026-12-27 (modelo draft actualizado); hay que redescargar si se tenia la version anterior.
- El contexto practico en los ficheros GGUF recomendados es de 256K, no el 1M del modelo base.
- Licencia MIT, sin restricciones de uso comercial conocidas, pero el aviso NOTICE debe revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Variante Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ling-3.3-flash-gguf/
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- Fork de Xylolabs: https://github.com/XylolabsInc/llama.cpp (rama `ling-3.3`)
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Benchmarks detallados: BENCHMARKS.md en el repositorio
