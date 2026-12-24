# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tensix-BFP4 es una cuantizacion empaquetada del modelo multimodal Qwen/Qwen3.5-9B, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El repositorio no distribuye pesos en formato estandar de PyTorch, sino tiles Tensix con cuantizacion en bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) aplicada a las capas de atencion, DeltaNet y MLP, mientras el resto de tensores permanece en BF16/FP32.

El objetivo es habilitar inferencia de un modelo de 9B con pipeline image-text-to-text sobre hardware Tenstorrent, con dos variantes: `bfp4-packed/` (9,374 GB empaquetados, KL medio 0,03473 sobre 16.312 posiciones en ingles y coreano) y `bfp8-packed/` (12,833 GB, KL medio 0,00074). La variante BFP4 reduce el peso en disco un 27 % respecto a BFP8 a costa de una divergencia de distribucion mayor, mientras BFP8 se mantiene practicamente indistinguible del modelo base.

Es relevante porque demuestra un flujo de cuantizacion especifico para el formato de tiles de Tensix, con metricas de paridad greedy 32/32 y datos de rendimiento y consumo energetico en TT-QuietBox 2 (Blackhole p300c). El proyecto es comunitario e independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el modelo base Qwen/Qwen3.5-9B incluye capas de atencion, DeltaNet y MLP segun la model card) |
| Parametros totales | no disponible (el ID indica 9B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` y `bfloat8_b` en atencion, DeltaNet y MLP; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); no son safetensors estandar de PyTorch, aunque el repo declara la libreria transformers |

Datos adicionales del repositorio: tamano total del repo 16,7 GB; descargas 26; likes 0; creado el 2026-11-11 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

El repositorio es una cuantizacion post-entrenamiento (PTQ) del modelo base Qwen/Qwen3.5-9B, no un modelo entrenado desde cero. La model card indica que las capas de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b` como tiles Tensix, y que el resto de tensores se mantienen en BF16/FP32. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.

La cuantizacion se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que aplica block floating point con calibracion tipo GPTQ. La evaluacion de calidad se mide como divergencia KL frente al modelo base sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat: 0,03473 para BFP4 y 0,00074 para BFP8. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Qwen/Qwen3.5-9B y no aparece en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat (la evaluacion KL incluye posiciones con chat template).
- Procesamiento image-text-to-text segun el pipeline declarado, heredado del modelo base.
- Razonamiento y generacion de codigo: capacidades del modelo base Qwen3.5-9B, no verificadas de forma independiente en esta cuantizacion.
- Soporte multilingue parcial verificado en ingles y coreano mediante la evaluacion KL; el resto de idiomas no esta documentado.
- Inferencia en hardware Tenstorrent Tensix mediante `tensix-runner` v0.2.0 o superior, con decodificacion de texto trazada (traced text decode) y MTP desactivado en las pruebas publicadas.
- Paridad greedy 32/32 respecto al modelo base en las pruebas de Blackhole p300c.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en TT-QuietBox 2 (Blackhole): ejecutar Qwen3.5-9B en 1, 2 o 4 chips con tensor parallelism (TP2, TP4). La variante BFP4 alcanza 60,48 tok/s en un chip y 124,11 tok/s en cuatro, lo que permite servir el modelo en entornos con aceleradores Tenstorrent en lugar de GPU.
- Inferencia con restriccion energetica: el consumo medido es de 74,3 W en un chip BFP4 (1,214 J/token) y 202,3 W en TP4 (1,707 J/token). Es adecuado para despliegues donde el presupuesto de potencia por rack es limitado.
- Evaluacion de cuantizacion en produccion: comparar BFP4 y BFP8 con las metricas KL publicadas (0,03473 frente a 0,00074) para decidir el equilibrio entre huella de memoria (9,374 GB frente a 12,833 GB empaquetados) y fidelidad al modelo base.
- Procesamiento multimodal image-text-to-text en hardware Tenstorrent: el pipeline declarado permite tareas de descripcion de imagenes y preguntas sobre imagenes, siempre que el runtime `tensix-runner` soporte la ruta de vision del modelo base.
- Prototipado de pipelines de cuantizacion: usar `tensix-bfp-gptq` y `tensix_bfp.packed unpack` para convertir pesos Tensix a BF16 y validar la paridad frente al modelo original antes de desplegar.
- Servicio de chat en ingles y coreano: la evaluacion KL cubre ambos idiomas con y sin plantilla de chat, lo que respalda su uso en asistentes conversacionales en esos dos idiomas.
- Benchmarking de rendimiento en Blackhole: los datos de pp512 y tg128 (por ejemplo, 3.038,46 tok/s de prefill y 60,48 tok/s de decode en un chip BFP4) sirven para dimensionar capacidad y latencia en clusters Tenstorrent.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion (KL medio sobre 16.312 posiciones en ingles y coreano, texto plano y chat template):

| Variante | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Variante | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica paridad greedy 32/32 y remite a BENCHMARKS.md para los PCC completos.

## Requisitos de hardware

- VRAM: no aplica directamente, ya que el modelo esta disenado para aceleradores Tenstorrent Tensix y no para GPU NVIDIA. El tamano empaquetado es de 9,374 GB (BFP4) y 12,833 GB (BFP8), y el repo completo ocupa 16,7 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP por chip) en configuraciones de 1, 2 o 4 chips con tensor parallelism. Los tags mencionan tambien Wormhole y Tensix en general, pero no hay metricas publicadas para Wormhole.
- GPU consumer: no hay soporte documentado para RTX 4090 u otras GPU consumer en la informacion proporcionada. El formato de pesos en tiles Tensix no es directamente cargable por llama.cpp, vLLM, Ollama o TGI.
- Despliegue: `tensix-runner` v0.2.0 o superior (repositorio XylolabsInc/tensix-runner), con el comando `tensix-runner run <dir>/bfp4-packed "<prompt>"`. La descarga se realiza con `hf download` incluyendo `bfp4-packed/*`.
- Conversion: `tensix_bfp.packed unpack` (de `tensix-bfp-gptq`) permite desempaquetar a BF16.
- Latencia y throughput: segun la tabla anterior, entre 41,37 y 124,11 tok/s en decode (tg128 d0) y entre 2.711,90 y 5.667,33 tok/s en prefill (pp512), dependiendo de variante y numero de chips.
- Eficiencia energetica: entre 1,214 y 2,315 J/token, con consumos de 74,3 W a 248,1 W segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tensix-BFP4 | no disponible (ID indica 9B) | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix (Blackhole) |
| Xylolabs/Qwen3.5-9B-Tensix-BFP8 (misma familia) | no disponible | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | GPU generica |

La comparativa con alternativas de terceros (por ejemplo, cuantizaciones GGUF o AWQ del mismo modelo base) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos y el runtime: esta cuantizacion solo es ejecutable con `tensix-runner` sobre hardware Tensix, mientras el modelo base requiere un stack de inferencia estandar.

## Limitaciones y advertencias

- Dependencia de hardware propietario: los pesos en tiles Tensix no se cargan con transformers, vLLM, llama.cpp ni Ollama de forma directa; requieren `tensix-runner` v0.2.0 o superior y aceleradores Tenstorrent.
- Divergencia de cuantizacion: la variante BFP4 presenta un KL medio de 0,03473, unas 47 veces mayor que BFP8 (0,00074). Para tareas sensibles a la fidelidad conviene usar BFP8 o validar con evaluaciones propias.
- Evaluacion de calidad limitada: la metrica KL solo cubre 16.312 posiciones en ingles y coreano; no hay datos de benchmarks de tareas (razonamiento, codigo, matematicas) ni de otros idiomas.
- Paridad greedy 32/32: es una muestra pequena; no garantiza comportamiento identico al modelo base en generaciones largas o con sampling.
- Riesgo de alucinacion: inherente al modelo base Qwen3.5-9B; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; deben evaluarse los del modelo base.
- Contexto: la longitud de contexto no esta indicada en la informacion proporcionada; no debe asumirse la del modelo base sin verificarla.
- Licencia: Apache 2.0 heredada del modelo base, con cambios registrados en NOTICE. Es permisiva para uso comercial, pero se debe citar Qwen/Qwen3.5-9B.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: 26 descargas y 0 likes en el momento de la consulta; el ecosistema de herramientas (`tensix-runner`, `tensix-bfp-gptq`) es reciente y puede cambiar.
- El comando de descarga de la model card referencia `Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix`, mientras que el ID del repositorio es `Xylolabs/Qwen3.5-9B-Tensix-BFP4`; conviene verificar el identificador correcto antes de automatizar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Assets de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
