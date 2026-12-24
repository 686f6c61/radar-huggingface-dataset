# turhancan97/visbench-instance_segmentation-dinov2_vits14

## Resumen

`visbench-instance_segmentation-dinov2_vits14` es una cabeza de sonda (probe head) entrenada, no un modelo de visión completo. La publica el usuario turhancan97 dentro del proyecto VisBench, un marco de evaluación que ajusta módulos ligeros sobre características congeladas de backbones de visión para medir qué información contiene realmente dicha representación. En concreto, esta sonda se ha entrenado sobre características de `dinov2_vits14` para la tarea de segmentación de instancias.

El artefacto no incluye el backbone: hay que cargar `dinov2_vits14` por separado y alimentar la sonda con características extraídas con `pooling=mean` y `feature_mode=dense_only`. El cargador rechaza cualquier otra configuración porque, según el autor, una cabeza ajustada con un pooling y alimentada con otro produce formas correctas pero métricas plausibles y erróneas.

Su relevancia es metodológica: permite reproducir y auditar la evaluación de capacidades de representaciones visuales congeladas sin reentrenar el backbone. Los resultados publicados son modestos (mask mAP@50 de 0,2697 y box mAP@50 de 0,2868 sobre 20 clases), lo que refleja la dificultad de la tarea de segmentación de instancias a partir de características lineales o ligeramente proyectadas, no un fallo del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sonda de instancias sobre backbone ViT congelado (`dinov2_vits14`); arquitectura interna de la cabeza: no disponible |
| Parametros totales | No disponible (tamano del repo: 0,0 GB; la cabeza es ligera) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la informacion proporcionada (el repo pesa 0,0 GB) |

Metadatos adicionales de la model card:

| Campo | Valor |
|---|---|
| Backbone | `dinov2_vits14` |
| Backbone key | `dinov2/dinov2_vits14/224/7764ea0f912e` |
| Tarea | `instance_segmentation` (nivel `high_level`) |
| Pooling | `mean` (solicitado `mean`) |
| Feature mode | `dense_only` |
| Layers | `None` |
| Libreria | `visbench` |
| Tags | `visbench`, `probing`, `instance_segmentation` |

## Arquitectura y entrenamiento

La sonda es un módulo de predicción conectado a las características densas de un ViT-S/14 de DINOv2 con congelación del backbone. La entrada se procesa a 224 px y la máscara se predice a tamaño 14 (`mask_size=14`), con umbral de máscara 0,5 y clases agnósticas (`mask_classes=agnostic`), es decir, la máscara no se condiciona a la clase. La cabeza tiene `hidden_dim=0` y `mask_hidden_dim=0`, lo que indica proyecciones sin capas ocultas adicionales. El protocolo es `visbench_anchor_free_instance`, con hasta 100 detecciones por imagen, NMS con IoU 0,5 y puntuación mínima 0,05.

El ajuste se realizó durante 10 épocas con AdamW, learning rate 0,0005, weight decay 0,0001, warmup de 1,5 épocas y batch size 8. La pérdida combina focal loss (`focal_alpha=0.25`, `focal_gamma=2.0`) con un peso de caja de 2,0 y un peso de máscara de 1,0; las máscaras se entrenaron usando cajas ground truth (`mask_train_boxes=ground_truth`). La evaluación usa umbrales de IoU de 0,5 a 0,95 en pasos de 0,05. No se proporcionan datos sobre el conjunto de entrenamiento, su composición, su número de imágenes ni el método de generación de las etiquetas, más allá de que se puntúan 20 clases.

## Capacidades

- Predicción de cajas delimitadoras y máscaras de instancia sobre imágenes de 224 px, con 20 clases evaluables.
- Funciona exclusivamente sobre características de `dinov2_vits14` extraídas con `pooling=mean` y `feature_mode=dense_only`; otras configuraciones se rechazan en la carga.
- Señal de evaluación reproducible: permite cuantificar qué capacidad de segmentación de instancias llevan las características del backbone congelado.
- No es un modelo generativo ni multimodal: no hay texto, tool calling, agentes ni razonamiento multi-paso.
- No hay capacidades de visión en lenguaje natural, respuesta a preguntas visuales ni descripción de imágenes.
- Capacidad multilingüe: no aplica.

## Casos de uso

- Auditoría de representaciones: usar la sonda para medir si un checkpoint concreto de `dinov2_vits14` conserva capacidad de segmentación de instancias, comparando `box_map_50` y `mask_map_50` frente a los valores de referencia (0,2868 y 0,2697).
- Selección de backbone en un pipeline de visión: cuantificar con una sonda barata (10 épocas, batch 8) qué backbone congelado conviene antes de invertir en un detector o segmentador completo.
- Investigación reproducible: servir como punto de referencia dentro de VisBench para comparar `dinov2_vits14` con otros backbones bajo el mismo protocolo `visbench_anchor_free_instance`.
- Evaluación de destilación o compresión: comprobar cuánta capacidad de segmentación de instancias sobrevive tras destilar el backbone, sin reentrenar cabezas desde cero en cada checkpoint.
- Prototipado de detección de objetos en fases tempranas: con 73,6473 detecciones por imagen y puntuación mínima 0,05, sirve para generar propuestas iniciales de cajas en conjuntos pequeños de 20 clases antes de pasar a un modelo especializado.
- Verificación de integraciones: comprobar que la extracción de características (`pooling=mean`, `feature_mode=dense_only`, 224 px) y la carga del hub de VisBench funcionan de extremo a extremo en un entorno de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `box_map_50` | 0,2868 |
| `mask_map_50` | 0,2697 |
| `mask_map_50_95` | 0,1002 |
| `classes_scored` | 20,0000 |
| `detections_per_image` | 73,6473 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible. Las métricas anteriores son las únicas reportadas en la model card y corresponden a la sonda sobre `dinov2_vits14` con `pooling=mean` y `feature_mode=dense_only`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La sonda es un módulo ligero (el repositorio ocupa 0,0 GB), pero el consumo real depende del backbone `dinov2_vits14`, que no se distribuye en este artefacto.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del backbone (ViT-S/14, entrada de 224 px), cabe en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño del backbone ViT-S/14; el dato no está confirmado en la documentación.
- Opciones de despliegue: la única vía documentada es la librería `visbench` (`visbench.get_backbone("dinov2_vits14")` y `load_probe_from_hub`). vLLM, llama.cpp, Ollama y TGI no son aplicables a una cabeza de sonda de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `turhancan97/visbench-instance_segmentation-dinov2_vits14` | `dinov2_vits14` | Segmentación de instancias (sonda) | 224 px | mask mAP@50 0,2697; box mAP@50 0,2868 | No disponible | HF (0 descargas, 0 likes) |
| Otras sondas de VisBench | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Segmentadores de instancias entrenados de extremo a extremo (p. ej. Mask R-CNN, Mask2Former) | No disponible | Segmentación de instancias | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos en la información proporcionada para establecer una comparativa cuantitativa. El modelo comparable más directo son otras sondas del mismo proyecto VisBench, cuyos datos de benchmarks no se han incluido.

## Limitaciones y advertencias

- No es un modelo autónomo: sin cargar `dinov2_vits14` como backbone y extraer características con `pooling=mean` y `feature_mode=dense_only`, la sonda no funciona; el cargador rechaza otras configuraciones.
- Las métricas publicadas son bajas (mask mAP@50 de 0,27 y mask mAP@50-95 de 0,10), por lo que no es adecuada para producción sin un modelo especializado.
- Las máscaras se entrenaron con cajas ground truth (`mask_train_boxes=ground_truth`), lo que puede inflar la calidad percibida de la máscara frente al uso real con cajas predichas.
- Las máscaras son agnósticas a la clase (`mask_classes=agnostic`): no distinguen la clase de cada píxel.
- El umbral de puntuación es 0,05, muy permisivo, con hasta 100 detecciones por imagen y una media de 73,6473: cabe esperar muchas detecciones de baja confianza.
- No se indica licencia, por lo que el uso comercial no está autorizado explícitamente y debe consultarse con el autor.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni riesgo de alucinación; al ser una tarea de segmentación, el riesgo relevante es de falsos positivos y máscaras mal localizadas.
- El artefacto tiene 0 descargas y 0 likes y fue creado en noviembre de 2026, por lo que no cuenta con validación comunitaria.
- No se especifica el conjunto de evaluación ni el número de imágenes, así que las métricas no son directamente comparables con publicaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-instance_segmentation-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
