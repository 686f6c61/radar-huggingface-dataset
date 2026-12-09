# yusuklee/koharu-layout-highres-fp16

## Resumen

Koharu Layout HighRes (fp16) es una conversión a media precisión (float16) del modelo original mayocream/koharu-layout-highres, publicado por el usuario yusuklee. No se trata de un modelo nuevo ni reentrenado: los pesos de `model.safetensors` se han convertido de float32 a float16 para reducir a la mitad el tamaño de descarga, mientras que `config.json`, `LICENSE` y `NOTICE` se mantienen sin modificar respecto al repositorio original. El modelo original fue entrenado y publicado por Mayo Takanashi (mayocream) para el proyecto Koharu.

Se trata de un modelo de segmentación de instancias basado en la arquitectura RF-DETR (Roboflow Detection Transformer), especializado en el análisis de maquetación (layout analysis) de páginas de manga y cómics. Su tarea principal es identificar y segmentar regiones como viñetas, bocadillos de diálogo, personajes o texto dentro de una página, lo que resulta útil en pipelines de traducción automática de cómics, digitalización y análisis documental.

Con 46.596.271 parámetros (aproximadamente 46,6 millones), es un modelo compacto orientado a inferencia eficiente. La licencia Apache-2.0 permite uso comercial. La relevancia de esta variante fp16 radica en la reducción del tamaño del repositorio (0,1 GB) manteniendo la misma funcionalidad que el original, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Roboflow Detection Transformer) |
| Parametros totales | 46.596.271 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (esta variante); float32 en el original |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR, una arquitectura de detección y segmentación de instancias que emplea un transformer con mecanismo de atención. RF-DETR combina un backbone de extracción de características con un decoder transformer para producir máscaras de instancia, siguiendo el paradigma de los DETR (Detection Transformers) pero optimizado por Roboflow para tareas de detección y segmentación. Esta variante concreta está especializada en el análisis de maquetación de páginas de manga y cómics.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o imágenes utilizadas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (poco habituales en modelos de visión). La model card de esta variante remite a la del modelo original para obtener detalles sobre el entrenamiento. La única modificación respecto al original es la conversión de los pesos de float32 a float16, sin reentrenamiento ni cambios en la configuración.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por instancia para regiones de una página.
- Análisis de maquetación de manga y cómics: detección de viñetas, bocadillos de diálogo, paneles y otras regiones.
- Segmentación de imágenes en general (pipeline `image-segmentation`).
- Procesamiento independiente del idioma, al operar sobre contenido visual.
- Integración con la librería `rfdetr` para carga e inferencia.
- Compatible con el ecosistema Koharu para pipelines de procesamiento de cómics.

## Casos de uso

- Traducción automática de cómics: el modelo segmenta bocadillos y regiones de texto, permitiendo aislar el texto para su OCR y traducción antes de recomponer la página.
- Digitalización y catalogación de archivos de manga: identificación automática de viñetas y paneles para indexar y estructurar colecciones digitales.
- Limpieza y restauración de escaneos: separar regiones de texto de regiones de dibujo para aplicar tratamientos diferenciados.
- Pipelines de OCR selectivo: enrutar únicamente las regiones de texto detectadas a motores de reconocimiento óptico, reduciendo coste computacional.
- Herramientas de edición asistida: detección de paneles para facilitar el recorte, recolocación o reflow de páginas en lectores digitales.
- Investigación en visión por computador: modelo compacto de referencia para experimentos de segmentación de instancias en dominios de ilustración y cómic.
- Despliegue en entornos con recursos limitados: la variante fp16 reduce el peso del modelo a la mitad, adecuada para servicios con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~46,6 millones de parámetros en float16, los pesos ocupan aproximadamente 93 MB; con overhead de activaciones, la inferencia cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionarán sin problema, aunque el modelo es lo bastante pequeño para ejecutarse incluso en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: librería `rfdetr` (la indicada por el autor), exportación a ONNX u otros runtimes según soporte de RF-DETR; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| yusuklee/koharu-layout-highres-fp16 | 46,6 M | Segmentación de instancias (layout manga) | Apache-2.0 | Hugging Face |
| mayocream/koharu-layout-highres | no disponible (original en float32) | Segmentación de instancias (layout manga) | Apache-2.0 | Hugging Face |
| RF-DETR (Roboflow, base) | no disponible | Detección/segmentación de instancias general | no disponible | Repositorio Roboflow |

La comparación más directa es con el modelo original del que deriva, que ofrece la misma funcionalidad en float32 con mayor tamaño de descarga. No se dispone de datos de rendimiento comparativo entre ambos ni con otros modelos de layout de manga en la información proporcionada.

## Limitaciones y advertencias

- Esta variante no es un modelo nuevo ni reentrenado: cualquier limitación del modelo original (mayocream/koharu-layout-highres) se hereda íntegramente.
- La conversión a float16 puede introducir diferencias numéricas mínimas frente al original en float32; no se documenta una evaluación de la degradación de precisión.
- Modelo especializado en manga y cómics: su rendimiento fuera de ese dominio no está garantizado.
- Riesgo de errores en la segmentación de páginas con maquetaciones atípicas, baja resolución o ruido de escaneo.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; no aplican consideraciones de alucinación textual.
- Sesgos: no se documentan sesgos específicos, pero podría reflejar sesgos presentes en los datos de entrenamiento del modelo original (estilos, géneros o formatos sobrerrepresentados).
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del autor original.
- El autor de esta variante declina la autoría del modelo; para soporte, resultados y uso recomendado debe consultarse el repositorio original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face (esta variante): https://huggingface.co/yusuklee/koharu-layout-highres-fp16
- Modelo original: https://huggingface.co/mayocream/koharu-layout-highres
- Proyecto Koharu: https://github.com/koharu-rs/koharu
