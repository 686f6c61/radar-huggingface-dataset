# Pakhei/zero-shot-cjk-glyph-locator

## Resumen

Zero-Shot CJK Glyph Locator es un modelo ligero de visión por computador desarrollado por Pakhei que localiza en una imagen las posiciones de caracteres chinos (ideogramas CJK) especificados en una consulta, devolviendo sus centros en el mismo orden en que se pidieron. Funciona en régimen zero-shot: en lugar de una cabeza de clasificación con clases fijas, compara cada candidato visual con una plantilla renderizada a partir de una fuente tipográfica, de modo que puede buscar cualquiera de los aproximadamente 20.000 ideogramas del rango U+4E00..U+9FFF sin reentrenamiento.

La arquitectura es de dos etapas: un detector CenterNet-lite (0,48 M de parámetros) propone centros de glifos y dos codificadores ResNet-lite gemelos (3,45 M cada uno) producen embeddings de 128 dimensiones para recortes de escena y plantillas de glifo. La asignación entre consultas y candidatos se resuelve con el algoritmo húngaro sobre la matriz de similitud coseno. El paquete completo ocupa unos 29 MB en ONNX y ejecuta en CPU sin dependencias de PyTorch.

Su relevancia radica en que cubre una tarea de grounding visual sobre un vocabulario abierto muy grande con un coste computacional mínimo y entrenado exclusivamente con datos sintéticos procedurales, sin imágenes recolectadas ni de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector CenterNet-lite (heatmap + offset + tamaño, stride 4) y doble codificador ResNet-lite contrastivo con asignación húngara |
| Parametros totales | 0,48 M (detector) + 3,45 M (encoder de escena) + 3,45 M (encoder de plantilla) ≈ 7,38 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen dinámica n×3×h×w en el detector, recortes de 40×40 px en el matcher) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh); cubre el rango CJK Unified Ideographs U+4E00..U+9FFF (~20.000 caracteres) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17): `detector.onnx` (1,8 MB), `matcher_scene.onnx` (13 MB), `matcher_template.onnx` (13 MB); existen también checkpoints de PyTorch |

## Arquitectura y entrenamiento

El modelo se organiza en tres componentes. La etapa A es un `CenterDetector` tipo CenterNet-lite con contexto residual dilatado y stride 4, que recibe una imagen RGB normalizada en [0,1] con resolución dinámica y produce un heatmap de centros, offsets subcelulares y dimensiones w×h; el decodificado aplica NMS de picos 3×3 con umbral `det_thresh=0.5`, hasta 12 candidatos y distancia mínima de 10 px. La etapa B usa dos codificadores ResNet-lite independientes (uno para recortes de escena, otro para plantillas renderizadas de 40×40 px) que generan vectores L2-normalizados de 128 dimensiones. La etapa C resuelve la asignación consulta-candidato mediante el algoritmo húngaro sobre la matriz de cosenos, y devuelve además una confianza `p` (softmax por consulta con temperatura 1/20) y un `margin` entre el candidato asignado y el segundo.

El entrenamiento se realizó íntegramente con datos sintéticos generados al vuelo, sin imágenes recolectadas ni de terceros. Los escenarios son lienzos de 320×100 px con 7 glifos no solapados sobre ocho familias de fondos procedurales (ondas de agua, mosaicos Delaunay, cintas brillantes, ruido de valor, rayos, espirales de puntos, line art hexagonal y franjas de luz), con un 15% de mezclas de dos familias. Los glifos miden 20-34 px, con rotación de ±12° (±25° en el 15%), cizalladura, escalado y operaciones morfológicas, además de rellenos sólidos o en degradado, transparencia 0,55-1,0, contornos o sombras en el 15% y aumento de color en el 30%. Los glifos de escena se muestrean de varias fuentes serif CJK; las plantillas siempre provienen de una única fuente serif limpia. El reparto de caracteres se hizo con semilla 1234 y separación estricta: 19.096 caracteres para entrenamiento y 1.500 reservados (la lista se distribuye en `glyph_locator/unseen_chars.txt`), de modo que ningún escenario de entrenamiento contiene caracteres reservados. El detector se entrenó con focal loss sobre el heatmap gaussiano más L1 en offsets y 0,5×L1 en w×h (AdamW, lr 2e-3, wd 1e-4, batch 32, 14.789 pasos, 20 minutos en GPU de Apple Silicon vía MPS). El matcher se entrenó con pérdida de InfoNCE simétrica, según la model card.

## Capacidades

- Localización zero-shot de glifos CJK: dada una imagen y una lista de caracteres, devuelve los centros en el orden de la consulta.
- Vocabulario abierto de aproximadamente 20.000 ideogramas del rango U+4E00..U+9FFF, sin reentrenamiento para caracteres nuevos.
- Detección de objetos por centro con NMS y decodificado de hasta 12 candidatos por imagen.
- Emparejamiento visual-tipográfico mediante codificadores contrastivos de 128 dimensiones.
- Asignación uno a uno consulta-candidato con el algoritmo húngaro.
- Señales de confianza por consulta: probabilidad softmax y margen coseno para rechazar predicciones inciertas.
- Resolución de entrada dinámica en el detector ONNX (n×3×h×w); verificado a 320×100 y 600×300 con diferencia máxima ≤ 1,1e-05 frente a PyTorch.
- Inferencia en CPU con dependencias ligeras (`onnxruntime`, `numpy`, `scipy`, `opencv-python-headless`, `pillow`, `fonttools`).
- No dispone de generación de texto, razonamiento lingüístico, tool calling ni capacidades de agente.

## Casos de uso

- Digitalización de documentos históricos o escaneados: introduciendo una lista de caracteres de interés, el modelo devuelve sus coordenadas en la página para extraer regiones y alimentar un OCR posterior o un recorte selectivo.
- Análisis de carteles y rótulos en chino: localizar la posición exacta de palabras o caracteres concretos en fotografías y materiales promocionales para indexación visual o recorte automático.
- Control de calidad de artes gráficas: comprobar que los caracteres de una etiqueta o envase aparecen en la imagen final y en la posición esperada, usando la confianza y el margen como criterio de aceptación.
- Búsqueda por palabra clave dentro de catálogos de imágenes: preprocesar un archivo con las consultas habituales y construir un índice de coordenadas por carácter, aprovechando los 4,6 ms por inferencia en MPS y 17,3 ms en CPU.
- Aplicaciones de accesibilidad y traducción en movil: al ser un modelo ONNX de 29 MB ejecutable en CPU, puede incrustarse en una app para señalar la ubicación de caracteres concretos en una foto antes de aplicar reconocimiento de texto.
- Análisis de libros infantiles o materiales didácticos: localizar qué ideogramas específicos aparecen en una ilustración para generar actividades de búsqueda de caracteres.
- Autenticación o verificación de marcas con caracteres chinos: localizar los glifos de una marca registrada en una imagen para comprobar presencia y orden de aparición.

## Benchmarks y rendimiento

Los datos proceden del `model-index` y de la model card del autor, evaluados sobre escenas sintéticas procedurales con caracteres reservados (500 imágenes, 1.500 objetivos); los valores no están verificados por un tercero.

| Metrica | Valor |
|---|---|
| All-3-hit @10px (v2) | 0,994 |
| All-3-hit @20px (v2) | 0,994 |
| Per-char hit @20px (v2) | 0,9973 |
| Detector recall @20px (v2) | 0,9974 |
| Detector precision @20px (v2) | 1,0 |
| Error mediano | 0,5 px |
| Latencia fin a fin (batch 1) | 17,3 ms en ONNX Runtime CPU; 4,6 ms en PyTorch MPS |

No se han publicado resultados de benchmarks sobre imágenes reales o datasets académicos estándar (tipo COCO o ICDAR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ONNX ocupa unos 29 MB, por lo que la inferencia cabe con holgura en cualquier GPU o incluso sin GPU; el consumo de memoria de activaciones no está detallado.
- GPU recomendadas: no requiere GPU. Funciona en CPU; el autor reporta 17,3 ms por inferencia completa en CPU y 4,6 ms en GPU de Apple Silicon mediante MPS.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (principal), checkpoints de PyTorch como vía alternativa; el detector ONNX admite resolución dinámica.
- Latencia y throughput: 17,3 ms de media end-to-end en batch 1 sobre ONNX Runtime CPU y 4,6 ms en PyTorch MPS; no se han publicado cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Enfoque | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zero-Shot CJK Glyph Locator | Detector CenterNet-lite + matcher contrastivo con plantillas renderizadas | ~20.000 ideogramas CJK zero-shot | Apache-2.0 | Hugging Face, pesos ONNX y PyTorch |
| PaddleOCR / PP-OCR | Detección + reconocimiento de texto con clases fijas | Depende del diccionario entrenado | Apache-2.0 | Repositorios oficiales |
| DocTR / TrOCR | Detección y reconocimiento de texto | Vocabulario cerrado por modelo | MIT / código abierto | Hugging Face y GitHub |

Los datos cuantitativos de comparación con estos modelos no están disponibles en la información consultada; la diferencia principal es que los OCR convencionales reconocen texto en lugar de localizar glifos específicos por consulta en vocabulario abierto.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre escenas sintéticas: el rendimiento en fotografías reales, documentos escaneados o tipografías no representadas en el conjunto procedural no está validado.
- Las métricas publicadas son sintéticas y no verificadas por terceros; no deben extrapolarse a producción sin evaluación propia.
- Limitado al rango CJK Unified Ideographs U+4E00..U+9FFF; no cubre extensiones CJK, hiragana, katakana ni hangul.
- Diseñado para glifos de 20-34 px en el entrenamiento; caracteres mucho mayores o menores pueden degradar la detección.
- Escenarios con más de 12 candidatos quedan truncados por el límite de candidatos del decodificado.
- El decodificado exige al menos tantos candidatos como caracteres en la consulta; con imágenes con mucho ruido o solapamientos puede fallar la asignación.
- Riesgo de emparejamiento incorrecto en caracteres visualmente similares; el margen coseno y la probabilidad `p` deben usarse para rechazar predicciones dudosas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y aviso de cambios; no hay restricciones adicionales conocidas.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su uso en producción debe ser como componente de un pipeline visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pakhei/zero-shot-cjk-glyph-locator
- Lista de caracteres reservados: `glyph_locator/unseen_chars.txt` en el repositorio del modelo
