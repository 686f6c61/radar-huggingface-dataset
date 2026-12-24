# Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` es una exportación empaquetada en tiles `bfloat8_b` del modelo `google/gemma-4-E4B-it-qat-q4_0-unquantized`, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., que adapta el formato de pesos del modelo base a la disposición de tiles que exige el stack `tt-metal`/`ttnn` a través de `tensix-runner`.

El modelo base es Gemma 4 E4B instruction-tuned, un modelo multimodal de tipo any-to-any (texto, imagen y audio) en la familia E4B, sometido a QAT con cuantización q4_0 y distribuido sin cuantizar aguas abajo para permitir reconversiones. Esta variante concreta aplica cuantización en bloque de punto flotante (`bfloat8_b`) únicamente a los pesos de atención y MLP, manteniendo cabeza, embeddings, audio, visión y el resto en `bf16`.

Su relevancia actual radica en que permite desplegar un modelo multimodal de 4B efectivos sobre aceleradores Tenstorrent con un impacto mínimo en calidad: 98,41 % de acuerdo top-1 y KL medio de 0,0014 frente al modelo de referencia, con coincidencia exacta en 32/32 tokens greedy respecto a `transformers` en configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (base Gemma 4 E4B instruct); disposición de pesos en tiles Tensix |
| Parametros totales | No disponible (familia E4B; el repo ocupa 12,3 GB) |
| Parametros activos | No disponible (etiqueta E4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` en bloque (atención y MLP); `bf16` en cabeza, embeddings, audio, visión y resto de capas |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles `bfp8-packed` (empaquetado propio, desempaquetable a `bf16`); safetensors en tags; librería `transformers` |
| Tamaño del repo | 12,3 GB |
| Carpeta principal | `bfp8-packed/` (12,268 GB) |
| Modelo base | `google/gemma-4-E4B-it-qat-q4_0-unquantized` |
| Pipeline | any-to-any |
| Runtime requerido | `tensix-runner` v0.2.0 o superior; `ttnn 0.83.0` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B en versión instruct (it), con soporte multimodal de entrada y salida (texto, imagen, audio) según el pipeline `any-to-any`. El modelo base pasó por entrenamiento con cuantización consciente (QAT) en formato q4_0, y se publicó en la variante `unquantized` para permitir re-cuantizaciones o conversiones específicas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha es la exportación específica para Tenstorrent Tensix: los pesos de atención y MLP se convierten a `bfloat8_b` y se empaquetan en tiles (block-floating-point), mientras que las capas sensibles (cabeza, embeddings, torres de visión y audio) permanecen en `bf16` para preservar la distribución de activaciones multimodales. El pipeline de conversión y desempaquetado proviene del repositorio `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`), y la ejecución se realiza mediante `tensix-runner` sobre `tt-metal`/`ttnn`. La inferencia puede lanzarse en modo trazado (`--kernels`) y con paralelismo tensorial (TP1, TP2, TP4 con `FABRIC_1D_RING`).

## Capacidades

- Generación de texto multimodal de tipo any-to-any según el pipeline declarado (entrada y salida de texto, y soporte de imagen y audio en `tensix-runner` v0.2.0 o superior).
- Procesamiento de imagen (`--image`) y audio (`--audio`) en Blackhole.
- Razonamiento, diálogo multi-turno y asistencia instruccional (variante instruct-it del modelo base).
- Multilingüe limitado: inglés y coreano.
- Ejecución determinista en NPU con paridad frente a `transformers`: 32/32 tokens greedy coincidentes en 1, 2 y 4 chips.
- Inferencia de baja latencia en decodificación (hasta 60,84 tok/s sostenidos en 1 chip Blackhole p300c).
- Escalado por chips con paralelismo tensorial (TP2, TP4).

Nota: no se documentan en la información disponible capacidades específicas de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistencia conversacional de baja latencia en el borde: el modelo puede gestionar diálogos multi-turno en inglés o coreano sobre NPUs Blackhole a 60 tok/s sostenidos por chip, lo que permite respuestas interactivas con 66 W de consumo por dispositivo.
- Inferencia multimodal local (imagen + texto): usando `--image` con `tensix-runner` v0.2.0 o superior, el modelo atiende tareas de descripción de imagen o VQA en entornos donde no se desea enviar datos a la nube.
- Procesamiento de audio en el dispositivo (`--audio`): transcripción o análisis de clips de audio en cargas de trabajo embebidas o de borde con presupuesto energético reducido (1,088 J/token en configuración de 1 chip).
- Servicio de inferencia en infraestructura Tenstorrent: desplegado con TP2 o TP4 sobre TT-QuietBox 2 (hasta 78,44 tok/s sostenidos), adecuado para endpoints internos de generación en entornos con parque de NPUs Tenstorrent.
- Evaluación de calidad y regresión de cuantización: al mantener la coincidencia 32/32 tokens greedy con `transformers` y un KL medio de 0,0014, sirve como base para audits de cuantización en pipelines de modelos Gemma 4.
- Prototipado de modelos any-to-any en entornos de investigación: la carpeta `bfp8-packed/` puede desempaquetarse a `bf16` mediante `tensix_bfp.packed unpack`, permitiendo reutilizar los pesos en otros experimentos.
- Despliegue en servidores con restricción de consumo eléctrico: la combinación de 66,2 W y 1,088 J/token en Blackhole p300c permite inferencia continua con coste energético medible y bajo.
- Integración en aplicaciones multilingües inglés-coreano: traducción y asistencia en esos dos idiomas soportados de forma nativa sin modelos auxiliares.

## Benchmarks y rendimiento

Calidad frente al modelo base `google/gemma-4-E4B-it-qat-q4_0-unquantized` (carpeta única `bfp8-packed/`):

| Metrica | Valor |
|---|---|
| KL medio | 0,0014 |
| Acuerdo top-1 | 98,41 % |
| Paridad greedy con `transformers` | 32/32 tokens en 1, 2 y 4 chips |
| PCC mínimo por capa | >= 0,999945 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3.074,91 | 53,77 | 52,63 | 60,84 | 66,2 | 1,088 |
| 2 | 4.235,38 | 69,97 | 68,20 | 78,44 | 112,8 | 1,438 |
| 4 | 2.866,94 | 68,26 | 68,15 | 77,82 | 191,4 | 2,460 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole), con imagen y audio disponibles en Blackhole mediante `tensix-runner` v0.2.0 o superior.
- Memoria: el repositorio ocupa 12,3 GB y la carpeta `bfp8-packed/` 12,268 GB; no se detalla la VRAM/RAM exacta necesaria por chip, pero cada configuración implica cargar la totalidad de los pesos particionados entre los chips usados (1, 2 o 4).
- GPU convencionales (A100, H100, RTX 4090): no aplica, este formato está empaquetado en tiles Tensix y no es directamente ejecutable en CUDA; sería necesario desempaquetar a `bf16` para volver a `transformers`.
- Opciones de despliegue: `tensix-runner` (CLI), con soporte TP1/TP2/TP4 y `FABRIC_1D_RING`; el desempaquetado a `bf16` se hace con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: decodificación de 53,77-69,97 tok/s (tg128 d0) y prefill de 2.866-4.235 tok/s (pp512) según el número de chips; energía de 1,088 a 2,460 J/token.
- Máquina de referencia: TT-QuietBox 2 con chips Blackhole p300c a 180 W TDP.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Xylolabs, bfp8-packed) | Tensix tiles `bfloat8_b`/`bf16` | Tenstorrent Blackhole/Wormhole | No disponible | Apache 2.0 | Paridad 98,41 % top-1 frente al base |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | Pesos no cuantizados (safetensors) | GPU/CPU con `transformers` | No disponible | No disponible en la información | Modelo base de referencia |
| Otras exportaciones Tensix de Gemma 4 | No disponible | Tenstorrent | No disponible | No disponible | No documentadas en la información |

No hay datos suficientes para comparar frente a alternativas de la misma categoría en el resto de dimensiones (parámetros, benchmarks de tarea).

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y coreano; el rendimiento en castellano no está garantizado.
- El formato Tensix empaquetado no es portable a GPU/CPU sin desempaquetar a `bf16` con la herramienta de `tensix-bfp-gptq`.
- No es un proyecto oficial de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El modelo base está marcado como `quantized` respecto a `google/gemma-4-E4B-it-qat-q4_0-unquantized`, por lo que la acumulación de cuantizaciones (QAT q4_0 → bf16 → bfloat8_b) puede introducir derivas menores en tareas sensibles, si bien las métricas reportadas (KL 0,0014, top-1 98,41 %) son muy bajas.
- Riesgo de alucinación habitual en modelos de 4B efectivos en instrucción; no se han publicado evaluaciones de safety.
- Licencia Apache 2.0 permite uso comercial, pero el `NOTICE` debe revisarse al redistribuir; las condiciones de la licencia del modelo base no se detallan en la información disponible.
- El tamaño del repositorio (12,3 GB) hace que la descarga requiera `--include "bfp8-packed/*"` si solo se necesita la carpeta de inferencia.
- La calidad de imagen y audio en Tensix depende de `tensix-runner` v0.2.0 o superior; versiones anteriores no las soportan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Runtime Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
