# saschabk/flickr-focal-length

## Resumen

Flickr focal length es un modelo de visión por computador desarrollado por el usuario independiente saschabk que estima la distancia focal a la que se tomó una fotografía, expresada en milímetros equivalentes a formato completo (35 mm), a partir únicamente de los píxeles de la imagen. El modelo no es un generador de texto ni un LLM: es un clasificador de visión construido sobre un backbone DINOv2 ViT-B/14 afinado, que emite una distribución de probabilidad sobre 48 distancias focales discretas entre 8 y 2000 mm, y de ahí deriva una estimación puntual, un intervalo del 80 % y una etiqueta de confianza.

El problema que resuelve es relevante en análisis forense de imágenes, catalogación de archivos fotográficos y verificación de metadatos: permite inferir información de captura cuando los EXIF han sido eliminados o manipulados. Se publica ahora una versión "compartible" del modelo, entrenada exclusivamente con fotografías de licencias que permiten su redistribución, mientras que el modelo principal (entrenado también con imágenes no comerciales y sin obras derivadas) no se ha publicado.

Técnicamente se apoya en `timm/vit_base_patch14_dinov2.lvd142m` (ViT-B/14, 86,2 millones de parámetros) y se distribuye en safetensors y en una versión ONNX cuantizada a int8 de 90 MB que corre en el navegador mediante ONNX Runtime Web. El repositorio ocupa 0,4 GB y la licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/14 (DINOv2), fine-tuning completo con cabeza de clasificación sobre 48 clases |
| Parametros totales | 86.167.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 392 x 392 px) |
| Tipos de cuantizacion | int8 (pesos en 8 bits, aritmética en float32) para la versión ONNX; safetensors en precisión completa |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX (`onnx/focal_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv2 ViT-B/14 preentrenado de forma autosupervisada (Oquab et al., 2023) y se afina en su totalidad para una tarea de clasificación de 48 clases, cada una correspondiente a una distancia focal en milímetros equivalentes a 35 mm. La entrada es la fotografía completa con el lado más largo redimensionado a 392 px (bicúbico de Pillow), centrada sobre un cuadrado relleno con RGB (124, 116, 104), escalada a 0-1 y normalizada con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. La salida es un vector de 48 probabilidades; la estimación, el rango del 80 % y la confianza se derivan de ellas con temperatura 1,7.

El entrenamiento usó 31.534 fotografías de entrenamiento y 3.703 de validación del dataset FlickrExif (Ramos et al., ICCV 2025), con la distancia focal registrada por la cámara convertida a equivalente de 35 mm y descartando imágenes recortadas (detectadas por la forma). La receta consistió en 6 pasadas a 224 px seguidas de 3 pasadas a 392 px, seleccionando la ronda final y calibrando los intervalos del 80 % con el conjunto de validación. Cada imagen se procesa también en espejo y se promedian ambas respuestas. La separación train/test es por fotógrafo: ningún autor aparece en ambos conjuntos.

## Capacidades

- Estimación de distancia focal en milímetros equivalentes a 35 mm a partir de píxeles, sin metadatos EXIF.
- Salida probabilística sobre 48 distancias focales (8 a 2000 mm), lo que permite derivar una estimación puntual, un intervalo del 80 % y una etiqueta de confianza.
- Clasificación en seis rangos focales: ultra gran angular (<24 mm), gran angular (24-34 mm), estándar (35-69 mm), tele corto (70-134 mm), teleobjetivo (135-299 mm) y supertele (300 mm+).
- Inferencia en CPU, GPU o navegador (ONNX Runtime Web) con la versión int8.
- Robustez a la orientación: procesamiento con imagen espejada y promedio de respuestas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de clasificación.

## Casos de uso

- Verificación de metadatos en flujos forenses: dado un archivo sin EXIF o con EXIF sospechosos, el modelo aporta una estimación independiente de la distancia focal que puede contrastarse con la declarada, con un intervalo del 80 % que acota la incertidumbre.
- Catalogación y enriquecimiento de archivos fotográficos: en bibliotecas y hemerotecas digitalizadas, permite etiquetar automáticamente el rango focal de imágenes históricas o sin metadatos, mejorando la búsqueda por tipo de encuadre.
- Detección de inconsistencias en plataformas de contenido: comparar la focal estimada con los EXIF de una subida ayuda a identificar manipulaciones o recortes no declarados, ya que los recortes hacen que la imagen "parezca" más tele.
- Análisis de estilo fotográfico: en estudios de fotografía o recomendadores de equipo, clasificar imágenes por rango focal permite inferir el tipo de óptica usada y agrupar portfolios por preferencias de encuadre.
- Herramientas educativas y demos interactivas: la versión ONNX int8 de 90 MB se ejecuta íntegramente en el navegador del visitante, sin servidor, lo que la hace adecuada para demos de visión por computador y materiales docentes.
- Preprocesado en pipelines de visión: como señal auxiliar en tareas de estimación de profundidad, reconstrucción 3D o análisis de escenas, donde conocer la focal aproximada aporta una pista geométrica adicional.
- Investigación en atributos de cámara: el modelo sirve como referencia reproducible para estudiar qué información de captura es recuperable solo desde píxeles, con separación por fotógrafo en la evaluación.

## Benchmarks y rendimiento

Evaluación sobre 10.294 fotos de test de 1.421 fotógrafos no vistos (ningún fotógrafo aparece en train y test):

| Metrica | Este modelo | Modelo principal (no publicado) |
|---|---|---|
| Error típico (mediana) | 12,9 % (IC 95 % 11,8-14,0) | 12,2 % |
| Rango focal correcto (uno de seis) | 71,0 % | 73,1 % |
| Intervalos del 80 % que contienen el valor real | 79,7 % | 81,3 % |

Desglose por rango focal real:

| Rango real | Fotos de test | Error típico | Rango correcto |
|---|---|---|---|
| Ultra gran angular (<24 mm) | 300 | 21,1 % | 56 % |
| Gran angular (24-34 mm) | 3.459 | 5,9 % | 78 % |
| Estándar (35-69 mm) | 3.069 | 14,3 % | 70 % |
| Tele corto (70-134 mm) | 2.009 | 19,6 % | 71 % |
| Teleobjetivo (135-299 mm) | 924 | 31,4 % | 56 % |
| Supertele (300 mm+) | 533 | 39,3 % | 66 % |

La versión ONNX int8, sobre 500 fotos de test aleatorias, presentó un error típico del 13,46 % frente al 13,49 % del modelo completo (diferencia -0,03 puntos, IC 95 % -0,6 a +0,4); sus estimaciones se situaron típicamente a un 0,2 % de las del modelo completo y coincidió en el rango focal en el 99,8 % de las fotos.

## Requisitos de hardware

- VRAM estimada: muy baja. El modelo completo en safetensors ocupa aproximadamente 345 MB, por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o más; la versión int8 ocupa 90 MB.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o RTX 4090, aunque el modelo es lo bastante pequeño para que la CPU sea una opción viable en producción de bajo volumen.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: PyTorch con `timm` y `safetensors` (código del repositorio `flickrfocal`), ONNX Runtime (incluido ONNX Runtime Web para navegador). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la información proporcionada; la model card solo indica que la inferencia se ha ejecutado en CPU y en navegador.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estimación de distancia focal desde píxeles en la documentación proporcionada. La comparación más directa disponible es interna, entre esta versión publicable y el modelo principal no publicado del mismo autor:

| Modelo | Parametros | Error típico (mediana) | Rango correcto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flickr-focal-length (este) | 86,2 M | 12,9 % | 71,0 % | CC BY-SA 4.0 | Pública en Hugging Face |
| Modelo principal del proyecto | no disponible | 12,2 % | 73,1 % | no disponible | No publicado |

Como referencia de backbone, DINOv2 ViT-B/14 (`timm/vit_base_patch14_dinov2.lvd142m`, Apache-2.0) es el modelo base, pero no realiza esta tarea por sí mismo.

## Limitaciones y advertencias

- La estimación es de campo de visión equivalente a 35 mm, no de los milímetros impresos en la lente: en cámaras con sensor más pequeño, la misma lente da un valor equivalente mayor.
- Las fotos recortadas y el zoom digital aparentan una focal más larga que la registrada por la cámara; el modelo se entrenó descartando recortes, pero no puede detectarlos en inferencia.
- Los teleobjetivos largos son el punto débil: el error típico sube al 31,4 % en 135-299 mm y al 39,3 % en 300 mm+, y en esos rangos los intervalos del 80 % contienen el valor real con menos frecuencia de la prometida.
- Los sujetos planos (un cartel, una pared) se ven igual a cualquier focal; el modelo devuelve entonces un rango amplio y poco informativo.
- Entrenado con fotos de Flickr de Creative Commons de 2000 a 2025, con sesgo hacia fotografía de aficionado; el rendimiento puede degradarse en dominios alejados (prensa, científica, móvil masiva).
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero exige atribución y compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinación en sentido figurado: al ser un clasificador, siempre emite una distribución de probabilidad, aunque la imagen no contenga información focal útil; la etiqueta de confianza debe usarse para filtrar.
- No disponible información sobre sesgos demográficos o geográficos más allá del sesgo de dominio fotográfico mencionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saschabk/flickr-focal-length
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/saschabk/flickr-focal-length
- Código, informe y detalles de entrenamiento: https://github.com/saschabk/flickr-focal-length
- Dataset FlickrExif: https://huggingface.co/datasets/CTU-OU/FlickrExif
- Paper FlickrExif (Ramos et al., ICCV 2025): https://arxiv.org/abs/2508.10637
- Paper DINOv2 (Oquab et al., 2023): https://arxiv.org/abs/2304.07193
- Modelo base en timm: https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
