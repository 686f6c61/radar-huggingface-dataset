# OpenVINO/face-detection-0206-fp16-ov

## Resumen

face-detection-0206-fp16-ov es un detector de rostros de Intel, distribuido a través del Open Model Zoo y convertido al formato OpenVINO IR (Intermediate Representation) con pesos comprimidos a FP16. Lo publica la organización OpenVINO en Hugging Face como artefacto listo para inferencia con OpenVINO Runtime, sin necesidad de conversión adicional. El modelo resuelve la detección de caras en imágenes: recibe un tensor BGR de 1x3x640x640 y devuelve hasta 750 cajas delimitadoras con su puntuación de confianza.

Técnicamente, se trata de un detector de una sola etapa con backbone ResNet-152 y cabeza ATSS, una arquitectura de detección basada en anclas libres (anchor-free) orientada a la localización precisa de objetos de pequeño y mediano tamaño. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el peso reducido tras la cuantización a FP16. Es relevante para desarrolladores que despliegan pipelines de visión por computador en CPU, GPU o NPU de Intel en entornos de borde y escritorio, donde el formato OpenVINO ofrece latencia baja y soporte nativo de aceleración por hardware.

A diferencia de los modelos generativos, esta ficha describe un modelo discriminativo de visión: no genera texto ni mantiene conversaciones, sino que produce detecciones estructuradas. La información disponible no incluye datos de entrenamiento, benchmarks numéricos ni especificaciones de parámetros totales más allá de la arquitectura declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de una etapa con backbone ResNet-152 y cabeza ATSS |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos comprimidos en OpenVINO IR); el original FP32 está disponible en el Open Model Zoo |
| Idiomas soportados | no disponible (modelo de visión independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (face-detection-0206.xml y face-detection-0206.bin) |
| Entrada | Imagen BGR 1x3x640x640, rango 0-255, NCHW float32 |
| Salidas | boxes [750, 5] (x_min, y_min, x_max, y_max en píxeles de entrada y confianza) y labels [750] |
| Compatibilidad | OpenVINO 2026.5.0 y superior |

## Arquitectura y entrenamiento

El modelo sigue el esquema de detección de objetos de una sola etapa: un backbone ResNet-152 extrae características multiescala de la imagen de entrada y una cabeza ATSS (Adaptive Training Sample Selection) predice las cajas delimitadoras y sus puntuaciones de confianza. ATSS es una variante de detección anchor-free que selecciona dinámicamente las muestras positivas y negativas durante el entrenamiento según la distancia estadística entre anclas y objetos, lo que mejora la precisión en objetos de distintos tamaños y evita la necesidad de ajustar hiperparámetros de asignación de anclas.

La información proporcionada no detalla el conjunto de datos de entrenamiento, el número de tokens o imágenes procesadas, ni si se aplicaron técnicas de ajuste fino o aumentación específicas. Se sabe que el modelo original se distribuye como parte del Open Model Zoo de Intel con pesos FP32 y que esta versión es una conversión directa a OpenVINO IR con compresión a FP16, sin cambios en la arquitectura. No se han documentado innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ya que no aplican a un detector de visión.

## Capacidades

- Detección de rostros en imágenes estáticas: localiza caras y devuelve cajas delimitadoras con puntuación de confianza, hasta un máximo de 750 detecciones por imagen.
- Procesamiento de imágenes en formato BGR con entrada fija de 640x640 píxeles en layout NCHW.
- Inferencia acelerada por hardware Intel: compatible con dispositivos CPU, GPU y NPU mediante OpenVINO Runtime.
- Ejecución en entornos de borde y escritorio con dependencias mínimas (OpenVINO, NumPy, OpenCV).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo, al ser un modelo discriminativo de visión.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Control de acceso y verificación de presencia: el modelo detecta rostros en la entrada de una cámara y permite contar personas o activar un flujo de reconocimiento facial posterior, gracias a su entrada fija de 640x640 y salida de cajas con confianza.
- Anonimización de imágenes y vídeo: en pipelines de privacidad, se usa para localizar caras y aplicar desenfoque o pixelado antes de publicar material, con umbral de confianza configurable para filtrar detecciones dudosas.
- Análisis de aforo en espacios públicos: integrado en un sistema de conteo sobre fotogramas de vídeo, permite estimar el número de personas presentes en una escena mediante el número de detecciones por frame.
- Preprocesado para reconocimiento facial: actúa como etapa de detección que recorta y alinea rostros antes de pasarlos a un modelo de identificación o verificación, reduciendo el coste computacional al procesar solo regiones relevantes.
- Automatización de galerías fotográficas: en aplicaciones de organización de fotos, detecta caras para agrupar imágenes por persona o generar miniaturas centradas en rostros.
- Sistemas de videovigilancia en el borde: desplegado en dispositivos con CPU o NPU Intel, ejecuta detección en tiempo real sin depender de la nube, aprovechando la compresión FP16 para reducir el consumo de memoria.
- Control de calidad en aplicaciones de captura documental: verifica que una imagen contiene un rostro visible y bien encuadrado antes de aceptarla en un flujo de registro o verificación de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,1 GB en disco con pesos FP16; la memoria en tiempo de ejecución es del mismo orden, inferior a 1 GB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos; el modelo es compatible con CPU, GPU y NPU de Intel a través de OpenVINO Runtime.
- Cabe en GPU de consumo: sí, por el tamaño reducido del artefacto (0,1 GB), aunque no se detallan modelos concretos de tarjetas gráficas compatibles.
- Opciones de despliegue: OpenVINO Runtime (Python y C++), con compilación para dispositivos CPU, GPU o NPU mediante `ov.Core().compile_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros detectores de rostros en la información proporcionada. La única referencia interna es el modelo original face-detection-0206 en FP32 del Open Model Zoo, del cual esta versión es una conversión a FP16 en formato OpenVINO IR; no se han publicado métricas que permitan comparar ambos formatos ni alternativas de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-detection-0206-fp16-ov | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (OpenVINO) |
| face-detection-0206 (FP32, original) | no disponible | no aplica | no disponible | Apache 2.0 | Open Model Zoo |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo card remite a la model card original de face-detection-0206 para consultar las limitaciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, especialmente con caras ocluidas, de perfil, mal iluminadas o de tamaño muy reducido.
- Limitaciones de contexto o idioma: la entrada está fijada a 640x640 píxeles sin conservar la relación de aspecto, lo que puede distorsionar imágenes con proporciones muy alejadas de la cuadrada; el modelo no procesa texto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, siempre que se conserve el aviso de licencia y la atribución correspondiente; el enlace de licencia apunta al repositorio de Open Model Zoo.
- Caveats para producción: requiere OpenVINO 2026.5.0 o superior; la salida está limitada a 750 detecciones por imagen; el umbral de confianza debe ajustarse según la aplicación; el modelo no realiza reconocimiento de identidad, solo detección de la presencia de rostros.
- Advertencia legal de Intel: el fabricante declara su compromiso con los derechos humanos y restringe el uso de sus productos a aplicaciones que no causen impactos adversos en dichos derechos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/face-detection-0206-fp16-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/face-detection-0206/README.md
- Repositorio Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo
- Documentación de OpenVINO: https://docs.openvino.ai/
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Página de Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Instalación de OpenVINO: https://docs.openvino.ai/install
- Pesos FP32 originales: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/face-detection-0206/
- Licencia Apache 2.0 del Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/LICENSE
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
