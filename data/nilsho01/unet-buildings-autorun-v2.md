# nilsho01/unet-buildings-autorun-v2

## Resumen

`nilsho01/unet-buildings-autorun-v2` es un modelo de segmentación de instancias de huellas de edificios en imágenes de teledetección de muy alta resolución (VHR). Lo desarrolla el usuario nilsho01 dentro del proyecto `fair-models` y es la continuación de `nilsho01/unet-buildings-autorun-v1`, con la misma arquitectura y receta de entrenamiento, pero ampliando el conjunto de datos con 3.293 chips del Open Cities AI Challenge (tier 1), pasando de 15.906 a 19.199 chips de entrenamiento.

Se trata de una U-Net con encoder EfficientNet-B4 preentrenado en ImageNet, implementada con `segmentation-models-pytorch` y con una cabeza de 4 salidas sigmoideas (máscara, distancia normalizada, frontera y centreness) que se decodifican mediante una watershed controlada por marcadores usando los h-maxima del canal de centreness. El modelo opera sobre recortes de 256×256 píxeles y está pensado para la extracción automática de edificios a partir de ortoimágenes aéreas y satelitales.

Su relevancia radica en que mejora a v1 en las métricas de segmentación de instancias (PQ de validación 57,30 frente a 56,74; PQ de benchmark 51,08 frente a 49,95) manteniendo una licencia permisiva Apache-2.0 y publicando pesos tanto en PyTorch (`.pth`) como en ONNX (opset 18, batch dinámico), lo que facilita su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder EfficientNet-B4 (segmentation-models-pytorch), cabeza `dist4` de 4 canales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 256×256 píxeles |
| Tipos de cuantizacion | no disponible (pesos en FP32; exportación ONNX estándar) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pth`) y ONNX (`model.onnx`, opset 18, batch dinámico) |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica con encoder EfficientNet-B4 inicializado con pesos de ImageNet y una cabeza de segmentación `dist4` que produce cuatro mapas sigmoideos: máscara de edificio, distancia normalizada al centro de la instancia, frontera y centreness. La decodificación a instancias se realiza con una watershed controlada por marcadores, sembrada con los h-maxima del canal de centreness dentro de la máscara. La configuración de decodificación está en `best_threshold.json["decode"]`: umbral de máscara 0,5, h 0,4, mínimo 30 píxeles y TTA con las 4 rotaciones (d4).

El entrenamiento usa 19.199 chips de 256×256 (15.906 del pool v2 más 3.293 chips del Open Cities AI Challenge tier 1), 60 épocas, batch 32, Adam con learning rate 2e-3 en el decoder y 2e-4 en el encoder, EMA 0,99, semilla 42, y las pérdidas `--legacy-seg-loss --sep-weight 10 --sep-sigma 4 --boundary-weight 4`. La validación corresponde al fold 3 del split `cv_folds_clean_oc/cv_folds.csv` (2.651 chips, 1.532 poblados), con todos los chips de Open Cities asignados a entrenamiento. El checkpoint publicado es el de mejor PQ de validación (época 60 de 60). Los argumentos completos están en `config.json`.

## Capacidades

- Segmentación de instancias de edificios sobre imágenes aéreas y satelitales de muy alta resolución (recortes de 256×256 píxeles, RGB de 3 canales).
- Producción de cuatro mapas por píxel: máscara binaria, distancia normalizada, frontera y centreness, que permiten separar edificios adyacentes mediante watershed.
- Detección de huellas individuales en escenas densas (estratos de densidad 50+ edificios por chip) y dispersas.
- Evaluación con TTA d4 (cuatro rotaciones) integrada en el protocolo de inferencia.
- Exportación a ONNX con dimensión de batch dinámica, salida `(N,4,256,256)` en logits, alineada con PyTorch hasta 6e-5.
- No dispone de soporte de tool calling, agentes, razonamiento multilingüe ni capacidades de texto: es exclusivamente un modelo de visión.

## Casos de uso

- Actualización de cartografía de edificios a partir de ortoimágenes: el modelo genera máscaras de instancia que, tras la watershed, se pueden vectorizar a polígonos y comparar con bases existentes (por ejemplo OpenStreetMap) para detectar altas y bajas.
- Respuesta a desastres: procesar imágenes aéreas post-evento para estimar edificios afectados o desaparecidos, aprovechando que el modelo se entrenó con datos de África, Myanmar y otras regiones del Open Cities AI Challenge.
- Control de crecimiento urbano: detectar nuevas construcciones en series temporales de imágenes VHR comparando las instancias segmentadas entre fechas.
- Monitorización de asentamientos informales: la segmentación por instancias permite contar y medir edificios individuales en áreas densas (estrato de densidad 50+ con PQ de 49,54 en benchmark).
- Integración en pipelines de teledetección: la exportación ONNX con batch dinámico permite desplegar el modelo en servicios de inferencia sobre lotes de chips de 256×256 sin dependencia de PyTorch.
- Generación de datasets de entrenamiento: usar las máscaras e instancias como preetiquetado automático para revisión humana en proyectos de anotación de huellas de edificios.
- Análisis de exposición y vulnerabilidad: combinar el conteo y área de edificios segmentados con capas de riesgo (inundación, sismo) para estimar población expuesta.

## Benchmarks y rendimiento

Resultados publicados en la model card (una sola semilla; validación en fold 3 limpio con 2.651 chips, benchmark `nilsho01/vhr-buildings-benchmark-v1` con 400 chips; instancias menores de 30 px ignoradas; TTA d4):

| Modelo | val PQ | val SQ | val RQ | bench PQ | bench SQ | bench RQ |
|---|---|---|---|---|---|---|
| `unet-effb4-dist3-buildings` | 56,06 | 79,03 | 70,93 | 49,30 | 76,28 | 64,63 |
| autorun v1 | 56,74 | 79,25 | 71,59 | 49,95 | 76,37 | 65,40 |
| **este modelo** | **57,30** | **79,53** | **72,06** | **51,08** | **76,69** | **66,60** |
| Δ vs v1 | +0,56 | +0,27 | +0,46 | +1,13 | +0,31 | +1,21 |

Desglose por estrato de tamaño (PQ, benchmark, v1 → este modelo): 0–8 px 12,66 → 11,58 (−1,07); 8–12 px 28,89 → 29,67 (+0,78); 12–16 px 42,27 → 43,30 (+1,03); 16–24 px 53,00 → 54,59 (+1,58); 24–40 px 58,21 → 59,14 (+0,93); 40+ px 60,97 → 62,11 (+1,14).

Desglose por densidad (PQ, benchmark): 1–9 edificios 57,70 → 56,76 (−0,94); 10–49 50,64 → 51,61 (+0,97); 50+ 47,89 → 49,54 (+1,65). Por región (PQ, benchmark): África 50,18 → 51,49; Myanmar 51,14 → 52,08; Otros 41,85 → 43,32. IoU por píxel en benchmark: 74,21 → 74,41. Chips vacíos con al menos un falso positivo: 9,9 % → 10,9 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño del repositorio (0,2 GB) y la arquitectura U-Net con EfficientNet-B4, los pesos en FP32 ocupan del orden de cientos de MB, pero no se publica una medición de VRAM.
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeño para ejecutarse en GPU consumer (por ejemplo RTX 3090/4090) y también en CPU, pero no se aportan datos de latencia ni throughput.
- Cabe en GPU consumer: sí, por tamaño de pesos (0,2 GB de repositorio), aunque no hay cifras oficiales de consumo.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` (código de ejemplo en la model card) y ONNX Runtime mediante `model.onnx` (opset 18, batch dinámico). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | PQ benchmark | Disponibilidad |
|---|---|---|---|---|---|
| `nilsho01/unet-buildings-autorun-v2` | U-Net + EfficientNet-B4, cabeza dist4 | 256×256 RGB | Apache-2.0 | 51,08 | Hugging Face (`.pth` y `.onnx`) |
| `nilsho01/unet-buildings-autorun-v1` | U-Net + EfficientNet-B4, misma receta | 256×256 RGB | Apache-2.0 | 49,95 | Hugging Face |
| `unet-effb4-dist3-buildings` | U-Net + EfficientNet-B4, cabeza dist3 | 256×256 RGB | no disponible | 49,30 | no disponible |

No se dispone de comparativas con otros modelos de segmentación de edificios (por ejemplo SpaceNet o variantes de Mask R-CNN) en la información proporcionada.

## Limitaciones y advertencias

- Edificios pequeños (lado inferior a 8 px) siguen siendo un punto débil y empeoran ligeramente respecto a v1 (PQ de benchmark 11,58 frente a 12,66).
- Chips dispersos (1–9 edificios) pierden 0,94 PQ en el benchmark respecto a v1.
- Tasa de falsos positivos del 10,9 % en chips vacíos del benchmark (10,2 % en validación).
- Los resultados provienen de una única semilla; el autor indica que no se ha medido la estabilidad de las diferencias de ~0,5 PQ para este modelo.
- El modelo está entrenado sobre datos de África, Myanmar y otras regiones del Open Cities AI Challenge; el rendimiento en otras geografías (estrato "Otros", PQ 43,32 en benchmark) es notablemente inferior.
- La licencia de los pesos es Apache-2.0, pero las imágenes y etiquetas base tienen atribución obligatoria: "© OpenStreetMap contributors, OpenAerialMap" (imágenes © OpenAerialMap contributors; etiquetas © OpenStreetMap contributors, ODbL-1.0) y "Open Cities AI Challenge, GFDRR Labs / Radiant MLHub, 2020" (imágenes CC BY 4.0, etiquetas ODbL-1.0).
- El autor indica que no se usaron datos CC BY-NC (como RAMP) para este modelo.
- La decodificación a instancias depende de la watershed con los parámetros de `best_threshold.json`; cambiar umbrales o el mínimo de 30 px altera las métricas de instancia.
- No es un modelo de propósito general: no procesa texto, no soporta tool calling ni razonamiento, y solo acepta recortes de 256×256 píxeles RGB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nilsho01/unet-buildings-autorun-v2
- Modelo predecesor: https://huggingface.co/nilsho01/unet-buildings-autorun-v1
- Dataset de benchmark: https://huggingface.co/datasets/nilsho01/vhr-buildings-benchmark-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nilsho01/vhr-buildings-automatic-annotation-v3-oc
- Dataset base de imágenes y etiquetas: https://huggingface.co/datasets/hotosm/vhr-building-segmentation
- Open Cities AI Challenge (GFDRR Labs / Radiant MLHub, 2020): doi 10.34911/rdnt.f94cxb
