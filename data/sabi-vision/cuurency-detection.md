# sabi-vision/cuurency-detection

## Resumen

SabiVision cuurency-detection (MOD-04) es un modelo de visión por computador para clasificación de divisas, desarrollado por sabi-vision como parte del sistema de asistencia SabiVision, orientado a personas ciegas o con discapacidad visual. El modelo se distribuye en formato TFLite para su ejecución en dispositivos Android dentro de una aplicación Flutter, lo que permite inferencia local sin conexión.

La arquitectura es MobileNetV3-Small con entradas de 224x224 píxeles y 4 clases de salida. Se ha obtenido mediante destilación de conocimiento desde EfficientNet-B4, una técnica que busca trasladar la capacidad de un modelo docente grande a una red compacta apta para móviles. El umbral de confianza configurado es 0,85.

El modelo es relevante en el ámbito de la tecnología asistencial porque demuestra un flujo de trabajo completo de destilación y cuantización para llevar visión artificial a dispositivos de gama baja, con licencia Apache 2.0 y soporte declarado únicamente en inglés. El repositorio no presenta descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | cuantizacion TFLite (el tag indica quantization; no se detalla el esquema exacto) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite |
| Tamano de entrada | 224 x 224 píxeles |
| Numero de clases | 4 |
| Modelo docente | EfficientNet-B4 (destilacion de conocimiento) |
| Umbral de confianza | 0,85 |
| Identificador de modulo | MOD-04 |
| Version | 1.0.0 |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3-Small, una red convolucional diseñada para inferencia en dispositivos móviles con bajo coste computacional. La entrada es una imagen RGB de 224x224 píxeles y la salida es una clasificación en 4 clases, presumiblemente correspondientes a distintas denominaciones de divisas, aunque la model card no detalla qué clases concretas son.

El entrenamiento se ha realizado mediante destilación de conocimiento desde EfficientNet-B4, según el campo `distilled_from` de la configuración. No se especifican el número de imágenes de entrenamiento, la composición del dataset, el número de épocas, la función de pérdida ni si se aplicaron técnicas de aumento de datos. El tag `quantization` indica que el modelo ha sido cuantizado para TFLite, pero no se detalla si la cuantización es de enteros de 8 bits, de 16 bits o de otro tipo. Tampoco se documenta el proceso de conversión ni el checksum SHA-256 del archivo TFLite, que aparece como `null` en la configuración.

## Capacidades

- Clasificación de imágenes de divisas en 4 clases con entrada de 224x224 píxeles.
- Inferencia en dispositivo (on-device) mediante TFLite, sin necesidad de conexión a red.
- Integración con Flutter a través de `tflite_flutter` para aplicaciones Android.
- Umbral de confianza configurable (0,85 por defecto) para filtrar predicciones de baja certeza.
- Verificación de integridad mediante checksum SHA-256 antes de activar o sustituir archivos de modelo.
- Soporte de sustitución en caliente (hot-swapping) de modelos en la aplicación.
- No se documentan capacidades de detección de objetos, segmentación, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Asistencia a personas con discapacidad visual para identificar divisas: el modelo clasifica una imagen capturada por la cámara del móvil y devuelve una de las 4 clases con umbral de confianza de 0,85, permitiendo descartar predicciones dudosas antes de comunicar el resultado al usuario.
- Aplicaciones Flutter de bajo consumo: al ejecutarse en TFLite sobre Android, el modelo puede integrarse en una app existente mediante `tflite_flutter` sin requerir servidores ni conexión de datos.
- Verificación de integridad en producción: el campo `tflite_checksum` permite comprobar el hash SHA-256 del archivo antes de activarlo, evitando la carga de modelos manipulados en despliegues móviles.
- Actualización remota de modelos: el soporte de hot-swapping permite distribuir nuevas versiones del modelo (por ejemplo, con más clases de divisas) sin publicar una nueva versión de la aplicación.
- Escenarios sin conectividad: en entornos con cobertura limitada, la inferencia local garantiza que la funcionalidad de reconocimiento de divisas siga disponible.
- Prototipado de sistemas asistenciales: el flujo de destilación desde EfficientNet-B4 a MobileNetV3-Small sirve como plantilla reproducible para otros módulos de SabiVision que necesiten clasificación de imágenes en móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TFLite de MobileNetV3-Small, está pensado para ejecutarse en CPU de dispositivos móviles, no en GPU de escritorio.
- GPU recomendadas: no aplica; el despliegue previsto es en Android mediante TFLite (CPU, GPU delegada o NNAPI, según la configuración de la app).
- Cabe en GPU de consumo: no aplica; el objetivo es ejecución en dispositivo móvil.
- Opciones de despliegue: TFLite con `tflite_flutter` en Flutter/Android; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SabiVision cuurency-detection (MOD-04) | MobileNetV3-Small (destilado de EfficientNet-B4) | 224x224 | 4 | TFLite | Apache 2.0 | Hugging Face (sabi-vision) |
| EfficientNet-B4 (modelo docente) | EfficientNet | variable | variable | TensorFlow / PyTorch | Apache 2.0 | Ampliamente disponible |
| MobileNetV3-Small (base) | MobileNetV3-Small | 224x224 | 1000 (ImageNet) | TensorFlow / TFLite | Apache 2.0 | Ampliamente disponible |

No se dispone de datos de rendimiento ni de comparativas publicadas con otros modelos específicos de detección de divisas en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte en inglés (`language: en`), aunque al ser un modelo de visión el idioma afecta principalmente a la documentación y a las etiquetas de clase.
- La model card no especifica qué 4 clases de divisas reconoce el modelo ni su distribución de entrenamiento.
- No se documentan sesgos conocidos, pero al ser un modelo destilado y cuantizado para móvil, su precisión puede degradarse en condiciones de iluminación adversas, baja resolución o divisas no representadas en el conjunto de entrenamiento.
- Riesgo de alucinación: como clasificador de 4 clases, siempre devolverá una de las 4 etiquetas; el umbral de confianza de 0,85 mitiga parcialmente este riesgo, pero no se documenta el comportamiento por debajo del umbral.
- El checksum SHA-256 aparece como `null` en la configuración publicada, por lo que la verificación de integridad no puede realizarse con los datos actuales del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de atribución y las obligaciones de la licencia en producción.
- El repositorio no presenta descargas ni interacciones registradas, lo que sugiere un modelo recién publicado o de uso interno; no hay evidencia de validación externa.
- No se documentan métricas de precisión, recall, F1 ni matrices de confusión, lo que impide evaluar su rendimiento real en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sabi-vision/cuurency-detection
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
