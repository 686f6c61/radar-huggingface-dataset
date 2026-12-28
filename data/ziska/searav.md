# ziska/SeaRaV

## Resumen

SeaRaV es un modelo de detección de objetos diseñado para el ámbito marítimo que detecta embarcaciones combinando una imagen radar de indicador de posición del plan (PPI) con cuatro vistas de cámara sincronizadas. Lo desarrolla el autor ziska (junto con Kun Zuo, Shihong Liu, Ziao Li, Tingxuan Gu y Chenqiang Gao, según la cita del paper), y el problema que resuelve es la fusión radar-visión en un entorno marino, donde la detección basada solo en cámaras sufre por condiciones meteorológicas y de iluminación.

La innovación principal es un enfoque centrado en el radar: el modelo inicializa las object queries a partir de las características del radar y emplea la geometría radar-cámara para localizar las características visuales correspondientes en las cuatro vistas. Las detecciones que comparten un mismo query ID corresponden a la misma embarcación predicha dentro de un fotograma. El repositorio incluye el checkpoint de PyTorch `searav.pt` (release v1.0.0) y se acompaña de un benchmark propio, SeaRaV, con 22.744 muestras sincronizadas procedentes de 30 secuencias simuladas.

Es relevante ahora porque publica conjuntamente un benchmark multivista radar-visión y un framework de fusión de sensores, cubriendo un nicho (detección de buques con radar PPI) poco representado en modelos abiertos, y facilita la reproducibilidad mediante scripts de inferencia y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (framework de fusión radar-visión con object queries; no se detalla la arquitectura de red en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de detección de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch completo en `searav.pt`) |
| Idiomas soportados | no disponible (no aplica; modelo de detección visual) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (`searav.pt`) |

## Arquitectura y entrenamiento

SeaRaV es un framework de detección de objetos multivista orientado al radar. Recibe como entrada una imagen radar PPI y cuatro vistas de cámara sincronizadas, inicializa las object queries desde las características del radar y utiliza la geometría radar-cámara para asociar esas queries con las características visuales correspondientes. Cada query produce una detección con un query ID que permite correlacionar la misma embarcación entre la vista radar y las cuatro cámaras.

No se dispone en la información proporcionada del detalle del backbone, del número de parámetros, del número de tokens de entrenamiento ni de si se emplearon técnicas como RLHF o DPO (poco habituales en un modelo de detección). El evaluador del modelo es el benchmark SeaRaV, con 22.744 muestras sincronizadas de 30 secuencias simuladas. El código de inferencia requiere Python 3.10, PyTorch 2.5.1 y torchvision 0.20.1, y permite seleccionar la condición del radar (`clean`, `low`, `mid`, `high`) mediante el parámetro `--condition`.

## Capacidades

- Detección de embarcaciones en imágenes radar PPI (indicador de posición del plan).
- Detección simultánea en cuatro vistas de cámara sincronizadas con la imagen radar.
- Fusión de sensores radar-cámara mediante object queries inicializadas desde el radar.
- Asociación entre vistas: las detecciones con el mismo query ID corresponden a la misma embarcación predicha.
- Salida de cajas envolventes en formato `xyxy`, puntuaciones de confianza y query IDs en `predictions.json`.
- Robustez a distintas condiciones de radar configurables: `clean`, `low`, `mid` y `high`.
- Soporte de umbral de confianza ajustable (`--threshold`).
- No se documentan capacidades de texto, tool calling, razonamiento multilingüe ni modalidades de audio.

## Casos de uso

- Vigilancia costera automatizada: procesar secuencias radar PPI junto con cuatro cámaras para detectar y localizar buques en tiempo real, aprovechando la fusión radar-visión para mantener detección en condiciones de baja visibilidad.
- Gestión del tráfico marítimo: correlacionar detecciones entre recurso radar y cámaras mediante el query ID para seguir una misma embarcación a lo largo de una secuencia.
- Detección en puertos y aproximaciones: usar el modelo con los cuatro ángulos de cámara para cubrir el campo de visión de la zona portuaria y asociar cada detección a la posición radar correspondiente.
- Investigación en fusión de sensores: servir como referencia reproducible (código, pesos y benchmark) para comparar métodos de fusión radar-visión centrados en radar.
- Evaluación de robustez frente a condiciones de radar degradadas: probar el modelo en los modos `clean`, `low`, `mid` y `high` para medir cómo degrada la detección según la condición del radar.
- Búsqueda y rescate marítimo (prototipos): combinar radar y cámaras para localizar embarcaciones pequeñas donde solo la visión puede fallar por iluminación o niebla.
- Conjuntos de datos y etiquetado asistido: usar el modelo para preetiquetar embarcaciones en secuencias radar-cámara sincronizadas dentro de pipelines de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia un benchmark propio (SeaRaV, con 22.744 muestras sincronizadas de 30 secuencias simuladas) e instrucciones de validación y test en el código, pero no se incluyen cifras numéricas de métricas (mAP, precisión, recall, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,3 GB, lo que da una cota superior aproximada del tamaño del checkpoint, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se indica; por el tamaño del repositorio (0,3 GB) es probable que sí, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: inferencia mediante los scripts del repositorio de código (`predict.py`) con PyTorch 2.5.1 y torchvision 0.20.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. El modelo pertenece a una categoría específica (detección de embarcaciones mediante fusión radar PPI-cámara multivista) para la que no se han encontrado alternativas en los datos disponibles.

## Limitaciones y advertencias

- El rendimiento en nuevas embarcaciones o configuraciones de sensores puede depender del renderizado del radar, la calibración de las cámaras y la sincronización, según la propia model card.
- La licencia no está disponible, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- El benchmark se construye con 30 secuencias simuladas; la transferencia a datos reales de radar no está documentada.
- No se documentan sesgos conocidos, pero al ser un modelo de detección visual/radar existe riesgo de falsos positivos y negativos en condiciones de mar complicadas o con clutter de radar.
- El campo `inference: false` en los metadatos indica que no hay una inferencia gestionada en el hub de Hugging Face; es necesario ejecutar los scripts del repositorio.
- Dependencias de versión estrictas: Python 3.10, PyTorch 2.5.1 y torchvision 0.20.1, lo que puede complicar la integración en entornos con otras versiones.
- No se proporcionan parámetros del modelo, arquitectura detallada ni métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/ziska/SeaRaV
- Hugging Face (dataset): https://huggingface.co/datasets/ziska/SeaRaV
- Paper (arXiv): https://arxiv.org/abs/2612.28132
- Código (GitHub): https://github.com/ziskazuo/SeaRaV
- Release (GitHub): https://github.com/ziskazuo/SeaRaV/releases/tag/v1.0.0
