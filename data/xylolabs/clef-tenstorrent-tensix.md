# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef for Tenstorrent Tensix es una versión cuantizada de Cloudflare/clef, un modelo de clasificación de texto (pipeline `text-classification`) especializado en tareas de decisión, publicado por Xylolabs. El modelo se distribuye empaquetado en tiles Tensix en formato block-floating-point, con capas MLP en `bfloat4_b`, capas de atención y DeltaNet en `bfloat8_b` y el resto en `bf16`, lo que reduce el peso empaquetado a 23,371 GB.

El objetivo de esta variante es ejecutar el modelo sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`. El modelo base Cloudflare/clef emplea una arquitectura con capas DeltaNet (atención lineal) combinadas con atención clásica, lo que explica la separación de cuantización entre MLP y bloques de atención/DeltaNet.

Es relevante porque demuestra un flujo de cuantización block-floating-point específico para hardware NPU abierto, con métricas de fidelidad (KL medio de 0,00939 frente a BF16 sobre 44 registros y 55 preguntas de 152 a 16.384 tokens) y datos de rendimiento y consumo energético medidos en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (atención lineal) y atención clásica (heredada de Cloudflare/clef); empaquetado en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de fidelidad cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | Block-floating-point: MLP en `bfloat4_b`, atención y DeltaNet en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

La variante deriva de Cloudflare/clef, un modelo de clasificación/decisiones de texto con arquitectura híbrida que combina bloques de atención clásica con capas DeltaNet (atención lineal). Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento con su herramienta `tensix-bfp-gptq`, asignando precisión distinta por tipo de capa (MLP en `bfloat4_b`, atención y DeltaNet en `bfloat8_b`) y empaquetando los pesos en el layout de tiles nativo de Tensix para su ejecución en `ttnn`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La innovación técnica destacable es el formato de cuantización block-floating-point orientado a NPU, con una fidelidad medida de KL medio 0,00939 frente a BF16 y coincidencia greedy-32 de 32/32 con `transformers` (PCC por capa >= 0,999992 en configuraciones de 1, 2 y 4 chips).

## Capacidades

- Clasificación de texto y modelos de decisión (pipeline `text-classification`), orientado a elegir entre opciones permitidas.
- Razonamiento sobre contextos largos: las pruebas de fidelidad cubren entradas de 152 hasta 16.384 tokens.
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels`.
- Desempaquetado a BF16 para inspección o ejecución fuera del formato empaquetado.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de documentos en inglés y coreano: el modelo puede asignar una categoría o decisión a textos de hasta 16.384 tokens, adecuado para triaje de tickets, moderación o enrutado de consultas.
- Filtrado y enrutado en pipelines de atención al cliente: al ser un modelo de decisión, se usa para elegir entre opciones predefinidas (departamento, prioridad, intención) antes de invocar un modelo generativo.
- Evaluación de opciones en sistemas de recomendación o selección: su naturaleza de "decision-model" permite puntuar alternativas permitidas con distribuciones comparables a BF16 (KL 0,00939).
- Despliegue en infraestructura Tenstorrent: ejecución en TT-QuietBox 2 con Blackhole, con 18,39 tok/s de decode en 1 chip y hasta 48,42 tok/s sostenidos en 4 chips, útil en entornos con restricciones energéticas (4,116 J/tok en 1 chip).
- Procesamiento por lotes en contexto largo: prefill de 972,41 tok/s (1 chip) a 2.094,75 tok/s (4 chips) en pp512, adecuado para clasificar documentos extensos.
- Validación y reproducción de cuantización: el flujo de desempaquetado a BF16 permite auditar la pérdida de fidelidad frente al modelo base en entornos de investigación.

## Benchmarks y rendimiento

Fidelidad de cuantización (KL medio frente a BF16, 44 registros / 55 preguntas, 152 a 16.384 tokens):

| Carpeta | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---:|---:|
| `bfp4-packed/` | 23,371 | 0,00939 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está empaquetado para NPUs Tenstorrent y ocupa 23,371 GB en disco en formato `bfp4-packed/`.
- GPU/NPU recomendadas: Tenstorrent Wormhole y Blackhole; los datos medidos corresponden a Blackhole p300c en TT-QuietBox 2 (1, 2 y 4 chips).
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en GPUs de datacenter (A100, H100).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga vía `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: prefill pp512 de 972,41 a 2.094,75 tok/s y decode de 18,39 a 48,42 tok/s según número de chips; consumo de 77,6 a 271,3 W y 4,116 a 5,602 J/tok.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | Clasificación/decisiones cuantizado BFP para Tensix | no disponible (probado hasta 16.384 tokens) | Apache 2.0 | Hugging Face, 61 descargas |
| Cloudflare/clef (base) | Clasificación/decisiones, arquitectura DeltaNet + atención | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de clef | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación/decisión, no un modelo generativo general: no debe usarse para generación libre de texto.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La cuantización introduce pérdida de fidelidad (KL medio 0,00939 frente a BF16); para tareas sensibles conviene validar con el modelo base.
- Dependencia estricta del ecosistema Tenstorrent (`tt-metal`, `ttnn`, versiones concretas de `tensix-runner` y `tensix-kernels`); no es portable a GPU sin desempaquetar a BF16.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio requiere `trust_remote_code`/código personalizado (`custom-code`), lo que implica revisar el código antes de ejecutarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
