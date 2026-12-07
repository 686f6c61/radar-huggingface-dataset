# tysirai/RetinaFace-MobileNet0.25-FaceDet

## Resumen

RetinaFace-MobileNet0.25-FaceDet es un modelo de detección de rostros publicado por TysirAI bajo el identificador tysirai/RetinaFace-MobileNet0.25-FaceDet. Se trata de un envoltorio "hosted" sobre la implementación RetinaFace del proyecto UniFace, con backbone MobileNet de factor de anchura 0,25, que devuelve cajas delimitadoras, cinco puntos faciales (landmarks), puntuaciones de confianza y una máscara de validez. No es un modelo de lenguaje: es un detector de caras de una sola etapa pensado para localización densa en imágenes "in the wild".

El modelo resuelve la tarea clásica de detección facial con landmarks en una única pasada, lo que lo hace adecuado para pipelines de visión por computador donde se necesita localizar caras y sus puntos de referencia (ojos, nariz, comisuras de la boca) a bajo coste computacional. Su backbone ligero (MobileNet 0,25) apunta a despliegues en CPU o en GPUs modestas, aunque la ficha no publica datos de latencia ni de rendimiento medido.

La relevancia actual es limitada pero concreta: el ecosistema de modelos de detección facial ligeros y con licencia permisiva (MIT en pesos) es útil para integrar en aplicaciones de análisis de imagen, preprocesado de datasets y sistemas de moderación o indexación. La arquitectura RetinaFace está descrita en el paper arXiv:1905.00641 y el modelo se apoya en pesos ONNX externos alojados en otro repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace (detector de caras de una etapa) con backbone MobileNet de factor de anchura 0,25 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (los pesos se cargan desde un grafo ONNX externo) |
| Idiomas soportados | no disponible (tarea de visión, independiente del idioma) |
| Licencia | MIT para los pesos; Apache-2.0 para el código; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors en el repo del envoltorio; los pesos reales se cargan desde un ONNX externo (tysirai/RetinaFace-MobileNet0.25-ONNX) |

## Arquitectura y entrenamiento

RetinaFace es un detector de caras de una sola etapa que combina un backbone convolucional con cabezas de detección multiescala para producir cajas, puntuaciones de confianza y cinco landmarks faciales por cara. En esta variante el backbone es MobileNet con factor de anchura 0,25, lo que reduce drásticamente el coste computacional frente a variantes con ResNet. El modelo sigue la formulación del paper "RetinaFace: Single-stage Dense Face Localisation in the Wild" (Deng et al., 2019), que introduce la localización densa de caras con supervisión de landmarks como tarea auxiliar.

El entrenamiento se realizó sobre el split de entrenamiento del dataset WIDER FACE (CUHK-CSE/wider_face), según indica la model card, con licencia de datos CC-BY-NC-ND-4.0. No se especifican en la información disponible el número de épocas, la composición exacta del dataset, ni si hubo etapas de ajuste fino adicionales. El envoltorio no replica los pesos: descarga el fichero ONNX del repositorio tysirai/RetinaFace-MobileNet0.25-ONNX en un commit concreto y verifica su SHA-256. La implementación de referencia procede del proyecto UniFace (github.com/yakhyo/uniface).

## Capacidades

- Detección de caras en imágenes con salida de cajas delimitadoras en formato x, y, w, h en píxeles de la imagen de entrada.
- Predicción de cinco landmarks faciales por cara (ojos, nariz y comisuras de la boca), con forma Tensor(B, N, 5, 2).
- Puntuaciones de confianza por detección, con umbral de score configurable (por defecto 0,02 en la descripción del nodo).
- Supresión de no máximos (NMS) con umbral por defecto de 0,4 y límite de hasta 750 caras por imagen.
- Salida con relleno hasta el máximo número de caras del lote, ordenada por score, con máscara booleana de validez.
- Procesamiento por lotes (dimensión B en todas las salidas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un detector de caras.

## Casos de uso

- Preprocesado de datasets de imagen: el modelo permite recortar y alinear caras antes de entrenar modelos de reconocimiento facial o de atributos, usando las cajas y los landmarks para normalizar la pose.
- Indexación y búsqueda en archivos fotográficos: detectar caras y sus landmarks permite agrupar imágenes por persona en pipelines de organización automática, con un coste bajo gracias al backbone MobileNet 0,25.
- Moderación de contenido en plataformas: la detección de caras con score de confianza permite aplicar políticas de anonimización o de revisión sobre imágenes subidas por usuarios.
- Anonimización y desenfoque automático: las cajas devueltas se pueden usar directamente para aplicar desenfoque o pixelado sobre las caras detectadas en flujos de publicación de imágenes.
- Análisis de atención y usabilidad: los cinco landmarks permiten estimar la orientación de la cabeza y la dirección de la mirada en estudios de interacción, sin necesidad de un modelo de reconocimiento completo.
- Sistemas de videovigilancia ligera en dispositivos de borde: al ser un detector de una etapa con backbone reducido, es candidato para ejecución en CPU o en GPUs de gama baja, aunque no se publican latencias medidas.
- Automatización de aforo y conteo de personas: el límite de 750 caras por imagen y el procesamiento por lotes permiten contar caras en escenas concurridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una tabla de fidelidad del envoltorio (tolerancias atol/rtol para boxes, landmarks, scores y valid), que no constituye una evaluación de precisión del detector frente a WIDER FACE ni frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un backbone MobileNet 0,25, la huella esperada es muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. Por el tamaño del backbone, es plausible su ejecución en GPUs de consumo, pero no hay datos oficiales que lo confirmen.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el diseño ligero lo hace verosímil, pero la ficha no lo garantiza.
- Opciones de despliegue: el modelo se carga mediante la librería tysirai (tysirai.load("hf://tysirai/RetinaFace-MobileNet0.25-FaceDet@v1")); los pesos subyacentes son un grafo ONNX, por lo que también podría ejecutarse con ONNX Runtime, aunque esta vía no está documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Landmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaFace-MobileNet0.25-FaceDet (este) | MobileNet 0,25 | Detección de caras | Sí (5 puntos) | MIT (pesos) | Hugging Face, vía librería tysirai |
| RetinaFace-MobileNet0.25-ONNX | MobileNet 0,25 | Detección de caras | Sí (5 puntos) | MIT | Hugging Face (ONNX) |
| RetinaFace (implementación UniFace) | Configurable (MobileNet/ResNet) | Detección de caras | Sí (5 puntos) | Según el repositorio | GitHub (yakhyo/uniface) |
| MTCNN | CNN en cascada | Detección de caras | Sí (5 puntos) | Varía según implementación | Ampliamente disponible |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparado (precisión en WIDER FACE, latencia o throughput) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado sobre WIDER FACE, un dataset con licencia CC-BY-NC-ND-4.0; aunque los pesos se publican como MIT, el uso comercial puede requerir revisión legal por la licencia de los datos de entrenamiento.
- No se publican métricas de precisión, recall ni mAP, por lo que no es posible evaluar su calidad frente a alternativas sin una validación propia.
- El envoltorio depende de un repositorio externo de pesos ONNX en un commit concreto; si ese repositorio cambia o desaparece, el modelo deja de ser reproducible.
- La salida se rellena hasta el máximo de caras del lote con una máscara de validez; un consumidor que ignore la máscara puede interpretar detecciones espurias como reales.
- El límite de 750 caras por imagen y el umbral de score por defecto (0,02) pueden no ser adecuados para todos los escenarios; requieren ajuste según la aplicación.
- Riesgo de sesgo: al entrenarse en WIDER FACE, puede presentar un rendimiento desigual según edad, género, tono de piel y condiciones de iluminación, sin que la model card documente evaluaciones de equidad.
- No es un modelo generativo: no produce texto, no soporta instrucciones y no debe emplearse para tareas de razonamiento o lenguaje.
- La fidelidad declarada se midió en CPU sobre escenas dibujadas, no sobre imágenes reales de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-FaceDet
- Pesos ONNX externos: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-ONNX
- Paper RetinaFace: https://arxiv.org/abs/1905.00641
- Código original (UniFace): https://github.com/yakhyo/uniface
- Dataset WIDER FACE en Hugging Face: https://huggingface.co/datasets/CUHK-CSE/wider_face
