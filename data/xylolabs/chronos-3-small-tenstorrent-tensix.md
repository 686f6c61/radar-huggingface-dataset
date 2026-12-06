# Xylolabs/chronos-3-small-Tenstorrent-Tensix

## Resumen

Chronos-3-small para Tenstorrent Tensix es una versión cuantizada del modelo de series temporales `amazon/chronos-3-small`, publicada por Xylolabs y adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix, stack `tt-metal`/`ttnn`). El modelo base es un modelo de pronóstico de series temporales de Amazon, y esta variante redistribuye sus pesos en formatos de bloque de coma flotante (BFP4 y BFP8) para aprovechar el hardware de Tenstorrent.

El repositorio incluye dos carpetas independientes, `bfp4/` y `bfp8/`, cada una con su propia configuración de cuantización, licencia y aviso. La carpeta `bfp4/` combina proyecciones de atención en `bfloat8_b`, proyecciones feed-forward en `bfloat4_b` (salvo el último bloque, en `bfloat8_b`) y la cabeza de cuantiles en `bfloat8_b`; la carpeta `bfp8/` mantiene las proyecciones en `bfloat8_b`. El resto de tensores se almacena en bf16.

La relevancia de esta ficha radica en que es un artefacto de despliegue para hardware específico, no un modelo nuevo: el interés está en la cuantización por bloques para NPU y en las comprobaciones de fidelidad numérica publicadas por el autor. El tamaño del repositorio es de unos 0,5 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de pronóstico de series temporales (base: amazon/chronos-3-small); pesos cuantizados para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) por bloques; resto en bf16 |
| Idiomas soportados | no disponible (tarea numérica de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores en bf16 sobre rejillas BFP4/BFP8 |

## Arquitectura y entrenamiento

El modelo base `amazon/chronos-3-small` es un modelo de pronóstico de series temporales. La model card de esta variante no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos no están disponibles en la información proporcionada. Lo que sí se describe es la estructura de cuantización: las proyecciones de atención y feed-forward del codificador se almacenan en `bfloat8_b` o `bfloat4_b` según la carpeta, y la cabeza de cuantiles (que produce 103 cuantiles de pronóstico) se mantiene en `bfloat8_b`.

No se ha realizado un entrenamiento nuevo: se trata de una cuantización post-entrenamiento con GPTQ. La calibración de GPTQ utiliza series sintéticas generadas por el exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). Los tensores no incluidos en las listas `quant4.json` se convierten de FP16 (formato del base) a bf16. Cada matriz cuantizada se almacena como valores bf16 sobre su rejilla BFP correspondiente.

## Capacidades

- Pronóstico de series temporales: genera 103 cuantiles de pronóstico y la mediana para un horizonte configurable.
- Entrada en CSV con columna `value` y columna opcional `series_id` para múltiples series.
- Ejecución sobre NPU Tenstorrent Tensix mediante `tensix-runner`.
- Dos perfiles de precisión: `bfp4/` (mayor compresión) y `bfp8/` (mayor fidelidad).
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes; el modelo es específico de pronóstico numérico.

## Casos de uso

- Pronóstico de demanda en retail: usar `tensix-runner forecast` con la carpeta `bfp8/` para generar cuantiles de demanda por SKU y planificar stock con intervalos de confianza.
- Predicción de carga en infraestructura: alimentar series de métricas (CPU, latencia) en CSV y obtener pronósticos por horizonte para escalado proactivo sobre hardware Tenstorrent.
- Mantenimiento predictivo: pronosticar series de sensores industriales con la variante `bfp4/` cuando el throughput importa más que la precisión fina.
- Pronóstico financiero de series cortas: usar los 103 cuantiles para modelar incertidumbre en series de precios o volúmenes.
- Despliegue en el borde con NPU: ejecutar el modelo en Blackhole u otras NPU Tensix donde no hay GPU disponible, aprovechando el formato BFP para reducir huella.
- Evaluación comparativa de cuantización: usar `bfp4/` y `bfp8/` como par de referencia para medir el impacto de la cuantización BFP en tareas de pronóstico.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, etc.), pero sí comprobaciones de fidelidad numérica frente al modelo base:

| Prueba | Resultado |
|---|---|
| Lectura de matrices en rejilla (host y DRAM) | Exacta en ambas carpetas |
| Bloques del codificador 0 y 11 (`bfp4/`, Blackhole simulado) | PCC 0.999988 y 0.999988 |
| Comparación de modelo completo (`bfp4/`, CPU) | Todos los 103 cuantiles y la mediana por encima de PCC 0.99 |
| Cuantil q0.001 (`bfp4/`) | PCC 0.997405 |
| Mediana (`bfp4/`) | PCC 0.999890 |
| `bfp8/` | Solo comprobación de rejilla |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole). Las comprobaciones se hicieron con ttsim v1.16.0 (simulación).
- CPU x86_64 para las salidas de referencia y la comparación de modelo completo.
- Tamaño en disco: 296,95 MiB por carpeta (`bfp4/` y `bfp8/`).
- No requiere GPU convencional; no se documenta VRAM porque el destino es NPU.
- Despliegue mediante `tensix-runner` (repositorio del autor), no mediante vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Licencia | Hardware |
|---|---|---|---|---|
| Xylolabs/chronos-3-small-Tenstorrent-Tensix | Pronóstico de series temporales | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| amazon/chronos-3-small (base) | Pronóstico de series temporales | FP16 | Apache 2.0 | CPU/GPU |
| Otras variantes cuantizadas de Chronos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue para hardware Tenstorrent; no funciona en GPU o CPU estándar sin el runner adecuado.
- Las comprobaciones de fidelidad de `bfp8/` se limitan a la lectura de rejilla; no hay comparación de modelo completo para esa carpeta.
- Las pruebas de `bfp4/` se hicieron en Blackhole simulado (ttsim), no en silicio real.
- La cuantización BFP4 puede degradar la precisión en series con alta variabilidad; se recomienda validar con datos propios.
- No se documentan sesgos ni comportamiento multilingüe porque el modelo es numérico.
- Riesgo de pronósticos poco fiables fuera de la distribución de los datos de calibración sintéticos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` de cada carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/chronos-3-small-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-small
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4316383
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
