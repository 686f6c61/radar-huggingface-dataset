# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw es una cuantizacion extrema de precision mixta del modelo MoE `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por TensorFold el 16 de diciembre de 2026. Emplea el esquema TFQ6 (TFP6 v6) con un presupuesto medio de 1,00 bits por peso en las capas MoE enrutadas (`0.50..4.50 bpw`), combinando cuantizacion Hadamard A8, LDLQ-H y MCKP, con el objetivo de reducir el peso activo a unos 81 GiB.

El problema que resuelve es claro: hacer viable un modelo DeepSeek V4.1 Flash de clase MoE en equipos de 128 GB de memoria unificada (Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X / GB10, AMD Strix Halo), donde el modelo en precision nativa no cabe. La cuantizacion deja los pesos activos en ~81,2 GiB (85,2 GiB cableados en M5 Ultra) y externaliza el modulo Engram (186,6 GiB) a streaming directo desde NVMe mediante `O_DIRECT`/mmap.

Es relevante porque demuestra inferencia local de un MoE de gran escala con perdida medida y acotada: KL global 0,4080 frente a la referencia, Top-1 del 82,74 % y decodificacion de 136,9 tok/s en M5 Ultra a 32K de contexto. La licencia es MIT y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) con capas densas, atencion, experto compartido y modulo DSpark (MTP) |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en M5 Ultra; 64K verificado en RTX Spark N1X |
| Tipos de cuantizacion | TFQ6 v6 (TFP6) de precision mixta, 0,50..4,50 bpw, media 1,0000 bpw en MoE; FP8/BF16 nativo en capas densas; MXFP4 en DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y formato propietario `.tffp6` (libreria `tensorfold`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (familia V4.1 Flash, checkpoint 1214) con 40 capas MoE enrutadas (`moe_L00..L39`), capas densas, atencion, experto compartido y un modulo DSpark de prediccion multi-token (`mtp.0..2`) en MXFP4. TensorFold no reentrena el modelo: aplica cuantizacion post-entrenamiento con cuantizacion Hadamard A8, LDLQ-H, resolucion MCKP del presupuesto de bits por capa y una implementacion SWAR IH-4 sin LUT. Los 40 ficheros MoE estan verificados con hash XXH64.

El reparto de pesos es el siguiente: MoE enrutado 63,99 GiB en `.tffp6` (1,0111 bpw de fichero), capas densas/atencion/experto compartido/DSpark 17,17 GiB, total activo ~81,2 GiB, y Engram (`model-00047/00048`) 186,6 GiB que se sirve por streaming desde disco sin ocupar RAM. El repo completo ocupa 290,2 GB. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto en modo prosa y modo codigo, con decodificacion especulativa via DSpark (74,5 % de aceptacion medida en RTX Spark N1X).
- Razonamiento matematico verificado en pruebas directas (consulta `311` resuelta correctamente en ambos equipos).
- Recuperacion en contexto largo: prueba needle a 11,5k tokens con resultado exacto (`ORBIT-7492-SIGMA`).
- Procesamiento de imagen y texto segun el pipeline declarado `image-text-to-text`.
- Capacidad de ejecucion en memoria unificada con pesos activos cableados y streaming de capas Engram desde NVMe.
- Soporte de cuantizacion A8 y A16 en el kernel, con variantes Metal 4 Q4a/Q5.
- No hay informacion disponible sobre tool calling, function calling, modo thinking, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Inferencia local de un MoE grande en portatil de 128 GB: el modelo cabe con ~30 GiB libres en M5 Ultra (85,2 GiB cableados), lo que permite ejecutar el modelo completo sin servidor remoto.
- Asistente de codigo en estacion de trabajo: 136,9 tok/s de decodificacion en M5 Ultra y 48,0 tok/s en RTX Spark N1X con `rc=0`, suficiente para autocompletado y generacion de parches en editores locales.
- Analisis de documentos largos: la ventana de 32K (M5 Ultra) y 64K (RTX Spark N1X) con needle exacto a 11,5k permite resumir y consultar contratos, informes o bases de codigo extensas.
- Razonamiento matematico asistido: la consulta `311` se resuelve correctamente a 121,6 tok/s en M5 Ultra y 48,2–50,2 tok/s en RTX Spark N1X, apto para tutoria o verificacion de calculos.
- Procesamiento multimodal de imagen y texto: el pipeline `image-text-to-text` habilita descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Despliegue en portatil con GPU integrada (RTX Spark N1X, Strix Halo): 649,3 tok/s de prefill a 11,5k tokens y carga en frio de 63,3 s hacen viable el arranque bajo demanda en un equipo de consumo profesional.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como referencia reproducible con KL, Top-1 y PPL publicados para comparar esquemas TFQ frente a FP8/BF16.

## Benchmarks y rendimiento

Evaluacion KL FP64 48x1024 sobre 49.104 tokens y vocabulario de 129.280:

| Modelo | RAM activa | MoE bpw | KL global | Code KL / Top-1 | Math KL / Top-1 | Top-1 | Top-5 | PPL (ref 2,8082) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1,15bpw (A8) | ~90,6 GiB | 1,1500 | 0,3192 | 0,1186 / 92,53 % | 0,1129 / 93,80 % | 85,32 % | 97,26 % | 3,3559 (+19,50 %) |
| TFQ Micro 1,15bpw (A16) | ~90,6 GiB | 1,1500 | 0,3206 | 0,1199 / 92,54 % | 0,1154 / 93,62 % | 85,25 % | 97,19 % | 3,3563 (+19,52 %) |
| TFQ Micro 1,15bpw (Metal 4 Q4a/Q5) | 94,7 GiB | 1,1500 | 0,3384 | 0,1231 / 92,42 % | 0,1367 / 93,24 % | 84,72 % | 97,08 % | 3,4061 (+21,29 %) |
| TFQ Micro 1,00bpw (A16) | ~81,2 GiB | 1,0000 | 0,4080 | 0,1516 / 91,01 % | 0,1534 / 92,77 % | 82,74 % | 96,30 % | 3,5824 (+27,57 %) |
| TFQ Micro 1,00bpw (A8) | ~81,2 GiB | 1,0000 | 0,4086 | 0,1520 / 90,96 % | 0,1504 / 92,82 % | 82,82 % | 96,27 % | 3,5858 (+27,69 %) |
| TFQ Micro 1,00bpw (Metal 4 Q4a/Q5) | 85,2 GiB | 1,0000 | 0,4278 | 0,1610 / 90,69 % | 0,1684 / 92,22 % | 82,33 % | 96,09 % | 3,6352 (+29,45 %) |

Rendimiento en vivo en Apple M5 Ultra (TensorFold Metal 4 + DSpark, 32K de contexto):

| Quant | RAM cableada | Prefill 11,5k | Decode codigo | Math (`311`) | Needle 11,5k | Decode prosa |
|---|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1,00bpw | 85,2 GiB | 2.565 tok/s (4,48 s) | 136,9 tok/s | 121,6 tok/s (PASS) | 93,9 tok/s (PASS) | 78,0 tok/s |
| TFQ Micro 1,15bpw | 94,7 GiB | 2.550 tok/s (4,51 s) | 124,7 tok/s | 118,8 tok/s (PASS) | 94,9 tok/s (PASS) | 71,0 tok/s |

Rendimiento en vivo en Microsoft Surface Laptop Ultra (NVIDIA RTX Spark N1X `sm_121a`, 128 GB, TensorFold CUDA + DSpark, 64K de contexto; 254 GB/s de LPDDR5X unificada, 48 SM, carga en frio de 63,3 s):

| Quant | Pesos activos | Prefill 11,5k | Decode codigo (A*) | Math (`311`) | Needle 11,5k | Decode prosa |
|---|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1,00bpw | 76,9 GiB (64,0 MoE + 12,9 denso) | 649,3 tok/s (17,7 s) | 48,0 tok/s (`rc=0`, 74,5 % DSpark) | 48,2–50,2 tok/s (PASS) | 38,1–39,6 tok/s (EXACT) | 31,9 tok/s |

## Requisitos de hardware

- Memoria activa: ~81,2 GiB en el modelo cuantizado (64,0 GiB MoE + 17,17 GiB densas/atencion/DSpark); 85,2 GiB cableados en M5 Ultra, 76,9 GiB activos en RTX Spark N1X.
- Almacenamiento: 290,2 GB de repo completo; los 186,6 GiB de Engram se sirven por streaming desde NVMe con `O_DIRECT`/mmap.
- Equipos objetivo: 128 GB de memoria unificada (Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X / GB10, AMD Strix Halo).
- No cabe en GPU consumer de 24-48 GB ni en configuraciones de 64 GB; requiere 128 GB de memoria unificada o una GPU con >= 128 GB de VRAM.
- Despliegue: libreria `tensorfold` (formato `.tffp6`), kernel Metal 4 (Q4a/Q5) en Apple Silicon y kernel CUDA `tensorfold-dsv41` en RTX Spark; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 2.565 tok/s y decode 136,9 tok/s en M5 Ultra; prefill 649,3 tok/s y decode 48,0 tok/s en RTX Spark N1X; carga en frio de 63,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MoE bpw | KL / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TFQ Micro 1,00bpw (este) | no disponible | 32K / 64K | 1,0000 | 0,4080 / 82,74 % | MIT | Hugging Face, formato `.tffp6` |
| TFQ Micro 1,15bpw | no disponible | 32K / 64K | 1,1500 | 0,3192 / 85,32 % | MIT | Hugging Face, formato `.tffp6` |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | nativo | referencia | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |

No hay informacion disponible sobre otros modelos comparables de la misma categoria cuantizados a 1 bpw.

## Limitaciones y advertencias

- Perdida de calidad medible: KL global 0,4080 y PPL de 3,5824 frente a la referencia de 2,8082 (+27,57 %), con Top-1 del 82,74 % frente al 85,32 % de la variante de 1,15 bpw.
- El recuento de parametros del repo esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere hardware especifico (memoria unificada de 128 GB) y la libreria `tensorfold`; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI.
- El streaming de Engram desde NVMe introduce dependencia de la velocidad y latencia del disco; el rendimiento puede degradarse con almacenamiento lento.
- El formato `.tffp6` es propietario y no es interoperable con safetensors estandar para las capas MoE.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento no se documentan en la informacion disponible.
- El modelo base es de diciembre de 2026 y la cuantizacion se publico el mismo dia; el ecosistema de herramientas puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio, paper o demo adicionales: no disponible
