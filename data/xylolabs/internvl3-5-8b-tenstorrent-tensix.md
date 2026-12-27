# Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix

## Resumen

Este repositorio contiene el backbone de texto cuantizado de InternVL3.5-8B, empaquetado en formato de tiles Tensix (BFP4) para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo desarrolla Xylolabs, un proyecto comunitario independiente, y se apoya en las herramientas tt-metal y TT-NN para ejecutar el modelo sobre hardware de Tenstorrent. Se trata de una cuantización a bloque de tipo block floating point con atención y capas MLP en `bfloat4_b` y el resto en `bf16`, lo que reduce el peso empaquetado a 6,409 GB.

La relevancia de esta conversión radica en que demuestra la viabilidad de ejecutar modelos de 8 mil millones de parámetros sobre NPUs Tensix no orientados tradicionalmente a LLM, con métricas de rendimiento y calidad de cuantización publicadas: desviación KL media de 0,04864 frente a BF16 sobre 15.976 posiciones en inglés y coreano, y coincidencia greedy 32/32 con transformers en configuraciones de 1, 2 y 4 chips.

Al estar basado en InternVL3.5-8B (sobre Qwen3), hereda una ventana de contexto amplia y soporte multilingüe, aunque esta publicación cubre únicamente el componente textual del modelo original, no la rama de visión. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone de texto de InternVL3.5-8B, basado en Qwen3) |
| Parametros totales | 8B (según el nombre y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atención y MLP) con `bf16` en las capas restantes; KL media 0,04864 frente a BF16 |
| Idiomas soportados | Multilingüe (KL evaluada sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas empaquetadas `text-bfp4-packed/` en tiles Tensix, con opción de desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base, InternVL3.5-8B, es un transformer decoder-only desarrollado por OpenGVLab construido sobre Qwen3. Esta ficha distribuye únicamente su backbone textual, cuantizado con una técnica de block floating point (BFP4) implementada en el repositorio `tensix-bfp-gptq`. Las matrices de atención y las capas MLP se almacenan en `bfloat4_b` y el resto de parámetros permanecen en `bf16`, todo ello empaquetado en tiles pensados para las unidades Tensix de Tenstorrent. No se publican datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) ni sobre el proceso de cuantización más allá del resultado de la KL.

La innovación técnica principal no reside en la arquitectura del modelo, sino en el empaquetado y el flujo de ejecución sobre NPUs Tensix: los pesos se organizan en tiles Tensix compatibles con la cadena de herramientas TT-NN/tt-metal, y se ejecutan mediante la herramienta `tensix-runner`. La cuantización BFP4 permite rebajar el tamaño y parece preservar la calidad de salida, dado que la coincidencia greedy 32/32 con la versión de referencia en transformers se mantiene en 1, 2 y 4 chips con una correlación de Pearson mínima por capa superior a 0,999993.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas, con calidad evaluada frente a BF16 en inglés y coreano (KL media 0,04864).
- Razonamiento y generación de código heredados de Qwen3, en la medida en que el backbone cuantizado los preserve.
- Soporte de conversación con plantillas de chat (la KL se mide también sobre salidas con plantilla de chat).
- Capacidades multilingües según la etiqueta `multilingual` del modelo original.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole, con escalado en paralelo de tensor a 1, 2 y 4 chips.
- Desempaquetado de los pesos BFP4 a BF16 para inspección o uso alternativo con `tensix-bfp-gptq`.
- Flujo de arranque asistido por agente: el autor publica un prompt para que un agente de código ejecute el modelo con `tensix-runner`.

## Casos de uso

- Inferencia sobre hardware Tenstorrent no convencional: investigadores que trabajan con Wormhole o Blackhole pueden desplegar un LLM de 8B en NPUs Tensix sin reentrenar ni recuantizar, usando los tiles empaquetados y `tensix-runner` como runtime.
- Evaluación de técnicas de cuantización BFP4: el repositorio publica la KL frente a BF16 (0,04864) y el script de verificación greedy 32/32, lo que permite reproducir experimentos de cuantización block floating point en hardware real.
- Servicio multilingüe de generación de texto en entornos con restricciones de energía o donde el hardware Tensix esté disponible, aprovechando el consumo medido de 83 W a 1 chip con 83,25 tok/s sostenidos.
- Escalado en paralelo de tensor: equipos con TT-QuietBox 2 pueden pasar de 1 a 2 chips para alcanzar 118–127 tok/s en decodificación y 5.881 tok/s en prefill, útil para cargas interactivas con latencia controlada.
- Pipeline de investigación en visión-lenguaje indirecta: como el backbone textual es reutilizable, puede integrarse en experimentos que necesiten el módulo de lenguaje de InternVL3.5 sobre aceleradores Tensix (la parte de visión no está incluida en este repositorio).
- Validación de despliegues en producción: la coincidencia exacta greedy con transformers permite servir el modelo cuantizado como sustituto de la referencia sin cambios en la lógica de negocio, siempre que el entorno disponga de NPUs Tensix.

## Benchmarks y rendimiento

No se publican resultados de MMLU, HumanEval o GSM8K en la información disponible. Sí se reportan métricas de cuantización y de rendimiento en hardware.

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,04864 (sobre 15.976 posiciones de inglés y coreano) |
| Prefill pp512, 1 chip Blackhole | 4.176,82 tok/s |
| Prefill pp512, 2 chips | 5.881,91 tok/s |
| Prefill pp512, 4 chips | 7.892,06 tok/s |
| Decode tg128, 1 chip | 77,74 tok/s |
| Decode tg128, 2 chips | 118,38 tok/s |
| Decode tg128, 4 chips | 114,95 tok/s |
| Decode d4096, 1 chip | 67,74 tok/s |
| Decode d4096, 2 chips | 101,30 tok/s |
| Decode d4096, 4 chips | 101,45 tok/s |
| Decode sostenido tg, 1 chip | 83,25 tok/s |
| Decode sostenido tg, 2 chips | 127,12 tok/s |
| Decode sostenido tg, 4 chips | 123,49 tok/s |
| Potencia, 1 chip | 83,0 W |
| Potencia, 2 chips | 141,8 W |
| Potencia, 4 chips | 228,6 W |
| Energía por token, 1 chip | 0,997 J/tok |
| Energía por token, 2 chips | 1,115 J/tok |
| Energía por token, 4 chips | 1,852 J/tok |
| Verificación greedy | 32/32 coincidencias con transformers en 1, 2 y 4 chips |
| Correlación Pearson por capa | mínima de 0,999993 |

Estas cifras corresponden a Blackhole p300c con límite de placa de 180 W, batch 1, decode con trazado simple (MTP desactivado) sobre TT-NN 0.83.0, con `FABRIC_1D_RING` en configuraciones TP2 y TP4.

## Requisitos de hardware

- Peso empaquetado: 6,409 GB en `text-bfp4-packed/`, dimensionado para NPUs Tensix (Wormhole y Blackhole).
- GPU o NPU objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c en TT-QuietBox 2 con 1, 2 y 4 chips.
- No está previsto para GPUs de consumo NVIDIA ni AMD; el formato de pesos son tiles Tensix empaquetados y no safetensors estándar hasta que se desempaqueta a BF16.
- Opciones de despliegue: `tensix-runner` como runtime de generación y `tensix-bfp-gptq` para desempaquetar a BF16; no se documenta compatibilidad con vLLM, llama.cpp ni TGI.
- Rendimiento: de 83,25 a 127,12 tok/s en decodificación sostenida según el número de chips, y hasta 7.892 tok/s en prefill pp512 con 4 chips.
- Consumo: 83 W a 1 chip, 141,8 W a 2 chips y 228,6 W a 4 chips; la energía por token crece de 0,997 a 1,852 J/tok al escalar, lo que indica que 1 chip es la configuración más eficiente energéticamente.
- Memoria del host y latencia de arranque: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato principal | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| InternVL3.5-8B-Tenstorrent-Tensix (esta ficha) | 8B | no disponible | Tiles Tensix BFP4 | NPUs Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| OpenGVLab/InternVL3_5-8B (base) | 8B | no disponible | safetensors BF16 | GPU convencionales | Apache 2.0 |
| Otros backbones Qwen3-8B cuantizados (p. ej. GPTQ/AWQ) | 8B | hasta 32K en la familia Qwen3 | GPTQ/AWQ/GGUF | GPU NVIDIA/AMD y CPU | Apache 2.0 |

La comparación se limita a los hechos disponibles: el modelo es una conversión del base sin datos de benchmarks de tareas, por lo que no es posible contrastar rendimiento de MMLU o HumanEval con alternativas. La diferencia operativa principal es el soporte de NPUs Tensix y el formato BFP4 empaquetado, que lo hace inutilizable fuera de ese ecosistema sin desempaquetar.

## Limitaciones y advertencias

- Esta publicación contiene únicamente el backbone textual; no incluye el codificador de visión de InternVL3.5, por lo que no se puede usar para tareas multimodales de imagen.
- La cuantización BFP4 introduce una desviación no nula frente a BF16 (KL media 0,04864); aunque la coincidencia greedy es perfecta en la prueba realizada, no hay evaluación en tareas complejas de razonamiento o código.
- El formato de pesos son tiles Tensix empaquetados; no es directamente cargable por runtimes estándar como vLLM o transformers sin pasar por el desempaquetado a BF16 con `tensix-bfp-gptq`.
- Dependencia fuerte del ecosistema Tenstorrent (TT-NN, tt-metal, `tensix-runner`), con reproducibilidad ligada a versiones concretas de software (TT-NN 0.83.0 y snapshots de 2026-12-14 a 2026-12-18).
- Proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; no hay garantía de soporte ni mantenimiento más allá del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones se documentan en `NOTICE` y conviene revisar los términos de marcas registradas de Tenstorrent al distribuir el modelo.
- Riesgo de alucinación inherente a un modelo de 8B; no hay datos publicados sobre sesgos por idioma o dominio.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni detalles de la longitud de contexto efectiva, por lo que la evaluación para producción debe hacerse por cuenta del integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía del Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/internvl3.5-8b-tenstorrent-tensix/
- Runner de Tenstorrent (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización BFP4 (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
