# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP es una exportación cuantizada en block floating point del modelo microsoft/Phi-4-mini-reasoning, empaquetada en tiles para su ejecución sobre NPUs Tenstorrent Tensix. La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y el artefacto se publica bajo licencia MIT, la misma del modelo base.

El paquete aplica `bfloat4_b` al bloque MLP, `bfloat8_b` a la atención y mantiene el resto en `bf16`, con el objetivo de reducir el peso del repositorio a 4,689 GB y habilitar la inferencia en hardware Tensix (Blackhole y Wormhole) mediante el runtime `tensix-runner`. No es un modelo nuevo: es una variante de despliegue del modelo de razonamiento de Microsoft, por lo que su calidad depende del modelo base y de la pérdida introducida por la cuantización (KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano).

Es relevante para desarrolladores que quieran ejecutar modelos de razonamiento en aceleradores Tenstorrent con baja huella de memoria y consumo energético controlado, con métricas publicadas de throughput y energía por token en chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning); exportación en tiles Tensix con block floating point |
| Parametros totales | no disponible en la información proporcionada (el recuento de parámetros del repo no se ha verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | MLP en `bfloat4_b`; atención en `bfloat8_b`; resto en `bf16` (block floating point empaquetado en tiles) |
| Idiomas soportados | en (inglés); la evaluación de KL incluye también coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); convertible a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a microsoft/Phi-4-mini-reasoning, un modelo de razonamiento de la familia Phi-4-mini. La información disponible no detalla el número de capas, dimensiones ni el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO), por lo que esos datos deben consultarse en la model card de Microsoft.

La innovación de esta exportación es la cuantización en block floating point orientada a Tensix: el bloque MLP se almacena en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`, todo empaquetado en tiles nativos del NPU. El paquete incluye métricas de fidelidad (KL medio de 1,1629 sobre 16.192 posiciones de WikiText-2 y Wikipedia en coreano), paridad greedy 32/32 en un chip, equivalencia eager/traced 32/32 y PCC mínimo por capa de 0,999986 en configuraciones de 2 y 4 chips. Requiere `tensix-runner` en el commit `e4361257` o posterior.

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado de Phi-4-mini-reasoning (etiquetas think).
- Razonamiento multi-paso y resolución de problemas, orientado a tareas de tipo matemático y lógico.
- Generación de código y respuesta a instrucciones, según las capacidades del modelo base.
- Ejecución en NPUs Tenstorrent Tensix (Blackhole p300c y Wormhole) mediante `tensix-runner`.
- Soporte de paralelismo tensorial TP2 y TP4 en Blackhole con kernels trazados.
- Conversión a `bf16` para su uso en Transformers con el paquete `tensix-bfp-gptq`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Inferencia de razonamiento en NPUs Tenstorrent: desplegar el modelo en Blackhole p300c con `tensix-runner` para obtener 117,64 tok/s de generación en un chip con 77,2 W, útil en entornos con restricciones de consumo energético.
- Servicio de bajo consumo en borde: el perfil de 0,653 J/token en un chip permite ejecutar cargas de razonamiento en dispositivos con presupuesto térmico limitado (TT-QuietBox 2, 180 W TDP).
- Escalado con paralelismo tensorial: usar TP2 o TP4 para aumentar el throughput de generación (hasta 135,20 tok/s en 4 chips) en cargas de batch 1 con latencia crítica.
- Evaluación y benchmarking de cuantización: comparar la fidelidad de `bfloat4_b`/`bfloat8_b` frente al modelo base en `bf16` usando las métricas KL y PCC publicadas.
- Investigación en formatos block floating point: servir como referencia reproducible para estudiar el impacto de la cuantización de 4 y 8 bits en bloques MLP y atención.
- Prototipado en Transformers: desempaquetar a `bf16` con `tensix_bfp.packed unpack` para validar pipelines de inferencia antes de portarlos al NPU.
- Integración en pipelines de preproducción con licencia permisiva: al ser MIT, puede incorporarse en productos internos o comerciales sin restricciones adicionales respecto al modelo base.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Fidelidad de la cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 4,689 | 1,1629 |

El KL medio se calcula sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante `tensix-runner` en el commit `e4361257` o posterior.
- VRAM: no disponible; el despliegue es sobre memoria del NPU Tensix, no sobre GPU. El repositorio ocupa 4,7 GB.
- GPU recomendadas: no aplica; el paquete está empaquetado en tiles Tensix. Para GPU habría que desempaquetar a `bf16` y usar el modelo base.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole con TP1, TP2 y TP4.
- Consumo: 77,2 W (1 chip), 130,7 W (2 chips), 209,9 W (4 chips) en las pruebas publicadas.
- Opciones de despliegue: `tensix-runner` (runtime principal), `tensix-bfp-gptq` para desempaquetar a `bf16`, y Transformers tras la conversión.
- Latencia y throughput: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips) y 135,20 tok/s (4 chips) en tg128; pp512 de 5.876 tok/s (1 chip), 2.732 tok/s (2 chips) y 5.149 tok/s (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP | no disponible | no disponible | safetensors en tiles Tensix, BFP4/BFP8 | MIT | Hugging Face (57 descargas, 0 likes) |
| microsoft/Phi-4-mini-reasoning | no disponible en la información proporcionada | no disponible en la información proporcionada | safetensors para GPU/CPU | MIT | Hugging Face (modelo base oficial) |
| Otras cuantizaciones de Phi-4-mini-reasoning (GGUF, etc.) | no disponible | no disponible | GGUF, AWQ, GPTQ | MIT | no disponible en la información proporcionada |

La comparativa se limita al modelo base oficial y a la ausencia de alternativas documentadas en la información proporcionada. La diferencia clave frente al modelo base es el formato de despliegue (tiles Tensix con cuantización en bloque) y el hardware objetivo (NPUs Tenstorrent en lugar de GPU).

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: KL medio de 1,1629 frente al modelo base en `bf16`, lo que puede degradar tareas de razonamiento sensibles.
- El modelo está etiquetado únicamente para inglés (`language: en`), aunque la evaluación de KL incluya coreano; el rendimiento en otros idiomas no está documentado.
- No se han publicado benchmarks de calidad (MMLU, GSM8K, HumanEval) para esta variante cuantizada.
- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner` (commit `e4361257` o posterior); no es directamente ejecutable en GPU sin desempaquetar a `bf16`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT permisiva para uso comercial, heredada del modelo base; deben respetarse las condiciones de atribución y las notas de cambios en `NOTICE`.
- Riesgo de alucinación inherente al modelo base de razonamiento; no se documentan mitigaciones específicas en esta exportación.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Las métricas de rendimiento se han medido en configuraciones concretas (batch 1, kernels trazados, `ttnn 0.83.0`); el rendimiento en otros entornos puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
