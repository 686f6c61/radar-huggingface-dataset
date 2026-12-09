# pictograph/pictograph-sceneparse150-m

## Resumen

PG-SceneParse150-M es un modelo de segmentación de instancias desarrollado por Pictograph Research, obtenido mediante fine-tuning del modelo base Roboflow RF-DETR Seg Medium sobre el conjunto de datos ADE-20K. Está diseñado para el análisis de escenas interiores y exteriores, segmentando hasta 150 clases semánticas que abarcan elementos arquitectónicos (paredes, techos, ventanas, puertas), mobiliario (mesas, sillas, sofás, armarios), elementos naturales (árboles, cielo, agua, montañas) y objetos cotidianos. El modelo resuelve la tarea de comprender la composición espacial de una fotografía, devolviendo máscaras poligonales por instancia con sus cajas delimitadoras y puntuaciones de confianza.

Arquitectónicamente se apoya en RF-DETR Seg Medium, un transformer de detección en tiempo real con cabecera de segmentación, distribuido como pesos ONNX en precisión FP32 con una resolución de entrada fija de 432x432 píxeles. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia BSD 3-Clause, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU (vía ONNX Runtime) para segmentación de escenas con un vocabulario amplio de 150 clases, algo poco habitual en modelos de este tamaño. Con 35 descargas y una única interacción en Hugging Face, se trata de un modelo de nicho orientado a pipelines de visión por computador que necesitan etiquetado estructural de imágenes sin depender de GPUs dedicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Medium (detection transformer con cabecera de segmentación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 432x432) |
| Tipos de cuantización | FP32 (pesos ONNX en precisión completa); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (`pictograph-sceneparse150-m.onnx`) + `config.json` |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Seg Medium, un detector transformer en tiempo real que combina un backbone de extracción de características con un decoder transformer y una cabecera de segmentación de instancias. La salida se compone de máscaras por instancia que el SDK de Pictograph poligoniza, junto con cajas delimitadoras y puntuaciones de confianza. La entrada es una imagen RGB de 432x432 píxeles en formato NCHW float32, con la normalización especificada en el `config.json` del repositorio.

El entrenamiento se realizó mediante fine-tuning sobre ADE-20K, un conjunto de 22.207 imágenes anotadas con 150 clases de escena. Los hiperparámetros documentados son: 12 épocas, batch size de 4, learning rate de 0.0002 y precisión FP32. No se especifica en la información disponible el número total de tokens de entrenamiento (no aplica a visión), la composición detallada del dataset más allá de su tamaño, ni si se emplearon técnicas de aumento de datos o regularización adicionales. Tampoco se documenta el uso de RLHF/DPO, algo esperable en un modelo de visión. La versión del modelo es 1.0.0.

## Capacidades

- Segmentación de instancias en imágenes con 150 clases de escena (primeras 60 documentadas: pared, edificio, cielo, suelo, árbol, techo, carretera, cama, ventana, hierba, armario, acera, persona, tierra, puerta, mesa, montaña, planta, cortina, silla, coche, agua, cuadro, sofá, estantería, casa, mar, espejo, alfombra, campo, sillón, asiento, valla, escritorio, roca, armario ropero, lámpara, bañera, barandilla, cojín, base, caja, columna, cartel, cómoda, mostrador, arena, lavabo, rascacielos, chimenea, nevera, grada, camino, escaleras, pista, vitrina, mesa de billar, almohada, puerta mosquitera, escalinata).
- Detección de objetos con cajas delimitadoras asociadas a cada instancia segmentada.
- Salida de máscaras poligonales (polígonos con anillos exteriores) listas para integración en pipelines de anotación o visualización.
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración con el SDK de Pictograph, que aplica el preprocesado y postprocesado exactos del modelo.
- Despliegue como endpoint alojado o API a través de la plataforma Pictograph.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Anotación automática de datasets de interiorismo y arquitectura: el modelo segmenta paredes, suelos, techos, ventanas y mobiliario en fotografías de habitaciones, generando máscaras poligonales que pueden precargarse en herramientas de etiquetado para revisión humana, reduciendo el tiempo de anotación manual.
- Análisis de escenas para realidad aumentada: la segmentación de superficies como suelo, paredes y mesas permite a aplicaciones de RA identificar planos de apoyo y regiones donde colocar objetos virtuales, usando las máscaras y cajas delimitadoras como entrada geométrica.
- Moderación y clasificación de contenido visual: la detección de personas, camas, bañeras o piscinas en imágenes permite filtrar o etiquetar contenido sensible en plataformas de compartición de fotos, aprovechando las 150 clases del vocabulario.
- Automatización de inventario inmobiliario: a partir de fotografías de viviendas, el modelo identifica y localiza electrodomésticos (nevera), mobiliario (sofá, mesa, armario) y elementos estructurales (ventana, puerta, escaleras), alimentando fichas de propiedades de forma semiautomática.
- Segmentación para edición fotográfica asistida: las máscaras por instancia de cielo, árbol, agua o edificio permiten aplicar reemplazos de fondo o ajustes selectivos de color en herramientas de retoque, con la ventaja de operar en CPU sin infraestructura GPU.
- Análisis de escenas urbanas y exteriores: la detección de carretera, acera, coche, edificio, rascacielos y valla posibilita estudios de accesibilidad o planificación urbana a partir de fotografías de calle, con salida estructurada por instancia.
- Preprocesado para pipelines de visión en dispositivos de borde: al ejecutarse en ONNX Runtime sobre CPU, el modelo puede desplegarse en servidores sin GPU o en entornos con recursos limitados para tareas de indexación y búsqueda visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| mAP | 26,39 % |
| mAP@50 | 41,41 % |

Evaluados sobre el conjunto de datos ADE-20K para la tarea de segmentación de instancias. No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo de 0,1 GB en FP32 y entrada de 432x432, la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo está pensado para ejecutarse también en CPU. GPU de gama alta (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), aunque su diseño prioriza la inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), SDK de Pictograph (`pip install "pictograph[inference]"`), endpoint alojado en Pictograph. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables sobre ADE-20K en la información proporcionada. Como referencia cualitativa, se puede comparar con el modelo base y con alternativas genéricas de segmentación:

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-SceneParse150-M | RF-DETR Seg Medium fine-tuned | 150 | 432x432 | BSD 3-Clause | ONNX en Hugging Face |
| Roboflow RF-DETR Seg Medium | RF-DETR Seg Medium base | no disponible | no disponible | no disponible | Hugging Face / Roboflow |
| Segment Anything (SAM) | Segmentación promptable | sin clases semánticas | variable | Apache 2.0 (versión original) | Público |

La comparación cuantitativa de rendimiento con SAM u otros segmentadores no está disponible en la información proporcionada, ya que las métricas publicadas se limitan al mAP sobre ADE-20K y no hay resultados de terceros sobre el mismo conjunto.

## Limitaciones y advertencias

- El mAP global de 26,39 % es moderado; la precisión por clase puede variar notablemente y las clases poco representadas en ADE-20K probablemente rindan peor.
- Solo se documentan las primeras 60 de las 150 clases en la model card; el resto no está listado, lo que dificulta auditar el vocabulario completo.
- Resolución de entrada fija de 432x432: objetos pequeños o escenas muy detalladas pueden perder precisión por el reescalado.
- Riesgo de alucinación de instancias: como todo modelo de detección, puede generar máscaras espurias o falsos positivos en imágenes fuera de la distribución de ADE-20K (escenas interiores y exteriores comunes).
- Sesgos potenciales derivados del dataset ADE-20K: la distribución de escenas, estilos arquitectónicos y contextos culturales del conjunto de entrenamiento condiciona el rendimiento en dominios no representados.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-step; cualquier uso conversacional requiere un modelo adicional.
- La licencia BSD 3-Clause permite uso comercial, pero conviene revisar las condiciones del modelo base (Roboflow RF-DETR Seg Medium) y del dataset ADE-20K para asegurar el cumplimiento en producción.
- El postprocesado de las máscaras (poligonización y decodificación) es específico de la arquitectura; usar ONNX Runtime en crudo requiere reimplementar el decoding, por lo que se recomienda el SDK de Pictograph.
- No se documentan latencias ni throughput, por lo que las estimaciones de rendimiento en producción deben medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/pictograph-sceneparse150-m
- Página del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pictograph-sceneparse150-m
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentación del SDK y guía de inferencia local: https://pictograph.io/docs/local-inference
- Documentación general del SDK: https://pictograph.io/docs
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Modelo base Roboflow RF-DETR Seg Medium: https://huggingface.co/Roboflow/rf-detr-seg-medium
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Licencia BSD 3-Clause: https://opensource.org/license/bsd-3-clause
