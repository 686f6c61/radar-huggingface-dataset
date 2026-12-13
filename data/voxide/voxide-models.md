# voxide/voxide-models

## Resumen

Voxide models es una colección de exportaciones ONNX de modelos de segmentación y extracción de características orientadas a microscopía y imagen médica, publicada por el proyecto Voxide (un visor de volúmenes con aceleración GPU para microscopía). El repositorio no entrena ningún modelo propio: empaqueta checkpoints upstream sin modificaciones en formato ONNX para que puedan ejecutarse en CPU mediante ONNX Runtime dentro de la aplicación Voxide y en pipelines externos.

El núcleo de la colección son los pares encoder/decoder de SAM 2.1 (en sus variantes Hiera Tiny, Small, Base+ y Large) para segmentación interactiva en cortes 2D, y SAM-Med3D turbo para volúmenes 3D. A ellos se suman seis modelos de extracción de características para el clasificador por píxel de Voxide (DINOv2 ViT-S/14 y ViT-B/14 con registers, los dos primeros bloques de VGG16, el backbone Cellpose cyto3 y los encoders ViT-T de micro-sam para microscopía óptica y electrónica), un modelo de detección de puntos (Spotiflow `hybiss`) y un modelo de segmentación de núcleos (StarDist `2D_versatile_fluo`).

La relevancia práctica es doble: por un lado ofrece artefactos ONNX listos para inferencia en CPU sin dependencia de PyTorch, con verificación SHA-256 por fichero; por otro, la licencia es heterogénea (Apache-2.0, BSD-3-Clause y CC-BY-4.0 según el fichero), lo que obliga a revisar la procedencia de cada artefacto antes de usarlo en producción. No es un modelo de lenguaje: no genera texto ni razona, sino que produce máscaras y mapas de características sobre imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (SAM 2.1), ViT con registers (DINOv2), CNN (VGG16, Cellpose), ViT-T (micro-sam), 3D U-Net-like (SAM-Med3D turbo) |
| Parametros totales | no disponible (solo se publican tamanos de fichero ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión; no hay ventana de tokens) |
| Tipos de cuantizacion | no disponible; el autor declara exportaciones sin cuantización ("No fine-tuning, quantization or other change to the weights") |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | per-file: Apache-2.0, BSD-3-Clause y CC-BY-4.0 según el fichero |
| Formato de pesos | ONNX (opset 18, IR version 8) |
| Libreria | ONNX Runtime (ejecución en CPU) |
| Tamano del repositorio | 2,4 GB |
| Pipeline declarado | mask-generation |
| Modelos base | facebook/sam2.1-hiera-tiny, -small, -base-plus, -large; facebook/dinov2-with-registers-small, -base |

## Arquitectura y entrenamiento

Los modelos son exportaciones de inferencia de checkpoints upstream, generadas con PyTorch 2.9.0 y convertidas a ONNX (opset 18, IR version 8). El autor indica explícitamente que no hay fine-tuning, cuantización ni modificación de pesos: se trata de los mismos parámetros que los originales, solo reempaquetados. Cada modelo de segmentación se divide en un par encoder/decoder, lo que permite cachear el embedding de la imagen una vez y reutilizarlo en sucesivas iteraciones de prompt (puntos, cajas o máscaras), el patrón habitual de la segmentación interactiva tipo SAM.

SAM 2.1 emplea un backbone Hiera jerárquico con atención en memoria para propagación temporal en vídeo; SAM-Med3D turbo adapta la filosofía promptable a volúmenes médicos 3D. DINOv2 con registers incorpora tokens de registro para mitigar artefactos de atención en parches de bajo contenido. VGG16 se recorta a sus dos primeros bloques como extractor de bajo nivel, Cellpose cyto3 aporta un backbone preentrenado en citoplasma celular y micro-sam proporciona encoders ViT-T específicos de microscopía óptica y electrónica. No se documentan en la información disponible los volúmenes de entrenamiento, la composición de datasets ni si hubo RLHF/DPO (no aplicable en esta familia).

## Capacidades

- Segmentación interactiva 2D promptable con SAM 2.1 en cuatro escalas (Tiny, Small, Base+, Large), con compromiso calidad/velocidad seleccionable.
- Segmentación 3D de volúmenes médicos con SAM-Med3D turbo, orientada a estructuras anatómicas en imagen médica.
- Extracción de características por píxel para entrenar clasificadores: DINOv2 ViT-S/14 y ViT-B/14, VGG16 bloques 1-2, Cellpose cyto3 y encoders micro-sam ViT-T (óptica y electrónica).
- Detección de puntos (spot detection) con Spotiflow `hybiss`, típica en imágenes de hibridación in situ y microscopía de fluorescencia.
- Segmentación de núcleos con StarDist `2D_versatile_fluo`.
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU ni PyTorch en tiempo de ejecución.
- Verificación de integridad por SHA-256 de cada fichero antes de cargarlo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Segmentación interactiva en el visor Voxide: el usuario hace clic sobre una célula en un corte 2D y el par encoder/decoder SAM 2.1 Tiny (110 MB + 17 MB) devuelve la máscara; al cachear el embedding del encoder, los clics sucesivos son baratos y la experiencia se mantiene fluida en CPU.
- Anotación asistida de datasets de microscopía: usar SAM 2.1 Hiera Large (853 MB de encoder) para generar máscaras de alta calidad que luego se corrigen manualmente, reduciendo el coste de etiquetado frente a la anotación desde cero.
- Segmentación volumétrica en imagen médica: SAM-Med3D turbo procesa volúmenes 3D completos, adecuado para delimitar órganos o lesiones en estudios de imagen donde el enfoque 2D por cortes pierde coherencia espacial.
- Conteo y localización de núcleos: StarDist `2D_versatile_fluo` sobre imágenes de fluorescencia permite obtener instancias nucleares separadas, base para análisis de proliferación o citometría de imagen.
- Detección de puntos subdifracción: Spotiflow `hybiss` localiza transcritos o moléculas individuales en imágenes de hibridación, un paso previo al análisis cuantitativo de expresión.
- Clasificación por píxel con features preentrenadas: extraer mapas de DINOv2 ViT-B/14 o del backbone Cellpose cyto3 y entrenar un clasificador ligero encima, aprovechando representaciones robustas sin entrenar desde cero con datasets pequeños.
- Integración en pipelines de análisis de imagen en servidores sin GPU: al ser ONNX ejecutable en CPU con ONNX Runtime, los modelos encajan en entornos de CI o clústeres sin aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tamanos de fichero y hashes SHA-256, no métricas de calidad de máscara (IoU, Dice) ni de throughput.

## Requisitos de hardware

- VRAM: no aplica en el modo previsto; los modelos están pensados para ejecutarse en CPU con ONNX Runtime. El consumo es de RAM del sistema, no de VRAM.
- RAM estimada: proporcional al tamano del encoder cargado; SAM 2.1 Tiny ocupa unos 110 MB de pesos y SAM 2.1 Large unos 853 MB, más el espacio de activaciones de la imagen de entrada.
- GPU: no se documenta soporte GPU en la información disponible; el autor describe ejecución en CPU. Podría ejecutarse con el provider CUDA de ONNX Runtime, pero no está declarado ni validado.
- GPU de consumo: irrelevante para el caso de uso declarado; cualquier equipo con CPU moderna y RAM suficiente puede ejecutar los modelos.
- Despliegue: ONNX Runtime (principal), integración nativa en la aplicación Voxide mediante importación de modelos o descarga desde el repositorio con `huggingface_hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxide models (esta ficha) | no disponible (tamanos ONNX de 1 MB a 853 MB) | no aplica | no disponible | per-file (Apache-2.0, BSD-3-Clause, CC-BY-4.0) | Hugging Face, ONNX |
| SAM 2.1 original (Meta) | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | GitHub, checkpoints PyTorch |
| SAM-Med3D original | no disponible en la informacion | no aplica | no disponible | no disponible en la informacion | GitHub, checkpoints PyTorch |
| Cellpose / StarDist / Spotiflow originales | no disponible en la informacion | no aplica | no disponible | BSD-3-Clause (Cellpose, StarDist) | GitHub, pesos propios |

La comparativa se limita a procedencia y licencia porque la información proporcionada no incluye métricas de rendimiento de ninguna de las alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts en lenguaje natural; las entradas son imágenes y prompts geométricos (puntos, cajas, máscaras).
- Licencia heterogénea por fichero: es imprescindible verificar la licencia concreta de cada artefacto (Apache-2.0, BSD-3-Clause o CC-BY-4.0) antes de uso comercial; el campo `license: other` del repositorio no basta.
- Obligaciones de atribución: las licencias BSD-3-Clause y CC-BY-4.0 exigen atribución y, en el caso de CC-BY, condiciones adicionales; la model card remite a las secciones de atribución de cada familia.
- Sin cuantización publicada: los ficheros ONNX son de precisión completa, por lo que el coste en RAM y latencia en CPU puede ser alto para los encoders grandes (SAM 2.1 Large, 853 MB).
- Sin datos de benchmarks: no hay evidencia publicada en el repositorio sobre calidad de máscara o robustez en dominios distintos al de entrenamiento original.
- Dependencia de la aplicación Voxide para el flujo completo: la descarga automática, la verificación SHA-256 y el descubrimiento por nombre de fichero están implementados en esa aplicación; fuera de ella hay que gestionar manualmente los pares encoder/decoder y los nombres exactos.
- Riesgo de uso fuera de dominio: los modelos están orientados a microscopía e imagen médica; su comportamiento en fotografía natural u otros dominios no está documentado.
- Sesgos: no disponibles en la información proporcionada; en imagen médica, la composición del dataset original condiciona el rendimiento por población y modalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voxide/voxide-models
- Perfil del autor: https://huggingface.co/voxide
- SAM 2.1 (Meta): https://github.com/facebookresearch/sam2
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- SAM-Med3D: https://github.com/uni-medical/SAM-Med3D
- Paper SAM-Med3D: https://arxiv.org/abs/2310.15161
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper VGG16: https://arxiv.org/abs/1409.1556
- Paper SAM-Med3D / referencia adicional citada en tags: https://arxiv.org/abs/2408.15954
- Paper Cellpose (referencia citada en tags): https://arxiv.org/abs/2309.16588
