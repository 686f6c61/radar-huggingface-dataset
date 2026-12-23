# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo Mistral AI `Ministral-3-14B-Instruct-2512-BF16`, publicado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Wormhole y Blackhole (arquitectura Tensix). No es un modelo nuevo: es una conversión de formato orientada al stack `tt-metal`/`ttnn`/`tt-forge` que sustituye los pesos BF16 por representaciones de punto flotante por bloques (`bfloat4_b` y `bfloat8_b`), manteniendo el resto en BF16.

El objetivo es doble: reducir el espacio de memoria (de 23,5 GB de repo a 10,593 GB en la variante bfp4 y 15,627 GB en bfp8) y habilitar la inferencia de un decoder de texto de 14B en NPUs Tenstorrent de bajo consumo. La model card reporta fidelidad alta frente a la referencia FP32: KL media de 0,01849 (bfp4) y 0,00046 (bfp8) sobre 12.104 posiciones, con coincidencia exacta en 32/32 pasos greedy y PCC mínimo por capa ≥ 0,999968.

Es relevante porque muestra una vía práctica de cuantización específica para hardware no-GPU, con métricas de precisión, rendimiento y consumo energético publicadas, y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 14B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b` + atención en `bfloat8_b` (variante bfp4); atención y MLP en `bfloat8_b` (variante bfp8); resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); descomprimibles a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantización post-entrenamiento (GPTQ, según el repositorio `tensix-bfp-gptq`) del checkpoint `mistralai/Ministral-3-14B-Instruct-2512-BF16`. La cuantización usa formato de punto flotante por bloques (`bfloat4_b`, `bfloat8_b`), un esquema nativo de los núcleos Tensix que comparte exponente por bloque y reduce el coste de memoria y de cómputo frente a BF16.

La conversión afecta solo al decoder de texto. La variante bfp4 cuantiza las capas MLP a 4 bits y la atención a 8 bits; la bfp8 cuantiza atención y MLP a 8 bits. El resto de tensores permanece en BF16. La model card documenta la fidelidad mediante divergencia KL sobre WikiText-2 (inglés) y Wikipedia en coreano, en texto plano y con plantilla de chat, además de verificación paso a paso frente a referencia FP32.

## Capacidades

- Generación de texto en modo chat e instrucciones, heredadas del modelo base Instruct.
- Razonamiento y matemáticas: capacidades del modelo base, sin métricas publicadas en esta ficha.
- Generación de código: capacidades del modelo base, sin métricas publicadas en esta ficha.
- Multilingüe: 11 idiomas declarados (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponible; el empaquetado es únicamente del decoder de texto.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del decoder de texto en Wormhole o Blackhole (por ejemplo, TT-QuietBox 2 con chips `p300c`) usando `tensix-runner`, con soporte de tensor paralelo TP1, TP2 y TP4.
- Servicio de chat multilingüe en entornos de bajo consumo: con 70,6 W medidos en un chip Blackhole a batch 1, es adecuado para despliegues con restricciones térmicas o de energía donde no se dispone de GPU.
- Evaluación de cuantización bfp4 frente a bfp8: permite comparar dos niveles de compresión (10,593 GB frente a 15,627 GB) con métricas de KL y de rendimiento publicadas para elegir el equilibrio precisión/memoria.
- Prototipado de pipelines de generación de texto en hardware Tenstorrent: útil para equipos que integran `tt-metal`/`ttnn`/`tt-forge` y necesitan un modelo Instruct de 14B como referencia.
- Investigación en cuantización de punto flotante por bloques: el repositorio `tensix-bfp-gptq` y los datos de KL sirven como base reproducible para estudiar el impacto de bfp4/bfp8 en capas MLP y de atención.
- Despliegue con contexto largo en NPU: la model card reporta throughput a `d=4096` (26,89-27,01 tok/s con 4 chips), lo que permite escenarios de conversación con prompts extensos, aunque la longitud máxima de contexto no está documentada.
- Generación de texto en producción con licencia permisiva: Apache 2.0 facilita la integración comercial, siempre que se respete la cláusula del modelo base sobre no infringir derechos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización y de rendimiento en hardware Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19, TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Métricas de cuantización:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 15,627 | 0,00046 |

La KL se calcula sobre 12.104 posiciones de inglés y coreano (test de WikiText-2 y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/RAM de acelerador: 10,593 GB para `text-bfp4-packed/` y 15,627 GB para `text-bfp8-packed/` (tamaños empaquetados; el repo completo ocupa 23,5 GB).
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole `p300c` (TT-QuietBox 2) con 1, 2 y 4 chips.
- GPU consumer: no aplica; el formato está empaquetado para Tensix y requiere descomprimir a BF16 para otros backends.
- Consumo medido: 70,6-74,8 W con 1 chip, 117,9-120,2 W con 2 chips y 200,6-203,3 W con 4 chips.
- Eficiencia energética: 3,222-3,420 J/tok con 1 chip; 4,665-4,826 J/tok con 2; 6,997-7,123 J/tok con 4.
- Despliegue: `tensix-runner` (v0.2.0 o posterior), con `ttnn 0.83.0` y `tt-metal`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput de prefill: 3.173-4.238 tok/s (pp512) según chips y formato; decodificación de 20,77 a 28,86 tok/s (tg128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (bfp4) | 14B | no disponible | 23,32 tok/s tg128 d=0 en 1 chip Blackhole; KL 0,01849 | Apache 2.0 | Hugging Face, 43 descargas, 0 likes |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (bfp8) | 14B | no disponible | 20,77 tok/s tg128 d=0 en 1 chip Blackhole; KL 0,00046 | Apache 2.0 | Hugging Face, 43 descargas, 0 likes |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (modelo base) | 14B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el decoder de texto del modelo base; no incluye otras modalidades si el modelo base las tuviera.
- La variante bfp4 introduce una pérdida de fidelidad medible (KL 0,01849 frente a 0,00046 en bfp8); para tareas sensibles conviene validar con el propio conjunto de evaluación.
- No se documenta la longitud máxima de contexto del modelo base en esta ficha.
- El formato empaquetado depende de `tensix-runner` v0.2.0 o posterior y de `ttnn`/`tt-metal`; no es directamente consumible por backends estándar sin descomprimir a BF16.
- Licencia Apache 2.0, con la cláusula adicional del modelo base: no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son los heredados del modelo base.
- El número de descargas (43) y de likes (0) indica una adopción muy limitada, por lo que la validación comunitaria es escasa.
- El rendimiento publicado corresponde a batch 1 y decodificación trazada simple; no se documentan cifras para batch mayor ni para decodificación especulativa (MTP desactivado).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` (en el repositorio del modelo)
- Cambios respecto al modelo base: `NOTICE` (en el repositorio del modelo)
