# OhRats/Qwen3.5-2B-Water

## Resumen

OhRats/Qwen3.5-2B-Water es un conjunto de cuantizaciones del modelo base Qwen/Qwen3.5-2B, publicadas por el usuario OhRats bajo el formato propietario "Water" (librería `water`, etiqueta `trellis2d`). No es un modelo entrenado desde cero, sino un empaquetado comprimido de los pesos de Qwen3.5-2B en cuatro niveles de precisión (`4.0b`, `5.0b`, `6.0b` y `8.0b`), donde cada nivel se mide por su fidelidad frente al modelo original en predicción del siguiente token.

El pack incluye también los embeddings de tokens y la cabeza de salida empaquetados, y emplea realimentación de error (error feedback) a partir de las activaciones del propio modelo. Es relevante para desarrolladores que quieran ejecutar Qwen3.5-2B en GPUs NVIDIA con menor huella de memoria y un compromiso explícito y medido entre tamaño y calidad de predicción.

El repositorio ocupa 22,0 GB en total (suma de todos los packs y artefactos), con packs individuales que van de 1,65 GiB a 2,43 GiB. La información pública disponible es escasa: no se detallan licencia, idiomas, arquitectura del modelo base ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es Qwen/Qwen3.5-2B; la ficha no detalla su arquitectura) |
| Parametros totales | No disponible (el nombre del modelo base indica 2B, sin confirmación en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Water en cuatro niveles: `4.0b` (1,65 GiB), `5.0b` (1,81 GiB), `6.0b` (1,98 GiB), `8.0b` (2,43 GiB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Water (librería `water`, etiqueta `trellis2d`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen/Qwen3.5-2B en la documentación proporcionada. Lo que sí se describe es el procedimiento de cuantización: los packs Water comprimen los pesos del modelo original, incluyendo los embeddings de tokens y la cabeza de salida, y cada tamaño utiliza realimentación de error derivada de las activaciones del propio modelo.

La ficha del autor reporta métricas de fidelidad frente al modelo original medidas sobre 2.046 tokens de WikiText-2: Top-1 (frecuencia con la que el pack y el original predicen el mismo siguiente token) y KL (distancia entre sus distribuciones de predicción, menor es mejor). No se indica el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y predicción del siguiente token, heredadas del modelo base Qwen/Qwen3.5-2B.
- Razonamiento, código y matemáticas: no confirmado en la documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en GPUs NVIDIA mediante la herramienta Water (`water start qwen3.5-2b:4.0b`).

## Casos de uso

- Despliegue de Qwen3.5-2B en GPUs con memoria limitada: usar el pack `4.0b` (1,65 GiB) o `5.0b` (1,81 GiB) para reducir la huella de memoria manteniendo una fidelidad de predicción del 91,7% o 94,3% en Top-1 frente al original.
- Evaluación de compromiso calidad/memoria: comparar los cuatro niveles (`4.0b` a `8.0b`) con las métricas Top-1 y KL publicadas para elegir el punto de operación adecuado según el presupuesto de VRAM.
- Servicio de inferencia en producción con requisitos de latencia: al reducir el tamaño de los pesos, los packs de menor tamaño pueden ofrecer menor tiempo de carga y menor uso de memoria, a costa de una mayor distancia KL (0,030 en `4.0b` frente a 0,002 en `8.0b`).
- Prototipado rápido en estaciones de trabajo con GPU NVIDIA: instalar Water y arrancar el pack con un único comando (`water start qwen3.5-2b:4.0b`) para pruebas de generación de texto.
- Investigación sobre cuantización: el pack sirve como caso de estudio de cuantización con realimentación de error y empaquetado de embeddings y cabeza de salida.
- Integración en pipelines existentes que ya usan Qwen3.5-2B: sustituir los pesos originales por un pack Water para reducir el consumo de memoria sin cambiar el modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad de cada pack frente al modelo original, medidas sobre 2.046 tokens de WikiText-2:

| Quant | Tamano | Top-1 | KL |
|---|---:|---:|---:|
| `4.0b` | 1,65 GiB | 91,7% | 0,030 |
| `5.0b` | 1,81 GiB | 94,3% | 0,013 |
| `6.0b` | 1,98 GiB | 95,8% | 0,006 |
| `8.0b` | 2,43 GiB | 97,9% | 0,002 |

Top-1 indica la frecuencia con la que el pack y el modelo original predicen el mismo siguiente token; KL es la distancia entre sus predicciones (menor es mejor). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de los packs son de 1,65 GiB (`4.0b`), 1,81 GiB (`5.0b`), 1,98 GiB (`6.0b`) y 2,43 GiB (`8.0b`), a los que habría que sumar el overhead de ejecución y la caché KV.
- GPU recomendadas: no disponible; la documentación solo indica que Water se ejecuta en GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmado; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: herramienta Water (instalación mediante `curl -fsSL https://water.ohrats.party/install.sh | sh` y arranque con `water start qwen3.5-2b:4.0b`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, los cuatro packs Water del mismo modelo base se comparan entre sí en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad frente al modelo original: incluso el pack `8.0b` tiene un Top-1 del 97,9% y KL de 0,002, no una coincidencia perfecta.
- El pack `4.0b` presenta la mayor distancia KL (0,030) y el menor Top-1 (91,7%), por lo que puede degradar la calidad en tareas sensibles.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto y arquitectura del modelo base no disponibles.
- Dependencia de la herramienta Water y de GPUs NVIDIA; no se documentan alternativas de despliegue.
- El autor advierte de que, si se instaló Water antes del 26 de diciembre de 2026, es necesario ejecutar `water update` antes de usar los packs.
- No se han publicado benchmarks estándar de capacidades (razonamiento, código, matemáticas), solo métricas de fidelidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen3.5-2B-Water
- Repositorio de Water: https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
- Modelo base: Qwen/Qwen3.5-2B (referenciado en la ficha; no se proporciona URL directa)
