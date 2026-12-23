# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning-plus preparada por Xylolabs para su ejecución en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original es un modelo de razonamiento de Microsoft, y esta variante redistribuye sus pesos como tiles Tensix empaquetados en el directorio `bfp4-packed/`, con el MLP en formato block floating point de 4 bits (`bfloat4_b`), la atención en `bfloat8_b` y el resto de capas en `bf16`.

La cuantización busca reducir el peso del checkpoint a 11,042 GB empaquetados manteniendo una divergencia KL media de 0,02118 frente al modelo en BF16, medida sobre 14.528 posiciones de texto de referencia en inglés y coreano. El paquete incluye un runner propio (`tensix-runner`) y kernels (`tensix-kernels`) para ejecutar inferencia sobre hardware Tenstorrent, con métricas de rendimiento y consumo publicadas para Blackhole p300c en configuraciones de 1, 2 y 4 chips.

Es relevante para desarrolladores que quieran desplegar modelos de razonamiento de tamaño medio en aceleradores Tenstorrent en lugar de GPUs convencionales, y para quienes necesiten una referencia de cuantización block floating point aplicada a un modelo de razonamiento con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-reasoning-plus); pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | Inglés (etiqueta `language: [en]`) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; convertible a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning-plus, es un transformer decoder-only orientado a razonamiento; esta ficha no dispone de detalles adicionales sobre su arquitectura interna, número de capas, dimensión de atención ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles.

La aportación de esta variante es la cuantización: Xylolabs aplica block floating point con `bfloat4_b` en las capas MLP y `bfloat8_b` en la atención, manteniendo el resto en `bf16`, y empaqueta los pesos como tiles Tensix para su carga directa en NPUs Wormhole y Blackhole mediante TT-NN. La metodología de cuantización se documenta en el repositorio `tensix-bfp-gptq`. La fidelidad respecto al modelo BF16 se reporta como una KL media de 0,02118 sobre 14.528 posiciones de referencia en inglés y coreano.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Phi-4-reasoning-plus.
- Modo de razonamiento con etiquetas think, propio de la familia Phi-4-reasoning.
- Generación de código y matemáticas (capacidades del modelo base; no se detallan métricas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: el modelo está etiquetado solo como inglés; la evaluación de KL incluye texto coreano, pero no se declara soporte multilingüe.
- Capacidades de visión o audio: no disponibles.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels`.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo de razonamiento en Blackhole p300c o TT-QuietBox 2 usando `tensix-runner`, con throughput medido de 41,10 tok/s en decodificación con 1 chip y 84,38 tok/s sostenidos con 4 chips.
- Servicio de razonamiento en entornos con restricción energética: el consumo medido es de 85,5 W con 1 chip y 1,951 J/token, lo que permite planificar despliegues con presupuesto de energía por token.
- Evaluación de cuantización block floating point: usar el checkpoint como referencia para comparar `bfloat4_b`/`bfloat8_b` frente a BF16 en tareas de razonamiento, con la KL de 0,02118 como línea base.
- Investigación en aceleradores alternativos: comparar el rendimiento de Tensix frente a GPU en un modelo de razonamiento de tamaño medio, con métricas de prefill (2.360,40 tok/s en pp512 con 1 chip) y decode.
- Prototipado de pipelines de razonamiento en inglés: el modelo está etiquetado solo en inglés, por lo que es adecuado para flujos internos de análisis y resolución de problemas en ese idioma.
- Conversión y reempaquetado de pesos: usar `tensix-bfp-gptq` para desempaquetar a BF16 y reutilizar los pesos en otros runners o para validar la fidelidad de la cuantización.
- Validación de kernels: emplear el modelo como carga de trabajo de referencia para probar `tensix-kernels` y TT-NN 0.83.0, con verificación de coincidencia greedy (32/32) frente a transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de cuantización y de rendimiento en hardware Tenstorrent:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,02118 (14.528 posiciones, inglés y coreano) |
| Coincidencia greedy-32 frente a transformers | 32/32 |
| PCC por capa | >= 0,999993 |

Rendimiento en Tenstorrent Blackhole p300c (límite de placa 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el checkpoint empaquetado ocupa 11,042 GB y está pensado para NPUs Tenstorrent, no para GPU.
- GPU recomendadas: no disponible; el modelo no está orientado a GPU en esta distribución.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las métricas publicadas corresponden a Blackhole p300c y TT-QuietBox 2 en configuraciones de 1, 2 y 4 chips.
- Cabe en GPU de consumo: no disponible para esta distribución; para ejecución en GPU habría que desempaquetar a BF16 con `tensix-bfp-gptq` y usar un runner estándar, cuyos requisitos no se detallan.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: prefill pp512 de 2.360,40 tok/s con 1 chip y 4.210,72 tok/s con 4 chips; decode tg128 de 41,10 tok/s con 1 chip y 79,44 tok/s con 4 chips; sostenido de 43,80 a 84,38 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP | no disponible | no disponible | KL 0,02118 frente a BF16; 41,10 tok/s decode en 1 chip Blackhole | MIT | Hugging Face, 46 descargas |
| microsoft/Phi-4-reasoning-plus | no disponible en esta ficha | no disponible | modelo de referencia en BF16 | MIT (según la model card de esta variante) | Hugging Face |
| Otras variantes cuantizadas de Phi-4-reasoning-plus | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento de razonamiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está etiquetado solo en inglés; no se declara soporte para castellano ni otros idiomas.
- La cuantización introduce una divergencia measurable frente a BF16 (KL media de 0,02118); no es una réplica exacta del modelo original.
- El checkpoint está empaquetado para Tensix y no se puede cargar directamente en runners de GPU sin desempaquetar a BF16.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir requisitos de memoria a partir del tamaño del repo.
- Riesgo de alucinación: no disponible en la información proporcionada; es una característica general de los modelos de lenguaje y debe evaluarse en el caso de uso concreto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial; las modificaciones se documentan en `NOTICE` y se debe citar microsoft/Phi-4-reasoning-plus.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las métricas de rendimiento corresponden a versiones concretas de software (tensix-runner de 2026-12-15/16, tensix-kernels de 2026-12-14, TT-NN 0.83.0) y pueden variar con otras versiones.
- El rendimiento publicado es con batch 1 y decode trazado sin MTP; no cubre escenarios de batch alto ni decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio del modelo)
