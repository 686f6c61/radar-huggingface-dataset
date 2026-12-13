# vinayiitm/mosquito-detector-v2

## Resumen

Mosquito-detector-v2 es un sistema de deteccion y clasificacion de mosquitos publicado por el usuario vinayiitm en Hugging Face. No es un modelo unico, sino un pipeline de dos etapas: un detector YOLO11m ajustado a 768 px que localiza el insecto en la imagen y un clasificador ConvNeXt small (preentrenado en ImageNet-12k y afinado) que identifica la especie sobre parches cuadrados de 384 px. Las probabilidades de ambas etapas se fusionan con pesos fijos (0,9 para el clasificador y 0,1 para el detector).

El modelo resuelve un problema concreto de entomologia aplicada y salud publica: la vigilancia de poblaciones de mosquito, donde no basta con detectar el insecto, sino que hay que identificar la especie para evaluar el riesgo de transmision de enfermedades. La combinacion de deteccion y clasificacion en cascada permite procesar fotografias de trampas o muestras de campo de forma automatica.

Es relevante por su enfoque practico y reproducible: usa arquitecturas conocidas (YOLO11 y ConvNeXt), publica los pesos de ambas etapas y documenta la logica de fusion y las metricas de validacion. El repositorio ocupa 0,2 GB y el pipeline esta pensado como image-classification, aunque internamente realiza deteccion de objetos. La informacion disponible es muy limitada: no hay datos sobre el dataset de entrenamiento, idiomas, licencia ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en cascada: YOLO11m (deteccion) + ConvNeXt small (clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | YOLO11m en `.pt`; ConvNeXt en `.safetensors` |
| Resolucion de entrada | 768 px (etapa A); 384x384 px (etapa B) |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | image-classification |

## Arquitectura y entrenamiento

La etapa A es un YOLO11m afinado a una resolucion de 768 px que devuelve cajas delimitadoras de mosquitos. La etapa B es un ConvNeXt small inicializado desde `convnext_small.in12k_ft_in1k_384` (preentrenado en ImageNet-12k y afinado en ImageNet-1k a 384 px) y ajustado sobre parches cuadrados de 384 px; los pesos publicados corresponden a un promedio de pesos (EMA). La fusion combina las salidas de ambas etapas: la probabilidad de especie es 0,9 veces la de la etapa B mas 0,1 veces la de la etapa A, y la confianza final es el producto de la probabilidad por la puntuacion del detector, con test-time augmentation (TTA) activada.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, las especies cubiertas ni si se aplicaron tecnicas de aumento de datos mas alla del TTA en inferencia. Tampoco se documentan procesos de ajuste fino con RLHF/DPO, algo por otra parte esperable en un modelo de vision. La configuracion del pipeline se encuentra en el archivo `pipeline.json` del repositorio.

## Capacidades

- Deteccion de mosquitos en imagenes mediante cajas delimitadoras (etapa A, YOLO11m).
- Clasificacion de especie sobre parches de mosquito recortados (etapa B, ConvNeXt small).
- Fusion de ambas etapas para producir una probabilidad de especie y una confianza combinada.
- Test-time augmentation (TTA) activada en inferencia para estabilizar las predicciones.
- Procesamiento de imagenes a resolucion media (768 px de deteccion, 384 px de clasificacion).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No se documentan capacidades de vision general (segmentacion, OCR, VQA) fuera del dominio del mosquito.

## Casos de uso

- Vigilancia entomologica automatizada: procesar fotografias de trampas de luz o de ovitrampas para contar y clasificar mosquitos por especie, reduciendo la revision manual en programas de control de vectores.
- Monitorizacion de especies invasoras: desplegar el pipeline sobre imagenes de capturas ciudadanas para detectar la presencia de especies como *Aedes albopictus* y activar alertas tempranas.
- Salud publica y epidemiologia: estimar la composicion de especies en una zona para evaluar el riesgo de transmision de arbovirus y priorizar intervenciones.
- Investigacion de campo: prefiltrar grandes volumenes de imagenes de muestras entomologicas antes del analisis taxonomico experto, acelerando la anotacion.
- Control de calidad en laboratorio: verificar de forma automatica la especie de especimenes criados en insectarios antes de experimentos.
- Educacion y divulgacion: herramienta de identificacion asistida para talleres de ciencia ciudadana sobre biodiversidad de dipteros.
- Integracion en plataformas de analisis de imagenes: al ser un pipeline con pesos separados, puede orquestarse con scripts propios o con frameworks de vision (Ultralytics para la etapa A y librerias de clasificacion para la etapa B).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de hold-out con una caja por fotografia:

| Metrica | Valor |
|---|---|
| mAP@0.5:0.95 | 0,5990 |
| mAP@0.5 | 0,7736 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, frente a otros detectores de insectos) ni metricas de precision por especie en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano de las arquitecturas (YOLO11m y ConvNeXt small) el pipeline completo deberia caber holgadamente en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponibles; por el perfil de los modelos, una GPU consumer moderna (familia RTX 30/40) o una T4 deberian ser suficientes para inferencia.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio (0,2 GB) y las arquitecturas empleadas, aunque no se confirma en la documentacion.
- Opciones de despliegue: Ultralytics para la etapa A (formato `.pt`), y frameworks de clasificacion de imagenes (PyTorch, ONNX Runtime, TensorRT) para la etapa B en `.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, la etapa A se basa en YOLO11m y la etapa B en ConvNeXt small, ambas arquitecturas publicas con pesos preentrenados disponibles, pero no se aportan comparaciones de rendimiento frente a otros detectores de insectos o pipelines de clasificacion de especies.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-detector-v2 | no disponible | no aplica | mAP@0.5 = 0,7736 (hold-out) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no se documentan el dataset, las especies cubiertas, el numero de imagenes ni el proceso de anotacion, lo que dificulta evaluar la generalizacion.
- Las metricas de hold-out se calculan con una sola caja por fotografia, un escenario simplificado que puede no reflejar el rendimiento en imagenes con varios especimenes.
- Riesgo de falsos positivos y confusion entre especies morfologicamente similares; la fusion con pesos fijos (0,9/0,1) no se justifica en la documentacion.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- No hay informacion sobre sesgos: el rendimiento puede degradarse con condiciones de iluminacion, fondos o resoluciones distintas a las del entrenamiento.
- El modelo no es un sistema de identificacion taxonomica validado; cualquier uso en salud publica deberia acompanarse de verificacion por expertos.
- No se documentan requisitos de version de librerias ni compatibilidad con frameworks concretos para la etapa B.

## Enlaces

- Hugging Face: https://huggingface.co/vinayiitm/mosquito-detector-v2
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
