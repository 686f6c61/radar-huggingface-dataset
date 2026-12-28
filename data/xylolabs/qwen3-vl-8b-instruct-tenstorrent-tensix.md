# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una exportacion cuantizada y empaquetada en tiles del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. No es un modelo nuevo: los pesos derivan del checkpoint oficial de Qwen (familia Qwen3-VL, 8B de parametros, arquitectura densa) y se han convertido a formatos `bfloat4_b` y `bfloat8_b` propietarios de Tensix para reducir el peso del repositorio a unos 8,3 GB.

El problema que resuelve es la brecha de software entre los modelos de vision-lenguaje de ultima generacion y el hardware de inferencia de Tenstorrent (Blackhole, Wormhole). El modelo cubre la tarea image-text-to-text con ventana de contexto nativa de 256K tokens (ampliable a 1M segun la model card de Qwen), y esta pensado para desarrolladores que quieran desplegar Qwen3-VL sobre aceleradores Tensix sin reescribir el stack.

Su relevancia ahora es acotada pero concreta: es una de las primeras exportaciones publicas de Qwen3-VL para Tensix, con benchmarks medidos en Blackhole p300c (TT-QuietBox 2) y una licencia Apache 2.0 heredada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso de la familia Qwen3-VL (vision encoder ViT + LLM); cuantizacion empaquetada en tiles Tensix |
| Parametros totales | 8B (heredados de Qwen/Qwen3-VL-8B-Instruct) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 262 144 tokens (256K) nativos; ampliable a 1M segun la model card de Qwen |
| Tipos de cuantizacion | MLP en `bfloat4_b`; atencion en `bfloat8_b`; resto de capas en `bf16` (formato "Xylolabs BFP4") |
| Idiomas soportados | en, ko (segun metadatos del repo); OCR soportado en 32 idiomas segun la model card de Qwen |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento propio de esta exportacion: se trata exclusivamente de una conversion de pesos. La arquitectura subyacente es Qwen3-VL en su variante densa de 8B, con tres actualizaciones tecnicas citadas por el autor del modelo base: Interleaved-MRoPE (asignacion de frecuencias sobre tiempo, ancho y alto para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT de varios niveles para alinear imagen y texto con mayor granularidad) y alineacion texto-marca temporal para localizacion de eventos en video.

El repositorio contiene una unica carpeta, `bfp4-packed/`, de 8,316 GB, con divergencia media KL de 0,0253 respecto al modelo en BF16. Segun la documentacion, la exportacion requiere `tensix-runner` v0.2.0 o posterior y ha sido validada frente a `transformers` con 31+1 de 32 tokens greedy coincidentes en un chip, 32/32 en TP2 (2 chips) y 32/32 en TP4 (4 chips). No se han publicado datos sobre dataset de entrenamiento, tokens vistos ni fases de RLHF/DPO de este checkpoint concreto.

## Capacidades

- Generacion de texto y comprension de imagen en un unico modelo (pipeline image-text-to-text).
- Razonamiento multimodal en STEM y matematicas, con analisis causal y respuestas basadas en evidencia segun la model card de Qwen.
- Percepcion espacial: posicionamiento de objetos, puntos de vista y oclusiones; grounding 2D y 3D.
- Comprension de video de larga duracion con indexacion a nivel de segundo y contexto de hasta 256K tokens (1M ampliable).
- Agente visual: operacion de interfaces GUI de PC y movil, reconocimiento de elementos e invocacion de herramientas.
- Generacion de codigo a partir de imagenes o videos (Draw.io, HTML, CSS, JS).
- OCR en 32 idiomas, con robustez ante baja luz, desenfoque e inclinacion.
- Comprension de texto comparable a modelos solo-texto segun el fabricante.
- No se documenta soporte explicito de tool calling ni modo thinking en la informacion disponible para esta exportacion.

## Casos de uso

- Automatizacion de soporte con capturas de pantalla: el modelo analiza imagenes enviadas por usuarios junto con texto de conversacion y mantiene contexto de hasta 256K tokens, adecuado para hilos largos con multiples adjuntos.
- Operacion de agentes GUI: reconocimiento de elementos en pantallas de escritorio o movil e invocacion de acciones, apropiado para tareas de automatizacion de pruebas de interfaz sobre hardware Tensix.
- Inspeccion visual de documentos: extraccion de texto con OCR en 32 idiomas y analisis de estructura en documentos largos, aprovechando la ventana extendida.
- Generacion de interfaz a partir de mockups: conversion de imagenes de diseno en codigo HTML, CSS o JS, util en flujos de prototipado rapido.
- Analisis de video de vigilancia o monitorizacion: localizacion de eventos con marcas temporales a nivel de segundo sobre grabaciones de varias horas.
- Razonamiento STEM asistido: resolucion de problemas de matematicas y ciencias a partir de figuras, diagramas o pizarras fotografiadas.
- Despliegue en borde o entornos de bajo consumo: con 1,254 J/token en un solo chip Blackhole p300c a 82,7 W, encaja en escenarios donde la eficiencia energetica importa mas que el throughput maximo.
- Inferencia en cluster pequeno: escalado con tensor parallelism TP2 y TP4 dentro de TT-QuietBoxes para mayor throughput (106,02 tok/s en TP4).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana, kernels trazados, ttnn 0.83.0; ruta de texto):

| Configuracion | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3 904 | 62,69 | 56,01 | 82,7 | 1,254 |
| bfp4-packed | 2 (TP2) | 5 530 | 87,09 | 76,26 | 131,6 | 1,450 |
| bfp4-packed | 4 (TP4) | 7 547 | 106,02 | 94,78 | 223,8 | 1,942 |

Calidad de cuantizacion: KL medio respecto a BF16 de 0,0253. Fidelidad de generacion: 31+1/32 tokens greedy coincidentes con `transformers` en 1 chip, 32/32 en TP2 y 32/32 en TP4.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta exportacion; la model card de Qwen referencia graficas externas de rendimiento multimodal y de texto puro sin tabulacion numerica en el texto proporcionado.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Blackhole p300c, TT-QuietBox 2); la model card cita tambien Wormhole como marca del ecosistema, aunque los benchmarks solo cubren Blackhole.
- Tamano del checkpoint: 8,316 GB en formato BFP4 empaquetado; los pesos se desempaquetan a `bf16` para la carga.
- Configuraciones validadas: 1 chip, 2 chips en tensor parallelism (TP2) y 4 chips en TP4.
- Consumo: 82,7 W en 1 chip, 131,6 W en TP2, 223,8 W en TP4 (medidos con TDP de 180 W por QuietBox).
- No cabe en GPU de consumo: el formato de pesos es especifico de Tensix y no es compatible con CUDA, ROCm ni llama.cpp.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior, con soporte de kernels trazados (`--kernels`). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp.
- Throughput: 62,69 tok/s de generacion en 1 chip y 106,02 tok/s en TP4 con contexto cero; 56,01 y 94,78 tok/s con contexto de 4096 tokens.
- Prefill: 3 904 tok/s en 1 chip, 7 547 tok/s en TP4 para secuencias de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B densos | 256K (1M ampliable) | Tensix (Blackhole) | Apache 2.0 | 62,69 tok/s en 1 chip Blackhole; KL 0,0253 a BF16 |
| Qwen/Qwen3-VL-8B-Instruct (original) | 8B densos | 256K (1M ampliable) | GPU NVIDIA/AMD | Apache 2.0 | No medido en esta informacion |
| Qwen3-VL-4B-Instruct | 4B densos | 256K | GPU o NPU | Apache 2.0 | Referenciado en graficas del fabricante sin datos numericos en el texto |

La comparativa directa de rendimiento contra el BF16 original no esta disponible en los datos proporcionados, salvo el KL medio de 0,0253 como indicador de degradacion por cuantizacion. No se identifican en la informacion disponible otros modelos de 8B para Tensix con los que comparar.

## Limitaciones y advertencias

- Hardware muy especifico: los pesos solo funcionan en NPU Tensix con `tensix-runner` v0.2.0+, lo que excluye su uso en GPU de consumo o en herramientas habituales como vLLM u Ollama.
- Ecosistema incipiente: 0 descargas y 0 likes en el repositorio en el momento de la consulta; el autor declara ser un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Cuantizacion agresiva: el MLP esta en `bfloat4_b` con una divergencia KL media de 0,0253 frente a BF16, lo que puede afectar tareas sensibles a precision numerica.
- Benchmarks solo de texto: las mediciones publicadas cubren la ruta de texto, no la ruta visual; el rendimiento con imagenes y video sobre Tensix no esta documentado.
- Idiomas declarados: los metadatos del repo listan solo en y ko, aunque la model card de Qwen menciona OCR en 32 idiomas y contexto multilingue; la cobertura real del castellano en esta exportacion no esta verificada.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible; aplican los riesgos habituales de modelos de vision-lenguaje.
- Fidelidad de generacion: la verificacion greedy contra `transformers` en 1 chip no es perfecta (31+1/32), lo que indica diferencias menores de numerica respecto a la implementacion de referencia.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto no declara garantias ni soporte; el archivo NOTICE lista los cambios respecto al checkpoint original y debe revisarse antes de redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Model Zoo y guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwenlm.ai/
- Papers referenciados en los tags (arxiv): 2505.09388, 2502.13923, 2409.12191, 2308.12966
- Diagrama de arquitectura Qwen3-VL: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
