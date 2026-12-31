# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8` es una cuantizacion de bloques en punto flotante (block floating point) del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs y orientada a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo no cambia la arquitectura del original: es un transformer denso de 8.000 millones de parametros con la misma plantilla de chat, pero sus matrices de atencion y MLP se almacenan en formato `bfloat8_b`, mientras el resto de capas permanece en BF16.

La relevancia de esta ficha radica en su caracter de artefacto de despliegue mas que de investigacion: empaqueta los pesos en carpetas `bfp8-packed/` (9,277 GB) y `bfp4-packed/` (5,292 GB) y se acompaña de un runtime propio (`tensix-runner`, version 0.4.0 o superior) para ejecutar el modelo sobre NPUs Tenstorrent mediante `tt-metal`, `ttnn` y `tt-forge`. Con 4 chips Blackhole p300c se miden 5.206,97 tok/s en prefill (pp512) y 33,51 tok/s en decodificacion (tg128, distancia 0), con una potencia sostenida de 182,5 W.

Se trata de un repositorio con actividad muy limitada (12 descargas, 0 likes, creado el 11 de noviembre de 2026 y actualizado el 29 de diciembre de 2026), por lo que debe considerarse un proyecto comunitario experimental y no un artefacto respaldado por Tenstorrent Inc., tal y como declara el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-3.0-8b-instruct`); cuantizacion por bloques en punto flotante para NPU Tensix |
| Parametros totales | 8B segun el nombre del modelo base (recuento no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la prueba de decodificacion usa distancias de hasta 4096 tokens) |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) en atencion y MLP; `bfloat4_b` (BFP4) en la variante `bfp4-packed/`; resto de capas en BF16 |
| Idiomas soportados | No disponibles como campo estructurado; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 (con `NOTICE` de cambios sobre el modelo base) |
| Formato de pesos | Safetensors empaquetados (`bfp8-packed/`, `bfp4-packed/`), desempacables a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del `granite-3.0-8b-instruct` de IBM. El README lo describe como un proceso de cuantizacion de bloques en punto flotante aplicado a las matrices de atencion y de las capas MLP, que pasan a `bfloat8_b` en la carpeta `bfp8-packed/` o a `bfloat4_b` en `bfp4-packed/`, dejando el resto de los tensores en BF16. El pipeline asociado se publica en el repositorio `XylolabsInc/tensix-bfp-gptq`, que incluye la utilidad `python -m tensix_bfp.packed unpack` para descomprimir los pesos empaquetados a BF16. No se detalla en la informacion proporcionada el algoritmo exacto de cuantizacion, el tamano de bloque ni el proceso de calibracion.

La evaluacion de la perdida de fidelidad se hace mediante divergencia KL sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y dentro de la plantilla de chat. Los valores reportados son 0,00120 de KL medio para BFP8 y 0,06716 para BFP4, lo que situa a la variante de 8 bits como mucho mas proxima al modelo original que la de 4 bits. No hay datos de entrenamiento adicional, RLHF ni DPO en la ficha: son los del modelo base de IBM, no los de esta publicacion.

## Capacidades

- Generacion de texto en el formato de chat instructivo del `granite-3.0-8b-instruct`.
- Razonamiento y conversacion multi-turno segun la plantilla de chat del modelo base.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no revalidada en esta ficha.
- Soporte multilingue parcial: la evaluacion KL cubre ingles y coreano; no se declara una lista de idiomas.
- Ejecucion sobre aceleradores Tenstorrent Wormhole y Blackhole con `tensix-runner` (>= 0.4.0), `tt-metal`, `ttnn` y `tt-forge`.
- Tenencia paralela de tensor (TP) configurable a 1, 2 y 4 chips, con verificación de concordancia numerica: con TP4 se reproduce FP32 en 32/32 pasos greedy con un PCC minimo por capa de 0,999976, y con 1 chip y TP2 se coincide con la ejecucion eager en 32/32 pasos.
- Integracion con `oTensix` bajo el nombre corto `granite3.0:8b`.
- No se describe modo de razonamiento extendido ni etiquetas think en la ficha.

## Casos de uso

- Inferencia local sobre NPUs Tenstorrent: el caso principal es desplegar un asistente de chat de 8B en un TT-QuietBox 2 con 4 chips Blackhole, aprovechando los 31-33 tok/s de decodificacion medidos y un consumo sostenido de 182,5 W.
- Entornos con presupuesto energetico restringido: con un solo chip Blackhole la generacion se sostiene en 28,65 tok/s con 68,0 W (2,372 J/tok), lo que hace viable desplegar en nodos de borde electricamente limitados, frente a alternativas en GPU de mayor TDP.
- Servicios de texto con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de atribucion mas alla de la propia licencia.
- Prototipado de investigacion en cuantizacion: las carpetas BFP8 y BFP4 con metricas KL medias permiten estudiar el compromiso entre fidelidad numerica y huella de memoria (9,277 GB frente a 5,292 GB empaquetados).
- Evaluacion de pilas de software Tenstorrent: `tt-metal`, `ttnn` y `tt-forge` a traves de `tensix-runner`, con la opcion `--trace` para inspeccionar el grafo compilado.
- Pipelines de agentes: la ficha proporciona un prompt listo para agentes de programacion que automatiza la descarga con `hf download` y la ejecucion con `tensix-runner`, util para integrar el modelo en entornos de CI o reproduccion automatica.
- Procesamiento de documentos y generacion asistida en ingles y coreano: el punto de operacion de las pruebas KL (16.248 posiciones de WikiText-2 y Wikipedia coreana) sugiere que el modelo esta destinado a cargas de texto en ambos idiomas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, reloj de serie, batch 1, decodificacion trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19; TP4 usa `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Metricas de fidelidad de cuantizacion (KL medio sobre 16.248 posiciones de ingles y coreano, WikiText-2 test y Wikipedia coreana, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`; resto BF16 | 9,277 | 0,00120 |
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`; resto BF16 | 5,292 | 0,06716 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad de tarea para esta cuantizacion. Tampoco hay mediciones publicadas para Blackhole fuera de la configuracion anterior ni para Wormhole.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix de las familias Wormhole y Blackhole. Las cifras publicadas corresponden a chips Blackhole p300c de 180 W TDP, en configuracion de 1, 2 o 4 chips (TP12 y TP4).
- Memoria: la carpeta `bfp8-packed/` ocupa 9,277 GB empaquetada y la `bfp4-packed/` 5,292 GB; el repositorio completo es de 13,8 GB. El espacio final tras desempacar a BF16 no esta indicado en la ficha.
- No cabe en GPU de consumo con la ruta de ejecucion documentada: el runtime es `tensix-runner`, especifico de Tenstorrent, y no se menciona soporte para CUDA, ROCm, llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Software requerido: `tensix-runner` version 0.4.0 o superior, con `ttnn` 0.83.0 y `tt-metal`; `tt-forge` aparece en las etiquetas. Opcionalmente `oTensix` (nombre corto `granite3.0:8b`) y el paquete `tensix-bfp-gptq` para desempacar a BF16.
- Latencia y throughput: prefill de 4.314 a 5.310 tok/s (pp512) y decodificacion de 28,62 a 33,51 tok/s (tg128, distancia 0); con distancia 4096 los valores bajan a 26,77-31,05 tok/s.
- Eficiencia energetica: 2,372 J/tok con 1 chip, 3,296 J/tok con 2 chips y 5,492 J/tok con 4 chips. El escalado de 1 a 4 chips aumenta la velocidad de decodificacion de 28,65 a 33,23 tok/s sostenidos, pero empeora la energia por token.
- La primera ejecucion compila los kernels y es mas lenta que las siguientes, segun advierte la propia ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8` (esta ficha) | 8B (no verificado) | No disponible | `bfloat8_b` / `bfloat4_b` empaquetado para Tensix | Apache 2.0 | Hugging Face, 12 descargas |
| `ibm-granite/granite-3.0-8b-instruct` | 8B | No disponible en la informacion | BF16 (modelo original) | Apache 2.0 | Hugging Face, oficial de IBM |
| `bfp4-packed/` del mismo repositorio | 8B (no verificado) | No disponible | `bfloat4_b`, 5,292 GB, KL medio 0,06716 | Apache 2.0 | En el mismo repositorio |

La comparacion con alternativas de terceros del mismo tamano no esta respaldada por datos en la informacion proporcionada: no se incluyen metricas de modelos rivales en la ficha, y el propio autor remite a su `BENCHMARKS.md` para los "rivals", archivo no incluido en el material disponible.

## Limitaciones y advertencias

- Licencia: Apache 2.0, compatible con uso comercial; deben conservarse el aviso de licencia y el archivo `NOTICE` con la lista de cambios sobre el modelo base.
- Fidelidad numerica: la variante BFP8 tiene un KL medio de 0,00120 y la BFP4 de 0,06716 sobre 16.248 posiciones; BFP4 es notablemente menos fiel al modelo original y puede degradar tareas sensibles.
- Cobertura de evaluacion muy reducida: solo ingles y coreano (WikiText-2 y Wikipedia coreana), en texto plano y con plantilla de chat. No hay evaluacion de capacidades de codigo, matematicas, instrucciones ni tool calling para esta cuantizacion.
- Hardware muy especifico: requiere NPUs Tenstorrent Wormhole o Blackhole y el runtime `tensix-runner` (>= 0.4.0). No se documenta ruta de ejecucion en GPU NVIDIA, AMD ni Apple.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la ficha; son los heredados del modelo base `granite-3.0-8b-instruct`, no evaluados aqui.
- Madurez del proyecto: 12 descargas y 0 likes; la ultima actualizacion es del 29 de diciembre de 2026 y el artefacto proviene de un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc. (Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.).
- Dependencia de un repositorio auxiliar: la ejecucion necesita `tensix-runner` y el codigo de `tensix-bfp-gptq`, lo que anade superficie de fallos y requiere versiones concretas del stack.
- Inconsistencia de nomenclatura en la propia ficha: el identificador del repositorio es `granite-3.0-8b-instruct-Tensix-BFP8`, pero los comandos de inicio rapido descargan `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix`; conviene verificar el nombre exacto antes de automatizar descargas.
- Escalado energeticamente desfavorable: pasar de 1 a 4 chips reduce la velocidad de decodificacion, multiplica la potencia por 2,7 y eleva el coste de 2,372 a 5,492 J/tok; el paralelismo solo aporta mejoras moderadas en este modelo de 8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Empaquetado y cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Integracion oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
