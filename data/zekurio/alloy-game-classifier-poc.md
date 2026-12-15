# zekurio/alloy-game-classifier-poc

## Resumen

Alloy Game Classifier POC es un modelo de clasificación de imágenes desarrollado por zekurio que identifica a qué videojuego de PC pertenece una captura de pantalla. Se construye sobre el backbone ConvNeXt-Small preentrenado en ImageNet-22k y ajustado en ImageNet-1k (`timm/convnext_small.fb_in22k_ft_in1k`), al que se añade una cabeza de clasificación coseno para distinguir entre 73 juegos populares de PC. El modelo se distribuye en formato ONNX de archivo único (opsets 18, 190,2 MiB) y está pensado para ejecutarse con ONNX Runtime en CPU o GPU.

El modelo es un proof-of-concept archivado: el autor recomienda usar las versiones Tiny, Nano o Full de la colección de 723 juegos para instalaciones nuevas. Aun así, se mantiene por reproducibilidad y ofrece métricas sólidas: 89,47 % de top-1 y 96,12 % de top-5 en el split de test de un solo fotograma, y hasta 99,56 % de top-1 cuando se promedian los logits de cuatro fotogramas simulados. Además, incorpora detección de juegos no vistos mediante umbral de energía OOD (AUROC 0,9073) y umbral de confianza calibrado.

Es relevante ahora porque demuestra un pipeline completo de clasificación de gameplay con calibración, detección OOD y despliegue ligero en ONNX, una combinación poco común en modelos de este tipo y útil como referencia para sistemas de identificación de contenido de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (backbone `convnext_small.fb_in22k_ft_in1k`) con cabeza de clasificación coseno |
| Parametros totales | no disponible (peso ONNX de 190,2 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible (el repo incluye un archivo ONNX en float32; el tag `base_model:quantized` aparece en los metadatos) |
| Idiomas soportados | no disponible (modelo de visión sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (opsets 18), archivo único `model.onnx` |

## Arquitectura y entrenamiento

El modelo emplea el backbone ConvNeXt-Small (`convnext_small.fb_in22k_ft_in1k` de `timm`), una red convolucional moderna con bloques ConvNeXt y normalización LayerNorm, preentrenada en ImageNet-22k y ajustada en ImageNet-1k. Sobre las características penúltimas de 768 dimensiones se añade una cabeza de clasificación coseno que produce logits para 73 clases (una por juego). La entrada es un tensor `pixel_values` de forma `[batch, 3, 224, 224]` en RGB, obtenido mediante redimensionado bicúbico directo del fotograma completo a 224x224 (sin recorte central, para preservar las cuatro esquinas del HUD) y normalización con media y desviación estándar de ImageNet. El modelo devuelve dos salidas: `logits` (pre-softmax, `[batch, 73]`) y `embedding` (características L2-normalizadas de 768 dimensiones).

El entrenamiento se realizó en una GPU NVIDIA L4 de Google Colab durante 20 épocas con precisión mixta BF16, Mixup/CutMix, EMA y aumentaciones específicas de gameplay (recompresión JPEG, desenfoque, borrado aleatorio y sin volteo horizontal). La calibración posterior fija una temperatura `T = 0.797601`, un umbral de confianza de 0,35 y un umbral de energía OOD de -5,015806. Los datos de calibración OOD provienen de 626 capturas de 15 juegos no soportados. La evaluación agrupó capturas por autor y eliminó duplicados perceptuales.

## Capacidades

- Clasificación de capturas de pantalla de gameplay entre 73 juegos populares de PC.
- Detección de juegos no vistos (out-of-distribution) mediante umbral de energía y umbral de confianza calibrados.
- Agregación multi-fotograma: promediar logits de 3 a 5 fotogramas de un clip reduce errores debidos a menús, pantallas de carga o escenas oscuras.
- Extracción de embeddings de 768 dimensiones L2-normalizados para búsqueda por similitud o clustering.
- Inferencia en CPU y GPU mediante ONNX Runtime con un único archivo de 190,2 MiB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).

## Casos de uso

- Identificación automática de juego en capturas subidas a una plataforma: el modelo clasifica cada imagen en menos de 100 ms en CPU y devuelve top-1, top-5 y probabilidad calibrada, suficiente para etiquetar automáticamente bibliotecas de screenshots.
- Moderación y organización de contenido de gameplay en foros o comunidades: al agrupar por juego las capturas enviadas por usuarios, se facilita el filtrado y la categorización sin intervención manual.
- Detección de clips de juegos no soportados: el umbral de energía OOD (AUROC 0,9073) permite marcar capturas de juegos fuera del catálogo de 73 clases para revisión humana o reentrenamiento.
- Clasificación de clips de video en tiempo casi real: promediando logits de 3 a 5 fotogramas por clip se alcanza un 99,56 % de top-1 en la simulación de cuatro fotogramas, con latencias de 167 a 371 ms por lote de 4 fotogramas en CPU (Ryzen 5 5600X).
- Búsqueda visual por similitud: los embeddings de 768 dimensiones permiten construir un índice vectorial para recuperar capturas visualmente parecidas o agrupar escenas del mismo juego.
- Integración en pipelines de análisis de streaming: el modelo ONNX de archivo único se despliega con ONNX Runtime sin dependencias pesadas, adecuado para servidores sin GPU o entornos embebidos.
- Generación de datasets etiquetados: como clasificador con umbral de confianza, puede preetiquetar grandes volúmenes de capturas para entrenar modelos posteriores de la colección de 723 juegos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Split | Muestras | Top-1 | Top-3 | Top-5 | Macro F1 | ECE |
|---|---:|---:|---:|---:|---:|---:|
| Validación (un fotograma) | 1.601 | 89,82 % | 95,88 % | 97,00 % | 0,8964 | 0,0189 |
| Test (un fotograma) | 1.596 | 89,47 % | 95,30 % | 96,12 % | 0,8947 | 0,0230 |
| Test (simulación de cuatro fotogramas) | 1.825 | 99,56 % | 99,84 % | - | - | - |

| Métrica adicional | Valor |
|---|---:|
| AUROC de energía OOD en 15 juegos no vistos | 0,9073 |
| Latencia CPU (ONNX Runtime, Ryzen 5 5600X), 1 fotograma | ~50-91 ms |
| Latencia CPU, lote de 4 fotogramas | ~167-371 ms |

En una comparación posterior sobre clips reales (documentada en la model card de `alloy-game-classifier-v1-full`), este modelo identificó 203 de 228 clips repartidos entre 68 de sus 73 juegos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (peso ONNX de 190,2 MiB más activaciones de un lote pequeño de 224x224).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una NVIDIA L4, pero la inferencia es viable en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), aunque el modelo está optimizado para CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte de proveedores como `CPUExecutionProvider`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: ~50-91 ms por fotograma y ~167-371 ms por lote de 4 fotogramas en CPU (Ryzen 5 5600X) con ONNX Runtime; no se publican cifras de GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor referencia versiones alternativas de la misma familia:

| Modelo | Clases | Estado | Licencia | Enlace |
|---|---:|---|---|---|
| alloy-game-classifier-poc (este) | 73 | Archivado (proof-of-concept) | MIT | https://huggingface.co/zekurio/alloy-game-classifier-poc |
| alloy-game-classifier-v1 (Tiny) | 723 | Activo | MIT | https://huggingface.co/zekurio/alloy-game-classifier-v1 |
| alloy-game-classifier-v1-nano (Nano) | 723 | Activo | MIT | https://huggingface.co/zekurio/alloy-game-classifier-v1-nano |
| alloy-game-classifier-v1-full (Full) | 723 | Activo | MIT | https://huggingface.co/zekurio/alloy-game-classifier-v1-full |

No se han publicado comparativas con modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Cobertura limitada a 73 juegos populares de PC; los juegos no vistos se marcan mediante umbrales de energía y confianza, pero juegos visualmente similares de la misma saga o motor pueden producir falsos positivos en un solo fotograma.
- El modelo está archivado como proof-of-concept; el autor recomienda usar las versiones Tiny, Nano o Full de la colección de 723 juegos para instalaciones nuevas.
- La métrica histórica de cuatro fotogramas agrupa capturas separadas del mismo juego, no fotogramas consecutivos de un clip real; en clips reales el rendimiento es inferior (203 de 228 clips).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- No se documentan sesgos específicos, pero al ser un clasificador entrenado con capturas de autoría variable, puede verse afectado por sesgos de estilo visual, resolución o HUD de los datos de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con confianza alta en escenas ambiguas (menús, pantallas de carga, escenas oscuras); se mitiga con el promediado multi-fotograma y los umbrales calibrados.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- El modelo no procesa texto ni audio; su uso en producción debe limitarse a clasificación de imágenes de gameplay.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-poc
- Revisión original del prototipo: https://huggingface.co/zekurio/alloy-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- Versión Tiny (v1): https://huggingface.co/zekurio/alloy-game-classifier-v1
- Versión Nano (v1): https://huggingface.co/zekurio/alloy-game-classifier-v1-nano
- Versión Full (v1): https://huggingface.co/zekurio/alloy-game-classifier-v1-full
- Colección de 723 juegos: https://huggingface.co/collections/zekurio/alloy-game-classifiers-6b210bad4bc1fc17459b0029
- Backbone base: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
