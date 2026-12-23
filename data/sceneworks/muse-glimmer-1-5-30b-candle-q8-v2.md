# SceneWorks/muse-glimmer-1.5-30b-candle-q8-v2

## Resumen

Muse Glimmer 1.5 30B (candle Q8) es una conversión cuantizada a 8 bits del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por SceneWorks en formato safetensors para su uso con el runtime Candle. El repositorio contiene 31.464.866.816 parámetros en pesos completos y ocupa 34,3 GB, lo que sitúa al modelo original en la categoría de 30B densos orientados a inferencia en CPU mediante cuantización Q8_0.

La conversión aplica un esquema de cuantización bloque a bloque específico para Candle: cada bloque empaquetado de 32 valores almacena una escala FP16 en little-endian seguida de 32 bytes con signo, calculando `d = max(abs(x))/127` en FP32 y redondeando al más cercano con empates alejándose de cero. Los embeddings de tokens y la cabeza de salida se mantienen en BF16 sin cuantizar, y el repositorio incluye ficheros de trazabilidad (`PRECISION.json`, `SOURCE_REVISION.json`) que documentan cada matriz modificada y las revisiones de origen.

El interés de este snapshot reside en que permite ejecutar un modelo de 30B en CPU con el runtime Candle sin necesidad de GPU, a costa de requerir un lector Glimmer Q8 compatible y de que la cualificación en tiempo de ejecución se realiza por separado. La licencia Apache 2.0 del snapshot y la política de uso de Meta condicionan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (muse_glimmer, segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 31.464.866.816 (31,5B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 en bloques de 32 valores con escala FP16; embeddings y cabeza de salida en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | safetensors (snapshot para runtime Candle) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `meta-models/Muse-Glimmer-1.5-30B` en BF16, del que SceneWorks ha derivado esta versión cuantizada. No se han publicado en la información proporcionada detalles sobre la arquitectura interna (tipo de atención, número de capas, dimensión oculta), el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada en este snapshot es exclusivamente la cuantización: un esquema Q8_0 v2 para Candle en el que cada bloque de 32 valores lleva una escala FP16 seguida de 32 enteros con signo, con cálculo de escala en FP32, redondeo al más cercano con empates alejándose de cero y uso de inverso cero cuando `d = 0`. Los embeddings de tokens y la cabeza de salida permanecen en BF16 para preservar precisión en esas capas. La model card advierte que el snapshot requiere un lector Glimmer Q8 compatible y que la cualificación del runtime es un proceso separado.

## Capacidades

- Generación de texto autoregresiva (capacidad inferida del modelo base; no se detalla en la información proporcionada).
- Razonamiento y generación de código: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el Hub no lista idiomas).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.
- Ejecución en CPU mediante el runtime Candle con cuantización Q8_0, que es la capacidad diferencial de este snapshot frente al modelo base en BF16.

## Casos de uso

- Inferencia en CPU sin GPU: el snapshot está diseñado para ejecutarse con Candle en CPU usando Q8_0, lo que permite desplegar un modelo de 30B en servidores sin acelerador gráfico, siempre que se disponga de un lector Glimmer Q8 compatible.
- Prototipado local en estaciones de trabajo: al ocupar 34,3 GB en disco y mantener embeddings y cabeza en BF16, el modelo puede cargarse en máquinas con suficiente RAM para experimentación y evaluación de calidad antes de pasar a producción.
- Evaluación de cuantización: los ficheros `PRECISION.json` y `SOURCE_REVISION.json` permiten auditar qué matrices se cuantizaron y comparar la salida Q8 frente al BF16 original en tareas de validación.
- Procesamiento por lotes en servidores de CPU: para pipelines offline donde la latencia no es crítica y se prioriza evitar coste de GPU, el formato Q8 reduce el ancho de banda de memoria respecto a BF16.
- Integración en aplicaciones Rust con Candle: al estar empaquetado para el runtime Candle, encaja en servicios escritos en Rust que ya usen esa librería para inferencia.
- Verificación de seguridad y calidad previa a despliegue: la model card exige verificar calidad y seguridad para la aplicación concreta, por lo que el snapshot sirve como paso intermedio de validación antes de adoptar el modelo en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos cuantizados ocupan aproximadamente 34,3 GB en disco (tamaño del repo); en memoria se requiere espacio adicional para el contexto KV y buffers de runtime. No se proporcionan cifras oficiales de RAM pico.
- GPU recomendadas: no disponible; el snapshot está orientado a CPU mediante Candle (etiqueta "candle Q8").
- Cabe en GPU de consumo: no confirmado; con ~34 GB de pesos no cabe en GPUs de 24 GB (RTX 4090) sin offloading o cuantización adicional.
- Opciones de despliegue: runtime Candle con lector Glimmer Q8 compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-candle-q8-v2 | 31,5B | No disponible | safetensors Q8_0 (Candle) | Apache 2.0 | Snapshot cuantizado para CPU |
| meta-models/Muse-Glimmer-1.5-30B | 30B (nominal) | No disponible | BF16 | No disponible en la informacion | Modelo base del snapshot |
| Otras alternativas de 30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse sobre el modelo base.
- Riesgo de alucinación: no cuantificado; la model card recomienda verificar calidad y seguridad para la aplicación concreta.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el Hub ni en la model card.
- Restricciones de licencia: el snapshot es Apache 2.0, pero el modelo base está sujeto a la política de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- Dependencia de runtime: requiere un lector Glimmer Q8 compatible con Candle; la cualificación del runtime es un proceso separado y no está garantizada por el snapshot.
- Precisión: la cuantización Q8_0 introduce pérdida de precisión frente al BF16 original; los embeddings y la cabeza se mantienen en BF16, pero el resto de matrices están cuantizadas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.
- Fecha de creación del snapshot: 23 de diciembre de 2026, según metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Ficheros de trazabilidad en el repo: `PRECISION.json`, `SOURCE_REVISION.json`, `LICENSE`, `USAGE_POLICY.md`
