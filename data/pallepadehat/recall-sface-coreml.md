# pallepadehat/recall-sface-coreml

## Resumen

SFace for Recall (Core ML) es una conversión a Core ML del modelo SFace de reconocimiento facial, que emplea la arquitectura MobileFaceNet como backbone. El modelo original, junto con sus pesos, lo distribuye OpenCV Zoo bajo licencia Apache 2.0, y esta conversión la publica el usuario pallepadehat bajo la misma licencia. Su función es generar embeddings faciales de 128 dimensiones a partir de recortes de rostro alineados de 112x112 píxeles, que después se comparan mediante similitud de coseno.

El paquete se distribuye como un Apple Archive (`sface.aar`) pensado para integrarse en Recall, una aplicación de macOS que permite buscar fotografías personales directamente en el dispositivo, sin enviar imágenes a servidores externos. Por tanto, no se trata de un modelo generativo ni de un modelo de lenguaje, sino de un extractor de características especializado en verificación e identificación facial.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos no están alojados de forma convencional en Hugging Face o que el paquete se distribuye por otra vía. No hay información sobre pipeline, idiomas ni benchmarks en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (red convolucional para reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato Core ML; el tamaño del artefacto es de 17.966.331 bytes) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML empaquetado como Apple Archive (`sface.aar`) |
| Entrada | recorte de rostro alineado de 112x112 píxeles |
| Salida | embedding de 128 dimensiones |
| Metrica de comparacion | similitud de coseno |
| Hash sha256 | 9233e05deb35542328d439199b55bf7b0b9a5c653e3fad07ce47b5bbcecc2d3a |

## Arquitectura y entrenamiento

El modelo se basa en MobileFaceNet, una variante compacta de red convolucional diseñada específicamente para reconocimiento facial en dispositivos con recursos limitados. La conversión a Core ML tiene como objetivo aprovechar la aceleración por hardware de Apple (Neural Engine y GPU integrada) en macOS, de modo que la inferencia se ejecute localmente. La entrada es un recorte facial alineado de 112x112 píxeles y la salida es un vector de 128 dimensiones que representa la identidad facial; la comparación entre dos rostros se realiza calculando la similitud de coseno entre sus embeddings.

No se dispone de información sobre el proceso de entrenamiento en la documentación proporcionada: no se indican el número de tokens ni de imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, funciones de pérdida específicas (como ArcFace o CosFace) o ajuste fino posterior. Tampoco se detalla si la conversión a Core ML introduce cambios en precisión respecto al modelo original de OpenCV Zoo. Toda esta información debe considerarse no disponible.

## Capacidades

- Extracción de embeddings faciales: genera un vector de 128 dimensiones a partir de un recorte de rostro alineado de 112x112 píxeles.
- Verificación facial (1:1): permite decidir si dos recortes corresponden a la misma persona comparando sus embeddings con similitud de coseno.
- Identificación facial (1:N): permite buscar el rostro más parecido dentro de un conjunto de embeddings previamente indexados.
- Ejecución en dispositivo: al estar en formato Core ML, está diseñado para inferencia local en hardware Apple, sin dependencia de servicios en la nube.
- Integración en aplicaciones macOS: el paquete Apple Archive está pensado para su inclusión en la aplicación Recall.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento; es un modelo especializado exclusivamente en reconocimiento facial.

## Casos de uso

- Búsqueda de fotos personales por rostro en macOS: la aplicación Recall indexa los embeddings de las caras detectadas en la fototeca y permite recuperar imágenes de una persona concreta comparando vectores con similitud de coseno, todo en local.
- Organización automática de álbumes familiares: agrupar fotografías por persona mediante clustering de embeddings de 128 dimensiones, sin subir imágenes a la nube.
- Verificación de identidad en aplicaciones de escritorio: comprobar que el rostro capturado por la cámara coincide con el registrado previamente, usando el umbral de similitud de coseno adecuado.
- Control de acceso local en entornos de confianza: autenticación biométrica complementaria en aplicaciones macOS internas, siempre con salvaguardas adicionales.
- Deduplicación de retratos en archivos fotográficos: detectar imágenes repetidas de la misma persona en bibliotecas grandes comparando embeddings.
- Prototipado de pipelines de visión en Apple Silicon: usar el modelo como componente de extracción de características dentro de una aplicación Core ML más amplia, aprovechando la aceleración del Neural Engine.
- Etiquetado asistido de imágenes para investigación: generar embeddings para análisis posteriores de similitud facial en conjuntos de datos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto ocupa 17.966.331 bytes (aproximadamente 17 MB), por lo que la huella de memoria es reducida y compatible con hardware Apple de gama consumer.
- GPU recomendadas: hardware Apple con soporte Core ML (chips de la serie M y Apple Neural Engine). No se especifican requisitos para GPU NVIDIA.
- Cabe en consumer GPU: sí, en el contexto de equipos Apple; no aplica a GPU discretas de PC.
- Opciones de despliegue: Core ML en macOS, integrado en la aplicación Recall mediante el paquete `sface.aar`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| SFace for Recall (Core ML) | MobileFaceNet | 112x112 / embedding 128D | Apache 2.0 | Hugging Face (pallepadehat) |
| SFace original (OpenCV Zoo) | MobileFaceNet | 112x112 / embedding 128D | Apache 2.0 | OpenCV Zoo |
| Alternativas de reconocimiento facial ligeras (p. ej. FaceNet, ArcFace) | varía | varía | varía | no disponible en la información proporcionada |

La comparación con FaceNet o ArcFace no puede completarse con datos verificados en la información disponible; se indica como no disponible.

## Limitaciones y advertencias

- Requiere recortes de rostro alineados de 112x112 píxeles; un preprocesamiento incorrecto degrada la calidad del embedding.
- No se han publicado métricas de precisión, tasas de falsos positivos o falsos negativos en la información disponible.
- Riesgo de sesgos demográficos inherente a los modelos de reconocimiento facial; no se documenta ninguna evaluación de equidad.
- El repositorio registra 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que puede indicar que el artefacto no está accesible de forma estándar en Hugging Face.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre su idoneidad para aplicaciones de seguridad.
- El uso de reconocimiento facial está sujeto a normativas de protección de datos (RGPD en la Unión Europea); es responsabilidad del integrador cumplir con el consentimiento y la base legal aplicables.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/pallepadehat/recall-sface-coreml
- Modelo original en OpenCV Zoo: https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface
