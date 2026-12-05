# Remek/basal-omni-2.0-nano-MLX

## Resumen

basal-omni-2.0-nano-MLX es un port experimental en MLX de 8 bits del modelo basal-omni-2.0-nano, un modelo de decisión tipada construido sobre una base Gemma 4 E2B y desarrollado por el autor Remek. Su propósito no es la generación de texto libre al uso, sino la toma de decisiones estructuradas: clasificación, elección entre opciones, puntuación y calibración de probabilidades sobre tareas concretas. El modelo está pensado para ejecutarse en Apple Silicon mediante el motor de inferencia basal en modo MLX.

El modelo original lee el estado de entrada en dos direcciones (de izquierda a derecha y de derecha a izquierda) antes de responder, lo que le permite resolver tareas de decisión con mayor precisión. Este port MLX, sin embargo, solo lo lee en una dirección, por lo que ejecuta los mismos pesos como un modelo más débil. El propio autor lo marca explícitamente como experimental y no recomendado para uso en producción, y remite al repositorio principal servido con el motor basal completo para obtener el comportamiento exacto.

Con 4.628 millones de parámetros y un tamaño de repositorio de 5,3 GB, el modelo soporta únicamente texto (los codificadores de imagen y audio no están incluidos en esta carpeta) y está orientado a idiomas polaco e inglés. Es relevante ahora como ejemplo de modelo de decisión calibrada con pesos abiertos, pero su utilidad práctica queda limitada por la degradación de precisión inherente a la lectura unidireccional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E2B), lectura bidireccional en el modelo original; lectura unidireccional en este port |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, MLX |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Gemma 4 E2B, un transformer de aproximadamente 4.600 millones de parámetros. La innovación técnica principal del modelo original es la lectura bidireccional del estado: el modelo procesa la entrada en ambos sentidos antes de emitir una decisión, lo que mejora la calibración y la precisión en tareas de clasificación y elección. Esta capacidad está implementada en el motor basal, no en los pesos, y por tanto no se reproduce en este port MLX, que solo lee en una dirección.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que la calibración del modelo original (`CALIBRATION.json`) se ajustó sobre lecturas bidireccionales y no es válida para la lectura unidireccional, por lo que este port incluye un archivo `CALIBRATION.mlx.json` con temperaturas por tipo y por bucket, sin umbrales certificados. La cuantización a 8 bits introduce una pérdida mínima: el port coincide con la lectura unidireccional en bf16 en el 98,8 % de las decisiones, de modo que la degradación proviene de la lectura, no de la cuantización.

## Capacidades

- Toma de decisiones tipada: modos `choice`, `noul`, `score`, `multi`, `act` y `tool`, con hasta 255 opciones por consulta.
- Clasificación y elección entre opciones con probabilidades calibradas por tipo y bucket.
- Puntuación y calibración de decisiones sobre tareas de conocimiento, exámenes y comprensión lectora.
- Procesamiento de documentos reales en polaco e inglés.
- Soporte de tareas de decisión externas en inglés (panel de 10 tareas públicas).
- Modo texto únicamente: los codificadores de imagen y audio no están incluidos en esta carpeta.
- No se documenta soporte de tool calling genérico, agentes multi-paso ni modo thinking; las capacidades se limitan a los modos de decisión del motor basal.

## Casos de uso

- Clasificación documental en polaco: el modelo puede asignar documentos reales a categorías predefinidas mediante el modo `choice`, con una precisión reportada de 0,923 en el conjunto PL-Real de 300 documentos reales.
- Filtrado y triaje de correo o tickets: usando el modo `score` o `choice` con opciones acotadas, el modelo puede priorizar entradas según criterios definidos, aunque sin umbrales certificados las acciones automáticas quedan diferidas.
- Evaluación de exámenes y preguntas de conocimiento: el modo `noul` permite responder preguntas de opción múltiple en polaco e inglés, con precisión de 0,656 en el conjunto PL general.
- Puntuación de respuestas candidatas: el modo `score` permite ordenar alternativas generadas por otro sistema, útil en pipelines de reranking.
- Decisión multi-etiqueta: el modo `multi` permite asignar varias categorías a una misma entrada, adecuado para etiquetado temático de corpus.
- Prototipado en Apple Silicon: investigadores que quieran experimentar con modelos de decisión calibrada en un Mac con 24 GB de memoria unificada pueden servir este port con `basal-serve --mode mlx` y refitear la calibración con `basal-calibrate` sobre sus propios datos etiquetados.

## Benchmarks y rendimiento

El autor publica resultados comparando la lectura bidireccional (modelo principal) con la unidireccional (lectura de este port), medidos con el motor basal 3.0.2 sobre una NVIDIA H100 en bf16:

| Benchmark | Dos direcciones (repo principal) | Una dirección (lectura de este port) | Misma respuesta top |
|---|---|---|---|
| PL decisions (test held-out, 7.081 items) | 0,922 | 0,811 | 84,4 % |
| PL general (conocimiento, exámenes, lectura; 3.079 items) | 0,674 | 0,656 | 82,6 % |
| PL-Real (300 documentos reales en polaco) | 0,940 | 0,923 | 93,7 % |
| EN corpus test (1.479 items) | 0,667 | 0,644 | 81,1 % |
| EN external panel (10 tareas públicas, 3.842 items) | 0,768 | 0,720 | 81,4 % |

Medición del port MLX en un Apple M4 Pro (24 GB) sobre las 8.560 decisiones held-out:

| Lectura | Precisión | Misma respuesta top que dos direcciones (bf16) | Misma respuesta top que una dirección (bf16) |
|---|---|---|---|
| Dos direcciones, motor basal, bf16 (repo principal) | 0,878 | – | 83,7 % |
| Una dirección, motor basal, bf16 | 0,782 | 83,7 % | – |
| Una dirección, MLX 8 bits (este port) | 0,779 | 83,6 % | 98,8 % |

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 5,3 GB de memoria unificada en Apple Silicon; los estados largos requieren memoria adicional.
- GPU recomendadas: Apple Silicon (probado en un M4 Pro de 24 GB). Para el modelo principal en dos direcciones, el autor reporta ejecución en NVIDIA H100 y en GPUs Hopper con FlashAttention 3 y Blackwell.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 24 GB de memoria unificada. No se documenta soporte para GPUs NVIDIA de consumo en este port.
- Opciones de despliegue: `basal-serve --mode mlx` (motor basal con extra `mlx`, Python 3.11 o superior, arm64 nativo). Para el modelo principal: `basal-serve --mode eager --device mps` en Apple Silicon o `--mode fast` en NVIDIA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión PL decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-nano (repo principal) | 4.628 M | no disponible | 0,922 (dos direcciones) | apache-2.0 | Hugging Face, motor basal |
| basal-omni-2.0-nano-MLX (este port) | 4.628 M | no disponible | 0,811 (una dirección) | apache-2.0 | Hugging Face, MLX |
| Alternativas de decisión calibrada del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos de decisión tipada calibrada) en la documentación proporcionada.

## Limitaciones y advertencias

- El autor marca el modelo como experimental y no recomendado: la lectura unidireccional degrada la precisión entre 0,011 y 0,111 puntos según el benchmark respecto al modelo principal.
- Solo el 83,6-84,4 % de las respuestas coinciden con las del modelo servido en dos direcciones, lo que lo hace inadecuado para replicar el comportamiento del modelo original.
- Sin umbrales certificados: `basal-serve` devuelve probabilidades calibradas, pero difiere toda acción automática de los modos `act` y `tool` en cualquier objetivo de error.
- El archivo `CALIBRATION.json` del modelo principal no es válido para este port; la calibración incluida solo contiene temperaturas por tipo y bucket.
- Solo texto: no incluye codificadores de imagen ni audio.
- Idiomas limitados a polaco e inglés; no se documenta soporte multilingüe adicional.
- Riesgo de alucinación no cuantificado en la documentación; al ser un modelo de decisión, el riesgo se manifiesta como clasificaciones erróneas más que como texto inventado.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 permite uso comercial, pero la degradación de precisión y la falta de umbrales certificados desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-nano-MLX
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-nano
- Repositorio del motor de inferencia: https://github.com/rkinas/basal
- Sitio web: https://basal.si5.pl/
