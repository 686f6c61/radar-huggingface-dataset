# yAissin/pixel-flip

## Resumen

Pixel-Flip es un modelo de visión por computador para forense de imágenes aéreas, desarrollado por el equipo BitFlip (autor yAissin) para la competición TSYP14, Track 3, donde obtuvo el segundo puesto. Su tarea es determinar si una imagen de satélite o aérea ha sido editada o generada por IA, y en caso afirmativo localizar las regiones manipuladas mediante una máscara de segmentación.

El modelo se construye sobre el codificador DINOv3 ConvNeXt-Tiny de Meta (preentrenado en LVD-1689M) al que se añade un decodificador U-Net, una rama a resolución completa, una cabeza de máscara y una cabeza de clasificación de tres clases (auténtica, editada, sintética). Cuenta con 32,3 millones de parámetros y se distribuye como checkpoint de PyTorch de 123 MB junto con un fichero JSON de umbrales calibrados.

Es relevante porque aborda un problema creciente en teledetección: la proliferación de imágenes satelitales manipuladas o generadas sintéticamente que pueden distorsionar análisis geográficos, verificaciones de daños o estudios ambientales. El modelo ofrece tanto una decisión a nivel de imagen como una localización a nivel de píxel, pensado como herramienta de apoyo a la revisión humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-Tiny (codificador) + U-Net (decodificador) + rama a resolución completa + cabeza de máscara + cabeza de clasificación de 3 clases |
| Parámetros totales | 32,3 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | dinov3-license (uso solo de investigación y no comercial; restricciones de uso militar, bélico, nuclear, espionaje y armas) |
| Formato de pesos | PyTorch checkpoint (`gdd_convnext_dinov3_v5.pt`, 123 MB) + `detector.json` con umbrales calibrados |
| Pipeline | image-segmentation |
| Modelo base | facebook/dinov3-convnext-tiny-pretrain-lvd1689m |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea un codificador DINOv3 ConvNeXt-Tiny preentrenado por Meta sobre el dataset LVD-1689M, sobre el que se monta un decodificador U-Net para la predicción de máscaras de segmentación. Además, incorpora una rama a resolución completa que preserva detalle fino, una cabeza de máscara para localizar las regiones manipuladas y una cabeza de clasificación de tres clases que distingue entre imagen auténtica, editada y sintética. El total de parámetros es de 32,3 M.

El entrenamiento se realizó sobre el dataset GDD (geodf/gdd), que incluye fMoW, Million-AID y xBD, complementado con EuroSAT RGB y baldosas falsificadas generadas a partir de este, WHU-RS19 y RSSCN7. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de visión de este tipo). El modelo se acompaña de un fichero `detector.json` con umbrales calibrados que deben usarse en lugar del umbral almacenado en el checkpoint.

## Capacidades

- Detección de manipulación en imágenes aéreas y de satélite: clasifica cada imagen como auténtica, editada o sintética.
- Localización de regiones manipuladas mediante máscara de segmentación a nivel de píxel.
- Detección de distintos tipos de edición: empalmes (splices), ediciones de color, copy-move y desenfoque (blur).
- Detección de imágenes generadas por IA, con buen rendimiento en generadores no vistos durante el entrenamiento.
- Funciona sobre imágenes de gran tamaño y sobre baldosas Sentinel-2 de 64 px.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Verificación de imágenes satelitales en estudios ambientales: el modelo puede señalar si una imagen de teledetección usada en informes de deforestación o cambios de uso del suelo ha sido editada, aportando una máscara de las zonas sospechosas para revisión humana.
- Análisis de daños en catástrofes: en evaluaciones post-desastre basadas en imágenes aéreas (por ejemplo, xBD), el modelo ayuda a detectar posibles manipulaciones en las imágenes recibidas antes de extraer conclusiones operativas.
- Control de calidad en pipelines de datos de observación de la Tierra: integrado como filtro previo en la ingesta de imágenes, marca automáticamente las que presentan indicios de edición o generación sintética para su exclusión o revisión.
- Detección de desinformación geográfica: en contextos de verificación periodística o de análisis de conflicto, el modelo sirve como primera barrera para identificar imágenes satelitales falsificadas difundidas en redes.
- Auditoría de conjuntos de datos de entrenamiento: permite revisar datasets de teledetección antes de usarlos para entrenar otros modelos, detectando muestras manipuladas o sintéticas.
- Investigación en forense de imágenes: como línea base reproducible para estudiar técnicas de detección de manipulaciones (splices, copy-move, blur) en imágenes de satélite y comparar con nuevos métodos.
- Análisis de baldosas Sentinel-2 a pequeña escala: para conjuntos de imágenes de 64 px, el modelo detecta el 99,4 % de empalmes y ediciones de color, siendo útil en cribados masivos de mosaicos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Imágenes grandes: generadores y lugares como en entrenamiento | AUC 0,987 |
| Imágenes grandes: generadores no vistos | AUC 0,995 |
| Imágenes grandes: lugares no vistos | AUC 0,971 |
| Máscara de edición | F1 0,65 |
| Baldosas Sentinel-2 de 64 px: empalmes y ediciones de color | 99,4 % detectados |
| Baldosas Sentinel-2 de 64 px: copy-move | 65 % detectados |
| Baldosas Sentinel-2 de 64 px: blur | 24 % detectados |
| Falsas alarmas en 22.000 baldosas Sentinel-2 no vistas | 0,7 % |
| Falsas alarmas en imágenes aéreas DOTA | 42 % |
| Falsas alarmas en Million-AID | ~5 % |
| Objetos pequeños copiados dentro de una imagen | 36 % detectados |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 32,3 M de parámetros en precisión completa el checkpoint ocupa 123 MB, por lo que la inferencia cabe holgadamente en GPU de gama media y en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en precisión completa.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), dado el reducido número de parámetros.
- Opciones de despliegue: el modelo se distribuye como checkpoint de PyTorch (`weights_only=True`) y el código de carga (`enc_unet.py`, `detector.py`) está en el Space de demostración; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo se apoya en el codificador DINOv3 ConvNeXt-Tiny de Meta como base, pero no se ofrecen comparativas con otros detectores de manipulación de imágenes satelitales.

## Limitaciones y advertencias

- Las falsas alarmas dependen fuertemente del tipo de imagen: 42 % en imágenes aéreas DOTA y aproximadamente 5 % en Million-AID, frente al 0,7 % en Sentinel-2.
- Los objetos pequeños copiados dentro de una imagen solo se detectan el 36 % de las veces.
- La detección de desenfoque (blur) es muy baja (24 %).
- El modelo está diseñado exclusivamente para imágenes aéreas y de satélite; no debe usarse con otro tipo de imágenes.
- El resultado es una pista para revisión humana, no una prueba concluyente.
- Los pesos son públicos, por lo que un atacante puede estudiarlos para diseñar imágenes que evadan el detector; no debe confiarse únicamente en este modelo.
- Licencia restrictiva: uso solo de investigación y no comercial debido a los datos de entrenamiento; la licencia DINOv3 prohíbe usos militares, bélicos, nucleares, de espionaje y relacionados con armas.
- Algunos datasets de entrenamiento tienen licencias poco claras o restringidas (WHU-RS19 con licencia incierta, RSSCN7 solo para investigación y uso académico, xBD con CC BY-NC-SA), lo que refuerza la restricción de uso no comercial.
- No se dispone de información sobre sesgos específicos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yAissin/pixel-flip
- Demo (Space): https://huggingface.co/spaces/yAissin/pixel-flip
- Código en GitHub: https://github.com/Yassin-ayedi/Pixel-Flip
- Dataset GDD: https://huggingface.co/datasets/geodf/gdd
- EuroSAT RGB (Zenodo): https://zenodo.org/records/7711810
- Copia WHU-RS19: https://huggingface.co/datasets/jonathan-roberts1/WHU-RS19
- Copia RSSCN7: https://huggingface.co/datasets/jonathan-roberts1/RSSCN7
- Modelo base DINOv3 ConvNeXt-Tiny: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
