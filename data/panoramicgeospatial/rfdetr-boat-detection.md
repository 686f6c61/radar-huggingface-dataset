# panoramicgeospatial/rfdetr-boat-detection

## Resumen

RF-DETR Base boat detector es un modelo de detección de objetos en formato ONNX, obtenido al afinar el modelo RF-DETR Base (de la familia DETR) sobre imágenes RGB de dron para localizar embarcaciones. Lo publica el usuario de Hugging Face panoramicgeospatial y está pensado para integrarse en el proyecto fAIr de Humanitarian OpenStreetMap Team (HOT), donde se documentan las licencias de datos, métricas y limitaciones asociadas al modelo `rfdetr_boat_detection`.

El modelo resuelve un problema concreto de cartografía humanitaria y de teledetección: detectar barcos en ortoimágenes aéreas capturadas con dron a una resolución aproximada de 0,15 m por píxel (equivalente al nivel de zoom 20 de OpenAerialMap). Su relevancia radica en que se distribuye como un único fichero ONNX ligero (el repositorio ocupa unos 0,1 GB) con entradas y salidas bien definidas, lo que facilita su despliegue en pipelines de inferencia sin necesidad de dependencias de entrenamiento.

La información pública disponible es muy escasa: no se detallan el número de parámetros, el conjunto de entrenamiento ni resultados de benchmarks. La ficha refleja únicamente los datos presentes en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Base (detector basado en transformer, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1 x 3 x 560 x 560) |
| Tipos de cuantizacion | no disponible (pesos entregados en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`rfdetr-base-boats-world-v2.onnx`) |

Detalles de la interfaz del fichero ONNX según la model card:

| Elemento | Especificacion |
|---|---|
| Entrada | 1 x 3 x 560 x 560, float32, RGB normalizado 0-1 con media/desviación estándar de ImageNet |
| Salida `dets` | 1 x 300 x 4, coordenadas cx, cy, w, h expresadas como fracciones de la imagen |
| Salida `labels` | 1 x 300 x 2 logits |
| Tamano del repositorio | 0,1 GB |
| Biblioteca declarada | onnx |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Base, un detector de objetos de la familia DETR (Detection Transformer) que combina un backbone de extracción de características con un decoder basado en atención para predecir un conjunto fijo de detecciones (hasta 300 cajas por imagen). El fichero publicado corresponde a un ajuste fino (fine-tuning) de esos pesos sobre imágenes RGB de dron para la clase "barco".

No se ha publicado información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO (no aplicables habitualmente a detección) ni innovaciones técnicas específicas del ajuste. La model card indica que los pesos originales de RF-DETR Base son Apache-2.0 y provienen del paquete `rfdetr`, y que el productor del modelo es Panoramic Geospatial. Para datos de entrenamiento, licencias de los datos y limitaciones detalladas, la model card remite a la documentación del proyecto fAIr de HOT (modelo `rfdetr_boat_detection` en `github.com/hotosm/fAIr-models`), que no se incluye en la información disponible.

## Capacidades

- Detección de objetos de la clase "barco" en imágenes RGB aéreas capturadas con dron.
- Funciona sobre ortoimágenes a una resolución de aproximadamente 0,15 m por píxel (zoom 20 de OpenAerialMap).
- Devuelve hasta 300 detecciones por imagen con coordenadas normalizadas (cx, cy, w, h como fracciones) y logits de clasificación.
- Inferencia mediante ONNX Runtime, sin dependencias de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No tiene capacidades multilingües, de generación de texto, de visión general (VQA, captioning) ni de audio.
- No se documentan modos especiales como thinking mode ni decodificación especulativa.

## Casos de uso

- Cartografía humanitaria: integración en el proyecto fAIr de HOT para marcar embarcaciones en ortoimágenes aportadas por la comunidad y priorizar tareas de mapeo en zonas costeras o afectadas por desastres.
- Monitorización de puertos y zonas costeras: procesar vuelos de dron a 0,15 m/píxel para contar embarcaciones fondeadas o atracadas y detectar cambios entre pasadas.
- Gestión de espacios naturales protegidos: inventariar embarcaciones en reservas marinas o humedales a partir de ortofotografías de dron, usando las coordenadas normalizadas para georreferenciar las detecciones.
- Apoyo a operaciones de búsqueda y rescate: pasar rápidamente imágenes de dron de una zona de búsqueda marítima para localizar embarcaciones y priorizar la revisión humana de las detecciones con mayor confianza.
- Auditoría de vertidos o actividades ilegales: combinar el detector con vuelos periódicos para señalar embarcaciones en zonas restringidas y generar alertas para inspección.
- Procesamiento por lotes en pipelines ONNX: al ser un único fichero ONNX con entradas y salidas fijas, se puede desplegar en servidores sin GPU o con GPU mediante ONNX Runtime para procesar ortomosaicos troceados en ventanas de 560 x 560 píxeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con entrada de 1 x 3 x 560 x 560 en float32 y un modelo RF-DETR Base, la huella es moderada (del orden de pocos GB), pero no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible. Al ser un modelo ONNX, puede ejecutarse tanto en CPU como en GPU compatibles con ONNX Runtime (CUDA, DirectML, TensorRT según configuración).
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo actuales (por ejemplo, series RTX 30/40), aunque no se ha publicado una medición específica.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), con posibilidad de exportar o convertir a TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, podría compararse con otros detectores de objetos en imágenes aéreas (por ejemplo, variantes de YOLO o DETR afinadas para teledetección), pero no se han incluido datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card remite a la documentación de fAIr de HOT para conocer las limitaciones detalladas; esas limitaciones no están incluidas en la información disponible.
- El modelo está entrenado específicamente para imágenes RGB de dron a ~0,15 m/píxel (zoom 20). Su rendimiento fuera de esa resolución, con imágenes satelitales de menor resolución o con otras condiciones de iluminación, no está documentado.
- No hay información publicada sobre sesgos del dataset de entrenamiento (cobertura geográfica, tipos de embarcaciones, condiciones meteorológicas).
- Riesgo de alucinación/falsos positivos: como todo detector de objetos, puede producir detecciones espurias; no se han publicado métricas de precisión o recall que permitan cuantificarlo.
- La salida `labels` tiene 2 logits, lo que sugiere una clasificación binaria (barco / no barco), pero la model card no detalla la semántica exacta de las clases.
- Licencia Apache-2.0 para los pesos, permisiva para uso comercial; sin embargo, las licencias de los datos de entrenamiento y las condiciones de uso en fAIr deben consultarse en la documentación del proyecto, que no está incluida aquí.
- Para producción, conviene validar el modelo sobre imágenes propias del dominio de aplicación, ya que no se han publicado benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/panoramicgeospatial/rfdetr-boat-detection
- Repositorio fAIr-models de HOT (referenciado en la model card): https://github.com/hotosm/fAIr-models
- Paquete RF-DETR (mencionado como origen de los pesos base): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible
