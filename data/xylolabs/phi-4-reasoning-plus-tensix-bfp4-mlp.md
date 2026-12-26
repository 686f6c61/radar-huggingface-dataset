# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning-plus publicada por Xylolabs, empaquetada en tiles Tensix con formato block floating point (BFP4) para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante la librería `tensix-runner`. El modelo base es un modelo de razonamiento en inglés de Microsoft; esta versión mantiene la arquitectura y el conocimiento del original, pero reduce el espacio de almacenamiento cuantizando las capas MLP a `bfloat4_b`, las capas de atención a `bfloat8_b` y dejando el resto de pesos en `bf16`.

El repositorio ocupa 11,0 GB en formato empaquetado (`bfp4-packed/`) y se distribuye con licencia MIT, la misma del modelo original. Se publica como un paquete de inferencia orientado a hardware específico: no es un checkpoint genérico para GPUs convencionales, sino un artefacto pensado para cargarse directamente en Tenstorrent Tensix a través de `tensix-runner` y las herramientas de `tensix-bfp-gptq`.

La relevancia de esta ficha radica en dos puntos: permite ejecutar un modelo de razonamiento de gran tamaño con cuantización de 4 bits por bloque en NPUs de Tenstorrent, y ofrece métricas de rendimiento medidas en TT-QuietBox 2 (Blackhole) con distintos números de chips, así como la degradación de calidad frente a la versión BF16 medida en KL divergence.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-reasoning-plus de Microsoft); pesos empaquetados en tiles Tensix con block floating point |
| Parámetros totales | No disponible en la información proporcionada (el modelo base corresponde a la familia Phi-4; el recuento no está verificado en el repo) |
| Parámetros activos | No aplicable (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLP en `bfloat4_b` (BFP4), atención en `bfloat8_b` (BFP8), resto de pesos en `bf16` |
| Idiomas soportados | Inglés (`en`); los benchmarks de KL se calculan también sobre texto de referencia en coreano |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); desempaquetables a `bf16` con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia Phi-4-reasoning-plus de Microsoft, un transformer decoder-only orientado a razonamiento de varios pasos. Xylolabs no reentrena el modelo: transforma los pesos originales en tiles Tensix y aplica una cuantización selectiva por capa. Las MLP se cuantizan a `bfloat4_b` (block floating point de 4 bits) y las proyecciones de atención a `bfloat8_b` (8 bits), mientras que el resto de pesos permanece en `bf16`. El resultado se organiza en dos carpetas: `bfp4-packed/` (11,042 GB) y la versión desempaquetada a BF16 que se puede generar con la herramienta `tensix-bfp-gptq`.

La calidad de la cuantización se evalúa respecto a la versión BF16 del modelo base con divergencia KL sobre 14.528 posiciones de texto de referencia en inglés y coreano. La media de KL para `bfp4-packed/` es 0,02118. No hay información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos, heredados del modelo base Phi-4-reasoning-plus.
- Ejecución nativa de inferencia en NPUs Tenstorrent Tensix (Wormhole y Blackhole) con `tensix-runner`.
- Desempaquetado de tiles BFP4/BFP8 a `bf16` mediante `tensix-bfp-gptq` para inspección o procesamiento posterior.
- Compatibilidad con decodificación en modo traced; la model card indica que la decodificación greedy-32 coincide con la implementación en transformers (32/32) con PCC ≥ 0,999993 por capa.
- Soporte de paralelismo de tensor (TP2 y TP4) para repartir el modelo entre 2 y 4 chips, con el aumento de throughput correspondiente.
- Modelo solo texto y en inglés; no hay evidencia en la información disponible de soporte de tool calling, agentes, visión o audio.

## Casos de uso

- Inferencia en NPUs de Tenstorrent: el paquete está diseñado para cargarse directamente en TT-QuietBox 2 u otros sistemas con Wormhole/Blackhole mediante `tensix-runner`, evitando conversiones adicionales.
- Investigación sobre cuantización BFP4/BFP8: la métrica KL (0,02118 frente a BF16) permite comparar la degradación de calidad de esta cuantización con otras estrategias de compresión.
- Despliegue multi-chip con paralelismo de tensor: en configuraciones de 2 o 4 chips el throughput de decodificación sube de 41,10 tok/s a 68,55 y 79,44 tok/s respectivamente, lo que interesa para servicios que necesitan más tasa de generación.
- Evaluación de hardware energético: los datos de potencia (85,5 W a 1 chip; 263,4 W a 4 chips) y energía por token (1,951 a 3,122 J/tok) permiten estimar costes operativos de un despliegue en Blackhole.
- Prototipos de razonamiento en IA abierta: el modelo base Phi-4-reasoning-plus está orientado a problemas de matemáticas, código y razonamiento; esta versión permite validar esas capacidades en un entorno de hardware alternativo.
- Integración en pipelines de investigación sobre cuantización: la carpeta desempaquetada a BF16 permite comparar directamente los resultados de `tensix-runner` con la referencia de transformers en tareas concretas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode traced sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad frente al modelo BF16:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,02118 |
| Posiciones de evaluación | 14.528 (inglés y coreano) |
| Coincidencia greedy-32 | 32/32 |
| PCC por capa | ≥ 0,999993 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Aceleradores soportados: Tenstorrent Tensix en Wormhole y Blackhole; los datos de rendimiento corresponden a Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W).
- Tamaño del artefacto: 11,0 GB en el repositorio (`bfp4-packed/`), con las capas MLP en 4 bits y atención en 8 bits.
- Configuración mínima: 1 chip Blackhole (prefill 2.360,40 tok/s, decode 41,10 tok/s, 85,5 W).
- Escalado: 2 y 4 chips con paralelismo de tensor (TP2 y TP4), con throughput de decode de 68,55 y 79,44 tok/s respectivamente.
- No es un paquete para GPUs convencionales (CUDA o ROCm); no se indican requisitos de VRAM para GPUs en la información disponible.
- Software: `tensix-runner` (fuentes del 2026-12-15 para 1 chip y del 2026-12-16 para TP2/TP4), `tensix-kernels` (fuente del 2026-12-14) y TT-NN 0.83.0.
- Flujo de despliegue: descarga de `bfp4-packed/*` con `hf download`, ejecución con `tensix-runner run ... --kernels /ruta/a/tensix-kernels`, y desempaquetado opcional a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: los valores de la tabla anterior son las únicas cifras de rendimiento publicadas; no se ha informado de primer token (TTFT) aparte del prefill medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP | No disponible (hereda el tamaño del modelo base) | No disponible | BFP4 MLP + BFP8 atención + BF16 resto | Sí (modelo de razonamiento) | MIT | Hugging Face + tensix-runner; solo NPU Tenstorrent |
| microsoft/Phi-4-reasoning-plus | No disponible en la información proporcionada | No disponible | BF16 | Sí | MIT | Hugging Face; transformers y GPUs convencionales |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | No disponible | No disponible | Tiles Tensix (versión comunitaria) | Sí | MIT | Hugging Face; tensix-runner |

No se dispone de datos suficientes en la información proporcionada para comparar rendimientos de benchmark con modelos de terceros; la comparación con las dos variantes anteriores es estructural y de empaquetado.

## Limitaciones y advertencias

- La cuantización a BFP4/BFP8 introduce degradación de calidad frente a BF16; la KL media medida es 0,02118 sobre inglés y coreano, pero no se han publicado métricas por tarea.
- El paquete está atado a Tensix/TT-NN: no se puede usar en GPUs CUDA o ROCm sin conversión previa, y no se ofrece una versión para hardware genérico.
- El modelo base está publicado en inglés; no hay soporte declarado de otros idiomas, aunque los evaluadores de KL usen coreano como referencia.
- No hay información sobre el número de parámetros, longitud de contexto ni sesgos del modelo base en la documentación disponible.
- Riesgo de alucinación presente como en cualquier modelo de razonamiento; los benchmarks de coincidencia (32/32, PCC ≥ 0,999993) solo validan fidelidad numérica frente a BF16, no veracidad de contenidos.
- Es un proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los datos de rendimiento provienen de configuraciones concretas (batch 1, decode traced sin MTP, fuentes fechadas en diciembre de 2026); otras configuraciones pueden dar cifras distintas.
- La licencia MIT del modelo base permite uso comercial, pero conviene revisar la licencia del original y los avisos de modificación en `NOTICE` del repo antes de desplegar en producción.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Versión comunitaria relacionada: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
