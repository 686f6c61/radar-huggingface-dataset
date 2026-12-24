# UGREENDEV/RK182X-VIT-dinov3-vitl16-pretrain-lvd1689m

## Resumen

RK182X-VIT-dinov3-vitl16-pretrain-lvd1689m es un artefacto de inferencia en formato RKNN derivado de `facebook/dinov3-vitl16-pretrain-lvd1689m`, publicado por UGREENDEV para su ejecución en los SoC de Rockchip RK1820 y RK1828. Se trata de un ViT (Vision Transformer) de tipo «large/patch 16» entrenado con el paradigma de autoaprendizaje DINOv3 de Meta y destinado a extracción de características visuales, no a generación de texto.

La relevancia de esta ficha radica en que permite desplegar un encoder visual de última generación sobre hardware embebido con NPU (no GPU) en una configuración muy agresiva: resolución 224x224, cuantización w4a16 y reparto en 8 núcleos NPU del chip. El repositorio ocupa 0,2 GB, muy por debajo del peso de los pesos originales en safetensors, lo que lo hace viable en dispositivos con memoria limitada.

El modelo es una derivación cuantizada del modelo original: no incluye cabecera de clasificación ni decode de texto, sino que devuelve descriptores visuales (embeddings) para tareas posteriores como búsqueda por similitud, agrupamiento o clasificación con cabecera aguas abajo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) DINOv3 |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 224x224 píxeles) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponibles (tarea visual, sin entrada de texto) |
| Licencia | dinov3-license (licencia «other» de Meta) |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Resolucion de entrada | 224x224 |
| Nucleos NPU | 8 |
| Chips objetivo | RK1820, RK1828 |
| Repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo original `facebook/dinov3-vitl16-pretrain-lvd1689m` es un ViT de la familia DINOv3, entrenado con auto-supervisión (sin etiquetas) sobre un gran corpus de imágenes (el sufijo `lvd1689m` hace referencia al dataset LVD-1689M). La variante prosigue el preentrenamiento con el objetivo de aprender representaciones densas que sirvan tanto para tareas globales (clasificación) como locales (segmentación, detección). El checkpoint `pretrain` es la base sin ajuste fino para usar como extractor de características.

En este repositorio, el modelo no se distribuye en su forma original, sino convertido con RKNN Toolkit y cuantizado a w4a16 para ejecutarse en la NPU de los RK1820/RK1828. El autor indica explícitamente que se trata de «artefactos convertidos derivados de los pesos originales», no pesos sin modificar. La cuantización de pesos a 4 bits y activaciones a 16 bits es la única configuración disponible en la versión de runtime indicada (v1.1.0). No se publican detalles sobre número de tokens/imágenes de entrenamiento, ni si el proceso de conversión introdujo ajuste de calibración adicional (no disponible).

## Capacidades

- Extracción de características de imagen a 224x224, devolviendo embeddings listos para downstream.
- Aprendizaje y recuperación visual: por su origen DINOv3, genera features semánticamente densas aptas para similitud.
- Compatible con pipelines de clasificación, agrupamiento (clustering), búsqueda por similitud y segmentación cuando se acompaña de cabeceras o módulos adicionales.
- Ejecución en NPU Rockchip (RK1820, RK1828) bajo RKNN Runtime v1.1.0.
- No incluye cabecera de clasificación (advertencia explícita en la model card: «a downstream classification head is not included»).
- No realiza generación de texto, tool calling, ni razonamiento multilingüe (modelo perceptual).
- No soporta audio ni vídeo de forma nativa (la configuración incluida es una imagen 224x224).

## Casos de uso

- Búsqueda de imágenes por similitud en dispositivos embebidos: el embedding de las imágenes se calcula en la NPU y se compara mediante distancia coseno o producto escalar contra un índice vectorial, permitiendo búsqueda local sin servidor.
- Clasificación de imágenes en el edge: se extrae el vector con este modelo y se entrena una cabecera lineal o MLP en un host con los embeddings, útil en cámaras inteligentes y control de calidad industrial por ser 224x224 y 8 núcleos NN.
- Clasificación de contenido para filtrado en dispositivos: clustering de imágenes por categoría (p. ej. detección de contenido inapropiado) combinando los embeddings con un clasificador externo.
- Agrupación y etiquetado de galerías (face grouping en el sentido amplio de similitud no biométrica, o agrupación de productos): sirve para deduplicar y ordenar colecciones fotográficas en dispositivos de memoria limitada.
- Segmentación y detección como backbone congelado: las características densas de DINOv3 son adecuadas como entrada a cabeceras de segmentación o detección aguas abajo, incluso cuando el modelo no se reentrena.
- Aplicaciones de recomendación visual: generar embeddings de catálogo de productos a 224x224 en el edge para recomendar productos visualmente similares en tiendas o apps.
- Recuperación multivectorial en sistemas de vídeo: aunque la ventana nativa es una imagen, las features por fotograma permiten construir índices temporales de similitud visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (ImageNet k-NN, linear probing, etc.) para esta variante cuantizada. Cualquier comparativa con el modelo original `facebook/dinov3-vitl16-pretrain-lvd1689m` deberá hacerse por cuenta del usuario, y la cuantización w4a16 puede degradar la calidad de los descriptores respecto al checkpoint en float16.

## Requisitos de hardware

- Entorno objetivo: SoC Rockchip RK1820 y RK1828 con NPU de 8 núcleos; no se distribuyen pesos en formatos estándar (safetensors, GGUF) y no se documenta ejecución en CPU o GPU convencional.
- Memoria: el repositorio completo ocupa 0,2 GB; los archivos de la configuración concreta (w4a16) ocupan menos, lo que permite cargar el modelo en RAM/NPU de dispositivos embebidos con poca memoria.
- GPU compatible: no procede — el artefacto es RKNN y requiere la NPU del chip Rockchip. No se indica soporte para A100, H100, RTX 4090 ni similares.
- Consumer GPU: no soportado con este formato; para ejecutar el modelo original en GPU habría que usar `facebook/dinov3-vitl16-pretrain-lvd1689m` en PyTorch/ONNX.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el toolkit RKNN Toolkit correspondiente. No está diseñado para vLLM, llama.cpp, Ollama ni TGI (es un ViT de imagen, no un LLM).
- Verificación de versiones: antes de ejecutar, comprobar en el dispositivo con `rknn-smi -v` que el runtime instalado coincide con v1.1.0 (indicación de la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Despliegue/Disponibilidad |
|---|---|---|---|---|---|
| RK182X-VIT-dinov3-vitl16-pretrain-lvd1689m (este) | ViT-L/16 DINOv3 cuantizado w4a16 en RKNN | no disponible | 224x224 | dinov3-license | Solo NPU RK1820/RK1828, runtime 1.1.0 |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ViT-L/16 DINOv3 original | no disponible | 224x224 | dinov3-license | PyTorch/Transformers, GPU/CPU |
| Otros ViT de extracción visual (p. ej. SigLIP, CLIP ViT-L/14) | ViT-L/16 | no disponible | resoluciones variables | según modelo (Apache-2.0 en varios) | ONNX, Transformers, TensorRT |

La ventaja diferencial de esta variante es la cuantización w4a16 en RKNN, que habilita despliegue embebido con NPU; la contrapartida es la restricción al hardware Rockchip y la falta de soporte directo en herramientas estándar.

## Limitaciones y advertencias

- Solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0; un desajuste de versión en el dispositivo puede provocar errores de carga o resultados incorrectos.
- El artefacto es una derivación cuantizada, no los pesos originales; la degradación de calidad por cuantización w4a16 no está cuantificada en la documentación.
- No incluye cabecera de clasificación; requiere añadir una cabecera aguas abajo.
- La licencia dinov3-license debe revisarse íntegramente en el archivo LICENSE y las atribuciones en NOTICE; las restricciones de uso comercial del modelo base se heredan a esta derivación. El autor declara explícitamente que «los artefactos son derivados convertidos» y «siguen sujetos a la licencia del modelo original».
- También rigen las licencias de RKNN Toolkit y RKNN Runtime, y las bibliotecas de runtime no están incluidas en el paquete.
- No se ha publicado información sobre sesgos ni casos de fallo; al ser un modelo visual, el sesgo se traslada a las tareas de recuperación/clasificación en las que se aplique.
- Riesgo de falsos positivos en similitud visual en dominios alejados del preentrenamiento; utilice umbrales validados por dominio.
- No ofrece capacidades de texto, agentes ni tool calling; no apto para chat ni razonamiento.
- El número de descargas y likes es 0 en el momento de la ficha; el autor y la revisión son recientes (creación 2026-11-20, actualización 2026-12-17), por lo que la madurez del artefacto en comunidad es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-dinov3-vitl16-pretrain-lvd1689m
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3 y NOTICE: incluidos en el repositorio (`LICENSE`, `NOTICE`)
