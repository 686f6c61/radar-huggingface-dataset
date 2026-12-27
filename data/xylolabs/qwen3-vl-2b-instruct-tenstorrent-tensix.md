# Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-2B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo vision-lenguaje Qwen3-VL-2B-Instruct de Qwen (Alibaba), publicada por Xylolabs y empaquetada especificamente para los aceleradores Tensix de Tenstorrent (Blackhole y Wormhole) mediante el stack tt-metal y TT-NN. El modelo resuelve el problema de ejecutar inferencia multimodal (imagen y texto a texto) sobre hardware NPU de Tenstorrent, algo que no es posible con los pesos originales en bf16 sin adaptacion previa.

La publicacion incluye dos variantes empaquetadas como tiles de Tensix: `bfp4-packed/` (atencion en bfloat8_b, MLP en bfloat4_b) y `bfp8-packed/` (atencion y MLP en bfloat8_b), ambas con la torre de vision, embeddings, normalizaciones y cabeza en bf16. El repo ocupa 3,9 GB e incluye solo pesos en safetensors; el codigo de ejecucion vive en el repositorio `tensix-runner`. Es relevante porque demuestra que un modelo VLM de 2B parametros puede servirse en NPUs de bajo consumo (62,9 W en una Blackhole p300c) con velocidades de decodificacion de casi 220 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje Qwen3-VL (interleaved-MRoPE en el modelo base), adaptado a tiles Tensix |
| Parametros totales | ~2B (modelo base Qwen3-VL-2B-Instruct; recuento exacto no disponible) |
| Parametros activos | No aplica (arquitectura densa en el modelo base) |
| Longitud de contexto | 256K nativo, expandible a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b, empaquetados en tiles Tensix |
| Idiomas soportados | No disponibles en la ficha; el modelo base de Qwen3-VL soporta multilingue y OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en dos carpetas: `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-2B-Instruct: un transformer denso multimodal con torre de vision, proyeccion al espacio de texto y decodificador de lenguaje, con atencion interleaved-MRoPE sobre ejes de tiempo, ancho y alto para razonamiento sobre video de horizonte largo. La adaptacion de Xylolabs aplica cuantizacion de punto flotante por bloques (block floating point) con precisones mixtas: atencion en `bfloat8_b` y MLP en `bfloat4_b` en la variante bfp4, o ambos en `bfloat8_b` en bfp8. La torre de vision, los embeddings, las normalizaciones y la cabeza se mantienen en `bf16` completo.

No se publican en la informacion disponible datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO). La cuantizacion se evaluo mediante divergencia KL sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat: la variante bfp4 obtiene KL media de 0,05116 y top-1 del 88,70% frente a bf16, mientras que la bfp8 baja a KL media de 0,00153 y top-1 del 97,56%. En la medicion en Blackhole la coincidencia greedy-32 con `transformers` fue de 32/32 y la PCC minima por capa fue >= 0,999969.

## Capacidades

- Generacion de texto y razonamiento en una unica interfaz imagenes-texto (pipeline `image-text-to-text`).
- Comprension visual: percepcion espacial 2D y 3D, juicio de posiciones, puntos de vista y oclusiones.
- Video de horizonte largo con recuperacion completa e indexacion a nivel de segundo (segun el modelo base).
- OCR en 32 idiomas, robusto en baja iluminacion, desenfoque, inclinacion y caracteres raros o antiguos.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Agentes visuales: operacion de interfaces de PC y moviles, reconocimiento de elementos e invocacion de herramientas.
- Razonamiento multimodal STEM y matematicas con respuesta logica y basada en evidencia.
- Soporte de tool calling y funcionamiento en modo instruccion (variante Instruct).
- Reconocimiento visual amplio: celebridades, anime, productos, lugares, flora y fauna.

## Casos de uso

- Digitalizacion de documentos escaneados: transcripcion de facturas, formularios y actas con OCR multilingue y analisis de estructura de documento, aprovechando los 256K tokens de contexto para procesar expedientes completos en una sola pasada.
- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos de un problema (recibo defectuoso, pantalla de error) junto con el texto del usuario y responder en el mismo turno.
- Agentes de automatizacion de GUI: reconocimiento de elementos e invocacion de herramientas para rellenar formularios en interfaces de PC o moviles, gracias a sus capacidades de agente visual.
- Generacion de interfaces desde bocetos: conversion de mockups o capturas en HTML, CSS, JS o Draw.io para prototipado rapido en entornos de desarrollo.
- Control de calidad industrial en el borde: analisis de imagenes de video en NPU Blackhole o Wormhole con un sobrecoste energeticamente bajo (62,9 W y 0,287 J/token en bfp4 con una chip), adecuado para inspeccion en planta con restricciones termicas.
- Analisis de video de videovigilancia o contenido audiovisual: resumen y recuperacion de eventos con indexacion a nivel de segundo, apoyandose en el contexto extendido del modelo base.
- Tutoria y asistencia STEM: explicacion de diagramas, problemas fisicos o graficos con razonamiento paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los unicos datos cuantitativos son las metricas de calidad de cuantizacion y de rendimiento en hardware Tenstorrent:

| Metrica | bfp4-packed | bfp8-packed |
|---|---:|---:|
| Tamano empaquetado (GB) | 2,251 | 2,743 |
| KL media frente a BF16 | 0,05116 | 0,00153 |
| Top-1 frente a BF16 | 88,70% | 97,56% |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificacion trazada, MTP off):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 10.139,75 | 196,78 | 148,33 | 219,28 | 62,9 | 0,287 |
| bfp4-packed | 2 | 10.392,73 | 176,32 | 150,84 | 183,84 | 104,4 | 0,568 |
| bfp4-packed | 4 | 9.581,42 | 196,56 | 162,50 | 213,34 | 185,2 | 0,868 |
| bfp8-packed | 1 | 9.268,71 | 142,41 | 117,73 | 156,58 | 70,5 | 0,451 |
| bfp8-packed | 2 | 9.811,86 | 163,10 | 141,92 | 181,16 | 114,1 | 0,630 |
| bfp8-packed | 4 | 10.619,58 | 194,04 | 164,46 | 213,93 | 193,9 | 0,906 |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix Blackhole y Wormhole. No se distribuyen pesos para GPU convencional en este repo.
- VRAM equivalente: los pesos empaquetados ocupan 2,251 GB (bfp4) y 2,743 GB (bfp8) en disco; no hay datos de memoria en chip consumida.
- Configuracion de prueba: Blackhole p300c (180 W TDP), 1, 2 y 4 chips en TT-QuietBox 2.
- Consumo y eficiencia: de 62,9 W (1 chip, bfp4) a 193,9 W (4 chips, bfp8), con 0,287-0,906 J/token.
- Latencia y throughput: decodificacion entre 117,73 y 196,78 tok/s en tg128 y prefill pp512 de 9.268 a 10.619 tok/s segun configuracion.
- Software: `tensix-runner` (fuente de 2026-12-16 a 2026-12-21), `tensix-kernels` (fuente de 2026-12-14 a 2026-12-17) y TT-NN 0.83.0.
- Descarga: `hf download Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix --include "bfp4-packed/*"` y ejecucion con `tensix-runner run`.
- No hay datos sobre despliegue en vLLM, llama.cpp, Ollama o TGI para estos pesos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---:|---:|---|---|
| Qwen3-VL-2B-Instruct-Tenstorrent-Tensix (bfp4) | ~2B | 256K (hasta 1M en el base) | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3-VL-2B-Instruct (base, bf16) | ~2B | 256K-1M | Apache 2.0 | GPU (bf16) |
| Qwen3-VL-4B-Instruct (base) | ~4B | 256K-1M | Apache 2.0 | GPU (bf16) |
| Alternativas VLM de 2B en NPU Tenstorrent | No disponible | No disponible | No disponible | No disponible |

La ventaja diferencial de esta publicacion es la disponibilidad de pesos preempaquetados para Tensix con metricas de calidad de cuantizacion publicadas; frente al base en bf16 pierde entre 11,3 y 2,4 puntos de top-1 segun variante. No se dispone de datos de otros VLM comparables empaquetados para Tenstorrent.

## Limitaciones y advertencias

- La variante bfp4 tiene un top-1 del 88,70% frente a bf16, lo que implica degradacion notable en tareas sensibles; bfp8 es la opcion conservadora (97,56%).
- Los datos de calidad se midieron sobre WikiText-2 y Wikipedia coreano; no cubren evaluaciones visuales, matematicas ni de agentes.
- Los idiomas soportados no se especifican en la ficha; la unica referencia es la declaracion del modelo base sobre OCR en 32 idiomas.
- Riesgo de alucinacion y sesgos inherentes al modelo base Qwen3-VL-2B-Instruct; no hay evaluacion de seguridad publicada en esta adaptacion.
- Licencia Apache 2.0, con modificaciones anotadas en `NOTICE` (Copyright 2026 Jiyong Youn y Xylolabs Inc.); el uso comercial esta permitido.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a su titular.
- Solo se publican metricas para inferencia de texto trazada con batch 1 y MTP desactivado; el rendimiento multimodal no se reporta.
- El repo no incluye el codigo de ejecucion ni los kernels: la puesta en marcha requiere clonar `tensix-runner` y `tensix-kernels` con versiones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-tenstorrent-tensix/
- Demo: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Papers referenciados en las etiquetas: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
