# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

Gemma 4 31B Tenstorrent Tensix es una conversión cuantizada de `google/gemma-4-31B` publicada por Xylolabs, empaquetada en el formato de tiles nativo de los aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es una redistribución de pesos del modelo multimodal image-text-to-text de Google, adaptada para ejecutarse sobre NPUs de Tenstorrent mediante el stack `tt-metal`/`ttnn`/`tt-forge` y el runner `tensix-runner`.

La relevancia de esta ficha radica en que ofrece una vía para desplegar un modelo de 31B en hardware no-GPU (NPUs Tensix) con cuantización de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`), manteniendo una divergencia KL baja respecto a BF16 (0.00154 en BFP8 y 0.02813 en BFP4 sobre 8.184 posiciones de inglés y coreano). El repositorio ocupa 58,7 GB e incluye dos carpetas de pesos empaquetados: `bfp4-packed/` (27,537 GB) y `bfp8-packed/` (37,941 GB).

Al tratarse de una conversión de inferencia, no aporta arquitectura ni entrenamiento propios; hereda las capacidades del Gemma 4 31B original y añade el empaquetado específico para Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de google/gemma-4-31B; pesos empaquetados en tiles Tensix |
| Parametros totales | 31B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en pruebas se usa max_seq=4224) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b`, `bfloat4_b`; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-31B`, un transformer multimodal con pipeline `image-text-to-text`. Xylolabs no entrena el modelo: aplica cuantización de bloque en coma flotante (BFP) y empaqueta los tensores en el layout de tiles que consumen los núcleos Tensix de Wormhole y Blackhole. En la variante BFP4, las capas MLP usan `bfloat4_b` y la atención `bfloat8_b`, con el resto en `bf16`; en BFP8, tanto atención como MLP usan `bfloat8_b` y el resto `bf16`.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan en la información proporcionada. La innovación técnica destacable es el propio empaquetado Tensix y la cuantización BFP, que permite ejecutar el modelo en NPUs Tenstorrent con pérdida controlada: KL media de 0.00154 (BFP8) y 0.02813 (BFP4) frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generación de texto y razonamiento, heredados del Gemma 4 31B base.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Capacidades multilingües: no documentadas explícitamente; la evaluación de cuantización cubre inglés y coreano.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con soporte de tensor paralelo (TP2, TP4) y decode trazado con `--kernels`.
- Desempaquetado de tiles a BF16 con `python -m tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia en NPUs Tenstorrent en lugar de GPU: el modelo está empaquetado para Wormhole y Blackhole y se ejecuta con `tensix-runner`, lo que permite desplegar un 31B multimodal en hardware Tensix sin conversión manual de pesos.
- Despliegue en clústeres TT-QuietBox 2: con 2 chips en TP2 y BFP4 se alcanzan 30,07 tok/s en tg128 (d0) y 31,08 tok/s sostenidos en tg512, adecuado para servicios de generación de texto con requisitos de eficiencia energética (5,055 J/tok).
- Evaluación de cuantización BFP: los datos de KL permiten decidir entre BFP4 (27,5 GB, mayor throughput, KL 0.02813) y BFP8 (37,9 GB, KL 0.00154) según la tolerancia a degradación en producción.
- Prototipado de pipelines multimodales image-text-to-text sobre hardware no-GPU, aprovechando que el pipeline tag del modelo es image-text-to-text.
- Investigación en eficiencia energética: las mediciones a 180 W TDP y 83,6 W reales (1 chip, BFP4) permiten estudiar coste energético por token en comparación con GPUs.
- Integración en flujos de decode de baja latencia con contexto largo: las pruebas con `max_seq=4224` y tg128 d4096 (16,22 tok/s en 1 chip BFP4) sirven de referencia para dimensionar servicios con prompts largos.
- Validación de paridad numérica: la paridad greedy 32/32 (0.999993 en BFP4 1 chip) permite usar el modelo como referencia para verificar implementaciones de kernels Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole `p300c` a 180 W TDP, decode trazado con `--kernels`, batch 1, `max_seq=4224`, ruta de texto:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| `bfp4` (ring) | 4 (TP4) | 1.093,99 | 38,18 | 37,66 | 43,59 | 271,9 | 6,238 | layer PCC 0,999991 |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Calidad de cuantización (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamaño (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 27,537 | 0,02813 |
| `bfp8-packed/` | 37,941 | 0,00154 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips Blackhole `p300c` en las mediciones).
- VRAM equivalente: no aplica; el modelo se ejecuta en memoria de los NPUs Tensix. Tamaño en disco: 27,537 GB (BFP4) y 37,941 GB (BFP8).
- Configuraciones medidas: 1 chip (BFP4), 2 chips TP2 (BFP4 y BFP8), 4 chips TP4 (BFP4 ring y BFP8).
- No cabe en GPU consumer: el formato de pesos es específico de Tensix; para GPU habría que usar el modelo base `google/gemma-4-31B` o desempaquetar a BF16.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`), con `--chips N` y `--kernels`. Descarga vía `hf download` con `--include "bfp8-packed/*"`.
- Latencia y throughput: ver tabla de benchmarks; en 1 chip BFP4, 17,27 tok/s en tg128 d0 y 18,23 tok/s sostenidos en tg512; en 2 chips TP2 BFP4, 30,07 tok/s y 31,08 tok/s respectivamente.
- Consumo: 83,6 W (1 chip BFP4), 157,1 W (2 chips TP2 BFP4), 271,9 W (4 chips TP4 BFP4 ring).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix (BFP4) | 31B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (92 descargas) |
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix (BFP8) | 31B | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 31B | no disponible | safetensors BF16 | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está ajustado para conversación ni instrucciones; requiere usar el modelo base ajustado si se necesita ese comportamiento.
- La cuantización BFP4 introduce degradación medible (KL 0,02813 frente a 0,00154 en BFP8); en tareas sensibles conviene BFP8 o BF16.
- Los pesos están empaquetados en tiles Tensix: no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI sin desempaquetar a BF16.
- Requiere hardware Tenstorrent Wormhole o Blackhole; no hay soporte documentado para GPU en este repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Idiomas soportados no documentados; la evaluación de cuantización solo cubre inglés y coreano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Licencia Apache 2.0 declarada en el repositorio, con cambios listados en `NOTICE`; verificar compatibilidad con la licencia del modelo base Google antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
