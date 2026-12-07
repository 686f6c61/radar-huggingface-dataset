# tysirai/CenterFace-FaceDet

## Resumen

CenterFace-FaceDet es un modelo de detección y alineación facial publicado por TysirAI bajo el identificador `tysirai/CenterFace-FaceDet`. No se trata de un modelo de lenguaje, sino de un detector de caras que devuelve simultáneamente cajas delimitadoras, cinco puntos faciales (landmarks) y puntuaciones de confianza para cada rostro detectado en una imagen. Se distribuye como modelo "hosted": el repositorio de Hugging Face no contiene los pesos, sino que la librería `tysirai` carga el grafo ONNX original desde el repositorio `Star-Clouds/CenterFace` en un commit concreto y verifica su integridad mediante SHA-256.

La arquitectura subyacente corresponde al paper "CenterFace: Joint Face Detection and Alignment Using Face as Point" (arXiv:1911.03599, 2019), que plantea la detección facial como un problema de estimación de puntos centrales con mapas de calor, un enfoque derivado de CenterNet. El modelo está entrenado sobre el conjunto WIDER FACE (split de entrenamiento) y realiza detección y alineación en una sola pasada, lo que lo hace adecuado para pipelines de visión por computador que necesiten localizar rostros y sus puntos clave con baja latencia.

Su relevancia actual es la de un componente ligero y maduro para tareas de preprocesado facial (detección previa a reconocimiento, seguimiento, anonimización o análisis de imágenes), empaquetado con una interfaz moderna de la librería `tysirai`. El tamaño del repositorio es de 0,0 GB porque los pesos no se copian, y el modelo no registra descargas ni "likes" en el momento de redactar esta ficha. No dispone de pipeline declarado en Hugging Face ni de idiomas asociados, ya que no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de detección de puntos centrales (estilo CenterNet), detección y alineación conjuntas segun CenterFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye como grafo ONNX de los pesos originales) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX cargado desde `Star-Clouds/CenterFace` (commit `b82ec0c4`); el repo propio usa safetensors como tag de Hugging Face |
| Entrada | `images` de tipo imagen |
| Salidas | `boxes` Tensor(B, N, 4), `landmarks` Tensor(B, N, 5, 2), `scores` Tensor(B, N), `valid` Tensor(B, N) bool |
| Resolucion de entrada | redimensionada al siguiente multiplo de 32 del tamano propio de la imagen |
| Umbral de score | 0,05 |
| Umbral NMS | 0,3 |
| Formato de cajas | x, y, w, h en pixeles de la imagen de entrada |

## Arquitectura y entrenamiento

CenterFace formula la detección facial como una estimación de puntos: en lugar de predecir únicamente cajas, la red genera mapas de calor de centros faciales y, a partir de ellos, deriva las cajas, los cinco landmarks (ojos, nariz y comisuras de la boca) y las puntuaciones. Es una red totalmente convolucional, sin componentes Transformer ni mecanismos de atención, lo que explica su bajo coste computacional en comparación con detectores modernos basados en transformers. El modelo se entrenó sobre el split de entrenamiento de WIDER FACE, un conjunto de referencia para detección de caras en escenas no controladas con gran variación de escala, pose, iluminación y oclusión.

No se dispone de información sobre el número de tokens (no aplica), la composición exacta del dataset más allá de WIDER FACE train, ni sobre si se aplicaron etapas de refinamiento posteriores al entrenamiento supervisado. La model card indica que las salidas de fidelidad se generaron en CPU a partir de escenas dibujadas, y que el grafo carga los pesos originales del repositorio Star-Clouds/CenterFace verificados por SHA-256, sin copiarlos al repositorio propio. El preprocesado aplica un redimensionado al siguiente múltiplo de 32 de la resolución de la imagen y un postprocesado con umbral de score de 0,05 y NMS de 0,3. Las salidas se rellenan hasta el número máximo de caras del lote, se ordenan por puntuación y se acompañan de una máscara `valid`.

## Capacidades

- Detección de caras en imágenes con salida de cajas delimitadoras en formato x, y, w, h en píxeles.
- Alineación facial: predicción de cinco landmarks por rostro (ojos, nariz y comisuras de la boca).
- Puntuación de confianza por detección y máscara booleana `valid` para gestionar lotes con distinto número de caras.
- Procesamiento por lotes (tensores B, N) con relleno y ordenación por score.
- Funcionamiento en CPU, según la model card, además de GPU si el runtime lo permite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking", visión general, audio ni generación de texto.

## Casos de uso

- Preprocesado para reconocimiento facial: el modelo localiza y alinea los rostros antes de pasarlos a un extractor de embeddings, usando los cinco landmarks para normalizar la pose y mejorar la tasa de acierto del reconocedor.
- Anonimización y desenfoque automático: en pipelines de privacidad, se detectan todas las caras de una imagen o vídeo y se aplica desenfoque o pixelado sobre las cajas devueltas, con la máscara `valid` para descartar rellenos.
- Análisis de aforo y presencia: conteo de personas en imágenes de vigilancia o retail mediante el número de detecciones válidas por fotograma, aprovechando el bajo coste del detector convolucional.
- Etiquetado y curación de datasets: generación automática de cajas y landmarks para preanotar imágenes faciales antes de la revisión humana, reduciendo el trabajo manual en proyectos de visión.
- Seguimiento facial en vídeo: integración como etapa de detección por fotograma en un tracker (por ejemplo, SORT o ByteTrack) para mantener identidades de rostros a lo largo del tiempo.
- Control de calidad en captura biométrica: verificación de que en una imagen de enrolment hay exactamente un rostro válido, bien centrado y con landmarks detectados, antes de aceptar la muestra.
- Moderación de contenido: detección de rostros en imágenes subidas por usuarios para aplicar políticas de contenido o marcar material sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta tolerancias de fidelidad frente a las salidas de referencia del modelo original:

| Salida | atol | rtol |
|---|---|---|
| `boxes` | 0,05 | 0 |
| `landmarks` | 0,05 | 0 |
| `scores` | 0,001 | 0 |
| `valid` | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un detector convolucional ligero y de un grafo ONNX, la huella de memoria es reducida en comparación con modelos Transformer, pero no se especifica cifra.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte ONNX Runtime o CUDA debería poder ejecutarlo; el modelo original está pensado para despliegue en tiempo real.
- GPU de consumo: probablemente cabe en tarjetas consumer (RTX 3060, RTX 4090, etc.) por el reducido tamaño de la red, aunque no hay datos oficiales que lo confirmen.
- CPU: la model card indica que las salidas de fidelidad se generaron en CPU, por lo que la inferencia en CPU es viable.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/CenterFace-FaceDet@v1")`), ONNX Runtime, y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Salidas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterFace-FaceDet (este) | CNN de puntos centrales | Cajas, 5 landmarks, scores | Imagen redimensionada a múltiplo de 32 | MIT (pesos), Apache-2.0 (código) | Hugging Face vía librería `tysirai` |
| RetinaFace | CNN multi-escala | Cajas, 5 landmarks, scores | Imagen multi-escala | MIT (implementación de referencia) | Repositorios públicos y wrappers |
| MTCNN | Cascada de CNNs | Cajas, 5 landmarks | Pirámide de imágenes | MIT | Ampliamente disponible |
| SCRFD | CNN con búsqueda de sampleado | Cajas, 5 landmarks | Imagen multi-escala | MIT (implementación InsightFace) | Disponible en repositorios públicos |

No se dispone de datos de rendimiento comparativos en la información proporcionada para cuantificar diferencias de precisión o velocidad frente a estas alternativas.

## Limitaciones y advertencias

- Los datos de entrenamiento (WIDER FACE) están bajo licencia CC-BY-NC-ND-4.0, lo que puede restringir el uso comercial del modelo entrenado según la interpretación legal; conviene revisar esta condición antes de desplegarlo en producción.
- El modelo está entrenado principalmente con rostros de escenas no controladas; puede degradarse en imágenes muy pequeñas, con oclusiones severas, poses extremas o resoluciones muy bajas.
- Riesgo de falsos positivos y negativos: el umbral de score bajo (0,05) y el NMS de 0,3 son valores fijados en el grafo; ajustarlos requiere modificar el postprocesado.
- No se documentan sesgos demográficos específicos, pero los detectores entrenados en WIDER FACE pueden presentar diferencias de rendimiento entre grupos de edad, género o tono de piel.
- El repositorio no contiene los pesos: depende de la disponibilidad del repositorio externo `Star-Clouds/CenterFace` en el commit `b82ec0c4`; si ese repositorio cambia o desaparece, la carga puede fallar.
- No hay información sobre idiomas ni sobre capacidades de texto porque el modelo no las tiene; no debe usarse para tareas de lenguaje.
- El modelo no incluye pipeline declarado en Hugging Face, por lo que la integración debe hacerse a través de la librería `tysirai` o cargando el ONNX manualmente.
- No se han publicado métricas de precisión (mAP, recall) en la información disponible, lo que impide validar su calidad frente a alternativas sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CenterFace-FaceDet
- Paper CenterFace: https://arxiv.org/abs/1911.03599
- Código original: https://github.com/Star-Clouds/CenterFace
- Pesos originales (ONNX): https://github.com/Star-Clouds/CenterFace/tree/b82ec0c4844e89fd5a0305986aed9bdf33c72585/models/onnx
- Repositorio de pesos en Hugging Face: https://huggingface.co/Star-Clouds/CenterFace
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
