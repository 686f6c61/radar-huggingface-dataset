# rikai-ai/chanel_p01_auth_24092026

## Resumen

CHANEL P01 es un sistema de clasificación binaria de imágenes (real frente a falsa) orientado a la autenticación de productos Chanel, publicado por rikai-ai bajo licencia Apache 2.0. El repositorio no contiene un modelo de lenguaje, sino un pipeline de visión por computador compuesto por tres artefactos de pesos: un detector YOLO11m de Ultralytics para localizar el logotipo, y dos clasificadores ResNet50 de grano fino basados en CMAL (uno original y otro continuado desde él en half precision). El tamaño total del repositorio es de 0,7 GB.

El sistema resuelve un problema concreto de verificación visual: dada una fotografía de un artículo, localiza el logo con un margen del 6 %, normaliza la imagen a 384×384 y decide entre las clases 0 = fake y 1 = real. La versión v1_4 del paquete `chanel_p01_v1_4` combina las predicciones de los dos clasificadores mediante la regla de que la media de p(fake) sea mayor o igual a 0,1 para declarar el artículo como falso, sustituyendo el argmax del modelo original.

La relevancia del modelo es acotada: se trata de un artefacto de nicho para un dominio muy específico, con métricas reportadas por el propio autor sobre datos que en parte solapan con el entrenamiento, lo que limita la confianza en su generalización. No dispone de pipeline declarado en Hugging Face ni de idiomas especificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de visión: detector YOLO11m (Ultralytics) + clasificador ResNet50 fine-grained (CMAL) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible; se menciona un checkpoint en half precision (`state_dict`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (YOLO11m), `.pth` y `.pt` (ResNet50 CMAL) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas en cascada. La primera es un detector YOLO11m de Ultralytics que localiza el logotipo con un umbral de confianza de 0,25. La segunda es un clasificador ResNet50 de grano fino basado en CMAL, que recibe la imagen recortada según la detección de YOLO con un margen del 6 %, rotada de vertical a horizontal si procede, redimensionada a 384×384 y normalizada con media y desviación estándar de 0,5. El paquete de procesamiento se denomina `chanel_p01_v1_4`.

El modelo original se entrenó con una partición por imagen, sin conservar la lista de vídeos asociados. El checkpoint continuado del 30 de diciembre de 2026 se entrenó sobre 55 vídeos/imágenes originales de la clase Fake y 80 de la clase Real, usando el conjunto completo. No se registró la fecha de entrenamiento del modelo original, que se subió a Hugging Face el 6 de noviembre de 2026. La decisión final en v1_4 se toma promediando p(fake) de ambos clasificadores y declarando Fake cuando la media es mayor o igual a 0,1; la versión anterior utilizaba únicamente el modelo original con argmax.

## Capacidades

- Detección de logotipos Chanel en imágenes mediante YOLO11m con umbral de confianza 0,25.
- Clasificación binaria real/fake con dos clasificadores ResNet50 CMAL combinados por promedio de probabilidad.
- Preprocesado integrado: recorte con margen del 6 %, rotación de vertical a horizontal, redimensionado a 384×384 y normalización con media/std 0,5.
- Funcionamiento en imágenes en color.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Verificación previa a la publicación en marketplaces de segunda mano: el pipeline localiza el logo y aplica la regla de umbral para marcar anuncios sospechosos antes de que un revisor humano intervenga.
- Triaje en atención al cliente: ante reclamaciones de autenticidad con foto adjunta, el sistema clasifica la imagen y prioriza los casos con p(fake) elevada para revisión manual.
- Control de calidad en procesos de recepción de mercancía: integrado en una aplicación de escritorio o servicio interno, permite descartar automáticamente artículos cuya imagen no supera la verificación.
- Auditoría de catálogos de distribuidores: procesado por lotes de imágenes de producto para detectar inconsistencias entre la marca declarada y la evidencia visual del logotipo.
- Filtrado en plataformas de contenido: detección automática de imágenes que suplantan la marca en publicaciones generadas por usuarios.
- Herramienta de apoyo pericial: como primera criba documentada (con la salida de probabilidad de ambos clasificadores) en informes de inspección, siempre con validación humana posterior.
- Investigación en clasificación fine-grained: el par de checkpoints CMAL con y sin continuación de entrenamiento sirve como caso de estudio de ajuste fino y de combinación de clasificadores.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de prueba reportadas por el autor, no comparables con benchmarks estándar:

| Versión | Clase | Aciertos / total | Observaciones |
|---|---|---|---|
| v1_4 | Fake | 441 / 488 | Imágenes de tiendas presentes en el conjunto de entrenamiento; las imágenes sin logo detectado cuentan como fallo |
| v1_4 | Real | 450 / 498 | Mismas condiciones que la fila anterior |
| Anterior (partición por imagen) | Real | 206 / 210 | Evaluación con partición por imagen |
| Anterior (partición por imagen) | Fake | 249 / 254 | Evaluación con partición por imagen |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,7 GB, por lo que la inferencia de YOLO11m junto con dos ResNet50 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para el pipeline en inferencia; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 o superiores, aunque no hay datos oficiales.
- Opciones de despliegue: no se documentan; los formatos `.pt` y `.pth` son compatibles con PyTorch y con Ultralytics para el detector. No hay indicación de soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de autenticación de productos ni benchmarks frente a alternativas.

## Limitaciones y advertencias

- Las métricas de la versión v1_4 se obtuvieron sobre imágenes de tiendas que ya estaban en el conjunto de entrenamiento, por lo que el modelo puede haberlas memorizado y el rendimiento real sobre datos nuevos es incierto.
- Las imágenes en las que YOLO no detecta el logotipo se contabilizan como fallo, de modo que la tasa de error efectiva depende de la calidad de la detección previa.
- El entrenamiento continuado usó solo 55 vídeos/imágenes Fake y 80 Real sobre el conjunto completo, un volumen reducido que aumenta el riesgo de sobreajuste.
- No se registró la fecha de entrenamiento del modelo original ni la lista de vídeos asociados a la partición por imagen, lo que dificulta reproducir la evaluación.
- El umbral de 0,1 sobre la media de p(fake) es una decisión de diseño del autor sin justificación estadística publicada; conviene recalibrarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el detector YOLO11m de Ultralytics tiene su propia licencia (AGPL-3.0 o licencia comercial de Ultralytics), que debe verificarse antes de distribuir el pipeline.
- No hay información sobre sesgos, cobertura de condiciones de iluminación, ángulos o calidades de imagen, ni sobre el idioma de la documentación (la model card está en vietnamita).
- No se declara pipeline en Hugging Face ni idiomas soportados, lo que indica un artefacto poco integrado en el ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-ai/chanel_p01_auth_24092026
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
