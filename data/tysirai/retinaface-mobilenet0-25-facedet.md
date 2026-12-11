# tysirai/RetinaFace-MobileNet0.25-FaceDet

## Resumen

RetinaFace-MobileNet0.25-FaceDet es un modelo de detección de rostros de una sola etapa publicado por TysirAI bajo el identificador `tysirai/RetinaFace-MobileNet0.25-FaceDet`. Se trata de un envoltorio alojado (hosted) que ejecuta los pesos ONNX del release original de UniFace, concretamente la variante RetinaFace con backbone MobileNet de factor de anchura 0,25, descrita en el artículo RetinaFace: Single-stage Dense Face Localisation in the Wild (arXiv:1905.00641, 2019). El modelo devuelve, en una sola pasada, cajas delimitadoras, cinco puntos faciales (ojos, nariz y comisuras de la boca), puntuaciones de confianza y una máscara de validez para cada rostro detectado.

El problema que resuelve es la localización densa de caras en imágenes sin restricciones, incluyendo escenarios con oclusiones, escalas pequeñas y poses extremas propios del conjunto WIDER FACE. Su interés práctico radica en el tamaño reducido del backbone MobileNet 0,25, que lo hace apto para inferencia en CPU y en dispositivos con recursos limitados, manteniendo una precisión razonable en los subconjuntos easy y medium del benchmark.

La ficha corresponde a una versión v1 creada en diciembre de 2026. El repositorio de Hugging Face ocupa 0,0 GB porque no copia los pesos: el grafo carga el ONNX externo desde `tysirai/RetinaFace-MobileNet0.25-ONNX` en un commit fijado y verifica su SHA-256. La licencia de los pesos es MIT, el código es Apache-2.0 y los datos de entrenamiento están bajo CC-BY-NC-ND-4.0, una asimetría relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace, detector de caras de una sola etapa con backbone MobileNet de factor de anchura 0,25 y cabezas densas de clasificación, regresión de cajas y landmarks |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye como grafo ONNX (los pesos externos son ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | pesos MIT; código Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors en el repo contenedor; los pesos reales son un archivo ONNX externo alojado en `tysirai/RetinaFace-MobileNet0.25-ONNX` (commit `4c01b57572d48cecc04cab22b99638469633773c`) |
| Entrada | imagen (`images`) |
| Salidas | `boxes` Tensor(B, N, 4) en formato x, y, w, h en píxeles; `landmarks` Tensor(B, N, 5, 2); `scores` Tensor(B, N); `valid` Tensor(B, N) bool |
| Umbral de score | 0,02 |
| Umbral NMS | 0,4 |
| Máximo de caras por imagen | 750 |
| Tamaño del repo | 0,0 GB (no copia pesos) |
| Descargas | 234 |
| Likes | 0 |

## Arquitectura y entrenamiento

RetinaFace es un detector de una sola etapa que combina un backbone convolucional con un módulo de pirámide de características (FPN) y tres cabezas paralelas por nivel: clasificación de cara, regresión de cajas y regresión de cinco landmarks faciales. En esta variante el backbone es MobileNet con factor de anchura 0,25, lo que reduce drásticamente el coste computacional respecto a las variantes con ResNet. El modelo opera sobre la imagen a su tamaño original, aplica un umbral de score de 0,02 y un umbral de NMS de 0,4, y devuelve hasta 750 caras por imagen. Las salidas se rellenan (padding) hasta el número máximo de caras del lote, se ordenan por score y se acompañan de una máscara `valid`; las cajas se expresan como x, y, w, h en píxeles de la imagen de entrada.

El entrenamiento se realizó sobre el split de entrenamiento de WIDER FACE (`CUHK-CSE/wider_face`), el conjunto de referencia para detección de caras en condiciones no controladas. No se dispone de información sobre el número de tokens (no aplica), la composición exacta del dataset más allá de WIDER FACE train, ni sobre si hubo etapas de refinamiento adicionales. Los pesos provienen del release de UniFace, cuyo código original está en `github.com/yakhyo/uniface`, y se cargan sin modificar desde el repositorio ONNX externo, verificados por SHA-256. La model card indica que las salidas de fidelidad se produjeron en CPU a partir de escenas dibujadas.

## Capacidades

- Detección de rostros en imágenes individuales o por lotes, con cajas en píxeles de la imagen de entrada.
- Localización de cinco landmarks faciales por rostro (dos ojos, nariz y dos comisuras de la boca).
- Puntuación de confianza por detección y máscara booleana de validez para distinguir detecciones reales del relleno del lote.
- Manejo de escenas densas: hasta 750 caras por imagen con los umbrales por defecto.
- Inferencia en CPU viable gracias al backbone MobileNet 0,25; la model card confirma ejecución en CPU para el conjunto de fidelidad.
- Salida ordenada por score, lo que facilita el filtrado posterior por umbral en el pipeline del usuario.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.
- No incluye modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación y anonimización de imágenes: el modelo detecta y localiza caras para aplicar desenfoque o pixelado antes de publicar contenido, con la ventaja de que el backbone MobileNet 0,25 permite procesar lotes grandes en CPU sin GPU dedicada.
- Preprocesado para reconocimiento facial: las cajas y los cinco landmarks sirven para alinear y recortar rostros antes de pasarlos a un modelo de verificación o identificación, reduciendo errores de alineación en pipelines biométricos.
- Análisis de aforo y presencia: conteo de personas en imágenes de cámaras fijas mediante el número de detecciones válidas, útil en entornos donde no se puede desplegar hardware GPU.
- Etiquetado asistido de datasets: generación automática de cajas y landmarks sobre imágenes nuevas para acelerar el etiquetado humano en proyectos de visión, con revisión posterior de las detecciones de baja confianza.
- Aplicaciones móviles y de borde: integración del grafo ONNX en apps que necesitan detección facial en tiempo real sin conexión, gracias al reducido coste del backbone y a la licencia MIT de los pesos.
- Control de calidad en captura de documentos de identidad: verificación de que existe exactamente un rostro bien localizado y con landmarks consistentes antes de aceptar una foto para un proceso KYC.
- Filtrado previo en sistemas de videovigilancia: descartar fotogramas sin caras antes de invocar modelos más costosos de reconocimiento o análisis, ahorrando cómputo en el resto del pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre WIDER FACE (split val, revisión v1) y sobre la media del leaderboard `face/wider@v1` (revisión 2026.1). Ninguno de los valores está verificado (`verified: false`).

| Benchmark | Metrica | Valor |
|---|---|---|
| WIDER FACE val | AP easy | 90,75 |
| WIDER FACE val | AP medium | 88,17 |
| WIDER FACE val | AP hard | 73,69 |
| face/wider@v1 average | AP easy (media) | 90,75 |
| face/wider@v1 average | AP medium (media) | 88,17 |
| face/wider@v1 average | AP hard (media) | 73,69 |

No se han publicado en la información disponible resultados de latencia, throughput ni comparaciones con otras variantes de RetinaFace.

## Requisitos de hardware

- VRAM estimada: no disponible. El backbone MobileNet 0,25 es de tamaño reducido y está pensado para ejecución en CPU; la model card confirma inferencia en CPU para el conjunto de fidelidad.
- GPU recomendadas: no se especifican. Por el perfil del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería sobredimensionada; el caso natural es CPU.
- Cabe en GPU consumer: sí, con enorme margen, dado el reducido coste del backbone; también en dispositivos de borde si el runtime ONNX lo permite.
- Opciones de despliegue: el grafo se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/RetinaFace-MobileNet0.25-FaceDet@v1")`); al ser ONNX, puede ejecutarse con ONNX Runtime, y los pesos originales están disponibles en `tysirai/RetinaFace-MobileNet0.25-ONNX`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria: el repositorio de Hugging Face ocupa 0,0 GB porque no copia los pesos; el consumo real depende del archivo ONNX externo y del runtime.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos, por lo que la comparación cuantitativa no está disponible. A continuación se indican alternativas de la misma categoría con los datos conocidos, marcando como no disponible lo que no se ha podido verificar.

| Modelo | Arquitectura | Contexto / entrada | AP easy (WIDER FACE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RetinaFace-MobileNet0.25-FaceDet | RetinaFace + MobileNet 0,25 | imagen | 90,75 | pesos MIT; datos CC-BY-NC-ND-4.0 | Hugging Face (envoltorio hosted + ONNX externo) |
| RetinaFace con backbone ResNet (variantes del paper original) | RetinaFace + ResNet | imagen | no disponible en esta ficha | no disponible | código en GitHub (yakhyo/uniface) y releases del paper |
| Otras variantes de UniFace | RetinaFace con distintos backbones | imagen | no disponible en esta ficha | no disponible | repositorio UniFace |

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse como indicativos hasta una evaluación independiente.
- La licencia de los datos de entrenamiento es CC-BY-NC-ND-4.0 (WIDER FACE train), lo que puede restringir el uso comercial del modelo derivado aunque los pesos se declaren MIT; conviene revisar esta asimetría con asesoramiento legal antes de un despliegue en producción.
- El modelo es un detector puramente visual: no procesa texto, no tiene capacidades multilingües y no soporta tool calling ni razonamiento multi-paso.
- Los umbrales por defecto (score 0,02, NMS 0,4, máximo 750 caras) están fijados en el grafo; ajustarlos requiere postprocesado propio sobre las salidas `boxes`, `scores` y `valid`.
- Las salidas se rellenan hasta el máximo de caras del lote, por lo que es imprescindible usar la máscara `valid` para no tratar entradas de relleno como detecciones.
- Riesgo de falsos positivos en escenas con patrones similares a caras y de falsos negativos en rostros muy pequeños, de perfil extremo o con oclusiones severas, como refleja la caída de AP en el subconjunto hard (73,69 frente a 90,75 en easy).
- No se documentan sesgos demográficos específicos, pero al entrenarse sobre WIDER FACE hereda las limitaciones de representación de ese conjunto.
- El modelo depende de pesos externos alojados en otro repositorio; si ese repositorio cambia o desaparece, la carga falla, aunque el commit está fijado y se verifica por SHA-256.
- No se proporcionan datos de latencia ni de comportamiento en producción, por lo que las estimaciones de rendimiento deben medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-FaceDet
- Pesos ONNX externos: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-ONNX
- Paper RetinaFace (arXiv:1905.00641): https://arxiv.org/abs/1905.00641
- Código original UniFace: https://github.com/yakhyo/uniface
- Dataset WIDER FACE en Hugging Face: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
