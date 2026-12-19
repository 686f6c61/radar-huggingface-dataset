# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es un empaquetado de pesos cuantizados del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicado por Xylolabs, preparado específicamente para ejecutarse sobre aceleradores NPU Tenstorrent de las generaciones Wormhole y Blackhole mediante el stack tt-metal/ttnn. Solo incluye el decodificador de texto: la parte de visión del modelo base ha sido omitida.

El paquete ofrece dos variantes en formato block floating point: una con MLP en `bfloat4_b` y atención en `bfloat8_b` (10,593 GB empaquetados, KL medio de 0,01849 frente al BF16 de referencia), y otra con atención y MLP en `bfloat8_b` (15,627 GB, KL medio de 0,00046). La evaluación de divergencia cubre 12.104 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat.

Su relevancia radica en que permite desplegar un modelo instructivo de 14B en hardware Tenstorrent con métricas de rendimiento y consumo energético medidas por chip (hasta 4 chips en TP4), algo poco habitual en el ecosistema open source, dominado por CUDA. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto del modelo base; visión omitida) |
| Parametros totales | 14B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (atención/MLP), resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del decodificador de texto de Ministral-3-14B-Instruct-2512-BF16. Xylolabs aplica un esquema de block floating point (BFP) sobre los pesos: en la variante `text-bfp4-packed/` el bloque MLP se cuantiza a `bfloat4_b` mientras la atención permanece en `bfloat8_b`; en `text-bfp8-packed/` tanto atención como MLP usan `bfloat8_b`. El resto de tensores se mantiene en BF16. Los pesos se almacenan en un formato empaquetado propio de Tensix y pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` desde el repositorio tensix-bfp-gptq.

No se proporcionan detalles sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La validación de la cuantización se realiza mediante divergencia KL frente a la referencia FP32/BF16 en 12.104 posiciones, con coincidencia exacta en 32/32 pasos greedy y un PCC mínimo por capa de 0,999968 en las pruebas reportadas.

## Capacidades

- Generación de texto en modo instructivo (chat template del modelo base).
- Razonamiento y conversación multi-turno (capacidades heredadas del modelo base; no se detallan en la información disponible).
- Multilingüe: 11 idiomas declarados (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y el stack tt-metal/ttnn.
- Soporte de tensor paralelismo (TP4 con `FABRIC_1D_RING`) para escalar a 4 chips.
- Sin capacidades de visión: el codificador visual del modelo base ha sido omitido en este empaquetado.
- Tool calling, function calling y modo agente: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de texto en clústeres Tenstorrent Blackhole (TT-QuietBox 2): el paquete está optimizado para ejecutarse en chips p300c con `tensix-runner`, alcanzando 28,86 tok/s en decodificación con 4 chips en la variante BFP4.
- Despliegue con restricciones energéticas: las mediciones reportadas muestran 3,222 J/token con 1 chip en BFP4 y 74,8 W de consumo, lo que lo hace adecuado para entornos donde la eficiencia energética por token es un criterio de selección.
- Evaluación de cuantización BFP: sirve como referencia práctica para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en calidad (KL de 0,01849 frente a 0,00046) y en rendimiento (23,32 frente a 20,77 tok/s con 1 chip).
- Investigación en hardware alternativo a CUDA: permite a equipos de investigación comparar el rendimiento de un LLM de 14B en NPU Tensix frente a GPU, con métricas de pp512 (hasta 4.238 tok/s) y tg128.
- Generación de texto multilingüe en producción: el modelo cubre 11 idiomas, incluidos español, francés, alemán, chino, japonés, coreano y árabe, con validación de calidad en inglés y coreano.
- Prototipado de asistentes conversacionales en entornos Tenstorrent: el paquete incluye la plantilla de chat del modelo base y se ejecuta con un comando único de `tensix-runner`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, ttnn 0.83.0):

| Variante | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Calidad de cuantización (KL medio frente a BF16 en 12.104 posiciones):

| Variante | Tamaño empaquetado (GB) | KL medio |
|---|---:|---:|
| `text-bfp4-packed/` | 10,593 | 0,01849 |
| `text-bfp8-packed/` | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, 180 W TDP).
- VRAM/tamaño: 10,593 GB empaquetados para BFP4 y 15,627 GB para BFP8 (tamaño del repo completo: 23,5 GB).
- Escalado: 1, 2 o 4 chips en tensor paralelismo (TP4 con `FABRIC_1D_RING`).
- No está diseñado para GPU consumer (RTX 4090, etc.) ni CUDA; requiere el stack tt-metal/ttnn.
- Despliegue: `tensix-runner` (versión 2b70968 o posterior) y `ttnn 0.83.0`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (hasta 28,86 tok/s en decodificación con 4 chips y 4.238 tok/s en prefill pp512).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (BFP4/BFP8) | 14B (base) | no disponible | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face (97 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | GPU (BF16) | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 14B | no disponible | GPU/CPU | Apache 2.0 | no disponible en la información proporcionada |

La comparativa con alternativas de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada más allá del modelo base.

## Limitaciones y advertencias

- Solo decodificador de texto: la capacidad de visión del modelo base está omitida.
- La variante BFP4 introduce una divergencia mayor (KL 0,01849) que BFP8 (KL 0,00046); para aplicaciones sensibles a la calidad conviene usar BFP8.
- La validación de calidad se limita a inglés y coreano (12.104 posiciones); no hay datos de divergencia para el resto de idiomas declarados.
- Requiere hardware Tenstorrent específico y el stack `tensix-runner`/`ttnn`; no es portable a GPU sin desempaquetar a BF16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La licencia Apache 2.0 del modelo base incluye la restricción de no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; son los heredados del modelo base.
- Longitud de contexto: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
