# TechPuneet2220/deepfake-face-detection

## Resumen

Deepfake Face Detection es un clasificador de imágenes binario desarrollado por TechPuneet2220 que distingue entre rostros reales y rostros generados o manipulados (deepfakes). Utiliza como backbone la arquitectura EfficientNet-B0 y se ha entrenado en PyTorch sobre el conjunto de datos público `xhlulu/140k-real-and-fake-faces`, compuesto por 70 000 imágenes reales y 70 000 falsas.

El modelo resuelve una tarea concreta de moderación y verificación de contenido: dada una imagen de un rostro, devuelve una etiqueta «Real» o «Fake». Su relevancia práctica radica en su ligereza (EfficientNet-B0 es una CNN compacta y ampliamente soportada) y en que, pese a ello, incorpora explicabilidad mediante Grad-CAM en la aplicación web asociada, lo que facilita la inspección visual de las regiones que motivan cada decisión.

Se trata de un repositorio recién publicado (25 de diciembre de 2026), con licencia MIT, cero descargas registradas y un tamaño de repositorio prácticamente nulo en el momento de la consulta, por lo que la información técnica disponible es escasa y limitada a la model card. No se han publicado detalles sobre cuantización, idiomas (no aplica, es una tarea de visión) ni datos de evaluación formal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN) |
| Parámetros totales | no disponible (EfficientNet-B0 estándar ronda los 5,3 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de visión, no lingüística) |
| Licencia | MIT |
| Formato de pesos | PyTorch (no disponible el detalle exacto de los archivos; el repo no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNet-B0, una red convolucional diseñada mediante escalado compuesto, que equilibra profundidad, anchura y resolución de entrada para maximizar la eficiencia computacional. La cabeza de clasificación se ha adaptado a una tarea binaria (Real/Fake). La model card menciona que la aplicación web asociada incorpora Grad-CAM para ofrecer explicabilidad de las predicciones, lo que sugiere que se conservan las activaciones de las últimas capas convolucionales.

El entrenamiento se realizó en PyTorch sobre el dataset `xhlulu/140k-real-and-fake-faces` (70 000 imágenes reales y 70 000 falsas), durante 5 épocas con batch size 64 sobre una GPU Tesla T4. No se indica si hubo augmentación de datos, congelación de capas previas al fine-tuning, uso de esquemas de validación específicos ni ajuste de hiperparámetros adicional. No se documenta ningún tipo de refinamiento por preferencias (RLHF, DPO) ni técnicas de decodificación especulativa, ya que no es un modelo generativo.

## Capacidades

- Clasificación binaria de imágenes de rostros: distingue entre «Real» y «Fake (Deepfake)».
- Inferencia sobre imágenes individuales mediante la tarea `image-classification` de Hugging Face.
- Explicabilidad mediante Grad-CAM en la aplicación web del autor (no garantizada en el uso directo del checkpoint).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües (no aplica).
- No hay modo «thinking», visión generativa, audio ni ninguna otra capacidad especial documentada.

## Casos de uso

- **Moderación de contenido en redes sociales**: el modelo puede filtrar imágenes subidas por usuarios que contengan rostros sintéticos antes de su publicación, reduciendo el riesgo de suplantación de identidad. Su pequeño tamaño conviene para despliegue en entornos de moderación de alto volumen.
- **Verificación de perfiles en plataformas de citas o registros**: se puede integrar en un pipeline de onboarding que marque cuentas cuya foto de perfil reciba una puntuación alta de «Fake» para revisión humana adicional.
- **Análisis forense preliminar en periodismo**: redacciones o equipos de verificación pueden usarlo como primer filtro para detectar imágenes candidatas a manipulación antes de aplicar técnicas forenses más costosas.
- **Detección de identidades falsas en plataformas KYC**: como capa adicional (no excluyente) en procesos de verificación, señalando imágenes sospechosas para revisión manual antes de validar una identidad.
- **Investigación académica en detección de deepfakes**: como baseline reproducible y ligero para comparar contra detectores más complejos en estudios sobre generalización de detectores.
- **Auditoría de datasets**: revisar conjuntos de datos de caras antes de usarlos para entrenar modelos de reconocimiento facial, detectando muestras generadas que puedan contaminar el conjunto.
- **Piloto en aplicaciones web con Grad-CAM**: demos educativas que muestran cómo se localizan las regiones que delatan una imagen falsa, útil para formación y divulgación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de accuracy, precision, recall, F1 ni AUC, ni sobre el dataset de entrenamiento ni sobre conjuntos externos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un EfficientNet-B0 estándar, los requisitos son muy bajos; se estima (no confirmado en la información) del orden de menos de 1 GB para inferencia en float32 en GPU y bastante menos en fp16. Los detalles no están disponibles en la model card.
- **GPU recomendadas**: no disponibles explícitamente; el entrenamiento se realizó en una Tesla T4, lo que sugiere que la inferencia funciona con solidez en GPU de gama media o baja.
- **Consumo en GPU de consumo**: por la arquitectura y el tamaño típico de EfficientNet-B0, es muy probable que quepa en GPUs de consumo (p. ej. RTX 3060, RTX 4090) e incluso en CPU; sin embargo, esto no está documentado en la model card y debe confirmarse a partir de los archivos reales del repositorio.
- **Opciones de despliegue**: no documentadas. Dado que se empaqueta como modelo de `image-classification` en PyTorch, cabe esperar compatibilidad con `transformers`/`timm` y servidores de inferencia estándar, pero el detalle no está confirmado.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- **Rendimiento no verificado**: no se han publicado métricas de evaluación en el repositorio; no hay evidencia cuantitativa de precisión, recall ni de rendimiento sobre deepfakes modernos o generados por modelos de difusión recientes.
- **Generalización limitada**: entrenado íntegramente sobre `xhlulu/140k-real-and-fake-faces`, con solo 5 épocas y sin pruebas de generalización documentadas; es probable que su rendimiento caiga ante estilos, compresiones, resoluciones o generadores no representados en ese dataset.
- **Riesgo de sesgo**: el dataset de entrenamiento puede heredar sesgos de representación demográfica (etnia, edad, género); no hay documentación sobre la distribución de estas variables ni medidas de mitigación.
- **Riesgo de alucinación/clasificación errónea**: como todo clasificador binario, puede clasificar falsos positivos y negativos, especialmente ante imágenes reales con retoques o ilustraciones.
- **Licencia**: MIT, sin restricciones conocidas para uso comercial, con el caveat habitual de que el uso del modelo es responsabilidad del usuario.
- **Estado del repositorio**: publicado recientemente, con 0 descargas y 1 like; no hay evidencia de mantenimiento, versionado ni soporte. El tamaño de repo 0,0 GB sugiere que los pesos pueden no estar publicados o que se accede a ellos mediante otros artefactos.
- **XAI limitado en el uso directo**: Grad-CAM solo se menciona en la aplicación web; el checkpoint no aclara si expone activaciones necesarias para reproducirlo fuera de esa app.

## Enlaces

- Hugging Face: https://huggingface.co/TechPuneet2220/deepfake-face-detection
- Dataset de entrenamiento: https://huggingface.co/datasets/xhlulu/140k-real-and-fake-faces
- Artículo de EfficientNet: https://arxiv.org/abs/1905.11946 (no enlazado en la model card, referencia al backbone indicado)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código ni demos.
