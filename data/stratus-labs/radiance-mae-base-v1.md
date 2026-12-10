# stratus-labs/radiance-mae-base-v1

## Resumen

Radiance MAE Base v1 es un modelo fundacional de visión por computador especializado en imágenes SAR (radar de apertura sintética) del satélite Sentinel-1, desarrollado por Stratus Labs. Se trata de un Masked Autoencoder (MAE) con backbone ViT-Base, preentrenado de forma auto-supervisada sobre el split Sentinel-1 GRD del dataset SSL4EO-S12. Su propósito no es la inferencia directa de una tarea concreta, sino servir como extractor de características y backbone preentrenado para fine-tuning en tareas de observación de la Tierra.

El modelo procesa parches de 224 × 224 píxeles con dos canales (VV y VH) y produce representaciones de 768 dimensiones, tanto a nivel global (token CLS) como por parche (rejilla de 14 × 14 tokens). Con aproximadamente 110 millones de parámetros en total y unos 86 millones en el encoder, es lo bastante ligero para entrenarse y desplegarse en hardware modesto, y su licencia CC-BY-4.0 permite uso comercial con atribución.

Su relevancia actual radica en la escasez de modelos fundacionales abiertos para SAR, una modalidad con cobertura diurna y nocturna e independiente de las condiciones meteorológicas, crítica para monitorización de inundaciones, deforestación y cambios urbanos. Radiance se publica junto con un primer head downstream para segmentación de inundaciones (SEN1Floods11), lo que demuestra su utilidad práctica más allá del preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 Masked Autoencoder (encoder ViT + decoder ligero) |
| Parametros totales | ~110 M (encoder ~86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 224 × 224 píxeles con patch size 16 (196 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en precisión completa, PyTorch state dict) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch state dict (`epoch_099.pt`, 1,34 GB) |

## Arquitectura y entrenamiento

Radiance sigue la receta estándar de Masked Autoencoders para visión: un encoder ViT-B/16 con embedding de 768 dimensiones, 12 capas y 12 cabezas de atención, y un decoder de 8 bloques con dimensión 512. Durante el preentrenamiento se enmascara el 75 % de los parches (mask ratio 0,75) y el modelo aprende a reconstruir la señal SAR subyacente a partir del 25 % visible. La entrada es Sentinel-1 GRD en dos canales (VV y VH), normalizada en escala dB con media `[-12.577, -20.265]` y desviación estándar `[5.176, 5.870]`. El encoder produce un token CLS de 768 dimensiones y una rejilla espacial de 196 tokens.

El entrenamiento se realizó sobre el split Sentinel-1 GRD de SSL4EO-S12 durante 100 épocas, con batch size 64, optimizador AdamW (lr = 1,5e-4, weight decay = 0,05) y schedule coseno, en precisión bf16 autocast sobre una única NVIDIA GB10 (DGX Spark) durante aproximadamente 15 días. La pérdida final decreció de forma monótona a lo largo de las 100 épocas y se publican los pesos de la última época (`epoch_099.pt`). Una innovación destacable de implementación es el método `encode()`, añadido el 2026-09-06, que devuelve los tokens en orden ráster determinista; el `forward_encoder()` original de MAE devuelve los tokens en permutación aleatoria incluso con mask ratio 0, lo que corrompe la rejilla espacial si se usa directamente para cabezas densas.

## Capacidades

- Extracción de características para imágenes SAR Sentinel-1 GRD de dos canales (VV + VH) en parches de 224 × 224.
- Representación global (token CLS de 768 dimensiones) apta para clasificación a nivel de parche o imagen.
- Representación densa por parche (196 tokens de 768 dimensiones, reorganizables en rejilla 14 × 14) apta para segmentación y detección.
- Base para fine-tuning supervisado en tareas de observación de la Tierra: inundaciones, tipos de cultivo, deforestación, cambio urbano.
- Uso como extractor congelado con una cabeza ligera entrenada encima.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.
- No dispone de modo thinking ni de procesamiento de audio o vídeo.

## Casos de uso

- Segmentación de inundaciones: congelar el encoder y entrenar una cabeza de segmentación binaria sobre Radiance; el head publicado `radiance-sen1floods11-v1` alcanza un IoU de 0,598 en test, lo que permite monitorización operativa de crecidas con imágenes SAR independientes de nubes y luz solar.
- Clasificación de tipos de cultivo: usar las características densas de 14 × 14 para clasificar parcelas agrícolas a partir de parches Sentinel-1, aprovechando la sensibilidad del radar a la estructura de la vegetación y la humedad del suelo.
- Detección de deforestación: comparar representaciones de parches en distintas fechas para identificar pérdida de cobertura forestal, con la ventaja de que SAR penetra la nubosidad típica de regiones tropicales.
- Monitorización de cambio urbano: extraer características de parches de la misma zona en fechas distintas y entrenar una cabeza de detección de cambios para cartografía de expansión urbana.
- Gestión de emergencias y respuesta a desastres: integrar el modelo en pipelines de procesamiento de imágenes Sentinel-1 para generar mapas de afectación en horas, dado que el encoder es ligero (~86 M de parámetros) y puede ejecutarse en GPU de consumo.
- Investigación en teledetección: servir como backbone preentrenado de referencia para experimentos académicos sobre representaciones auto-supervisadas en SAR, con licencia permisiva y pesos abiertos.
- Preprocesamiento de features para modelos aguas abajo: usar `encode()` como extractor congelado y alimentar clasificadores ligeros en producción, reduciendo el coste de entrenamiento frente a entrenar desde cero.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Segmentación de inundaciones (head `radiance-sen1floods11-v1` v2) | SEN1Floods11, test retenido | IoU | 0,598 |
| Segmentación de inundaciones, fuera de región (Bolivia) | SEN1Floods11 | IoU | 0,651 |

No se han publicado resultados de benchmarks adicionales (clasificación, detección de cambios, comparativas con otros modelos SAR) en la información disponible. El autor indica explícitamente que aún no existe una comparación cabeza a cabeza con otros modelos fundacionales SAR bajo un protocolo compartido.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder (~86 M de parámetros) en fp32 ocupa aproximadamente 350 MB de pesos; en bf16/fp16, unos 175 MB. Con activaciones para un batch pequeño, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para fine-tuning de cabezas densas se recomienda 8-16 GB. El preentrenamiento original se realizó en una NVIDIA GB10 (DGX Spark).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso para fine-tuning de cabezas ligeras.
- Opciones de despliegue: PyTorch nativo (el repo incluye `model.py`), exportación a TorchScript o ONNX posible pero no documentada; no hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un ViT-Base sobre 196 tokens, se espera latencia de milisegundos por parche en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Radiance MAE Base v1 | ~110 M | SAR Sentinel-1 GRD (VV+VH) | 224 × 224, patch 16 | CC-BY-4.0 | Pesos abiertos en HF |
| Nocturne (Stratus Labs) | no disponible | Audio bioacústico | no disponible | Abierta (mismo lab) | Pesos abiertos en HF |
| Otros modelos fundacionales SAR | no disponible | SAR | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos fundacionales SAR comparables (parámetros, contexto, rendimiento, licencia) para establecer una comparativa rigurosa. El propio autor reconoce la ausencia de comparaciones cabeza a cabeza bajo protocolo compartido.

## Limitaciones y advertencias

- Entrada restringida a Sentinel-1 GRD en escala dB; otros productos SAR (SLC, IW) o imágenes ópticas Sentinel-2 quedan fuera de distribución y degradarán el rendimiento.
- Tamaño de parche fijo de 224 × 224 en los pesos publicados; otros tamaños requerirían reentrenar el modelo.
- No hay corrección de calibración radiométrica más allá de la normalización dB de SSL4EO-S12.
- Solo existe un benchmark downstream publicado (SEN1Floods11), por lo que la generalización a otras tareas no está validada empíricamente.
- Riesgo de errores espaciales si se usa `forward_encoder()` en lugar de `encode()`: los tokens se devuelven en permutación aleatoria y la rejilla se corrompe; el propio autor documenta un bug de este tipo en su primer fine-tune.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el dataset SSL4EO-S12 tiene su propia licencia que debe respetarse.
- Al ser un modelo auto-supervisado sin alineación ni RLHF, no hay garantías de calibración de incertidumbre en las predicciones de las cabezas downstream.
- Sin capacidades de texto, agentes ni tool calling; no apto para tareas de razonamiento lingüístico.
- Sesgos conocidos: no documentados explícitamente, pero la distribución global de SSL4EO-S12 puede infrarrepresentar ciertas regiones o condiciones de adquisición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratus-labs/radiance-mae-base-v1
- Head downstream de inundaciones: https://huggingface.co/stratus-labs/radiance-sen1floods11-v1
- Dataset SSL4EO-S12: https://huggingface.co/datasets/wangyi111/SSL4EO-S12
- Modelo hermano Nocturne: https://huggingface.co/stratus-labs/nocturne-v1-teacher
- Organización Stratus Labs: https://huggingface.co/stratus-labs
- Página de investigación: https://runstratus.com/research/radiance-mae-base-v1-sentinel1-sar
