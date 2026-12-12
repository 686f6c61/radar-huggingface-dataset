# vikash128/mosquito-hybrid-V5

## Resumen

Mosquito-hybrid-V5 es un sistema híbrido de visión por computador orientado a la detección de mosquitos y la clasificación de especies, publicado por el usuario vikash128 en Hugging Face. No se trata de un modelo de lenguaje, sino de un pipeline de dos etapas que combina un detector de objetos YOLO11m de seis clases con un clasificador de especies basado en la arquitectura `convnext_tiny` de la librería timm, aplicado sobre el recorte de cada caja delimitadora detectada.

El problema que aborda es la identificación automática de mosquitos en imágenes, una tarea relevante en entomología de salud pública y vigilancia de vectores. La innovación declarada por el autor es la fusión de las evidencias por clase del detector con la predicción del clasificador sobre el recorte, lo que según la model card eleva las métricas de validación sobre 750 imágenes reservadas: mAP6 pasa de 0,374 a 0,660 y mAP4 de 0,560 a 0,761 al comparar el modo solo YOLO frente al híbrido.

La información disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas soportados, y ocupa 0,2 GB. Los pesos se distribuyen en dos ficheros, `detector.pt` (Ultralytics) y `classifier.safetensors` (timm), acompañados de un `config.json` con los ajustes de recorte, TTA y fusión, y un `inference.ipynb` como referencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: detector YOLO11m (Ultralytics) + clasificador timm `convnext_tiny` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `detector.pt` (PyTorch/Ultralytics) y `classifier.safetensors` (timm) |

## Arquitectura y entrenamiento

El sistema se compone de dos redes en cascada. La primera es un detector YOLO11m de la familia Ultralytics configurado para seis clases, que localiza los mosquitos y proporciona evidencia por clase. La segunda es un clasificador de especies `convnext_tiny` de timm que se ejecuta sobre el recorte de cada caja delimitadora. Un fichero `config.json` centraliza los parámetros de recorte, test-time augmentation (TTA) y fusión de puntuaciones empleados por el cuaderno de inferencia.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición del dataset, el número de imágenes de entrenamiento ni si se aplicaron técnicas de aumento de datos más allá del TTA mencionado en inferencia. La única métrica de validación publicada corresponde a 750 imágenes reservadas, sin detallar la partición train/val/test ni la procedencia de las imágenes.

## Capacidades

- Detección de mosquitos en imágenes con un detector YOLO11m de seis clases.
- Clasificación de especies de mosquito mediante `convnext_tiny` sobre el recorte de la caja detectada.
- Fusión de evidencias detector-clasificador para mejorar las métricas de detección (mAP6 y mAP4).
- Soporte de test-time augmentation (TTA) configurable a través de `config.json`.
- Pipeline de inferencia reproducible mediante `inference.ipynb`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia entomológica de vectores: el pipeline permite procesar imágenes de trampas o capturas de campo para localizar mosquitos y clasificar especies, facilitando el seguimiento de poblaciones en programas de salud pública.
- Monitorización automatizada de trampas con cámara: integrado en un sistema de captura periódica, el detector localiza insectos y el clasificador asigna especie, reduciendo la revisión manual.
- Investigación académica en entomología: el cuaderno `inference.ipynb` y el `config.json` permiten reproducir el pipeline híbrido y comparar métricas con el modo solo YOLO.
- Clasificación asistida de muestras en laboratorio: el clasificador sobre recorte sirve como apoyo para etiquetar imágenes de colecciones entomológicas.
- Filtrado de imágenes en datasets: el detector puede usarse para descartar imágenes sin mosquitos o recortar regiones de interés antes de un etiquetado manual.
- Prototipos de alerta temprana: combinado con una cámara y un servicio de inferencia, el sistema puede generar avisos cuando se detecta una especie concreta en una zona monitorizada.

## Benchmarks y rendimiento

| Metrica (750 imagenes reservadas) | Solo YOLO | Hibrido |
|---|---|---|
| mAP6 | 0,374 | 0,660 |
| mAP4 | 0,560 | 0,761 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y las arquitecturas YOLO11m y `convnext_tiny`, es previsible que quepa en GPU de consumo, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de los pesos sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: Ultralytics (PyTorch) para el detector y timm/PyTorch para el clasificador; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-hybrid-V5 | Detector YOLO11m + clasificador convnext_tiny | no disponible | no aplica | no disponible | Hugging Face (0 descargas) |
| YOLO11m (Ultralytics) | Detector de objetos | no disponible en esta ficha | no aplica | sujeta a licencia Ultralytics | Ampliamente disponible |
| convnext_tiny (timm) | Clasificador de imágenes | no disponible en esta ficha | no aplica | según timm/original | Ampliamente disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito; conviene contactar con el autor antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Las métricas publicadas (mAP6 y mAP4) son inusualmente bajas en términos absolutos, lo que sugiere un dataset difícil o clases muy desbalanceadas; no se detalla la partición ni la composición del conjunto de validación.
- No hay información sobre sesgos del dataset (geografía, especie, condiciones de iluminación), lo que puede afectar a la generalización.
- Riesgo de falsos positivos y negativos en detección de objetos pequeños, habitual en YOLO con insectos; no se documentan umbrales de confianza recomendados.
- No se especifican requisitos de preprocesado (resolución de entrada, normalización) más allá de lo que contenga `config.json`.
- Al ser un modelo de visión, no aplican limitaciones de contexto o idioma, pero tampoco ofrece capacidades de texto.

## Enlaces

- Hugging Face: https://huggingface.co/vikash128/mosquito-hybrid-V5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
