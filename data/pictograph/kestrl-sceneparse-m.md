# pictograph/kestrl-sceneparse-m

## Resumen

KESTRL-SceneParse-M es un modelo de segmentación de instancias para análisis de escenas desarrollado por pictograph, publicado en Hugging Face bajo el identificador `pictograph/kestrl-sceneparse-m`. Está construido sobre la arquitectura KESTRL Seg Medium y entrenado con el dataset ADE-20K, orientado a la partición pixel a pixel de imágenes en 150 categorías de escenas interiores y exteriores (pared, edificio, cielo, suelo, árbol, persona, coche, entre otras).

El modelo recibe imágenes de 640x640 en precisión FP32 y se distribuye como pesos ONNX dentro de un repositorio de 0,1 GB, lo que simplifica su despliegue en entornos de inferencia ligeros mediante ONNX Runtime o a través del SDK de Pictograph, que aplica el preprocesado y postprocesado exactos del modelo. Su relevancia radica en ofrecer una solución de segmentación semántica-por-instancia lista para producción con un rendimiento declarado de 28,7 % mAP y 43,4 % mAP@50 sobre ADE-20K.

No se dispone de información sobre el número de parámetros, la longitud de contexto (concepto no aplicable a modelos de visión) ni los idiomas soportados, datos que se indican como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KESTRL Seg Medium (red de segmentación de instancias; arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 640x640) |
| Tipos de cuantizacion | FP32 (pesos ONNX); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | custom-license (licencia personalizada; ver limitaciones) |
| Formato de pesos | ONNX (`kestrl-sceneparse-m.onnx`) más `config.json` |

## Arquitectura y entrenamiento

La model card identifica el modelo como KESTRL Seg Medium, una arquitectura propia del ecosistema KESTRL orientada a segmentación de instancias. El modelo consume imágenes de 640x640 y opera en FP32. Los detalles internos de la arquitectura (número de capas, mecanismo de atención, backbone, cabezales de detección/máscara) no están documentados en la información disponible.

El entrenamiento se realizó sobre ADE-20K, con 22.207 imágenes, durante 14 épocas, con batch size 8 y tasa de aprendizaje 0,0004. No se documenta el uso de RLHF, DPO ni fases de alineación, algo esperable en un modelo puramente de visión. La versión publicada es la 1.0.0. La salida es una segmentación de instancias con 150 clases, donde cada instancia se exporta como polígono con caja delimitadora, confianza y nombre de clase. No se documentan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Segmentación de instancias de imagen a 640x640 con 150 clases de ADE-20K (pared, edificio, cielo, suelo, árbol, persona, coche, muebles, vegetación, elementos arquitectónicos, etc.).
- Salida estructurada: polígonos por instancia, bounding box, nivel de confianza y etiqueta de clase.
- Ejecución en ONNX Runtime (incluido `CPUExecutionProvider`), lo que permite inferencia en CPU.
- Integración con el SDK de Pictograph para preprocesado y postprocesado automáticos.
- Capacidad de despliegue como endpoint alojado o mediante API en la plataforma Pictograph.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Etiquetado automático de escenas para investigación en visión por computador: el modelo procesa imágenes de 640x640 y devuelve polígonos por instancia con confianza, útil para preanotar datasets antes de revisión humana.
- Análisis de escenas interiores en inmobiliaria: identificar habitaciones, muebles (sofá, cama, silla, mesa) y elementos arquitectónicos (pared, ventana, puerta) para generar descripciones automáticas de espacios.
- Procesado de imágenes aéreas o de paisaje: clasificar regiones de cielo, vegetación, agua, montaña, carretera y edificios, aprovechando las clases relevantes del conjunto ADE-20K.
- Automatización de procesos de edición de imagen: segmentar objetos por instancia como paso previo a recorte, eliminación o reemplazo de fondos.
- Sistemas de accesibilidad y narración de escenas: generar inventarios estructurables de los elementos presentes en una imagen para descripciones o interfaces asistidas.
- Pipelines de control de calidad visual en producción: detectar clases concretas (persona, coche, señal, escalera) en lotes de imágenes como filtro previo en flujos de verificación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ADE-20K:

| Benchmark | Metrica | Valor |
|---|---|---:|
| ADE-20K | mAP | 0,2867 (28,7 %) |
| ADE-20K | mAP@50 | 0,4339 (43,4 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone del número de parámetros, por lo que no es posible estimar VRAM con precisión. El repositorio ocupa 0,1 GB en formato ONNX FP32.
- Al ejecutarse con ONNX Runtime y soportar `CPUExecutionProvider`, puede desplegarse en CPU sin GPU dedicada, apto para entornos ligeros.
- GPU recomendadas: no disponible (no documentado).
- Compatibilidad con GPU de consumo: no disponible (al ser ONNX FP32, cualquier GPU con soporte CUDA puede ejecutarlo si se configura el provider correspondiente).
- Opciones de despliegue: ONNX Runtime, SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada o endpoint en la plataforma Pictograph.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| KESTRL-SceneParse-M | Segmentación de instancias | no disponible | 640x640 | 28,7 % mAP; 43,4 % mAP@50 en ADE-20K | Custom License | Hugging Face (ONNX) |
| Mask R-CNN (referencia ADE20K) | Segmentación de instancias | no disponible | variable | no disponible en la información | BSD/MIT según implementación | Ampliamente disponible |
| SegFormer (referencia ADE20K) | Segmentación semántica | no disponible | 512x512 / 640x640 | no disponible en la información | Apache-2.0 / MIT según variante | Hugging Face |
| Mask2Former | Segmentación universal | no disponible | variable | no disponible en la información | MIT (variantes) | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la tabla refleja únicamente categorías y disponibilidad generales.

## Limitaciones y advertencias

- La licencia es personalizada (`custom-license`). ADE20K tiene licencia dual: las imágenes son de uso exclusivo para investigación y educación no comercial (acuerdo específico con MIT CSAIL; el uso comercial requiere permiso de MIT CSAIL), mientras que las anotaciones, software y web son BSD-3-Clause (Copyright 2019 MIT, CSAIL). El uso comercial del modelo entrenado con estas imágenes debe verificarse con MIT CSAIL.
- No se han verificado los resultados de benchmark: la model card declara mAP/mAP@50 con `verified: false`.
- No se documentan sesgos, pero al entrenarse sobre ADE-20K (escenas fundamentalmente de interiores y exteriores comunes) el rendimiento puede degradarse en dominios no representados.
- La segmentación con 28,7 % mAP implica errores de máscara y falsos positivos frecuentes, por lo que se recomienda umbral de confianza y revisión humana en aplicaciones críticas.
- La entrada es fija a 640x640; imágenes de mayor resolución requerirán redimensionado, con pérdida de detalle en objetos pequeños.
- El decodificado de las salidas ONNX es específico de la arquitectura; para uso fuera del SDK de Pictograph hace falta implementar la lógica de decodificación.
- No se documentan parámetros totales ni requisitos de hardware, lo que dificulta planificar el aprovisionamiento.
- El modelo tiene 0 descargas y 0 likes en la fecha de publicación, sin validación comunitaria constatada.

## Enlaces

- Hugging Face: https://huggingface.co/pictograph/kestrl-sceneparse-m
- Página del modelo en Pictograph: https://pictograph.io/models/pictograph-research/kestrl-sceneparse-m
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentación del SDK de Pictograph: https://pictograph.io/docs
- Guía de inferencia local: https://pictograph.io/docs/local-inference
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Asset destacado: https://storage.googleapis.com/pictograph-assets/hf/heroes/kestrl-sceneparse-m.png?v=5e8518ad4bd9
