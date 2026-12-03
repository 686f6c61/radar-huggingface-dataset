# rigel08/polypshift-polyp-segmentation

## Resumen

PolypShift es un modelo de segmentación semántica de pólipos en imágenes de colonoscopia. Lo desarrolla el usuario rigel08 y se publica como un U-Net con codificador ResNet34 preentrenado en ImageNet. El modelo se entrenó sobre el conjunto público Kvasir-SEG y se evaluó sin reentrenamiento en tres conjuntos de datos distintos, lo que permite medir su comportamiento frente a domain shift entre hospitales y endoscopios.

El problema que aborda es la generalización de la segmentación médica: un modelo que funciona bien en el conjunto de entrenamiento puede degradarse notablemente cuando cambian la fuente de las imágenes, el equipo de captura o la población de pacientes. PolypShift cuantifica explícitamente esa caída (Dice de 0,894 en el test de la misma fuente frente a 0,649 en ETIS-Larib) y publica intervalos de confianza, lo que resulta útil para investigadores que necesitan una referencia realista de robustez.

El modelo se distribuye principalmente en formato ONNX con pesos de 16 bits (49 MB), lo que facilita su despliegue en entornos con recursos limitados. Es relevante ahora porque ofrece un artefacto ligero, reproducible y con evaluación multi-centro para experimentos de segmentación médica, aunque con restricciones de licencia estrictas y sin validez clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con codificador ResNet34 preentrenado en ImageNet |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el ONNX fp16 pesa 49 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1x3x256x256) |
| Tipos de cuantizacion | ONNX con pesos fp16; checkpoint PyTorch a precisión completa |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | kvasir-seg-research-and-education (uso exclusivo de investigación y educativo) |
| Formato de pesos | ONNX (`model_fp16.onnx`) y PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un U-Net clásico con un codificador ResNet34 inicializado con pesos de ImageNet. La entrada es una imagen RGB redimensionada a 256x256 píxeles, normalizada con media y desviación estándar de ImageNet, y la salida es un tensor de logits de 1x1x256x256 que se convierte en máscara binaria mediante sigmoide y un umbral de 0,4. El modelo aplica test-time augmentation con volteo horizontal, promediando la predicción original y la reflejada.

El entrenamiento se realizó sobre Kvasir-SEG (Jha et al., MMM 2020), un conjunto de imágenes de colonoscopia con máscaras de pólipos. Para evitar fuga de información, los fotogramas casi duplicados de un mismo vídeo se agruparon mediante ORB y RANSAC, de modo que ningún pólipo aparece a la vez en entrenamiento y test. El autor señala que el preentrenamiento en ImageNet aportó +0,069 de Dice (IC 95 %: 0,031–0,110). No se documenta el número de tokens ni de imágenes de entrenamiento, ni si hubo ajuste fino adicional o aumento de datos más allá del volteo en inferencia.

## Capacidades

- Segmentación binaria de pólipos en imágenes de colonoscopia, con salida de máscara a resolución 256x256.
- Inferencia en formato ONNX mediante onnxruntime, sin dependencia de PyTorch en producción.
- Test-time augmentation integrada (volteo horizontal) para estabilizar la predicción.
- Umbral de decisión configurable a través de `config.json` (valor por defecto 0,4).
- Evaluación publicada de generalización cruzada en tres conjuntos de datos distintos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modalidades adicionales (audio, vídeo, texto).

## Casos de uso

- Investigación en segmentación médica: sirve como línea base reproducible para comparar nuevas arquitecturas sobre Kvasir-SEG y sobre los conjuntos de evaluación cruzada CVC-ColonDB y ETIS-Larib.
- Estudio de domain shift: permite medir la degradación de Dice al pasar de un centro a otro y analizar qué técnicas de adaptación de dominio mitigan la caída.
- Preprocesado en pipelines de análisis retrospectivo: integrado vía ONNX en flujos que procesan grandes volúmenes de fotogramas de colonoscopia para extraer máscaras de pólipos y calcular métricas morfológicas.
- Docencia y formación: útil en asignaturas de imagen médica para ilustrar un pipeline completo de segmentación, desde la normalización hasta la umbralización y el test-time augmentation.
- Despliegue en entornos con recursos limitados: al pesar 49 MB en fp16 y ejecutarse con onnxruntime, cabe en CPU y en GPU de gama baja para prototipos y demos interactivas.
- Validación de infraestructura de inferencia: sirve como modelo de prueba para verificar servicios de segmentación de imágenes antes de sustituirlo por modelos con licencia comercial.
- Investigación sobre pólipos pequeños: el autor documenta que estos concentran buena parte de la caída de rendimiento, por lo que el modelo es útil para estudiar estrategias específicas en ese subconjunto.

## Benchmarks y rendimiento

Resultados publicados por el autor (Dice medio con IC 95 %):

| Conjunto de imagenes | Imagenes | Dice |
|---|---:|---|
| Kvasir-SEG held-out test (misma fuente) | 100 | 0,894 (0,862–0,920) |
| CVC-ColonDB (no visto) | 380 | 0,754 (0,726–0,781) |
| ETIS-Larib (no visto) | 196 | 0,649 (0,598–0,699) |

Ablación documentada: el preentrenamiento en ImageNet aportó +0,069 de Dice (IC 95 %: 0,031–0,110). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el ONNX fp16 pesa 49 MB y la entrada es de 256x256, por lo que el consumo es muy bajo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona también en CPU con onnxruntime.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: onnxruntime (Python, C++, JavaScript), integración en servicios web y en Hugging Face Spaces; el checkpoint PyTorch permite exportar a otros formatos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. Como referencia de categoría, PolypShift compite con otros segmentadores de pólipos basados en U-Net y sus variantes (U-Net++, PraNet, SANet), pero no se dispone de datos comparativos verificables en esta ficha, por lo que no se ofrece tabla.

## Limitaciones y advertencias

- Modelo de investigación, no es un dispositivo médico: no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Entrenado y evaluado únicamente con datos retrospectivos públicos.
- Una sola ejecución de entrenamiento, sin validación cruzada entre particiones.
- Todas las imágenes de test contienen un pólipo: no se evalúa el comportamiento en imágenes sin lesión.
- Los fotogramas de un mismo vídeo no son independientes, lo que puede inflar las métricas.
- Rendimiento peor en pólipos pequeños y en endoscopios distintos de los vistos en entrenamiento.
- Licencia restrictiva: los pesos heredan la licencia de Kvasir-SEG (solo investigación y educación), lo que impide el uso comercial.
- No se documentan sesgos demográficos ni de adquisición, pero al derivarse de un único conjunto público es probable que no represente la variabilidad real de la práctica clínica.
- El umbral de 0,4 y el test-time augmentation están fijados en `config.json`; cambiarlos sin recalibración puede alterar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rigel08/polypshift-polyp-segmentation
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rigel08/polypshift
- Código y resultados: https://github.com/rigel08/polyp-segmentation
- Perfil de GitHub: https://github.com/rigel08
- Portafolio: https://rigel08.github.io/portfolio-site/
- Resto de modelos y demos: https://huggingface.co/rigel08
- Licencia del conjunto Kvasir-SEG: https://datasets.simula.no/kvasir-seg/
