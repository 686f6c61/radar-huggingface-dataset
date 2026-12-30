# ouroborosofficial/Hy4.1-flash-220B-STQ-2.25-64GB

## Resumen

Hy4.1-flash-220B-STQ-2.25-64GB es una cuantizacion comunitaria del modelo `tencent/Hy4.1-flash`, un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros con 12.000 millones activos, creado por el usuario `ouroborosofficial`. El paquete esta disenado para ejecutar el modelo completo con vision en un unico equipo de consumo: una GPU de 16 GB de VRAM y 64 GB de RAM de sistema, sin desbordamiento de expertos a disco SSD.

La relevancia de esta version es su estrategia de compresion agresiva: empaqueta los 41 niveles de expertos enrutados con cuantizacion `STQ PAIR1 W16` a 2,25 bits por peso de media, mantiene el tronco denso en `Q8_0` y `lm_head` en BF16, e incorpora un borrador especulativo DFly2.1 y la vision SigLIP2. Segun el autor, alcanza 83,4 tok/s agregados en decodificacion y 2.081,6 tok/s de prefill a 16K en una RTX 5080 de 16 GB.

El repositorio ocupa 117,4 GB en total porque separa los pesos en dos ficheros: un paquete `.basalt` de 50,29 GiB y una tabla Engram en `F8_E4M3` de 59,01 GiB que se almacena en una unidad NVMe independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision SigLIP2 y borrador especulativo DFly2.1 |
| Parametros totales | 220.000 millones |
| Parametros activos | 12.000 millones |
| Longitud de contexto | 16K verificado (prefill citado a 16K); maximo nativo no disponible |
| Tipos de cuantizacion | `STQ PAIR1 W16` 2,2500 bpw (expertos enrutados); `Q8_0` (tronco denso); `F8_E4M3` (Engram); BF16 (`lm_head`) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Tencent Hy License Version 1.0 (`other`, no estandar OSI) |
| Formato de pesos | `.basalt` (pack Nest-LLM/Basalt v2) y `hy41-engram-e4m3.bin` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Tencent con 220B parametros totales, 12B activos y una tabla Engram de 59 GiB que el autor describe como componente de memoria/contexto del modelo. El paquete comunitario no reentrena el modelo, sino que redistribuye la cuantizacion existente de `beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw` (captura Hessiana LDLQ mas E2E-QAT) al formato `experts.layout` v8 de Nest-LLM. La asignacion de bits por experto es heterogenea: 6.298 expertos a 2,50 bpw, 8.396 a 2,25 bpw y 6.298 a 2,00 bpw, lo que suma 39,278 GiB para los 41 niveles de expertos.

El proceso de conversion verifica una biyeccion exacta de routers en los 41 niveles (`min_cos = 0,99999940`, `max_bias_diff = 0`). El paquete integra ademas un decodificador especulativo DFly2.1 de 1,59 GiB, el codificador visual SigLIP2 de 0,97 GiB y una cabeza de salida `lm_head` en BF16 completa. No se han publicado en la informacion disponible detalles sobre la composicion del dataset de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multilingue (ingles, chino y multilingue).
- Comprension de imagen a texto (`image-text-to-text`) mediante SigLIP2.
- Decodificacion especulativa integrada con DFly2.1 para reducir latencia de decode.
- Cuantizacion orientada a VRAM: sustrato `16gb-vram` y `64gb-ram`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local con presupuesto de 16 GB de VRAM: el paquete cabe en una RTX 5080 con 64 GB de RAM, permitiendo describir imagenes con SigLIP2 sin enviar datos a la nube.
- Analisis documental y OCR de imagenes en entornos con requisitos de privacidad: la tabla Engram reside en NVMe local y no requiere conectividad externa.
- Porcentaje de procesos en produccion con cuantizacion extrema: el autor reporta 80,40% de Top-1 respecto a BF16 en 25.500 tokens, adecuado para tareas tolerantes a pequeñas derivaciones de logits.
- Servicios multilingues en ingles y chino: el modelo base soporta ambos idiomas y multilingue, usando una sola instancia para atender usuarios en estas lenguas.
- Experimentacion en decodificacion especulativa: al incluir DFly2.1 integrado, sirve como banco de pruebas para evaluar borradores especulativos en hardware consumer.
- Investigacion de esquemas de cuantizacion MoE: la asignacion heterogenea 2,50/2,25/2,00 bpw por experto es un caso practico reproducible para validar tecnicas Hessian-LDLQ.
- Mobile edge con GPU de 16 GB: configuracion de una RTX 5060 Ti o 5080 con 64 GB de RAM para prototipos de IAs locales.

## Benchmarks y rendimiento

Rendimiento informado por el autor en `basalt-bench` (RTX 5080 16 GB + 64 GB DDR5 + Ryzen 9 9950X3D):

| Sistema y motor | Cuantizacion | Decode agg (tok/s) | conv / struct / prose | Prefill 16K (tok/s) | Desbordamiento a SSD |
|---|---|---:|---|---:|---:|
| Nest-LLM RTX 5080 16 GB + 64 GB RAM | Ouroboros STQ-2.25 | 83,4 (86,8 calentado) | 53,7 / 104,6 (110,2 pk) / 54,3 (57,2 pk) | 2.081,6 | 0 (0,0%) |
| RTX 5090 Laptop 24 GB + 96 GB RAM, Basalt stock | NVFP4 | 63,0 | no disponible | 1.915,9 | 0 |
| NVIDIA DGX Spark GB10 128 GB (4.000 USD) | NVFP4 | 46,0-47,2 | 31,4 / 58,2 / 27,7 | 835,8 | 0 |
| RTX 5060 Ti 16 GB + 192 GB RAM, Basalt stock | NVFP4 | 28,5 | no disponible | 57,1 | 0 |

Auditoria de fidelidad logit BF16 (25.500 tokens, `basalt-bench --kld 100 --kld-t 1`; referencia BF16 PPL base 31,7396):

| Paquete | RAM+VRAM | Top-1 BF16 | KLD medio | KLD mediana | KLD p99 | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | 440,0 GiB | 100,00% | 0,0000 | 0,0000 | 0,00 | 31,74 |
| 41x NVFP4 | 86,4 GiB | 85,97% | 0,2273 | 0,0286 | 3,88 | 32,70 |
| STQ-Trellis 3,000 bpw | 60,9 GiB | 83,79% | 0,2897 | 0,0385 | 4,63 | 34,28 |
| Ouroboros STQ-2,25 (este paquete) | 46,8 GiB | 80,40% | 0,4030 | 0,0700 | 5,60 | 36,80 (1,159x) |
| STQ-3,0 + GSQ-IQ2 hibrido (retirado) | 49,4 GiB | 75,48% | 0,6061 | 0,1253 | 7,76 | 37,15 (1,170x) |
| GSQ-RCO IQ2_XXS (retirado) | 39,5 GiB | 72,04% | 0,8477 | 0,1771 | 10,39 | 38,36 (1,209x) |

El autor indica que los resultados de GPQA-Diamond y AIME 2026 estan pendientes de finalizar en el momento de publicar la ficha.

## Requisitos de hardware

- VRAM: 16 GB en GPU (el autor asigna 3.526 slots de expertos en VRAM con un 66-75% de tasa de acierto en cache).
- RAM de sistema: 64 GB DDR5; 39,28 GiB de expertos quedan fijados en RAM con 0 de 20.992 expertos desbordados.
- Almacenamiento: dos unidades NVMe Gen4/Gen5, una para el `.basalt` (50,29 GiB) y otra para `hy41-engram-e4m3.bin` (59,01 GiB); carga en frio en 26 s, sin lecturas de expertos en ejecucion.
- GPU objetivo del autor: RTX 5080 16 GB; el tag `16gb-vram` indica compatibilidad con GPU consumer de 16 GB como RTX 5060 Ti o RTX 5080.
- Motor de despliegue: Nest-LLM (Basalt v2), con opcion `--ple-io direct` para la tabla Engram. Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan soportados en la informacion disponible.
- Throughput y latencia: 83,4 tok/s de decode agregado (86,8 calentado), 110,2 tok/s pico estructurado y 2.081,6 tok/s de prefill 16K; lookup de prompt 0-9 ms y 0 ms de parada en decode.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (STQ-2,25) | 220B totales / 12B activos | 16K verificado | 83,4 tok/s decode, 80,40% Top-1 BF16 | Tencent Hy License v1.0 | Hugging Face |
| `STQ-Trellis 3,000 bpw` | 220B / 12B | 16K | 83,79% Top-1, KLD 0,2897 | Tencent Hy License v1.0 | Requiere 96 GB RAM |
| `41x NVFP4` | 220B / 12B | 16K | 85,97% Top-1, KLD 0,2273 | Tencent Hy License v1.0 | Requiere 128 GB RAM |
| `GSQ-RCO IQ2_XXS` (retirado) | 220B / 12B | 16K | 72,04% Top-1, KLD 0,8477 | Tencent Hy License v1.0 | Retirado |
| Referencia BF16 | 220B / 12B | 16K | 100% Top-1 | Tencent Hy License v1.0 | 440 GiB |

## Limitaciones y advertencias

- Licencia `tencent-hy-license` no es una licencia de codigo abierto estandar; debe revisarse el texto oficial antes de uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el paquete reporta 80,40% de Top-1 frente a BF16, con una caida de fidelidad de logits mensurable (KLD medio 0,4030, p99 5,60) que puede incrementar derivas en generaciones largas.
- Dependencia fuerte del motor Nest-LLM/Basalt v2: no hay soporte reportado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- Requiere dos unidades NVMe Gen4/Gen5 y una configuracion de hardware concreta (Ryzen 9950X3D, DDR5); el rendimiento en otros sistemas puede degradarse.
- El contexto maximo nativo no se declara; los benchmarks solo verifican hasta 16K.
- Idiomas soportados limitados a ingles, chino y multilingue generico; no hay evaluacion especifica de calidad en castellano.
- El repositorio es muy reciente (creado el 2026-12-29) y con 0 descargas y 0 likes al momento de la ficha; los datos de benchmark son autoinformados por el autor y no estan verificados independientemente.
- Los resultados de GPQA-Diamond y AIME 2026 no estaban finalizados.
- La cuantizacion a 2,25 bpw implica perdida medible frente a BF16; no es adecuada para tareas donde la fidelidad de logits sea critica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ouroborosofficial/Hy4.1-flash-220B-STQ-2.25-64GB
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantizacion origen: https://huggingface.co/beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw
- Motor Nest-LLM (receta): https://github.com/ouroborosofficial/Nest-LLM/tree/recipe/hy4.1-flash-220b-64gb
- Repositorio Nest-LLM: https://github.com/ouroborosofficial/Nest-LLM
- Script de conversion: https://github.com/ouroborosofficial/Nest-LLM/blob/main/tools/convert/hy4flash_stq_pack.py
- Fichero de licencia: https://huggingface.co/ouroborosofficial/Hy4.1-flash-220B-STQ-2.25-64GB/blob/main/LICENSE
