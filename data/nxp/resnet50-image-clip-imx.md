# nxp/resnet50-image-clip-imx

## Resumen

ResNet50 Image CLIP es el codificador visual del modelo CLIP de OpenAI, adaptado por NXP para su ejecución eficiente en los procesadores de la familia i.MX (i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952). CLIP es una red neuronal entrenada con pares (imagen, texto) que proyecta ambas modalidades a un espacio de embedding compartido, de modo que la similitud coseno entre una imagen y su descripción textual puede medirse directamente. Este repositorio se centra exclusivamente en el codificador de imagen, que transforma una imagen RGB en un vector de 1024 dimensiones.

La aportación de NXP es la cuantización post-entrenamiento a int8 del codificador visual, manteniendo el codificador de texto en float32 para inferencia en CPU/host. El resultado es un modelo TFLite de 37,4 MB que ejecuta 4 GOPS sobre las NPU integradas en los SoC i.MX, con compilaciones específicas para el acelerador Ethos-U65 (i.MX 93) y la NPU eIQ Neutron (i.MX 95/952), además de una variante para el delegado VX del i.MX 8M Plus. El repositorio incluye también los scripts de regeneración (`recipe.sh`) y un ejemplo de inferencia (`example.py`).

El modelo resulta relevante para desarrolladores que despliegan búsqueda visual, clasificación zero-shot o recuperación multimodal en dispositivos empotrados con recursos limitados, donde una inferencia de 4 GOPS en int8 sobre NPU permite operar sin GPU dedicada ni conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (codificador visual de CLIP) |
| Parametros totales | 58.832.602 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen fija) |
| Tipos de cuantizacion | int8 (cuantización post-entrenamiento, esquema per-channel, entrada y salida int8); codificador de texto en float32 |
| Idiomas soportados | no disponible (el codificador visual no procesa texto; el codificador de texto asociado se mantiene en float32) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT) precompilado por plataforma; ONNX como origen |
| Forma de entrada | (1, 224, 224, 3) RGB, int8 |
| Forma de salida | (1, 1024) embedding de imagen, int8 (requiere desquantizar con scale/zero point) |
| FLOPS | 4 GOPS |
| Tamano del fichero int8 | 37,4 MB |
| Framework origen | ONNX (originalmente PyTorch, exportado a ONNX upstream) |
| Modelo base | mlunar/clip-variants (CLIP ResNet50 de OpenAI) |

## Arquitectura y entrenamiento

El modelo es el codificador visual de CLIP con backbone ResNet50, entrenado originalmente por OpenAI mediante aprendizaje contrastivo sobre pares (imagen, texto) a gran escala. CLIP alinea las representaciones de imagen y texto en un espacio compartido, lo que habilita capacidades zero-shot sin entrenamiento específico de tarea. NXP no reentrena el modelo: parte de los codificadores ONNX de `mlunar/clip-variants`, les asigna formas estáticas de entrada/salida, los simplifica y los convierte a TensorFlow Lite mediante `onnx2tf`.

La modificación principal es la cuantización entera post-entrenamiento (int8) únicamente del codificador visual, con entrada y salida int8 en esquema per-channel. La calibración se realiza con aproximadamente 100 imágenes muestreadas en tiempo de build de un subconjunto de ImageNetV2 con licencia de uso comercial. El codificador de texto permanece en float32. Para i.MX 93, el modelo se compila con el compilador Vela para la NPU Ethos-U65 (tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`); para i.MX 95 e i.MX 952 se convierte para la NPU eIQ Neutron con el SDK correspondiente (versiones 3.1.3, 3.2.1 y 3.2.3). No se documentan detalles sobre el número de tokens de entrenamiento ni sobre fases de RLHF/DPO, ya que se trata de un modelo de visión derivado de un backbone preentrenado.

## Capacidades

- Extracción de embeddings de imagen: genera un vector de 1024 dimensiones a partir de una imagen RGB de 224×224.
- Correspondencia imagen-texto zero-shot: al combinarse con el codificador de texto CLIP en float32, permite medir similitud coseno entre imagen y descripción textual sin entrenamiento específico.
- Clasificación zero-shot: emparejamiento de imágenes con etiquetas de texto libre mediante comparación de embeddings.
- Búsqueda y recuperación visual: indexación de embeddings para búsqueda por similitud.
- Inferencia en dispositivo: ejecución sobre NPU integradas (VX en i.MX 8M Plus, Ethos-U65 en i.MX 93, eIQ Neutron en i.MX 95/952).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un codificador visual, no un modelo generativo de lenguaje.
- Capacidades multilingües: no aplicables al codificador visual; dependen del codificador de texto asociado, que no se distribuye cuantizado en este repositorio.

## Casos de uso

- Búsqueda visual en dispositivos empotrados: indexar embeddings de imágenes capturadas por cámaras en un i.MX 8M Plus y recuperar coincidencias por similitud coseno contra un conjunto de referencia, sin conexión a la nube.
- Clasificación zero-shot en línea de producción: usar el embedding de imagen junto con etiquetas de texto precalculadas para clasificar productos o defectos en tiempo real sobre la NPU del i.MX 93.
- Moderación de contenido visual: comparar embeddings de imágenes entrantes contra descripciones textuales de categorías prohibidas para filtrar contenido en el propio dispositivo.
- Detección de similitud entre imágenes: comparar el vector de 1024 dimensiones de dos imágenes para tareas de duplicados, control de calidad o verificación de identidad visual.
- Sistemas de recomendación visual: generar embeddings de catálogo en el edge y enviar solo los vectores (4 KB en int8) a un servidor para búsqueda aproximada, reduciendo el ancho de banda frente al envío de imágenes completas.
- Automatización industrial con i.MX 95/952: integrar el modelo en pipelines de inspección visual sobre la NPU eIQ Neutron, aprovechando los 4 GOPS y el tamaño de 37,4 MB para caber en memoria flash y ejecutar en tiempo real.
- Asistencia a personas con discapacidad visual: emparejar la imagen de una cámara con un vocabulario de objetos para generar descripciones breves en un dispositivo portátil basado en i.MX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int8 ocupa 37,4 MB; el modelo requiere además memoria para activaciones y el delegado NPU. No se especifica el pico de memoria en la información disponible.
- Plataformas objetivo: NXP i.MX 8M Plus (delegado VX), i.MX 93 (NPU Ethos-U65, compilado con Vela), i.MX 95 e i.MX 952 (NPU eIQ Neutron, SDK 3.1.3/3.2.1/3.2.3).
- GPU de escritorio: no aplica; el modelo está compilado para NPU empotradas, no para CUDA. La inferencia en host se realiza con el runtime LiteRT (TensorFlow Lite).
- GPU de consumo: no aplica en el sentido habitual; el despliegue previsto es sobre SoC i.MX con NPU integrada.
- Opciones de despliegue: eIQ LiteRT (TensorFlow Lite) con el delegado NPU correspondiente (VX, Ethos-U o Neutron). No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a este modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la plataforma i.MX concreta y de la versión de BSP/SDK.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nxp/resnet50-image-clip-imx | 58,8 M | Imagen 224×224, salida 1024 | int8 (visión) | MIT | Hugging Face, TFLite por plataforma i.MX |
| CLIP ResNet50 original (OpenAI) | no disponible en la informacion | Imagen 224×224, salida 1024 | float32 | MIT | GitHub openai/CLIP, PyTorch |
| mlunar/clip-variants (modelo base) | no disponible en la informacion | Imagen 224×224 | float32 (ONNX) | no disponible en la informacion | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el codificador visual cuantizado; el codificador de texto se mantiene en float32 y debe obtenerse por separado para tareas imagen-texto.
- La cuantización int8 puede introducir pérdida de precisión en los embeddings frente al modelo float32 original; no se documenta la degradación exacta.
- La calibración se realizó con unas 100 imágenes de un subconjunto de ImageNetV2, lo que puede no representar dominios muy distintos (imágenes médicas, industriales, nocturnas).
- El modelo está compilado para plataformas i.MX concretas; no es portable directamente a otras NPU o GPU sin recompilación.
- Riesgo de sesgos y alucinaciones heredado del CLIP original de OpenAI: las correspondencias imagen-texto pueden reflejar sesgos del dataset de entrenamiento.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de las imágenes de calibración.
- No es un modelo generativo: no produce texto, código ni razonamiento; su uso está limitado a extracción de características visuales.
- Las versiones de BSP y SDK están fijadas por plataforma; actualizar el firmware puede requerir recompilar los assets.

## Enlaces

- Hugging Face: https://huggingface.co/nxp/resnet50-image-clip-imx
- Modelo base: https://huggingface.co/mlunar/clip-variants
- CLIP original (OpenAI): https://github.com/openai/CLIP
- onnx2tf: https://github.com/PINTO0309/onnx2tf
- Compilador Vela: https://github.com/nxp-imx/ethos-u-vela
- Imagen de ejemplo: https://huggingface.co/nxp/resnet50-image-clip-imx/resolve/main/images/flowers.jpg
- Fichero de manifiesto: https://huggingface.co/nxp/resnet50-image-clip-imx/blob/main/release_manifest.json
