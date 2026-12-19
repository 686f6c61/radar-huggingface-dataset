# ZhengPeng7/BiRefNet

## Resumen

BiRefNet (Bilateral Reference Network) es un modelo de segmentación de imágenes de alta resolución desarrollado por Peng Zheng y colaboradores de la Universidad de Nankai, la Universidad Politécnica del Noroeste, la Universidad Nacional de Defensa de China, la Universidad de Aalto, el Laboratorio de IA de Shanghái y la Universidad de Trento. Resuelve el problema de la segmentación dicotómica de imágenes (DIS), es decir, separar el objeto principal del fondo con bordes muy precisos, y se publicó en CAAI AIR 2024.

El modelo se basa en una arquitectura de red neuronal convolucional con referencias bilaterales (bilateral reference) que combina información de alto y bajo nivel para refinar los bordes de la máscara. Con 220,7 millones de parámetros, está diseñado para trabajar a resolución de 1024x1024 píxeles y se distribuye bajo licencia MIT, lo que facilita su uso comercial.

Su relevancia actual radica en que ofrece una alternativa open source de alta calidad para tareas de eliminación de fondo, generación de máscaras y segmentación de objetos camuflados o salientes, con más de 743.000 descargas en Hugging Face y una demo interactiva en Spaces. Es compatible con la librería `transformers` mediante `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con referencias bilaterales (BiRefNet) |
| Parametros totales | 220.700.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se recomienda FP16 en inferencia) |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

BiRefNet es una red neuronal convolucional diseñada específicamente para segmentación dicotómica de imágenes de alta resolución. Su innovación principal es el mecanismo de referencia bilateral, que combina características de alto nivel (semántica) y de bajo nivel (detalle espacial) mediante módulos de atención y fusión, permitiendo obtener máscaras con bordes muy precisos incluso en objetos con estructuras finas. El modelo procesa imágenes a 1024x1024 píxeles y está pensado para tareas de DIS (Dichotomous Image Segmentation), detección de objetos camuflados (COD) y detección de objetos salientes (SOD).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). El modelo se distribuye con código personalizado (`custom_code`) y requiere `trust_remote_code=True` al cargarse con `transformers`. La implementación oficial y el model zoo están en el repositorio de GitHub del autor.

## Capacidades

- Segmentación dicotómica de imágenes de alta resolución (1024x1024) con bordes precisos.
- Eliminación de fondo (background removal) y generación de máscaras (mask generation).
- Detección de objetos camuflados (Camouflaged Object Detection).
- Detección de objetos salientes (Salient Object Detection).
- Compatible con la pipeline `image-segmentation` de `transformers` mediante `AutoModelForImageSegmentation`.
- Inferencia en GPU con precisión FP16 (`birefnet.half()`) para reducir consumo de memoria.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de visión especializado).
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Eliminación de fondo en fotografías de producto: el modelo genera máscaras precisas a 1024x1024, adecuado para e-commerce donde se requiere separar el producto del fondo con bordes limpios.
- Segmentación de objetos camuflados en imágenes de fauna o entornos naturales: su entrenamiento en COD permite detectar animales u objetos que se confunden con el fondo.
- Generación de máscaras para pipelines de edición de imagen: se puede integrar como paso previo a modelos de inpainting o composición para aislar regiones de interés.
- Procesamiento por lotes en servidores con GPU: al ser un modelo de 220M de parámetros en FP16, cabe en GPUs consumer y permite inferencia batch para automatizar tareas de recorte.
- Extracción de sujetos en imágenes médicas o científicas donde se necesita separar una región de interés del fondo con alta fidelidad de borde.
- Integración en aplicaciones web mediante la demo de Hugging Face Spaces o despliegue propio con la librería `birefnet` y pesos safetensors.
- Análisis de imágenes satelitales o aéreas para aislar edificios, vehículos o masas de agua mediante segmentación binaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-4 GB en FP16 para una imagen de 1024x1024 (220,7M de parámetros a 2 bytes por parámetro ≈ 441 MB de pesos, más activaciones y buffers).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en GPUs con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: `transformers` con `AutoModelForImageSegmentation` y `trust_remote_code=True`; librería `birefnet`; código oficial de GitHub; Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet | 220,7M | 1024x1024 | Segmentación DIS/COD/SOD | MIT | Hugging Face, GitHub |
| SAM (Segment Anything) | no disponible | no disponible | Segmentación general | Apache 2.0 | Meta AI |
| U2-Net | no disponible | no disponible | SOD | Apache 2.0 | GitHub |
| IS-Net | no disponible | no disponible | DIS | MIT | GitHub |

No se dispone de datos comparativos de rendimiento en la información proporcionada para establecer una comparativa cuantitativa con estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de segmentación, puede tener sesgos en la detección de objetos según el dominio de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero puede producir máscaras incorrectas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); la resolución de entrada está fijada a 1024x1024 en los ejemplos de uso.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución.
- Caveats para producción: requiere `trust_remote_code=True` al cargar con `transformers`, lo que implica ejecutar código personalizado del autor; el código en Hugging Face puede no ser la versión más reciente (se recomienda clonar el repositorio de GitHub para la versión actualizada); el repo pesa 3,1 GB.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet
- GitHub: https://github.com/ZhengPeng7/BiRefNet
- Paper arXiv: https://arxiv.org/pdf/2401.03407
- Paper journal (CAAI AIR 2024): https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Página del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Google Drive (recursos): https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
- Colab inferencia single image: https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Colab inferencia y evaluación: https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl
