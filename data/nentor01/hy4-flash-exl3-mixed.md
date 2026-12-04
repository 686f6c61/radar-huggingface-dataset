# nentor01/Hy4-Flash-EXL3-mixed

## Resumen

Hy4-Flash-EXL3-mixed es una colección de cuantizaciones mixtas en formato EXL3 del modelo tencent/Hy4-flash, publicada por el usuario nentor01. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (entrada de imagen y texto), orientado a tareas de programación y uso agéntico. Esta ficha describe la versión cuantizada, no el modelo original, por lo que gran parte de sus especificaciones se heredan del modelo base y se detallan solo cuando la model card las menciona.

La aportación principal de este repositorio es una receta de cuantización de precisión mixta que asigna pocos bits a los expertos enrutados (aproximadamente el 95% de los pesos) y 6 bits a la atención, los expertos compartidos, el router y la cabeza de salida. Se ofrecen tres variantes (2.0, 2.5 y 3.0 bpw) con métricas de divergencia KL y coincidencia top-1 frente al original en BF16, además de una comparación directa con las cuantizaciones de turboderp del mismo modelo.

Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamaño en hardware con VRAM limitada (desde unos 41 GiB de pesos en la variante de 2.0 bpw), incluyendo el drafter de decodificación especulativa DFly2 y el codificador de visión en BF16. La librería de destino es ExLlamaV3, en su rama `dev`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el calculo de cache de la model card usa bloques de 32K tokens) |
| Tipos de cuantizacion | EXL3 mixta: expertos a 1.5/2/2.5/3 bits segun variante; atencion, expertos compartidos, router y cabeza de salida a 6 bits; drafter y vision en BF16; tablas Engram a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-community (Other) |
| Formato de pesos | safetensors EXL3 (shards numerados), `model-dfly.safetensors`, `model-vit.safetensors`, `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos con capacidad multimodal, ya que el pipeline declarado es image-text-to-text e incluye un codificador de visión (`model-vit.safetensors`, 441 tensores). La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí.

La innovación técnica de este repositorio es la receta de cuantización de precisión mixta. Los expertos enrutados reciben entre 1.5 y 3 bits según la variante (en la de 2.0 bpw los bits varían por capa: 1.5 bits en las capas 1-5, 2.5 bits en las 16-20 y 2 bits en el resto, según un escaneo de sensibilidad por capa), mientras que los componentes más sensibles se mantienen a 6 bits. Cada rama incluye el drafter de decodificación especulativa DFly2 (87 tensores, 1.7 GB) y el codificador de visión (0.9 GB), ambos idénticos byte a byte al original en BF16, además de una copia a 8 bits de las tablas n-gram de Engram (65 GB) que se leen fila a fila desde RAM o disco y no se cargan en VRAM.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Hy4-flash.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión incluido.
- Modo de razonamiento configurable vía el parámetro `reasoning_effort` con valores `no_think`, `high` y `max`, según la model card del modelo original.
- Decodificación especulativa mediante el drafter DFly2 incluido en cada rama.
- Uso orientado a programación y flujos agénticos, según declara el autor.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en local: las tres variantes están pensadas para uso en código y agentes, con métricas de calidad medidas específicamente sobre secuencias de código, lo que permite desplegar un asistente de código en una estación de trabajo con GPU de gran capacidad.
- Sesiones agénticas largas: la variante de 3.0 bpw se recomienda para sesiones con salida de herramientas y diffs, donde el contexto crece y la fidelidad de la cuantización importa más.
- Procesamiento de documentos con imágenes: al incluir el codificador de visión en BF16, puede emplearse en tareas image-text-to-text como extracción de información de capturas o diagramas.
- Inferencia con VRAM ajustada: la variante de 2.0 bpw ocupa unos 41.2 GiB de pesos, lo que permite ejecutar el modelo en GPUs de 48 GB con cache KV limitada.
- Despliegue con decodificación especulativa: el drafter DFly2 incluido acelera la generación en ExLlamaV3 sin pasos adicionales de configuración.
- Evaluación comparativa de cuantizaciones: las métricas KLD y top-1 publicadas permiten elegir la variante según el compromiso calidad/memoria en un pipeline concreto.
- Recuperación aumentada con tablas n-gram: las tablas Engram a 8 bits, leídas desde RAM o disco, permiten incorporar contexto n-gram sin consumir VRAM adicional.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al original en BF16, medidas sobre 140 secuencias retenidas (100 de chat, 40 de código; 28.200 posiciones de token) con ExLlamaV3 (rama `dev`, commit `2d79ab5`):

| Variante | bpw medido | Pesos cuantizados | KLD (menor es mejor) | Top-1 (mayor es mejor) |
|---|---:|---:|---:|---:|
| 2.0bpw (XS) | 2.15 | 44.2 GB | 0.397 | 79.0% |
| 2.5bpw (S) | 2.63 | 53.5 GB | 0.257 | 83.8% |
| 3.0bpw (M) | 3.11 | 62.8 GB | 0.178 | 86.8% |

Comparación con las cuantizaciones de turboderp del mismo modelo y tamaño:

| Tamano | Este repo KLD / top-1 | turboderp KLD / top-1 | Diferencia KLD de turboderp menos la nuestra (IC 95%) | Solo codigo |
|---|---:|---:|---|---|
| 2.0 bpw | 0.397 / 79.0% | 0.446 / 78.3% | +0.049 [+0.036, +0.063] | +0.097 [+0.069, +0.128] |
| 2.5 bpw | 0.257 / 83.8% | 0.285 / 82.6% | +0.028 [+0.018, +0.039] | +0.049 [+0.027, +0.071] |
| 3.0 bpw | 0.178 / 86.8% | 0.187 / 86.7% | +0.009 [+0.001, +0.017] | +0.024 [+0.004, +0.044] |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para pesos en GPU: 41.2 GiB (2.0 bpw), 49.8 GiB (2.5 bpw) y 58.5 GiB (3.0 bpw).
- VRAM adicional: 1.6 GiB para el drafter DFly2, 0.9 GiB para el codificador de visión si se usan imágenes y aproximadamente 1.6 GiB de cache KV por cada 32K tokens de contexto.
- Las tablas Engram (65 GB) no se cargan en VRAM; se leen desde RAM o disco en tiempo de ejecución.
- GPU recomendadas: no disponibles de forma explícita; por los requisitos de VRAM, la variante de 2.0 bpw encaja en GPUs de 48 GB y la de 3.0 bpw requiere GPUs de 64 GB o superiores.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) con todos los pesos en VRAM.
- Despliegue: ExLlamaV3, rama `dev` (probado en el commit `2d79ab5`); la versión 1.6.7 no carga el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-EXL3-mixed (este repo) | no disponible (MoE multimodal) | no disponible | KLD 0.397 / 0.257 / 0.178 en 2.0 / 2.5 / 3.0 bpw | tencent-hy-community | Hugging Face, 3 ramas |
| turboderp/Hy4-flash-exl3 | mismo modelo base | no disponible | KLD 0.446 / 0.285 / 0.187 en 2.0 / 2.5 / 3.0 bpw | tencent-hy-community | Hugging Face |
| tencent/Hy4-flash (original BF16) | no disponible | no disponible | referencia (KLD 0) | tencent-hy-community | Hugging Face |

Las alternativas comparables en la información disponible son únicamente las cuantizaciones de turboderp y el modelo original de Tencent. No se dispone de datos sobre otros modelos de la misma categoría.

## Limitaciones y advertencias

- La calidad se degrada al reducir el tamaño; la propia model card señala que la pérdida es mayor en 2.0 bpw y recomienda 3.0 bpw para sesiones agénticas largas.
- Requiere la rama `dev` de ExLlamaV3; la versión estable 1.6.7 no carga el modelo, lo que añade riesgo de inestabilidad en producción.
- El repositorio tiene un tamaño de 219.2 GB y la descarga de cada rama ronda los 112-130 GB, incluyendo las tablas Engram de 65 GB.
- La licencia tencent-hy-community es de tipo "other" y puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de un despliegue productivo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática en la documentación proporcionada.
- El autor del repositorio es un usuario individual (nentor01), no el desarrollador del modelo base; la reproducibilidad y el mantenimiento no están garantizados.
- Las métricas publicadas miden fidelidad frente al original, no rendimiento en tareas; no sustituyen a una evaluación propia en el dominio de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nentor01/Hy4-Flash-EXL3-mixed
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Cuantizaciones de turboderp: https://huggingface.co/turboderp/Hy4-flash-exl3
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
