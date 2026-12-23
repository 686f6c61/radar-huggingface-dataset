# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es un paquete de pesos cuantizados en formato block floating point (BFP) del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, preparado por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es una conversión optimizada del decoder de texto del modelo base, con capas MLP en `bfloat4_b`, capas de atención en `bfloat8_b` y el resto en BF16.

El problema que resuelve es la ejecución eficiente de un modelo de 14B de parámetros sobre hardware Tensix, un ecosistema de NPU alternativo a GPU que requiere pesos empaquetados y cuantizados específicamente. Con el paquete `text-bfp4-packed` (10,593 GB empaquetados) se obtiene una divergencia media de KL de 0,01849 frente al modelo BF16 de referencia, y con `text-bfp8-packed` (15,627 GB) de 0,00046, ambas medidas sobre 12.104 posiciones de texto en inglés y coreano.

Es relevante ahora porque demuestra que modelos instructivos de tamaño medio pueden desplegarse en hardware no-GPU con un consumo energético medido de entre 70 y 203 W según el número de chips, con tasas de generación de 20 a 29 tok/s y prefill de más de 3.000 tok/s. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (texto), cuantizado en block floating point para Tensix |
| Parametros totales | 14B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP `bfloat4_b` + atención `bfloat8_b` + resto BF16 (`text-bfp4-packed`); atención y MLP `bfloat8_b` + resto BF16 (`text-bfp8-packed`) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (packed Tensix), descomprimibles a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral-3-14B-Instruct-2512 en BF16, un transformer decoder de 14B de parámetros orientado a instrucciones. Xylolabs no entrena el modelo: aplica GPTQ con cuantización block floating point (formatos `bfloat4_b` y `bfloat8_b`) sobre las capas de atención y MLP, manteniendo el resto en BF16, y empaqueta los pesos en el layout que esperan las NPU Tensix de Tenstorrent (Wormhole y Blackhole).

La innovación técnica principal es el uso de block floating point compartido por bloques, que reduce el tamaño de los pesos a 10,593 GB (BFP4) o 15,627 GB (BFP8) empaquetados frente a los 23,5 GB del repositorio completo, con una degradación controlada medida en KL. El paquete se ejecuta mediante `tensix-runner` (v0.2.0 o superior) sobre `tt-metal`/`ttnn`, y puede desempaquetarse a BF16 con `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO adicionales en la información disponible.

## Capacidades

- Generación de texto en modo instructivo (chat template del modelo base).
- Razonamiento y respuesta a instrucciones en 11 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole con paralelismo de tensor (TP) de 1, 2 o 4 chips mediante `FABRIC_1D_RING`.
- Prefill de alta velocidad (más de 3.100 tok/s en pp512 con un chip, hasta 4.238 tok/s con 4 chips).
- Decodificación trazada (traced decode) con coincidencia exacta con la referencia FP32 en 32 de 32 pasos greedy (PCC mínimo por capa >= 0,999968).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada (la model card indica explícitamente que es el decoder de texto).

## Casos de uso

- Inferencia de bajo consumo en borde: despliegue del modelo en un TT-QuietBox 2 con chips Blackhole p300c a 70-203 W según el número de chips, adecuado para entornos con restricciones térmicas o de potencia donde una GPU no es viable.
- Servicio de chat multilingüe en producción: el modelo cubre 11 idiomas y mantiene coherencia numérica con la referencia BF16 (KL 0,00046 en BFP8), lo que permite servir conversaciones en español, francés, alemán o árabe sin reentrenamiento.
- Evaluación de hardware Tensix: el paquete sirve como referencia reproducible para medir throughput (20-29 tok/s en generación, más de 3.000 tok/s en prefill) y eficiencia energética (3,2-7,1 J/tok) en Wormhole y Blackhole.
- Prototipado de pipelines de generación de texto con `tensix-runner`: la CLI permite lanzar consultas directas (`tensix-runner run ... --chips 4`) para validar prompts y plantillas de chat antes de integrar en un servicio mayor.
- Investigación en cuantización block floating point: los dos paquetes (BFP4 y BFP8) permiten comparar el compromiso entre tamaño (10,6 GB frente a 15,6 GB) y fidelidad (KL 0,01849 frente a 0,00046) sobre el mismo modelo base.
- Despliegue en clústeres multi-chip con TP4: la configuración de 4 chips alcanza 28,86 tok/s en generación y 4.238 tok/s en prefill con 200,6 W, útil para servir varias peticiones concurrentes en un nodo Tensix.
- Integración en flujos de trabajo que requieren pesos desempaquetables: el comando `python -m tensix_bfp.packed unpack` permite recuperar BF16 para auditoría o para ejecutar el modelo en otras plataformas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Fidelidad frente al modelo BF16:

| Carpeta | Tamaño empaquetado (GB) | KL medio |
|---|---:|---:|
| `text-bfp4-packed/` | 10,593 | 0,01849 |
| `text-bfp8-packed/` | 15,627 | 0,00046 |

La KL se calcula sobre 12.104 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (chips p300c en las mediciones), no GPU.
- Configuraciones soportadas: 1, 2 o 4 chips con paralelismo de tensor (TP4 usa `FABRIC_1D_RING`).
- Tamaño de pesos empaquetados: 10,593 GB (BFP4) o 15,627 GB (BFP8); el repositorio completo ocupa 23,5 GB.
- Consumo medido: 70,6-74,8 W con 1 chip, 117,9-120,2 W con 2 chips y 200,6-203,3 W con 4 chips.
- Eficiencia energética: 3,222-3,420 J/tok con 1 chip; 4,665-4,826 J/tok con 2; 6,997-7,123 J/tok con 4.
- Despliegue: `tensix-runner` v0.2.0 o superior sobre `tt-metal`/`ttnn` 0.83.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- VRAM en GPU: no aplica; no se proporcionan requisitos para GPU en la información disponible.
- Latencia y throughput: ver tabla de benchmarks (20,77-28,86 tok/s en generación; 3.173-4.238 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP | 14B | no disponible | BFP4/BFP8 + BF16 | Apache 2.0 | NPU Tenstorrent |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP8 (carpeta `text-bfp8-packed`) | 14B | no disponible | BFP8 + BF16 | Apache 2.0 | NPU Tenstorrent |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete específico para NPU Tenstorrent: no se puede cargar directamente en transformers, vLLM ni llama.cpp sin desempaquetar a BF16.
- La cuantización BFP4 introduce una divergencia de KL de 0,01849, notablemente mayor que la de BFP8 (0,00046); para tareas sensibles a la fidelidad conviene usar el paquete BFP8.
- Solo incluye el decoder de texto; no hay capacidades de visión, audio ni multimodalidad en este paquete.
- La model card no documenta la longitud de contexto del modelo base ni límites por idioma; hay que consultar la ficha de Mistral AI para esos datos.
- La licencia Apache 2.0 del modelo base incluye la cláusula de no infringir derechos de terceros, incluidos derechos de propiedad intelectual; las modificaciones se listan en `NOTICE`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a una configuración concreta (batch 1, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19); otros entornos pueden variar.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
