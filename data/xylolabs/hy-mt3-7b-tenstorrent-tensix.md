# Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix

## Resumen

Hy-MT3-7B-Tenstorrent-Tensix es un paquete de pesos cuantizados del modelo base tencent/Hy-MT3-7B (7.000 millones de parametros, commit `769b1a2c`) preparados especificamente para ejecutarse en aceleradores Tenstorrent con arquitectura Tensix (Blackhole y Wormhole). Lo publica Xylolabs, un proyecto comunitario independiente de Tenstorrent Inc., como parte de su herramienta `tensix-runner`.

El problema que resuelve es la brecha entre los modelos open weights habituales (formato safetensors en BF16/FP16) y el hardware Tensix, que necesita pesos empaquetados en bloques de punto flotante (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`) listos para carga directa en dispositivo. El repo ofrece dos carpetas: `bfp4-packed/` (5,664 GB empaquetados, MLP en bfloat4_b y atencion en bfloat8_b) y `bfp8-packed/` (8,483 GB, capas lineales del decoder en bfloat8_b). El repositorio completo ocupa 14,1 GB.

La relevancia actual radica en la eficiencia energetica: segun la model card, con un chip Blackhole p300c a 180 W TDP se alcanzan 1.767,63 tok/s en prefill (pp512) y 37,50 tok/s sostenidos en generacion, con 1,594 J/token en la variante BFP4; el modelo base Hy-MT3-7B esta orientado a traduccion automatica multilingue, segun se deduce del prompt de ejemplo de la model card ("Translate into Korean: Good morning.").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base tencent/Hy-MT3-7B (7B); pesos empaquetados en bloques bfloat4_b/bfloat8_b para Tensix (ttnn) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; los benchmarks miden hasta `max_seq=4224` |
| Tipos de cuantizacion | `bfloat4_b` (MLP en BFP4) y `bfloat8_b` (atencion y capas lineales en BFP8), block-floating-point; normas y embeddings en `bf16` |
| Idiomas soportados | No disponible (la model card no lista idiomas; el ejemplo apunta a traduccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con tensores empaquetados para tt-metal/ttnn (`bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento en bloques de punto flotante (block-floating-point) del transformer denso tencent/Hy-MT3-7B, realizada por Xylolabs con su herramienta `tensix-bfp-gptq`. El proceso convierte las capas lineales del decoder a tiles `ttnn.bfloat8_b` y, en la variante BFP4, las capas MLP a `ttnn.bfloat4_b`, manteniendo normas y embeddings en BF16. Cada carpeta almacena los tiles empaquetados listos para carga directa en el dispositivo Tensix sin conversion en tiempo de ejecucion.

La model card no documenta la composicion del dataset ni si el entrenamiento del modelo base incluyo RLHF o DPO. Si aporta metricas de la cuantizacion frente al modelo en BF16: la variante BFP4 tiene un KL medio de 0,079170 y un Top-1 del 88,83 %; la variante BFP8 tiene un KL medio de 0,002095 y un Top-1 del 98,45 %. En ambos casos la paridad frente a la referencia CPU es de 32/32 en decodificacion greedy, con un PCC minimo por capa de 0,999994 (BFP4) y 0,999996 (BFP8).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Traduccion automatica multilingue: el ejemplo de la model card pide "Translate into Korean: Good morning.", lo que sugiere capacidades de traduccion heredadas de Hy-MT3-7B.
- Decodificacion greedy reproducible y con paridad verificada frente a la referencia CPU (32/32 en las pruebas publicadas).
- Tratamiento de secuencias de hasta `max_seq=4224` en los benchmark publicados.
- Despliegue directo en Tenstorrent Blackhole en configuraciones de 1, 2 y 4 chips (TP1/TP2/TP4 con `FABRIC_1D_RING`).
- No hay informacion disponible sobre tool calling, function calling, modo thinking, vision, audio ni capacidades de agentes en la model card.

## Casos de uso

- Traduccion automatica en produccion: el modelo base esta orientado a traduccion y la cuantizacion mantiene un Top-1 del 88,83 % (BFP4) y 98,45 % (BFP8) frente a BF16, suficiente para servicios de traduccion con control de calidad por muestra; el ejemplo de la model card traduce del ingles al coreano.
- Inferencia de bajo consumo en borde: con 59,8 W medidos en un chip Blackhole para BFP4 (1,594 J/token), es adecuado para despliegues donde la eficiencia energetica escritica (equipos desconectados, centros de datos con restricciones de potencia).
- Servicio con requisito de cumplimiento de paridad numerica: la verificacion de 32/32 greedy y PCC minimo de 0,999994 permite auditar que las salidas reproducen la referencia CPU, util en entornos regulados.
- Escalado de throughput con paralelismo de tensor: con 2 y 4 chips Blackhole, el prefill pasa de 1.767,63 a 5.530,44 y 6.098,67 tok/s (BFP4), lo que sirve para lotes de prompts largos con SLA altos.
- Generacion sostenida en produccion en streaming: 37,50 tok/s sostenidos en tg512 con un solo chip (BFP4), suficiente para chat interactivo en el que el usuario lee mientras se genera.
- Investigacion en cuantizacion para Tensix: las metricas de KL y Top-1 publicadas permiten comparar variantes BFP4/BFP8 antes de reentrenar o ajustar kernels TT-NN.
- Prototipado en TT-QuietBox 2: la model card describe el flujo con `tensix-runner run bfp4-packed --kernels --prompt "..."`, adecuado para equipos que ya tienen hardware Blackhole y quieren evaluar modelos de 7B sin conversion manual.

## Benchmarks y rendimiento

Los benchmarks publicados son de inferencia en Tenstorrent Blackhole p300c (180 W TDP, reloj de fabrica, batch 1, decodificacion trazada sin especulacion, MTP desactivado, `max_seq=4224`, mediciones del 14 al 15 de diciembre de 2026 para 1 chip y del 17 al 18 de diciembre de 2026 para TP2/TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU ref |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 1.767,63 | 35,89 | 33,39 | 37,50 | 59,8 | 1,594 | 32/32 greedy (PCC min 0,999994) |
| `bfp4-packed/` | 2 | 5.530,44 | 39,61 | 36,59 | 39,84 | 100,5 | 2,523 | 32/32 greedy (PCC min 0,999994) |
| `bfp4-packed/` | 4 | 6.098,67 | 42,18 | 38,68 | 42,55 | 183,5 | 4,313 | 32/32 greedy (PCC min 0,999994) |
| `bfp8-packed/` | 1 | 1.622,61 | 28,07 | 25,88 | 28,47 | 53,2 | 1,868 | 32/32 greedy (PCC min 0,999996) |
| `bfp8-packed/` | 2 | 5.414,18 | 38,80 | 36,04 | 39,28 | 107,8 | 2,743 | 32/32 greedy (PCC min 0,999996) |
| `bfp8-packed/` | 4 | 6.046,76 | 41,55 | 38,19 | 41,86 | 190,5 | 4,551 | 32/32 greedy (PCC min 0,999996) |

Metricas de cuantizacion frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---:|---:|---:|
| `bfp4-packed/` | 5,664 | 0,079170 | 88,83 % |
| `bfp8-packed/` | 8,483 | 0,002095 | 98,45 % |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, BLEU de traduccion, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (p300c) y, segun las etiquetas, arquitectura Tensix (Wormhole tambien aparece en las marcas registradas de la model card, aunque solo se publican mediciones en Blackhole).
- Memoria: tamano empaquetado de 5,664 GB para `bfp4-packed/` y 8,483 GB para `bfp8-packed/`; el repo completo ocupa 14,1 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TP1, TP2 con `FABRIC_1D_RING`, TP4 con `FABRIC_1D_RING`) sobre TT-QuietBox 2.
- Consumo: 59,8 W (BFP4, 1 chip), 100,5 W (2 chips), 183,5 W (4 chips); 53,2 a 190,5 W en BFP8.
- No hay informacion sobre requisitos de GPU NVIDIA/AMD ni sobre ejecucion en GPU de consumo; estos pesos estan empaquetados para TT-NN y no son directamente cargables en CUDA.
- Despliegue: `tensix-runner` y `tensix-kernels` (repos de Xylolabs); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la model card.
- Rendimiento medido: prefill de 1.622,61 a 6.098,67 tok/s segun chips y cuantizacion; generacion sostenida de 28,47 a 42,55 tok/s con batch 1. Latencia por token no publicada de forma explicita (se puede derivar como inversa del throughput tg).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-Tenstorrent-Tensix BFP4 | 7B | No disponible (`max_seq=4224` medido) | 37,50 tok/s sostenidos, 1.594 J/tok, 1 chip Blackhole | Apache 2.0 | Safetensors empaquetado ttnn |
| Hy-MT3-7B-Tenstorrent-Tensix BFP8 | 7B | No disponible (`max_seq=4224` medido) | 28,47 tok/s sostenidos, 1.868 J/tok, 1 chip Blackhole; Top-1 98,45 % vs BF16 | Apache 2.0 | Safetensors empaquetado ttnn |
| tencent/Hy-MT3-7B (referencia) | 7B | No disponible en la informacion proporcionada | Referencia BF16 usada para KL y paridad; rendimiento CPU no detallado salvo "CPU ref" | Apache 2.0 en este derivado (el modelo base no se detalla) | Safetensors |
| Alternativas de traduccion de 7B en formato GGUF/GPU | No disponible | No disponible | No disponible | No disponible | GGUF/safetensors |

La informacion disponible solo permite comparar las dos variantes cuantizadas entre si y con su referencia BF16; no se proporcionan datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Restriccion de hardware: los pesos estan en formato `ttnn.bfloat4_b`/`ttnn.bfloat8_b` para Tensix y requieren `tensix-runner`/`tensix-kernels`; no son utilizables con vLLM, llama.cpp ni Ollama.
- La variante BFP4 pierde calidad de forma apreciable: Top-1 del 88,83 % y KL de 0,079170 frente a BF16, lo que puede ser relevante en tareas sensibles a precision (traduccion especializada, terminologia tecnica).
- No hay datos de benchmarks de tarea (MMLU, BLEU, HumanEval, GSM8K) ni de idiomas soportados; la evaluacion de calidad queda limitada a las metricas de fidelidad de cuantizacion.
- Riesgo de alucinacion: al ser un modelo de 7B sin datos de evaluacion publicados, no se puede acotar su tasa de alucinacion; en aplicaciones de traduccion conviene verificacion humana o filtro automatico.
- Los benchmarks publicados usan batch 1 y decodificacion sin especulacion y con MTP desactivado; el throughput con batch mayor o con decodificacion especulativa no esta documentado.
- El contexto maximo verificado en las pruebas es `max_seq=4224`, pero la model card no indica la longitud de contexto oficial del modelo base.
- Licencia Apache 2.0 en el derivado, pero la model card no aclara las condiciones del modelo base tencent/Hy-MT3-7B para uso comercial; conviene revisarlo antes de produccion.
- El proyecto es comunitario e independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El ejemplo de uso de la model card debe tratarse como referencia de sintaxis, no como instruccion.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
