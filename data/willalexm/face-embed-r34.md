# willalexm/face-embed-r34

## Resumen

face-embed-r34 es un modelo de extracción de características faciales (face embedding) publicado por el usuario willalexm en Hugging Face. Se trata de una red IResNet-34 entrenada desde cero para convertir recortes faciales de 112 × 112 píxeles en vectores de 512 dimensiones, de modo que dos imágenes del mismo rostro produzcan vectores con alta similitud coseno y dos personas distintas produzcan vectores separados. El problema que resuelve es la verificación de identidad facial (comparar si dos fotos muestran a la misma persona) sin depender de modelos propietarios de terceros.

El modelo se entrenó con 114.220 imágenes de 5.530 identidades sintéticas procedentes del dataset Synthetic Identity Faces y de Vec2Face+, lo que evita el uso de rostros reales durante el entrenamiento. Con 34.165.184 parámetros y un repositorio de 0,3 GB, es lo bastante pequeño para ejecutarse en CPU mediante ONNX Runtime. Su relevancia actual radica en que ofrece una alternativa de licencia Apache 2.0 y entrenamiento con datos sintéticos, con métricas publicadas tanto en pares sintéticos (99,10 % de aciertos en misma persona) como en pares reales de LFW (94,47 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IResNet-34 (red residual invertida, extracción de características) |
| Parametros totales | 34.165.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 112 × 112) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors |
| Dimension de embedding | 512 |
| Tamano del repositorio | 0,3 GB |
| Libreria | onnx |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura IResNet-34, una variante de red residual invertida habitual en reconocimiento facial (familia ArcFace), que produce un embedding de 512 dimensiones por cada recorte facial de 112 × 112 píxeles alineado con la plantilla de cinco puntos de ArcFace. El entrenamiento se realizó desde cero sobre 114.220 imágenes correspondientes a 5.530 identidades sintéticas, combinando el dataset Synthetic Identity Faces del propio autor con Vec2Face+. No se documenta en la información disponible el número de tokens ni detalles de funciones de pérdida, aumentos de datos o etapas de ajuste fino.

El autor indica que LFW se utilizó además para filtrar los datos de entrenamiento, por lo que la métrica sobre LFW debe interpretarse como una guía aproximada y no como una evaluación limpia. El umbral que produjo un 0,1 % de falsos positivos durante el desarrollo arrojó un 0,159 % sobre 5.156 imágenes sintéticas nuevas, lo que da una idea de la generalización del umbral entre conjuntos.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes de 112 × 112 píxeles.
- Verificación de identidad (1:1) mediante similitud coseno entre dos vectores.
- Comparación por lotes de múltiples rostros con `numpy` y `onnxruntime`.
- Ejecución en CPU sin GPU, al distribuirse en formato ONNX.
- Entrenamiento con datos exclusivamente sintéticos, lo que reduce la exposición a rostros reales.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión para extracción de características.

## Casos de uso

- Control de acceso en oficinas: el modelo genera un embedding del rostro capturado por una cámara y lo compara por similitud coseno con el vector almacenado del empleado; su tamaño reducido permite ejecutarlo en un mini-PC con CPU.
- Organización de archivos fotográficos: agrupar automáticamente miles de fotos por persona calculando embeddings y aplicando clustering sobre los vectores de 512 dimensiones.
- Etiquetado de datasets de investigación: prefiltrar pares de imágenes candidatos a ser la misma persona antes de una revisión manual, usando el umbral de 0,159 % de falsos positivos como referencia.
- Verificación en aplicaciones de RRHH o KYC con consentimiento: comprobar que la foto del documento y la selfie corresponden a la misma persona, siempre que se añada una comprobación de vida (liveness) externa, ya que el modelo no la incluye.
- Detección de duplicados en bases de datos de clientes: comparar embeddings almacenados para detectar registros duplicados de una misma persona sin almacenar las imágenes originales.
- Prototipado de sistemas de reconocimiento facial en entornos con requisitos de licencia permisiva: al ser Apache 2.0 y ONNX, se integra en pipelines propios sin dependencias propietarias.
- Evaluación comparativa de modelos faciales: servir como línea base reproducible entrenada con datos sintéticos frente a modelos entrenados con datos reales.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---:|
| Misma persona, emparejamiento correcto (sintético) | 99,10 % |
| Personas distintas, emparejamiento incorrecto (sintético) | 0,159 % |
| Precisión en 6.000 pares de fotos reales de LFW | 94,47 % |

El umbral que dio un 0,1 % de falsos emparejamientos durante el desarrollo produjo un 0,159 % sobre 5.156 imágenes sintéticas nuevas. El autor advierte que LFW también se usó para filtrar los datos de entrenamiento, por lo que la cifra de LFW es solo una guía aproximada del rendimiento con fotos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34,2 M de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 137 MB, y en FP16 unos 68 MB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque el modelo está pensado para funcionar en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: ONNX Runtime (Python con `onnxruntime`, `numpy` y `pillow`), según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, los modelos de embedding facial más habituales (ArcFace, AdaFace, ArcFace con IResNet-100) se entrenan con datasets reales de gran escala como MS1MV3 o Glint360K, mientras que face-embed-r34 se entrena únicamente con datos sintéticos y publica su licencia Apache 2.0; no obstante, no hay datos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una vista previa de investigación (research preview): el autor recomienda usarlo solo con consentimiento.
- La precisión por grupos demográficos y tipos de cámara es desconocida.
- No incluye comprobación de vida (liveness), por lo que no debe usarse solo para autenticación en producción.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos y falsos negativos en la verificación de identidad.
- El umbral debe calibrarse con fotos de las cámaras y condiciones reales del despliegue; el umbral de desarrollo (0,1 % de falsos positivos) subió a 0,159 % en datos sintéticos nuevos.
- La métrica de LFW está sesgada porque LFW se usó para filtrar los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios reales.
- No hay información sobre sesgos por edad, género, etnia o iluminación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willalexm/face-embed-r34
- Dataset Synthetic Identity Faces: https://huggingface.co/datasets/willalexm/synthetic-identity-faces/tree/f2a1faf358022729bc31724f4e4175e29655e9d8
- Dataset Vec2Face+: https://huggingface.co/BooBooWu/Vec2Face_plus/tree/ad84be3dbc164ea8ca2128afd44c2583fa1f1f2a
- Métodos de entrenamiento y evaluación: METHODS.md (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
