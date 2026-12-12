# radical-ai/semsketch

## Resumen

SemSketch es un modelo de extracción de características visuales publicado por Radical AI como parte de su herramienta de segmentación interactiva para imágenes de microscopía. Se trata de un ViT-S/16 de DINOv3 (concretamente `timm/vit_small_patch16_dinov3.lvd1689m`) al que se le han eliminado los embeddings posicionales rotatorios (RoPE) y se les ha sustituido por un sesgo de distancia ALiBi compartido entre cabezas de atención. Posteriormente se ha destilado sobre OpenImages a resolución de 512 píxeles durante 20 épocas.

La motivación técnica es concreta: al prescindir de posiciones absolutas, las características densas del modelo se mantienen consistentes ante cambios arbitrarios de tamaño de imagen y recortes, algo crítico en microscopía donde las regiones de interés pueden aparecer en cualquier zona del campo visual y a distintas escalas. El checkpoint se usa como extractor por defecto en el pipeline `dino+ssd1b+sam3+vulture` de SemSketch, combinado con upsampling bilineal.

El repositorio también aloja una copia byte a byte del checkpoint SAM 3 de Meta (bajo licencia SAM), incluida únicamente para que los usuarios de SemSketch puedan instalarlo sin descargas con gating. Radical AI no ha creado ni modificado SAM 3, y los pesos DINOv3-ALiBi se distribuyen bajo la licencia DINOv3, no bajo la GPL de SemSketch. El modelo tiene un tamaño de repositorio de 3,9 GB, aunque los pesos del embedder en sí ocupan unos 360 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16) derivado de DINOv3, con RoPE eliminado y sesgo ALiBi compartido en atención |
| Parametros totales | no disponible (ViT-S/16 de timm, aproximadamente 21 M según la arquitectura base, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 512 px en entrenamiento, `dynamic_img_size=True`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | DINOv3 License (`license: other`, `license_name: dinov3`); SAM 3 aparte bajo SAM License |
| Formato de pesos | `.pth` (checkpoint PyTorch con estado de optimizador y metadatos); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de un ViT-S/16 de DINOv3 preentrenado (`vit_small_patch16_dinov3.lvd1689m`) y le aplica una modificación estructural: elimina los embeddings posicionales rotatorios y los reemplaza por un sesgo de distancia ALiBi compartido que SemSketch inyecta en la atención mediante la clase `semsketch.model.feats.upsampler.SharedAlibiBias`. Al no depender de posiciones absolutas, las representaciones densas son invariantes a traslaciones y a cambios de resolución, lo que permite procesar recortes y escalas arbitrarias sin degradar la coherencia de las features.

El entrenamiento consiste en una destilación sobre el conjunto OpenImages a 512 píxeles durante 20 épocas. La model card no detalla el número de tokens de imagen procesados, la composición exacta del dataset más allá de OpenImages, ni si se aplicaron técnicas de alineación adicionales. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; la única modificación arquitectónica relevante es la sustitución de RoPE por ALiBi.

## Capacidades

- Extracción de características densas de imagen (image feature extraction), orientada a segmentación.
- Consistencia de features ante cambios de tamaño y recortes gracias a la ausencia de posiciones absolutas.
- Segmentación interactiva de imágenes de microscopía dentro del pipeline SemSketch.
- Upsampling bilineal de las features para alinearlas con la resolución de entrada.
- Integración con SSD-1B y Vulture (procedentes de sus repositorios originales) y con SAM 3 de Meta para el pipeline completo.
- Compatible con `timm` (`timm.create_model(..., num_classes=0, dynamic_img_size=True)`).
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento; es exclusivamente un modelo visual.

## Casos de uso

- Segmentación interactiva de microscopía: el modelo actúa como extractor de features para que el usuario seleccione regiones y SemSketch proponga máscaras; la invariancia a posición y escala evita que la calidad caiga al mover el campo visual o cambiar el zoom.
- Análisis de imágenes histológicas en pipelines de investigación: al mantener features consistentes entre recortes, se pueden procesar mosaicos de portaobjetos por separado y combinar las representaciones sin artefactos de borde.
- Preprocesado para modelos de segmentación tipo SAM 3: las features densas del embedder alimentan la etapa de segmentación, y el repositorio incluye el checkpoint de SAM 3 para simplificar el despliegue.
- Extracción de embeddings para búsqueda o agrupamiento de imágenes científicas: las representaciones invariantes a resolución permiten comparar imágenes capturadas con distintos aumentos o encuadres.
- Prototipado de herramientas de anotación asistida: integrable en interfaces donde el usuario dibuja trazos o cajas y el modelo genera propuestas de máscara en tiempo de interacción.
- Investigación en representaciones visuales invariantes: sirve como punto de partida para estudiar el efecto de sustituir RoPE por ALiBi en ViT pequeños sobre tareas densas.
- Fine-tuning para dominios de imagen específicos (microscopía de fluorescencia, contraste de fases) partiendo de un backbone pequeño y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint del embedder ocupa unos 360 MB en disco y, al ser un ViT-S/16, la inferencia cabe holgadamente en GPUs de consumo, aunque no se documentan cifras exactas.
- GPU recomendadas: no disponible; por tamaño del backbone, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para el embedder, pero el pipeline completo con SSD-1B, Vulture y SAM 3 (este último de 3,45 GB en disco) eleva notablemente los requisitos.
- Cabe en GPU de consumo: previsiblemente sí para el embedder aislado; el pipeline completo requiere más memoria y no se especifica.
- Opciones de despliegue: carga directa con `timm` y PyTorch; el sesgo ALiBi debe añadirse mediante el loader de SemSketch (`semsketch.model.feats.upsampler.SharedAlibiBias`) para reproducir las features de entrenamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SemSketch (ALiBi DINOv3-S/16) | ViT-S/16 (aprox. 21 M, no confirmado) | Imagen 512 px en entrenamiento, tamaño dinámico | Extracción de features / segmentación | DINOv3 License | Hugging Face (`radical-ai/semsketch`) |
| DINOv3 ViT-S/16 (`timm/vit_small_patch16_dinov3.lvd1689m`) | ViT-S/16 | Tamaño dinámico con RoPE | Extracción de features | DINOv3 License | Hugging Face / timm |
| SAM 3 (Meta) | no disponible | Segmentación con conceptos | Segmentación | SAM License | Hugging Face (`facebook/sam3`) |

La comparación directa con otros embedders de microscopía no está disponible en la información proporcionada. Frente al DINOv3 ViT-S/16 original, la diferencia clave es la sustitución de RoPE por ALiBi, que aporta invariancia posicional a costa de un reentrenamiento por destilación sobre OpenImages.

## Limitaciones y advertencias

- Modelo exclusivamente visual: no procesa texto ni ofrece razonamiento, tool calling ni capacidades multilingües.
- No se documentan sesgos conocidos; al entrenarse sobre OpenImages, puede heredar los sesgos de ese dataset, especialmente en dominios alejados de la microscopía.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir segmentaciones incorrectas o features poco discriminativas en dominios visuales no representados.
- El sesgo ALiBi no está incluido en los pesos: hay que usar el loader de SemSketch para obtener features que coincidan con el entrenamiento; cargar el checkpoint solo con `timm` y `model.rope = None` no reproduce exactamente el comportamiento entrenado.
- Licencia DINOv3: es necesario revisar sus términos para uso comercial; no está cubierto por la GPL de SemSketch.
- El checkpoint `sam3.pt` del repositorio es una redistribución de Meta bajo SAM License, con términos de uso aceptable y control de exportaciones; no está avalado por Meta y su fuente autoritativa es `facebook/sam3`.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- El repositorio incluye estado de optimizador y metadatos de entrenamiento, lo que aumenta el tamaño en disco respecto a los pesos puros.

## Enlaces

- Hugging Face: https://huggingface.co/radical-ai/semsketch
- Repositorio SemSketch: https://github.com/Radical-AI/SemSketch
- Licencia DINOv3: https://huggingface.co/radical-ai/semsketch/blob/main/LICENSE-DINOv3.md
- Licencia SAM 3 (copia): https://huggingface.co/radical-ai/semsketch/blob/main/LICENSE-SAM3.md
- SAM 3 en Hugging Face (Meta): https://huggingface.co/facebook/sam3
- SAM 3 en GitHub (Meta): https://github.com/facebookresearch/sam3
- Paper SAM 3: https://ai.meta.com/research/publications/sam-3-segment-anything-with-concepts/
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
