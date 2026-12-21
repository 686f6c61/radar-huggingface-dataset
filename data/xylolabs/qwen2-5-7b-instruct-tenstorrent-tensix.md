# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-7B-Instruct empaquetada por Xylolabs en formato de tiles Tensix para aceleradores Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura transformer densa de 7.6 mil millones de parametros del modelo base, pero redistribuye la precision de los pesos en formato block-floating-point (BFP) para ejecutarse de forma nativa sobre el stack tt-metal/ttnn.

La relevancia de esta publicacion radica en que permite desplegar un modelo instructivo de 7B en hardware de inferencia no-GPU con consumo moderado: en Blackhole p300c (180 W TDP) se reportan hasta 99 tok/s en decodificacion con 4 chips en la variante BFP4, y 57 tok/s con un solo chip, con una degradacion de calidad medida de KL 0.0470 frente a BF16. Se ofrecen dos carpetas de precision: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16, 6.269 GB empaquetados) y BFP8 (atencion y MLP en bfloat8_b, resto bf16, 9.121 GB empaquetados).

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct), empaquetado en tiles Tensix |
| Parametros totales | 7.6B (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b, bfloat8_b, bf16 (mixto por modulo) |
| Idiomas soportados | en (segun metadatos; la evaluacion KL incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas bfp4-packed/ y bfp8-packed/) |
| Tamano del repo | 13.2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-7B-Instruct original. La innovacion tecnica no reside en el entrenamiento sino en el esquema de cuantizacion y empaquetado: los pesos se almacenan en formato block-floating-point (bfloat4_b y bfloat8_b) y se organizan en tiles nativos de Tensix, de modo que el hardware pueda consumirlos directamente sin conversion en tiempo de ejecucion. La precision se asigna por modulo: en BFP4 el MLP usa bfloat4_b, la atencion bfloat8_b y el resto queda en bf16; en BFP8 tanto atencion como MLP usan bfloat8_b y el resto bf16.

La calibracion se evalua con divergencia KL frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), obteniendo KL media de 0.0470 para BFP4 y 0.00158 para BFP8. Ademas, la decodificacion greedy-32 coincide con transformers en 31 de 32 tokens para BFP4 (configuraciones de 1, 2 y 4 chips) y en 32 de 32 para BFP8, con un PCC minimo por capa de 0.999813. El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba con datos multilingues y ajuste instructivo, aunque la model card de esta version no detalla esos datos de entrenamiento.

## Capacidades

- Generacion de texto en ingles, con calidad equivalente a BF16 segun las metricas de KL reportadas.
- Razonamiento y respuesta a instrucciones, heredados del ajuste instructivo de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base, no reevaluadas en esta ficha).
- Ejecucion nativa en aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Decodificacion trazada (plain traced decode) con MTP desactivado en las mediciones publicadas.
- Soporte de despliegue multi-chip (1, 2 y 4 chips) con escalado de throughput.
- Desempaquetado a BF16 mediante la herramienta tensix-bfp-gptq para inspeccion o reutilizacion.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo se ejecuta en Blackhole p300c con 75.6 W en BFP4 a 1 chip, lo que lo hace adecuado para entornos con restricciones termicas o de energia donde no se quiere depender de GPU.
- Servicio de chat en ingles con un solo chip: con 57 tok/s de decodificacion en BFP4 y 1 chip, es viable para asistentes conversacionales de baja concurrencia.
- Escalado horizontal en TT-QuietBox 2: con 4 chips se alcanzan 99 tok/s en BFP4 y 88 tok/s en decodificacion d4096, adecuado para cargas de mayor demanda dentro del mismo chasis.
- Evaluacion e investigacion de cuantizacion BFP: las metricas de KL y PCC por capa permiten estudiar el impacto de bfloat4_b/bfloat8_b en un transformer de 7B.
- Prototipado en entornos sin GPU: el modelo permite validar pipelines de generacion de texto sobre stack tt-metal/ttnn antes de portar a produccion.
- Benchmarking de hardware Tenstorrent: sirve como carga de referencia reproducible (pp512, tg128, d4096) para comparar configuraciones de chips y versiones de tt-metal.
- Desempaquetado y reutilizacion de pesos: la herramienta tensix-bfp-gptq permite recuperar BF16 para analisis o para otros frameworks.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decodificacion trazada sin MTP, tt-metal/ttnn 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| bfp4-packed | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| bfp4-packed | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| bfp8-packed | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| bfp8-packed | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| bfp8-packed | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Metricas de fidelidad frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 | Coincidencia greedy-32 |
|---|---:|---:|---|
| bfp4-packed | 6,269 | 0,0470 | 31/32 (1, 2 y 4 chips) |
| bfp8-packed | 9,121 | 0,00158 | 32/32 (1, 2 y 4 chips) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c, 180 W TDP, y TT-QuietBox 2).
- No es un modelo ejecutable en GPU convencional sin desempaquetado previo a BF16 mediante tensix-bfp-gptq.
- Tamano en disco: 6,269 GB para bfp4-packed y 9,121 GB para bfp8-packed; repositorio completo 13,2 GB.
- Configuraciones probadas: 1, 2 y 4 chips, con throughput creciente (ver tabla de benchmarks).
- Consumo medido: 68-75,6 W con 1 chip, 122,5-132,7 W con 2 chips, 214,9-225,2 W con 4 chips.
- Eficiencia energetica: 1,305 J/tok en BFP4 con 1 chip; 2,562 J/tok en BFP8 con 4 chips.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con tensix-kernels y TT-NN 0.83.0.
- Descarga selectiva por carpeta con `hf download --include "bfp4-packed/*"`.
- Latencia y throughput estimados: ver tabla de benchmarks; no se proporcionan datos de latencia p50/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP4) | 7,6B | No disponible | bfloat4_b / bfloat8_b / bf16 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP8) | 7,6B | No disponible | bfloat8_b / bf16 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | No disponible | BF16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,6B | No disponible | Q4/Q5/Q8 | Apache 2.0 | CPU/GPU |

La comparativa con cuantizaciones GGUF se incluye como referencia de categoria; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL 0,0470 frente a BF16 y una coincidencia greedy-32 de 31/32; puede degradar tareas sensibles a precision numerica.
- El modelo esta etiquetado solo para ingles (`language: [en]`), aunque la evaluacion KL incluye coreano; no se garantiza calidad multilingue.
- Requiere hardware Tenstorrent especifico y el stack tt-metal/ttnn; no es directamente ejecutable en GPU sin desempaquetado a BF16.
- Las mediciones publicadas usan batch 1 y decodificacion trazada sin MTP; el rendimiento con batching o MTP no esta documentado.
- No se han publicado benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) para esta version cuantizada.
- Riesgo de alucinacion inherente al modelo base de 7B; no se han publicado evaluaciones especificas de seguridad o sesgo para esta cuantizacion.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones documentadas en NOTICE; el uso comercial esta permitido bajo los terminos de dicha licencia.
- La longitud de contexto no se especifica en la informacion disponible; debe consultarse la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
