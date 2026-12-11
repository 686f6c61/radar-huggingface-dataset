# strangelab/sam2.1-hiera-tiny-cvat-image-only

## Resumen

SAM 2.1 Hiera Tiny para imágenes estáticas en CVAT (strangelab/sam2.1-hiera-tiny-cvat-image-only) es una variante derivada del modelo Segment Anything Model 2.1 de Meta, concretamente del checkpoint facebook/sam2.1-hiera-tiny. Lo publica el usuario strangelab y está pensado para la segmentación interactiva de imágenes fijas dentro de la herramienta de anotación CVAT, usando puntos positivos y negativos como entrada. No se han reentrenado pesos: la release elimina los módulos de memoria de vídeo del modelo original y conserva los pesos FP32 que emplea el interactor de imagen estática de CVAT.

El modelo resuelve un problema de despliegue concreto: el checkpoint upstream ocupa 155,9 MB y esta versión reducida baja a 125,8 MB (un 19,3% menos), manteniendo máscaras binarias idénticas píxel a píxel en las pruebas del autor (197 de 197 pasos de clic sobre 48 fotos de validación de COCO). Con 31.441.233 parámetros y un repositorio de 0,1 GB, es un modelo ligero orientado a inferencia en CPU.

Es relevante para equipos que anotan datasets de imagen en CVAT y quieren un interactor SAM 2.1 con menos almacenamiento y sin necesidad de GPU. Se distribuye bajo licencia Apache-2.0, igual que el modelo original, y es compatible con la librería transformers mediante las clases Sam2Model y Sam2Processor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera Tiny, variante de imagen estática (sin módulos de memoria de vídeo) |
| Parametros totales | 31.441.233 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; la release conserva pesos FP32 |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/sam2.1-hiera-tiny, un segmentador de imágenes y vídeo de Meta basado en un backbone Hiera jerárquico y un mecanismo de prompts con puntos. Esta release concreta no reentrena ni ajusta pesos: elimina los módulos de memoria de vídeo del checkpoint original y mantiene los pesos FP32 del interactor de imagen estática. La consecuencia práctica es un checkpoint un 19,3% más pequeño (de 155,9 MB a 125,8 MB) que reproduce exactamente las máscaras del modelo upstream en el escenario probado.

El autor documenta una validación con secuencias de clic fijas sobre 48 fotos de validación de COCO, comparando las máscaras generadas con las del checkpoint original: las 197 máscaras binarias coincidieron píxel a píxel. No se detalla la composición del dataset de entrenamiento original ni procesos de RLHF o DPO, porque no aplican a este tipo de modelo ni se documentan en la información disponible.

## Capacidades

- Segmentación interactiva de imágenes estáticas a partir de puntos positivos y negativos.
- Generación de máscaras binarias de alta calidad para objetos individuales.
- Integración nativa con CVAT como interactor CPU para tareas de autoanotación.
- Compatibilidad con transformers mediante Sam2Model y Sam2Processor.
- Comportamiento idéntico al checkpoint upstream en máscaras de imagen estática (validado en 197 pasos de clic).
- No incluye seguimiento de vídeo: para el tracker de vídeo SAM2 debe usarse el checkpoint upstream.
- No dispone de tool calling, capacidades de agente ni procesamiento de texto.
- Capacidades multilingües: no aplica.

## Casos de uso

- Anotación asistida en CVAT: el equipo configura el interactor con model_id=strangelab/sam2.1-hiera-tiny-cvat-image-only y device=cpu, y los anotadores refinan máscaras con clics positivos y negativos dentro de la interfaz.
- Preetiquetado de datasets de imagen: se generan máscaras iniciales para objetos de interés y se corrigen manualmente, reduciendo el tiempo de anotación frente a la delineación manual.
- Segmentación en entornos sin GPU: al estar pensado para CPU y ocupar 125,8 MB, puede ejecutarse en estaciones de trabajo modestas o servidores sin acelerador.
- Despliegue con almacenamiento restringido: la reducción del 19,3% en el peso del checkpoint facilita distribuir el modelo en contenedores o imágenes de agente con límites de tamaño.
- Segmentación de imágenes médicas o satelitales en flujos de anotación: sirve como primer paso para delimitar regiones de interés que después revisa un experto.
- Integración en pipelines de datos: mediante transformers se pueden generar máscaras por lotes a partir de coordenadas de clic definidas programáticamente.
- Prototipado de aplicaciones de edición de imagen: selección de objetos por clic para recortes, rellenos o composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta la equivalencia funcional con el checkpoint upstream: 197 de 197 pasos de clic con máscaras idénticas sobre 48 fotos de validación de COCO, y una reducción del tamaño del checkpoint de 155,9 MB a 125,8 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para un modelo de 31,4 millones de parámetros sería sobrada, pero el caso de uso documentado es CPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque la release está optimizada para CPU.
- Opciones de despliegue: CVAT con el agente de autoanotación (parámetros model_id y device=cpu), transformers (Sam2Model y Sam2Processor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/sam2.1-hiera-tiny-cvat-image-only | 31.441.233 | SAM 2.1 imagen estática | no aplica | Apache-2.0 | Checkpoint reducido (125,8 MB), validado para CVAT en CPU |
| facebook/sam2.1-hiera-tiny | no disponible en la información | SAM 2.1 imagen y vídeo | no aplica | Apache-2.0 | Checkpoint upstream (155,9 MB), incluye módulos de memoria de vídeo |
| Otros modelos SAM 2.1 de mayor tamaño | no disponible | SAM 2.1 | no aplica | Apache-2.0 | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Solo cubre imágenes estáticas: no sirve como tracker de vídeo; para ese caso debe usarse el checkpoint upstream facebook/sam2.1-hiera-tiny.
- La validación de equivalencia se limita a 48 fotos de COCO y 197 pasos de clic; no se garantiza comportamiento idéntico en otros dominios de imagen.
- No se han publicado evaluaciones de sesgo ni de robustez fuera del conjunto de prueba del autor.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la segmentación puede producir máscaras incorrectas en objetos ambiguos o de bajo contraste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta.
- Para producción en CVAT, fijar la versión del checkpoint y del agente, ya que el autor no documenta un proceso de mantenimiento a largo plazo.
- El repositorio tiene un uso muy bajo (32 descargas, 0 likes) en el momento de la consulta, lo que reduce la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/sam2.1-hiera-tiny-cvat-image-only
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Pesos originales referenciados: https://huggingface.co/facebook/sam2.1-hiera-tiny/tree/de431c4043854a71d8101e17995dfe596bf101a5
- Documentación de configuración del interactor SAM2 en CVAT: https://docs.cvat.ai/docs/annotation/auto-annotation/ai-models/
