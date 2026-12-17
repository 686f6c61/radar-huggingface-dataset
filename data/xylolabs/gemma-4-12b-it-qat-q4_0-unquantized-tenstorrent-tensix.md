# Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Exportación cuantizada y empaquetada en tiles de `google/gemma-4-12B-it-qat-q4_0-unquantized` para aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole), publicada por Xylolabs. El repositorio no es un modelo nuevo, sino un formato de despliegue específico: pesos en block floating point (`bfloat4_b` y `bfloat8_b`) dispuestos en tiles Tensix para ser consumidos por `tensix-runner` y el stack `tt-metal`/`ttnn`. Se ofrece en dos variantes: `bfp4-gateup-packed/` (12,915 GB) y `bfp8-packed/` (15,747 GB).

El modelo base es un Gemma 4 de 12B parámetros en versión instruct, con pipeline `any-to-any` (entrada/salida multimodal: texto, visión y audio, según los pesos en `bf16` que se conservan para head, visión y audio). El interés práctico está en que permite ejecutar un modelo de 12B en hardware Tenstorrent con consumo de 81,6 W en un solo chip y 38,85 tok/s en decodificación, con una degradación de calidad medida (KL medio 0,03348 y top-1 92,88 % en la variante bfp4).

La relevancia es acotada: es un proyecto comunitario independiente, no afiliado a Tenstorrent, con 0 descargas y 0 likes en el momento de la consulta, y requiere una versión concreta de `tensix-runner` (`e4361257` o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), multimodal any-to-any; pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | 12B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP gate/up en la variante bfp4), `bfloat8_b` (atención y MLP down), `bf16` (head, visión, audio y resto) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-gateup-packed/`, `bfp8-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it-qat-q4_0-unquantized`, es decir, un Gemma 4 de 12B parámetros ajustado con instrucciones y entrenado con quantisation-aware training (QAT) a q4_0. Sobre esa base, Xylolabs aplica una exportación a block floating point para Tensix: los pesos de las capas MLP gate/up se convierten a `bfloat4_b`, la atención y el MLP down a `bfloat8_b`, y se mantienen en `bf16` la cabeza de salida, los módulos de visión y audio y el resto de componentes. Los tensores se reorganizan en tiles Tensix para su carga directa por `ttnn` y `tt-forge`.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable del repositorio es el propio formato de empaquetado: permite ejecutar el modelo en NPUs Tenstorrent con cuantización de 4 y 8 bits en block floating point, con métricas de fidelidad frente a `transformers` (KL medio y top-1 sobre 8.048 posiciones de chat en inglés y coreano, extraídas de WikiText-2 test y Wikipedia en coreano). En la variante bfp4 se reporta KL 0,03348 y top-1 92,88 %; en bfp8, KL 0,00149 (top-1 no reportado).

## Capacidades

- Generación de texto y conversación multi-turno en inglés y coreano (idiomas declarados en la model card).
- Pipeline `any-to-any`: los pesos de visión y audio se conservan en `bf16`, lo que indica soporte multimodal de entrada (imagen y audio) además de texto.
- Razonamiento y generación de código: heredados del modelo base Gemma 4 12B instruct; no se detallan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner`, con soporte de paralelismo de tensor (TP2 y TP4) en Blackhole p300c.
- Desempaquetado a `bf16` para uso fuera de Tenstorrent mediante `tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia local en NPUs Tenstorrent: despliegue de un modelo de 12B en un Blackhole p300c (TT-QuietBox 2) con 81,6 W de consumo y 38,85 tok/s en decodificación, adecuado para entornos con restricciones de potencia y sin GPU.
- Servicio de chat en inglés y coreano: el modelo está ajustado para instrucciones y cubre ambos idiomas; la ventana de contexto no está documentada, por lo que conviene validar la longitud efectiva antes de producción.
- Evaluación de cuantización en hardware: comparar las variantes `bfp4-gateup-packed/` y `bfp8-packed/` con las métricas KL y top-1 publicadas para decidir el compromiso entre tamaño (12,915 GB frente a 15,747 GB) y fidelidad.
- Escalado con paralelismo de tensor: en TP2 se alcanzan 57,60 tok/s y en TP4 69,97 tok/s en tg128 d0, útil para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Procesamiento multimodal de entrada: al conservar visión y audio en `bf16`, el modelo puede recibir imágenes y audio además de texto, aunque no se documentan detalles de rendimiento en esas modalidades.
- Integración en pipelines de investigación con `transformers`: el repositorio declara `library_name: transformers` y `endpoints_compatible`, y los pesos pueden desempaquetarse a `bf16` para inspección o ajuste fino posterior.
- Prototipado de aplicaciones de bajo consumo: con 2,045 J/token en un solo chip, es adecuado para prototipos en entornos con presupuesto energético estricto.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-gateup-packed/` | 1 | 2.173 | 38,85 | 36,67 | 81,6 | 2,045 |
| `bfp4-gateup-packed/` | 2 (TP2) | 3.101 | 57,60 | 54,45 | 142,3 | 2,290 |
| `bfp4-gateup-packed/` | 4 (TP4) | 4.541 | 69,97 | 67,28 | 245,7 | 3,128 |
| `bfp8-packed/` | 1 | 2.016 | 32,48 | 30,99 | 82,5 | 2,493 |

Fidelidad frente a `transformers` (8.048 posiciones de chat en inglés y coreano, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---:|---:|---:|
| `bfp4-gateup-packed/` | 12,915 | 0,03348 | 92,88 |
| `bfp8-packed/` | 15,747 | 0,00149 | no disponible |

Coincidencia de tokens en 1 chip: 32/32 para `bfp8-packed/`; para `bfp4-gateup-packed/`, 30+2/32 en 1 chip y 31+1/32 en TP2/TP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). No está pensado para GPU NVIDIA ni para CPU convencional sin desempaquetar a `bf16`.
- Tamaño en disco: 12,915 GB (`bfp4-gateup-packed/`) y 15,747 GB (`bfp8-packed/`); el repositorio completo ocupa 24,5 GB.
- Memoria por chip: no disponible de forma explícita; el tamaño de cada carpeta indica el requisito agregado para 1 chip.
- Escalado: hasta 4 chips en TP4 (Blackhole p300c, TT-QuietBox 2).
- Consumo: 81,6 W en 1 chip con `bfp4-gateup-packed/`; 245,7 W en TP4.
- Despliegue: `tensix-runner` (versión `e4361257` o superior), stack `tt-metal`/`ttnn` 0.83.0 y `tt-forge`. Descarga con `hf download` incluyendo la carpeta deseada.
- Desempaquetado: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para obtener pesos `bf16`.
- Latencia y throughput: ver tabla de benchmarks (38,85 tok/s en 1 chip, 69,97 tok/s en TP4, 2.173-4.541 tok/s en pp512).
- No cabe en GPU de consumo: el formato está empaquetado para Tensix y requiere el runtime correspondiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix (`bfp4-gateup-packed/`) | 12B | no disponible | 38,85 tok/s (1 chip Blackhole), KL 0,03348, top-1 92,88 % | apache-2.0 | Hugging Face, 0 descargas |
| Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix (`bfp8-packed/`) | 12B | no disponible | 32,48 tok/s (1 chip Blackhole), KL 0,00149 | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it-qat-q4_0-unquantized (modelo base) | 12B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de 12B en formato GGUF para GPU/CPU | 12B | no disponible | no disponible | variable | amplia disponibilidad |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Dependencia estricta de hardware y software: requiere NPU Tensix y `tensix-runner` `e4361257` o superior; no es ejecutable en GPU NVIDIA, AMD ni CPU sin desempaquetar a `bf16`.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- La variante `bfp4-gateup-packed/` introduce una degradación medible (KL 0,03348, top-1 92,88 %, 30+2/32 tokens coincidentes en 1 chip); para aplicaciones sensibles a fidelidad conviene usar `bfp8-packed/`.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en este repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no documentada: hay que verificarla empíricamente antes de usar en producción.
- Licencia Apache 2.0 en este repositorio, pero la licencia y condiciones del modelo base `google/gemma-4-12B-it-qat-q4_0-unquantized` no se detallan; conviene revisar los términos de Gemma antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: ecosistema de usuarios y soporte muy limitado.
- Los cambios respecto al modelo base se listan en `NOTICE`; es recomendable revisarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Aviso de cambios: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/NOTICE
