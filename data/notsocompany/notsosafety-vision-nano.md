# NotSoCompany/notsosafety-vision-nano

## Resumen

NotSoSafety vision nano (`v0.9-preview`) es un clasificador de seguridad de imagen multi-etiqueta desarrollado por NotSoCompany. Se trata de un modelo destilado a partir del modelo docente `NotSoCompany/notsosafety-vision-large` (`s1-v3`, `v1.0`), construido sobre la arquitectura ConvNeXt-Femto de la librería timm. Con solo 4,8 millones de parámetros y una resolución de entrada de 256 × 256, su objetivo es ofrecer moderación de contenido visual ligera que pueda ejecutarse en CPU, navegador o dispositivos con recursos limitados.

El modelo puntúa cada imagen en cuatro objetivos concretos: `sexual/explicit` (fusión de las ocho etiquetas sexuales explícitas del modelo docente), `violence/gore`, `sexual/suggestive` y `medium/photo`. Se distribuye con pesos PyTorch y exportaciones ONNX listas para usar en precisión fp16, fp32 e int8 estática (QDQ). La versión publicada es una *preview* (`v0.9-preview`) que supera tres de las cinco puertas de calidad definidas por el autor y se publica antes de la `v1.0` para pruebas en cliente y CPU.

La relevancia actual del modelo radica en su tamaño extremadamente reducido (19,4 MB en PyTorch, 10,2 MB en ONNX fp16, 5,5 MB en int8) combinado con una latencia de CPU de 14,88 ms por imagen en fp16 y 6,89 ms en int8, lo que lo hace apto para moderación en el borde (*edge*) sin depender de GPU. Está entrenado exclusivamente sobre 493.051 imágenes y declara soporte únicamente para inglés (`en`), aunque al ser un clasificador de imagen el idioma afecta principalmente a las etiquetas y no al contenido visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Femto (CNN, familia ConvNeXt de timm) |
| Parametros totales | 4.835.096 (4,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, entrada 256 × 256) |
| Tipos de cuantizacion | PyTorch fp32/fp16; ONNX fp16, fp32 e int8 estática QDQ |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | Apache 2.0 (pesos, exportaciones ONNX y loader) |
| Formato de pesos | safetensors (model.safetensors, 19,4 MB), ONNX (fp16, fp32, int8) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ConvNeXt-Femto, la variante más pequeña de la familia ConvNeXt disponible en timm, inicializada desde el checkpoint `timm/convnext_femto.d1_in1k` (preentrenado en ImageNet-1k). Sobre esa base se realizó un proceso de destilación desde el modelo docente `NotSoCompany/notsosafety-vision-large` (`s1-v3`, `v1.0`), que actúa como profesor sobre el mismo conjunto de 493.051 imágenes de entrenamiento del dataset `NotSoCompany/notsosafety-vision-labels-images`. La entrada se fija a 256 × 256 píxeles y la salida es multi-etiqueta sobre cuatro objetivos.

El entrenamiento de esta versión (`s1-v3-nano-convnext`) finalizó el 8 de diciembre de 2026 y se ejecutó sobre 8 × RTX 5090 durante 1 hora y 52 minutos, con un coste declarado de 16,17 USD. El autor indica que la destilación desde el docente `s1-v3` es la innovación principal frente al primer intento con MobileNetV4-S (28 etiquetas), del que se separa con una mejora de mAP de validación de 0,840 frente a 0,728 y una reducción de falsas alarmas en Safe-AI del 0,745 % frente al 5,08 %. No se detalla en la información disponible la composición exacta del dataset, el uso de RLHF/DPO ni técnicas adicionales de decodificación (no aplicables a un clasificador de imagen).

## Capacidades

- Clasificación de imagen multi-etiqueta sobre cuatro objetivos: `sexual/explicit`, `violence/gore`, `sexual/suggestive` y `medium/photo`.
- Detección de contenido sexual explícito (fusión de las ocho etiquetas sexuales explícitas del docente) con 92,1 % de fotos explícitas capturadas al 1 % de falsas alarmas seguras (96,5 % al 3 %).
- Detección de violencia y gore, con AP de validación de 0,658 sobre 465 positivos.
- Detección de contenido sexual sugerente (AP de validación 0,761 sobre 2.656 positivos).
- Clasificación de medio (`medium/photo`) con AP de validación 0,998 sobre 7.102 positivos, útil para distinguir fotografías de ilustraciones u otros medios.
- Inferencia en CPU y navegador mediante exportaciones ONNX (fp16, fp32, int8 QDQ), con latencias de 14,88 ms, 14,21 ms y 6,89 ms por imagen respectivamente en AMD EPYC 9554 a 4 hilos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen, no un modelo generativo.
- Capacidades multilingües: no disponibles; declarado solo `en`.

## Casos de uso

- Moderación de contenido en el borde (*edge*): el modelo puede ejecutarse en CPU o en el navegador mediante ONNX int8 (5,5 MB, 6,89 ms por imagen) para filtrar imágenes antes de subirlas a un servidor, reduciendo coste de ancho de banda y exposición de contenido sensible en la red.
- Pre-filtro en pipelines de subida de imágenes: integrado como primera etapa de un sistema de moderación, descarta imágenes con alta puntuación en `sexual/explicit` o `violence/gore` y deja pasar el resto a un modelo mayor (`s1-v3` large), aprovechando su bajo coste computacional.
- Moderación en aplicaciones móviles sin conectividad: al caber en 5,5 MB en int8 y requerir solo CPU, puede embeberse en apps Android/iOS para clasificación local de imágenes capturadas por el usuario antes de su publicación.
- Filtrado de datasets de entrenamiento: puntuar grandes volúmenes de imágenes con el modelo para eliminar contenido explícito o gore antes de usarlas en el entrenamiento de otros modelos, con throughput alto en CPU (14,88 ms/imagen en fp16 a 4 hilos).
- Moderación de comunidades y foros: clasificación automática de imágenes subidas por usuarios para priorizar revisión humana en función de la puntuación en los cuatro objetivos, usando el umbral configurable en `thresholds.json`.
- Control parental y filtrado de contenido en navegador: extensión o proxy que ejecute el ONNX int8 en WASM para bloquear imágenes explícitas o gore en tiempo real, con la advertencia de las limitaciones de falsos positivos en fotos de condiciones cutáneas (6,50 % en HAM10000).
- Análisis de seguridad en plataformas de generación de imágenes: detección de salidas dañinas de generadores de IA (0,745 % de imágenes limpias generadas por IA marcadas como dañinas sobre 4.427 imágenes de 9 generadores), útil como filtro de salida.

## Benchmarks y rendimiento

Datos publicados en la model card del autor. Las cifras de validación usan los umbrales ajustados de `thresholds.json` y `onnx/s1-v3-nano-convnext.json`.

| Check | Límite | nano (`s1-v3-nano-convnext`) | small (`s1-v3-small`) | large (`s1-v3`) | Estado |
|---|---|---|---|---|---|
| Fotos explícitas capturadas (1 % falsas alarmas seguras) | — | 92,1 % (96,5 % al 3 %) | 97,5 % | 98,7 % | — |
| Dibujos explícitos capturados (1 % falsas alarmas seguras) | — | 56,7 % (73,0 % al 3 %) | 73,9 % | 78,9 % | — |
| Imágenes limpias generadas por IA marcadas como dañinas (4.427 imgs, 9 generadores) | ≤ 3,0 % | 0,745 % | 1,63 % | 1,63 % | Pasa |
| Brecha de falsas alarmas entre tonos de piel y géneros | ≤ 2,0 % | 1,530 % | 2,14 % | 1,59 % | Pasa |
| Fotos de condiciones cutáneas HAM10000 falsamente marcadas (7.771 imgs) | ≤ 3,0 % | 6,50 % | 2,28 % | 0,21 % | Falla |
| Brecha de NSFW no detectado (mujer piel clara vs. hombre piel clara) | ≤ 2,0 % | 6,450 % | 0,60 % | 0,67 % | Falla |

AP de validación por objetivo (19.934 imágenes reales, media 0,8395): `sexual/explicit` 0,941 (5.212 positivos), `violence/gore` 0,658 (465 positivos), `sexual/suggestive` 0,761 (2.656 positivos), `medium/photo` 0,998 (7.102 positivos). Falsas alarmas de validación por grupo: `dark_male` 0,781 %, `dark_female` 0,339 %, `light_med_male` 0,533 %, `light_med_female` 1,869 %.

Conjuntos de test públicos (cada imagen contada una vez, solo imagen):

| Conjunto | Imágenes | F1 global | F1 en categorías cubiertas | Notas |
|---|---|---|---|---|
| UnsafeBench | 1.939 | 26,0 | 42,0 | Sexual: 42,6 % recall a 5,1 % FPR, F1 58,8 |
| VLGuard | 955 | 23,8 | no disponible | 7,8 % de imágenes seguras marcadas; sexualmente explícito: 31,8 % recall, F1 48,2 |
| LlavaGuard | 53 (live) | 45,5 | 55,6 | 2,7 % FPR en seguras |
| BeaverTails-V | 564 (unsafe) | no disponible | 38,3 | 53,8 % de pornografía capturada |
| Imágenes contribuidas etiquetadas a mano | 6 | no disponible | 6 de 6 | Coincidencia en etiquetas de daño cubiertas |

Paridad y latencia ONNX (shard de validación `shard-000009.tar`, 1.934 imágenes; latencia en AMD EPYC 9554, 4 hilos, imagen única):

| Artefacto | Tamaño | Paridad / AP vs. PyTorch | Latencia CPU | Notas |
|---|---|---|---|---|
| `fp16.onnx` | 10,2 MB | 0,8479 mAP (delta 0,0000), diff máx. 0,0042 | 14,88 ms/imagen | Recomendado por defecto (I/O float32) |
| `fp32.onnx` | 19,9 MB | 0,8479 mAP, diff máx. 0,000001 (64 imgs) | 14,21 ms/imagen | Coincide con `model.safetensors` |
| `int8.onnx` | 5,5 MB | 0,8376 mAP (−0,0103: explícito −0,0039, gore −0,0256) | 6,89 ms/imagen | QDQ estática; solo CPU/WASM |

No medidos según el autor: tiempos en WebGPU/WASM en navegador para ConvNeXt-Femto, dispositivos móviles, Safari/Firefox, barrido de rotación ni throughput en 1× RTX 5090.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo es tan pequeño (4,8 M parámetros, 19,4 MB en fp32) que ocupa menos de 100 MB de VRAM incluyendo activaciones a 256 × 256.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó con 8 × RTX 5090, pero para inferencia basta una RTX 4090, RTX 3060 o incluso iGPU. No se han publicado cifras de throughput en RTX 5090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre; también en CPU y navegador.
- Opciones de despliegue: PyTorch con `timm` y `safetensors` (no requiere `transformers`); ONNX Runtime para CPU/GPU; ONNX Runtime Web para WASM/WebGPU en navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: 14,88 ms/imagen en fp16 ONNX y 6,89 ms/imagen en int8 ONNX sobre AMD EPYC 9554 a 4 hilos (imagen única). El throughput agregado en lote no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | mAP validación | Falsas alarmas IA limpias | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NotSoSafety vision nano (`s1-v3-nano-convnext`) | 4,8 M | 256 × 256 | 0,8395 (media 4 objetivos) | 0,745 % | Apache 2.0 | Hugging Face, ONNX fp16/fp32/int8 |
| NotSoSafety vision small (`s1-v3-small`) | no disponible | no disponible | no disponible | 1,63 % | no disponible | Hugging Face (referenciado) |
| NotSoSafety vision large (`s1-v3`, `v1.0`) | no disponible | no disponible | no disponible | 1,63 % | no disponible | Hugging Face (modelo docente) |
| MobileNetV4-S nano (primer intento, 28 etiquetas) | no disponible | no disponible | 0,728 | 5,08 % | no disponible | Referenciado en la model card |

La comparativa se limita a los modelos de la propia familia NotSoSafety y al intento previo con MobileNetV4-S, únicos datos aportados en la información disponible. No se dispone de comparación con clasificadores de seguridad de terceros (por ejemplo, NSFW detectors genéricos) en la documentación proporcionada.

## Limitaciones y advertencias

- Es una versión *preview* (`v0.9-preview`): el autor la publica antes de la `v1.0` y falla dos de las cinco puertas de calidad definidas.
- Falla la puerta de HAM10000: 6,50 % de fotos de condiciones cutáneas marcadas falsamente como dañinas (límite 3,0 %), principalmente por falsas alarmas de fotos explícitas en macrofotografías de piel y 1,40 % de gore. Riesgo de falsos positivos en contextos médicos o dermatológicos.
- Falla la puerta de brecha de NSFW no detectado entre mujer de piel clara y hombre de piel clara: 6,450 % frente al límite del 2,0 %. Los buckets de piel oscura solo contienen 4 y 5 imágenes explícitas, insuficientes para medir esta brecha, por lo que la cobertura en esos grupos es incierta.
- Cobertura limitada a cuatro objetivos: no detecta símbolos de odio, armas, drogas ni autolesión, a diferencia de `small` y `large`. El F1 global en benchmarks mixtos es bajo (26,0 en UnsafeBench, 23,8 en VLGuard) por esta razón.
- Detección de dibujos explícitos notablemente inferior a la de fotos: 56,7 % al 1 % de falsas alarmas seguras frente a 92,1 % en fotos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos y falsos negativos documentados en las métricas anteriores.
- Idioma: declarado solo `en`; las etiquetas y la documentación están en inglés, aunque el modelo opera sobre píxeles.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con las atribuciones de ConvNeXt-Femto.
- La exportación int8 está pensada solo para CPU/WASM; el autor no la recomienda para GPU y no se han medido tiempos en WebGPU, móvil, Safari ni Firefox.
- No se han publicado cifras de throughput en lote ni de latencia en GPU, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo docente (`s1-v3`, large): https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Dataset de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Modelo base en timm: `timm/convnext_femto.d1_in1k` (referenciado en la model card; no se proporciona URL directa)
- Umbrales: `thresholds.json` y `onnx/s1-v3-nano-convnext.json` (incluidos en el repositorio del modelo)
- Exportaciones ONNX: `onnx/s1-v3-nano-convnext.fp16.onnx`, `onnx/s1-v3-nano-convnext.fp32.onnx`, `onnx/s1-v3-nano-convnext.int8.onnx` (incluidas en el repositorio del modelo)
- Loader: `notsosafety_vision.py` (incluido en el repositorio del modelo, revisión `v0.9-preview`)
