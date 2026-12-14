# NikitaPFE/papillon

## Resumen

Papillon es una familia de modelos compactos de visión por computador orientados a fotografía, desarrollada por NikitaPFE. Su primera variante, Papillon 144, predice un único punto de enfoque sobre personas, perros y gatos a partir de una imagen RGB, devolviendo coordenadas normalizadas que una cámara o un editor fotográfico puede usar para sugerir dónde enfocar. El modelo no controla el objetivo: solo propone el punto.

La red es una CNN muy pequeña, con 53.217 parámetros entrenables (53.873 en el state dict FP32), que reduce una entrada de 144 × 96 píxeles a un mapa de puntuaciones de 18 × 12, selecciona el pico con una penalización cuadrática central y refina la posición con un softmax sobre la vecindad 3 × 3. Está pensada para despliegue embebido y WebAssembly: el modelo cuantizado en formato PFL ocupa 55.344 bytes de pesos y 62.848 bytes de workspace en C.

Su relevancia actual radica en el nicho: modelos de localización de sujeto extremadamente ligeros, con licencia Apache 2.0, que caben en dispositivos con recursos mínimos y se integran en pipelines de cámara sin GPU. No es un modelo de lenguaje ni un VLM: es un detector de punto de interés específico para escenas fotográficas con personas y mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (3 convoluciones + 4 bloques residuales) con cabeza de mapa de puntuaciones y refinamiento por softmax |
| Parametros totales | 53.217 entrenables (53.873 en el state dict FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 144 × 96 RGB) |
| Tipos de cuantizacion | Modelo cuantizado en formato propietario PFL (55.344 bytes de pesos); FP32 en safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) y PFL (plegado y cuantizado) |

## Arquitectura y entrenamiento

La red procesa una imagen RGB de 144 × 96 píxeles y la reduce mediante tres convoluciones y cuatro bloques residuales hasta un mapa de puntuaciones de 18 × 12. Sobre ese mapa se aplica una penalización cuadrática central para seleccionar el pico, y un softmax sobre la vecindad 3 × 3 del pico refina la coordenada final. El preprocesado de referencia encaja la foto en un marco gris de 720 × 480 con Lanczos y luego la reduce con un filtro de caja.

El entrenamiento se hizo desde pesos aleatorios durante diez épocas sobre 50.000 fotos, seguido de un fine-tuning de cuatro épocas sobre 14.590 fotos con doble peso de pérdida en cabezas de mascotas; se conservó el checkpoint de la segunda época de fine-tuning. Las dos fases compartieron 7.341 fotos. Se usó AdamW, lotes de 64, schedules one-cycle y entropía cruzada sobre objetivos gaussianos, con tasas de aprendizaje pico de 0,003 y 0,00055. Las anotaciones provienen de Open Images, COCO y Oxford-IIIT Pet (cajas de caras y animales, keypoints faciales y cajas de cabezas de mascotas), con comprobación de duplicados exactos y revisión visual de fotogramas similares.

## Capacidades

- Predicción de un punto de enfoque único para personas, perros y gatos en imágenes RGB.
- Devuelve coordenadas normalizadas (x, y) respecto a la imagen tras rotación EXIF, más un indicador `in_frame` que señala si el punto cae dentro de la foto o en el padding.
- Devuelve un punto incluso cuando la escena está vacía (sin sujetos detectados).
- Inferencia en FP32 con PyTorch y en versión cuantizada mediante el formato PFL y runtime nativo en C.
- Despliegue en WebAssembly y entornos embebidos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye umbral de confianza ni seguimiento de sujetos entre fotogramas.

## Casos de uso

- Enfoque automático asistido en cámaras compactas: el modelo sugiere el punto de enfoque sobre caras o mascotas con 144 × 96 de entrada y menos de 120 KB de huella en memoria, adecuado para firmware de cámara con CPU limitada.
- Edición fotográfica por lotes: un editor puede usar las coordenadas normalizadas para recortar o aplicar desenfoque selectivo centrado en el sujeto sugerido, integrando el runtime C o la versión PyTorch.
- Aplicaciones web de recorte inteligente: la versión WebAssembly permite ejecutar la inferencia en el navegador sin subir la imagen a un servidor, con la latencia de una CNN de 53.000 parámetros.
- Preprocesado en pipelines de visión: como etapa previa que propone una región de interés para modelos mayores de reconocimiento facial o de mascotas, reduciendo el coste computacional aguas abajo.
- Filtrado y organización de galerías: clasificar fotos según si el punto de enfoque cae sobre una persona o una mascota, útil para etiquetado automático en dispositivos de almacenamiento.
- Sistemas de captura en IoT y cámaras de bajo consumo: el modelo cabe en microcontroladores con decenas de kilobytes de RAM para pesos y workspace, y puede ejecutarse en CPU sin acelerador.
- Demos interactivas y prototipado: el Space de Hugging Face permite probar el comportamiento antes de integrar el modelo en un producto.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card (tasa de acierto: el punto cae dentro de una caja aceptada):

| Escena o prueba | Tasa de acierto |
|---|---:|
| Global | 84,28% |
| Cara única | 84,40% |
| Grupo de personas, cualquier cara | 85,88% |
| Gato o perro | 95,42% |
| Persona con mascota, objetivo cara | 77,45% |
| Persona con mascota, objetivo mascota | 26,55% |
| Persona con mascota, cualquier objetivo | 93,09% |
| Persona parcialmente visible, objetivo mascota | 40,36% |
| Cabezas de mascotas, Oxford-IIIT Pet | 93,77% |
| Cabezas de mascotas, conjunto etiquetado a mano | 92,59% |
| Baja luz simulada | 72,06% |
| Pares de ojos visibles, COCO val2017 | 45,77% |

El benchmark principal contiene 7.200 fotos. Las cuatro últimas filas usan pruebas separadas o entradas alteradas. Las filas de escena mixta evalúan objetivos distintos en las mismas fotos. El autor advierte que algunos benchmarks se reutilizaron durante el desarrollo y que no hay mediciones de nitidez óptica ni de latencia en cámara.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo cuantizado ocupa 55.344 bytes de pesos y 62.848 bytes de workspace en C, excluyendo entrada, salidas y pila.
- GPU recomendadas: no se requieren; el modelo está diseñado para CPU, embebido y WebAssembly. Cualquier GPU moderna puede ejecutar la versión PyTorch FP32 sin problema, pero no es el objetivo.
- Cabe en GPU de consumo y en microcontroladores: sí, con margen amplio; el límite práctico es el runtime (Python 3.13 + Clang para la versión cuantizada, o PyTorch para FP32).
- Opciones de despliegue: runtime nativo en C (cabecera `runtime.h`), WebAssembly, PyTorch (`training/predict_fp32.py`) y el script `predict.py` para la versión cuantizada. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el autor indica explícitamente que no hay mediciones de latencia en cámara.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Papillon 144 ocupa un nicho muy específico (localización de punto de enfoque para personas y mascotas con menos de 60.000 parámetros) y no se han identificado en la documentación modelos comparables de la misma categoría y tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado para personas, perros y gatos; no cubre otros sujetos ni escenas sin estos elementos. En escenas mixtas persona-mascota, la tasa de acierto cuando el objetivo es la mascota cae al 26,55%.
- Riesgo de alucinación: el modelo devuelve siempre un punto, incluso en escenas vacías, sin umbral de confianza; puede señalar un sujeto distinto del que pretendía el fotógrafo.
- La cuantización puede cambiar qué pico gana, desplazando el punto fuera de la foto o sobre otro sujeto.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; la entrada es una imagen de 144 × 96 RGB y no hay soporte multilingüe que evaluar.
- Restricciones de licencia: Apache 2.0 cubre código y pesos originales; la foto de ejemplo es CC0. Uso comercial permitido bajo los términos de Apache 2.0.
- Caveats para producción: no hay umbral de confianza ni seguimiento de sujetos; el autor no ha medido nitidez óptica ni latencia en cámara; algunos benchmarks se reutilizaron durante el desarrollo; la precisión en condiciones de baja luz simulada baja al 72,06% y en pares de ojos visibles al 45,77%.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub, lo que sugiere que los artefactos pueden no estar completamente publicados o que los metadatos están incompletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitaPFE/papillon
- Demo (Space): https://huggingface.co/spaces/NikitaPFE/papillon
- Código fuente: https://github.com/papillon-vision/papillon
- Receta de entrenamiento: https://github.com/papillon-vision/papillon/blob/main/TRAINING.md
- Open Images: https://storage.googleapis.com/openimages/web/download_v5.html
- COCO: https://cocodataset.org/
- Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Foto de ejemplo (Dog in Chacachacare, CC0): https://commons.wikimedia.org/wiki/File:Dog_in_Chacachacare.jpg
