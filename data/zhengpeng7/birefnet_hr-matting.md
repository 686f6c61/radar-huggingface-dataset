# ZhengPeng7/BiRefNet_HR-matting

## Resumen

BiRefNet_HR-matting es un modelo de segmentación de imágenes especializado en *image matting* de alta resolución con transparencia, desarrollado por Peng Zheng y colaboradores (Nankai University, Northwestern Polytechnical University, Aalto University, Shanghai AI Laboratory, entre otras instituciones). Forma parte de la familia BiRefNet (Bilateral Reference Network), presentada en el artículo "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (CAAI AIR 2024).

El modelo resuelve el problema de la extracción de primer plano con canal alfa de alta calidad en imágenes de hasta 2048x2048 píxeles, una tarea más exigente que la simple eliminación de fondo binaria porque requiere estimar la transparencia parcial en bordes y zonas semitransparentes (pelo, cristal, telas). Es relevante porque combina una arquitectura de referencia bilateral con entrenamiento a alta resolución, lo que permite obtener máscaras suaves y precisas sin post-procesado manual.

Cuenta con 220,7 millones de parámetros, se distribuye en formato safetensors con licencia MIT y está integrado en el ecosistema Hugging Face mediante la librería `birefnet` y `pytorch_model_hub_mixin`. El repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), red de segmentación basada en transformer con referencias bilaterales |
| Parametros totales | 220.700.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada entrenada a 2048x2048 |
| Tipos de cuantizacion | no disponible (el autor reporta evaluación en FP16) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imágenes de tipo *dichotomous image segmentation* (DIS), diseñada para separar primer plano y fondo con alta precisión en los bordes. La innovación principal es el módulo de **referencia bilateral**, que combina dos ramas de referencia (una de alto nivel semántico y otra de bajo nivel de detalle espacial) para propagar información entre ambas direcciones y reconstruir bordes finos. La arquitectura se apoya en un backbone tipo transformer/Swin y en módulos de decodificación multi-escala.

La variante `BiRefNet_HR-matting` está entrenada específicamente para *matting* con transparencia a resolución 2048x2048, lo que la diferencia de la versión `BiRefNet-matting` entrenada a 1024x1024. El checkpoint publicado corresponde a la época 135. No se detalla en la información disponible el número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO (no aplica en un modelo discriminativo de segmentación). El modelo se evalúa en modo FP16.

## Capacidades

- Segmentación de primer plano con canal alfa (matting con transparencia) en imágenes de alta resolución (hasta 2048x2048).
- Generación de máscaras suaves con valores de transparencia parcial en bordes y zonas semitransparentes.
- Segmentación dicotómica de imágenes (DIS), detección de objetos camuflados (COD) y detección de objetos salientes (SOD), según las etiquetas del repositorio.
- Eliminación de fondo (*background removal*) de alta calidad.
- Procesamiento de imagen únicamente: no soporta texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento (*thinking*).

## Casos de uso

- **E-commerce y catálogo de producto**: extracción de productos sobre fondo transparente para fichas de tienda online, aprovechando la resolución 2048x2048 para conservar detalle en bordes de telas, calzado y accesorios.
- **Edición fotográfica profesional**: generación de máscaras alfa para composición en Photoshop o pipelines de post-producción, donde la transparencia parcial en pelo y cristal es crítica.
- **Producción de vídeo y VFX**: integración en pipelines de rotoscopia asistida, usando el matting de alta resolución para aislar sujetos antes de la composición.
- **Publicidad y diseño gráfico**: creación automática de recortes de alta calidad para banners, cartelería y materiales promocionales sin intervención manual.
- **Procesamiento por lotes en backend**: servicio de eliminación de fondo vía API para plataformas de gestión de activos digitales (DAM), con inferencia en FP16 sobre GPU.
- **Investigación en visión por computador**: línea base para experimentos de DIS, COD y SOD, con pesos abiertos y licencia MIT que permiten reproducir y comparar resultados.
- **Automatización de flujos de impresión y merchandising**: preparación de artes con transparencia para serigrafía o impresión bajo demanda.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados en modo FP16:

| Dataset | Metodo | Resolucion | maxFm | wFmeasure | MAE | Smeasure | meanEm | HCE | maxEm | meanFm | adpEm | adpFm | mBA | maxBIoU | meanBIoU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TE-AM-2k | BiRefNet_HR-matting-epoch_135 | 2048x2048 | .974 | .997 | .989 | .002 | .998 | .987 | .988 | .961 | .981 | .000 | .879 | .965 | .893 |
| TE-P3M-500-NP | BiRefNet_HR-matting-epoch_135 | 2048x2048 | .980 | .996 | .989 | .002 | .997 | .987 | .989 | .880 | .900 | .000 | .853 | .947 | .897 |
| TE-AM-2k | BiRefNet-matting-epoch_100 | 1024x1024 | .973 | .996 | .990 | .003 | .997 | .987 | .989 | .987 | .991 | .000 | .846 | .952 | .890 |
| TE-P3M-500-NP | BiRefNet-matting-epoch_100 | 1024x1024 | .979 | .996 | .990 | .003 | .997 | .987 | .989 | .928 | .951 | .000 | .830 | .940 | .891 |
| TE-AM-2k | BiRefNet-matting-epoch_100 | 2048x2048 | .971 | .996 | .990 | .003 | .997 | .987 | .988 | .990 | .992 | .000 | .838 | .941 | .891 |
| TE-P3M-500-NP | BiRefNet-matting-epoch_100 | 2048x2048 | .978 | .995 | .990 | .003 | .996 | .987 | .989 | .955 | .971 | .000 | .818 | .931 | .891 |

La variante HR-matting mejora ligeramente en `maxBIoU` y `meanBIoU` frente a la versión estándar a 2048x2048, a costa de un `meanFm` inferior en TE-P3M-500-NP (.880 frente a .955).

## Requisitos de hardware

- **VRAM estimada**: con 220,7 M de parámetros, en FP16 los pesos ocupan aproximadamente 0,44 GB; sumando activaciones a 2048x2048 la inferencia requiere del orden de 4-8 GB de VRAM, aunque el autor no publica una cifra oficial.
- **GPU recomendadas**: NVIDIA A100, H100 o RTX 4090 para procesamiento por lotes a 2048x2048; RTX 3090/4080 como alternativa.
- **Consumer GPU**: cabe en GPUs de gama alta con 8-12 GB (RTX 3060 12 GB, RTX 4070), reduciendo la resolución de entrada si es necesario.
- **Opciones de despliegue**: inferencia nativa con PyTorch y la librería `birefnet`; exportación a ONNX o TensorRT no documentada en la información disponible; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrenamiento | Licencia | Enfoque |
|---|---|---|---|---|
| BiRefNet_HR-matting | 220,7 M | 2048x2048 | MIT | Matting con transparencia de alta resolución |
| BiRefNet-matting | no disponible | 1024x1024 | MIT | Matting con transparencia |
| BiRefNet (DIS general) | no disponible | 1024x1024 | MIT | Segmentación dicotómica general |
| REMBG / U2Net | no disponible | 320x320 | MIT (según variante) | Eliminación de fondo binaria |

La información disponible no incluye datos de benchmarks de los modelos comparables fuera de la propia familia BiRefNet, por lo que la comparación cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Modelo puramente de visión: no procesa texto ni instrucciones, por lo que no debe tratarse como un modelo multimodal conversacional.
- No se documentan sesgos específicos, pero al ser un modelo de segmentación entrenado con datasets de imágenes, puede fallar en dominios muy distintos a los de entrenamiento (imágenes médicas, satelitales, etc.).
- Riesgo de artefactos en bordes con fondos complejos o sujetos con transparencias extremas (cristal, humo, líquidos).
- La resolución de entrenamiento es 2048x2048; entradas muy superiores requerirán redimensionado o *tiling*, con posible pérdida de detalle.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; revisar la conservación del aviso de copyright.
- No se publican métricas de latencia ni requisitos de VRAM oficiales, por lo que el dimensionamiento en producción debe validarse empíricamente.
- El checkpoint corresponde a la época 135; no se detalla si existe una versión posterior ni su estabilidad frente a la actual.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet_HR-matting
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet
- Paper arXiv: https://arxiv.org/pdf/2401.03407
- Paper revista CAAI AIR: https://www.sciopen.com/article/pdf/10.26599/AIR.2024.9150038.pdf
- Página del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Modelo BiRefNet base: https://huggingface.co/ZhengPeng7/BiRefNet
- Modelo BiRefNet-matting: https://huggingface.co/ZhengPeng7/BiRefNet-matting
- Google Drive con material adicional: https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
- Colab de inferencia de imagen única: https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Colab de inferencia y evaluación: https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
