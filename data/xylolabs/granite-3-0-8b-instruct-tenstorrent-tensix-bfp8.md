# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe la cuantizacion `bfp8` de `ibm-granite/granite-3.0-8b-instruct` publicada por Xylolabs, un proyecto comunitario que adapta el modelo base de IBM a las unidades Tensix NPU de Tenstorrent (generaciones Blackhole y Wormhole). El repositorio ofrece pesos en formato de coma flotante en bloque (block-floating-point) `bfloat8_b` para las capas de atencion y MLP, manteniendo el resto en BF16, con el objetivo de ejecutar inferencia local sobre aceleradores Tenstorrent mediante el stack `tt-metal`/`ttnn` y la herramienta `tensix-runner`.

El modelo base es un transformer denso de 8 mil millones de parametros con plantilla de chat instructiva, orientado a generacion de texto y conversaciones multi-turno. La relevancia de esta variante radica en que ofrece un camino de despliegue alternativo a GPUs NVIDIA/AMD: pesos precompilados para topologia Tensix, con metricas publicadas de degradacion por cuantizacion (KL media de 0,00120 para BFP8 y 0,06716 para BFP4 frente al original en FP32 sobre 16.248 posiciones de texto en ingles y coreano) y datos de rendimiento y consumo energetico en chips Blackhole p300c.

El repositorio pesa 13,8 GB e incluye dos carpetas empaquetadas, `bfp8-packed/` (9,277 GB) y `bfp4-packed/` (5,292 GB), ademas de la licencia Apache 2.0 heredada del modelo base. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de calibracion de la cuantizacion en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `granite-3.0-8b-instruct`), cuantizado en coma flotante en bloque para Tensix NPU |
| Parametros totales | 8 mil millones (segun nomenclatura del modelo base; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y MLP, resto BF16), BFP4 (`bfloat4_b` en atencion y MLP, resto BF16), paquete empaquetado `bfp*-packed` con descompresion a BF16 mediante `tensix_bfp.packed unpack` |
| Idiomas soportados | No disponible de forma explicita; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 (heredada del modelo base; cambios listados en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en `bfp8-packed/` y `bfp4-packed/` (tamano de repo: 13,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM: un transformer denso de aproximadamente 8.000 millones de parametros con plantilla de chat instructiva. Xylolabs no reentrena ni hace fine-tuning, sino que cuantiza los tensores de atencion y MLP a formatos de coma flotante en bloque propietarios (`bfloat8_b` y `bfloat4_b`) compatibles con las unidades Tensix de Tenstorrent, y empaqueta los pesos para su carga directa en el stack `tt-metal`/`ttnn` y `tt-forge`.

La innovacion tecnica principal es la representacion BFP (block-floating-point) optimizada para el formato `b8`/`b4` de Tensix, con empaquetado que requiere un paso de descompresion (`python -m tensix_bfp.packed unpack`) si se quiere recuperar BF16. La fidelidad numerica se ha verificado mediante KL sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana, en texto plano y dentro de la plantilla de chat): 0,00120 para BFP8 y 0,06716 para BFP4. Ademas, en Blackhole p300c con TP4 se informa de coincidencia con FP32 en 32 de 32 pasos greedy (min layer PCC 0,999976); 1-chip y TP2 coinciden con ejecucion eager en 32 de 32 pasos. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo chat con plantilla instructiva del modelo base (`granite-3.0-8b-instruct`).
- Razonamiento y respuesta conversacional multi-turno (cualidades heredadas del modelo base de IBM).
- Inferencia sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole), mediante `tensix-runner`, `ttnn` y `tt-forge`.
- Ejecucion distribuida multi-chip con tensor parallelism (los datos publicados cubren modos 1-chip, TP2 y TP4 con `FABRIC_1D_RING` en TP4).
- Cuantizacion selectiva por capas: atencion y MLP en `bfloat8_b`/`bfloat4_b` con resto en BF16, con la posibilidad de descomprimir a BF16.
- Integracion con `oTensix` bajo el nombre corto `granite3.0:8b`.
- Cobertura multilingue: parcialmente evidenciada por la evaluacion KL en ingles y coreano; no se enumeran idiomas oficiales.
- Capacidades adicionales del modelo base (tool calling, agentes, codigo) no se detallan de forma especifica en la model card de esta variante; se heredarian del modelo base.

## Casos de uso

- Inferencia local sobre NPUs Tenstorrent: despliegue del modelo en instalaciones con Wormhole o Blackhole, sin GPU NVIDIA, usando `ttnn` y `tensix-runner` para servir generacion de texto on-premise.
- Evaluacion de cuantizacion BFP en hardware Tensix: este repositorio sirve para medir la degradacion numerica (KL) y de runtime en hardware real antes de adoptar BFP8 o BFP4 en produccion.
- Chatbot asistente en fraccion de servidor: la variante BFP8 (9,28 GB empaquetada) ofrece una opcion de modelo instructivo de 8B con consumo declarado de 68 W en 1 chip Blackhole p300c, adecuada para asistentes en borde con presupuesto energetico limitado.
- Prototipado con `tensix-runner` y agentes de codigo: el quickstart con prompt de agente y el comando `tensix-runner run ... --chips 4 --trace` facilitan la automatizacion de pruebas y la inspeccion de trazas.
- Servicio multi-chip con tensor parallelism: usando TP4 con `FABRIC_1D_RING` se alcanzan 33,51 tok/s en tg128 d=0 y 5.206,97 tok/s en pp512, util para despliegues con throughput moderado y una ventana de 4 chips.
- Portabilidad entre stacks: el repo sirve de puente para llevar un modelo instructivo conocido (Granite 3.0) a entornos `tt-forge`/`ttnn`, facilitando comparativas entre GPU y NPU.
- Integracion en entornos `oTensix`: al identificarse como `granite3.0:8b`, puede usarse dentro de las aplicaciones que ya consumen el catalogo de oTensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, reloj de fabrica, batch 1, decodificacion trazada sin especulacion, MTP off, `ttnn 0.83.0`, `tensix-runner` de 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Metricas de fidelidad de cuantizacion frente al modelo original en FP32 (KL media sobre 16.248 posiciones de WikiText-2 test y Wikipedia coreana, en texto plano y con plantilla de chat):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 5,292 | 0,06716 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 9,277 | 0,00120 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria equivalente: no se dispone de medidas de memoria pico, pero el repo ocupa 13,8 GB y las carpetas empaquetadas pesan 9,277 GB (BFP8) y 5,292 GB (BFP4). El modelo se ejecuta sobre memoria de los chips Tenstorrent, no sobre VRAM de GPU.
- Hardware objetivo: Tenstorrent Blackhole (medidas en p300c, 180 W TDP) y Wormhole, ambos con unidades Tensix. No se documenta soporte para GPU NVIDIA/AMD en la informacion proporcionada.
- Configuraciones validadas: 1 chip, TP2 y TP4 (TP4 requiere `FABRIC_1D_RING`).
- Rendimiento y consumo: 28,62 tok/s y 68 W en 1 chip; 33,51 tok/s y 182,5 W en 4 chips (tg128 d=0, BFP8).
- Software: `tensix-runner` v0.4.0 o superior, `ttnn` 0.83.0, `tt-forge`; para descargar pesos, comando `hf download`. El primer arranque compila los kernels y tarda mas.
- Herramientas auxiliares: `tensix_bfp.packed unpack` (repo `tensix-bfp-gptq`) para descomprimir a BF16; `oTensix` usa el identificador `granite3.0:8b`.
- Latencia: no se publican valores de latencia por token fuera de los tok/s indicados; el modo de decodificacion documentado es `plain traced decode`, sin MTP ni especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` | ~8B (repo sin verificar) | No disponible | BFP8 y BFP4 empaquetados para Tensix | Apache 2.0 | Hugging Face (14 descargas, 0 likes) |
| `ibm-granite/granite-3.0-8b-instruct` (base) | ~8B | No disponible en esta ficha | BF16 safetensors originales | Apache 2.0 | Hugging Face, oficial de IBM |
| Carpeta `bfp4-packed/` del mismo repo | ~8B (repo sin verificar) | No disponible | BFP4 en atencion y MLP | Apache 2.0 | Incluida en el mismo repo (5,292 GB) |

No se dispone de datos comparativos frente a otros modelos de 8B (por ejemplo Llama 3.1 8B o Qwen 2.5 7B) en la informacion proporcionada, y las diferencias de rendimiento entre esta variante y el modelo base en GPU no estan publicadas.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion numerica: KL media de 0,00120 en BFP8 y 0,06716 en BFP4; la BFP4 no es fiel al modelo original y puede afectar tareas sensibles.
- Los pesos estan empaquetados en formatos propietarios (`bfp8-packed/`, `bfp4-packed/`); para su uso fuera de Tensix hace falta descomprimir a BF16 con `tensix_bfp.packed unpack`.
- No se documentan herramientas de despliegue en GPU (vLLM, llama.cpp, Ollama, TGI) para estos pesos: el soporte se centra en `ttnn`/`tensix-runner`.
- Los datos de rendimiento publicados usan decodificacion sin especulacion (MTP off) y batch 1, por lo que el throughput en produccion con lotes mayores no esta caracterizado.
- No se enumeran idiomas oficialmente soportados; la evaluacion cubre solo ingles y coreano.
- No hay datos del contexto maximo ni de calidad en tareas de codigo, matematicas o tool calling en la informacion proporcionada.
- El proyecto es comunitario y no esta afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el `NOTICE` debe preservarse segun los terminos de la propia licencia.
- Riesgo de alucinacion no cuantificado para esta variante; al ser una cuantizacion del modelo base, hereda sus sesgos y limitaciones, no detallados aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kit de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Aplicacion oTensix: https://github.com/XylolabsInc/oTensix
- Documento de benchmarks: `BENCHMARKS.md` (en el propio repositorio de Hugging Face)
