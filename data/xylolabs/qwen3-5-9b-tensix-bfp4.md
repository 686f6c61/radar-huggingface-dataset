# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tensix-BFP4 es una cuantización empaquetada del modelo multimodal Qwen/Qwen3.5-9B, preparada por Xylolabs para ejecutarse sobre el acelerador Tensix de Tenstorrent (arquitectura Blackhole, TT-QuietBox 2). El modelo conserva la tarea image-text-to-text del original y reduce el peso de los bloques de atención, DeltaNet y MLP a formatos de bloque en coma flotante `bfloat4_b` o `bfloat8_b`, manteniendo el resto en BF16/FP32 y almacenando los tensores en mosaicos (tiles) nativos de Tensix.

La relevancia de esta ficha radica en que no es un checkpoint estándar de transformers: los pesos están empaquetados para el runtime `tensix-runner` de Xylolabs, lo que lo convierte en una pieza específica para despliegue en hardware Tenstorrent y no para GPU convencional. El repositorio ocupa 16,7 GB y ofrece dos variantes empaquetadas (`bfp4-packed/` y `bfp8-packed/`), con métricas de degradación KL y de rendimiento en chips Blackhole p300c.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente y no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con DeltaNet (según los bloques cuantizados indicados: atención, DeltaNet y MLP); arquitectura exacta del base no disponible |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; el nombre indica 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` y `bfloat8_b` en atención, DeltaNet y MLP; resto en BF16/FP32 |
| Idiomas soportados | No disponible (la evaluación KL cubre posiciones en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal image-text-to-text. La cuantización aplicada por Xylolabs afecta a los bloques de atención, DeltaNet y MLP, que se almacenan en formatos de bloque en coma flotante propios de Tensix (`bfloat4_b` para 4 bits y `bfloat8_b` para 8 bits), mientras que el resto de parámetros permanecen en BF16/FP32. Los pesos se organizan en mosaicos Tensix en lugar de tensores convencionales, por lo que requieren el runtime `tensix-runner` (versión >= ce67aea) y la librería `tensix-bfp-gptq` para desempaquetar.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La evaluación de la cuantización se realizó con una métrica de divergencia KL sobre 16.312 posiciones en inglés y coreano (plantilla plana y de chat): 0,03473 para la variante `bfp4-packed` y 0,00074 para `bfp8-packed`, lo que indica que la variante de 8 bits introduce una degradación muy inferior.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline image-text-to-text del modelo base).
- Procesamiento de imagen y texto combinados, heredado de Qwen3.5-9B.
- Razonamiento multimodal y respuesta a preguntas sobre imágenes.
- Capacidad multilingüe parcial documentada en la evaluación (inglés y coreano); el resto de idiomas no está especificado.
- Ejecución optimizada en hardware Tenstorrent Tensix con decodificación de texto trazada (traced text decode).
- Soporte de modo MTP (multi-token prediction) desactivado por defecto en las pruebas reportadas.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo está empaquetado específicamente para chips Blackhole (TT-QuietBox 2), por lo que su uso principal es ejecutar Qwen3.5-9B en aceleradores Tensix con el runtime `tensix-runner`, aprovechando los formatos `bfloat4_b`/`bfloat8_b` para reducir huella de memoria.
- Despliegue en entornos con restricciones de consumo energético: las métricas reportadas (74,3 W y 1,214 J/token en `bfp4-packed` con 1 chip) lo hacen adecuado para cargas de inferencia donde el consumo por token es un criterio de diseño.
- Evaluación de cuantización de bloque en coma flotante: investigadores que comparan `bfloat4_b` frente a `bfloat8_b` pueden usar las dos carpetas del repositorio para medir el compromiso entre tamaño (9,374 GB frente a 12,833 GB) y divergencia KL (0,03473 frente a 0,00074).
- Servicio de preguntas y respuestas sobre imágenes en un pipeline de chat: el pipeline image-text-to-text permite atender consultas visuales en conversaciones multirronda, siempre que el contexto lo permita (longitud no especificada).
- Prototipado de aplicaciones de visión y lenguaje en placas TT-QuietBox 2: con escalado de tensor paralelo TP2 y TP4 documentado (hasta 5.667,33 tokens/s de prefill en `bfp4-packed` con 4 chips), es viable para pruebas de carga y validación de rendimiento.
- Integración en flujos de investigación sobre hardware abierto: al ser un proyecto comunitario con licencia Apache 2.0 y scripts de desempaquetado a BF16, permite reproducir y auditar el proceso de cuantización en entornos de laboratorio.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, ttnn 0.83.0, `tensix-runner ce67aea`, paridad greedy 32/32):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| bfp4-packed | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| bfp4-packed | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| bfp8-packed | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| bfp8-packed | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| bfp8-packed | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Calidad de cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed | bfloat4_b en atención, DeltaNet y MLP | 9,374 | 0,03473 |
| bfp8-packed | bfloat8_b en atención, DeltaNet y MLP | 12,833 | 0,00074 |

La KL se calcula sobre 16.312 posiciones en inglés y coreano (plantilla plana y de chat). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No está pensado para GPU convencional: los pesos están empaquetados como tiles Tensix.
- Memoria: los pesos empaquetados ocupan 9,374 GB (`bfp4-packed`) y 12,833 GB (`bfp8-packed`); el repositorio completo mide 16,7 GB.
- Escalado: soporta tensor paralelo TP2 y TP4 con 2 y 4 chips respectivamente, según las tablas de rendimiento.
- Consumo: 74,3 W (1 chip, bfp4), 131,5 W (TP2), 202,3 W (TP4) en las pruebas reportadas.
- Despliegue: requiere `tensix-runner` (>= ce67aea) y, para desempaquetar a BF16, `tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (por ejemplo, 60,48 tok/s de generación en 1 chip con `bfp4-packed` y 124,11 tok/s con TP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tensix-BFP4 | ~9B (nombre; recuento no verificado) | No disponible | Tiles Tensix bfloat4_b/bfloat8_b | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B (nombre) | No disponible | Safetensors estándar | Apache 2.0 | Hugging Face |
| bfp8-packed (misma familia) | ~9B | No disponible | Tiles Tensix bfloat8_b | Apache 2.0 | Incluido en el mismo repo |

No se dispone de datos de modelos comparables de otros fabricantes o de cuantizaciones alternativas (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos están empaquetados para Tensix; no son directamente utilizables en GPU sin desempaquetar a BF16 con las herramientas de Xylolabs.
- La variante `bfp4-packed` introduce una divergencia KL media de 0,03473, notablemente superior a la de `bfp8-packed` (0,00074); para tareas sensibles a la precisión conviene evaluar la de 8 bits.
- La evaluación de calidad se limita a inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no disponible, lo que impide garantizar ventanas largas en producción.
- No se documenta soporte de tool calling, function calling ni agentes; no asumir estas capacidades.
- El proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son de Tenstorrent.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 9B procede únicamente del nombre del modelo.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero deben respetarse las obligaciones de atribución y el archivo NOTICE con los cambios.
- Riesgo de alucinación propio de los modelos de lenguaje; no hay datos específicos de evaluación de fidelidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
