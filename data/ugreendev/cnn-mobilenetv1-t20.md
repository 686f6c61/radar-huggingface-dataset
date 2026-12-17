# UGREENDEV/CNN-MobileNetV1-T20

## Resumen

CNN-MobileNetV1-T20 es una conversión al formato RKNN de un modelo de clasificación de imágenes basado en MobileNetV1, originalmente procedente del repositorio `tensorflow/models`. Lo publica el usuario UGREENDEV y está etiquetado para los chips Rockchip RK182X, en concreto RK1820 y RK1828. El artefacto está pensado para ejecutarse sobre la NPU de esos SoC, no como un modelo de propósito general en GPU o CPU.

La configuración disponible es una sola: `MobileNetV1-224x224-w8a8-1`, con resolución de entrada de 224x224 píxeles, cuantización de pesos y activaciones a 8 bits (w8a8) y un núcleo NPU. Se distribuye como derivado del modelo original bajo licencia Apache 2.0, con ficheros de verificación SHA-256 y documentación en inglés y chino.

Su relevancia es acotada pero clara: permite desplegar clasificación de imágenes de bajo coste en hardware Rockchip RK1820/RK1828 con el runtime RKNN v1.1.0, sin necesidad de reconvertir el modelo. No es un modelo de lenguaje ni un modelo multimodal generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV1 (red convolucional con convoluciones separables en profundidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (etiquetas de clase dependientes del dataset de origen) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Resolucion de entrada | 224x224 |
| Chips soportados | RK1820, RK1828 (familia RK182X) |
| Nucleos NPU | 1 |
| Pipeline | image-classification |
| Version del repositorio | v1.1.0 |

## Arquitectura y entrenamiento

El modelo subyacente es MobileNetV1, una CNN diseñada para eficiencia computacional mediante convoluciones separables en profundidad (depthwise separable convolutions), que reducen de forma sustancial el número de operaciones y parámetros frente a convoluciones estándar. La entrada es de 224x224 píxeles, el tamaño habitual de ImageNet, aunque el repositorio no detalla el dataset ni el procedimiento de entrenamiento del modelo original.

La información disponible no indica el número de tokens ni de imágenes de entrenamiento, la composición del dataset, ni si hubo ajuste fino posterior. Tampoco se documenta ninguna innovación técnica añadida en la conversión más allá de la cuantización w8a8 y la compilación para NPU RK182X con RKNN Runtime v1.1.0. Los detalles de atribución y conversión se recogen en los ficheros `LICENSE` y `NOTICE` del repositorio.

## Capacidades

- Clasificación de imágenes a 224x224 píxeles sobre NPU Rockchip RK1820 y RK1828.
- Inferencia cuantizada w8a8 con un único núcleo NPU, orientada a bajo consumo y baja latencia en dispositivos embebidos.
- Ejecución mediante RKNN Runtime v1.1.0 y driver correspondiente (verificable con `rknn-smi -v`).
- Verificación de integridad de artefactos mediante `SHA256SUMS`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos con SoC Rockchip RK1820/RK1828: el modelo se ejecuta directamente en la NPU con cuantización w8a8, lo que permite integrarlo en productos de bajo consumo sin GPU dedicada.
- Sistemas de visión en el borde (edge) para cámaras industriales: clasificación de piezas o defectos en tiempo real usando la entrada de 224x224 y un solo núcleo NPU.
- Clasificación de productos en retail o logística: reconocimiento de categorías visuales en terminales con hardware Rockchip, aprovechando el formato RKNN ya compilado.
- Filtrado previo en pipelines de visión: usar el clasificador como primera etapa para descartar o etiquetar imágenes antes de modelos más pesados.
- Prototipado de aplicaciones de IA en el borde: al estar ya convertido y verificado con SHA-256, sirve como referencia para validar el flujo RKNN Runtime v1.1.0 en RK1820/RK1828.
- Clasificación de imágenes en dispositivos sin conectividad: inferencia local en hardware Rockchip, sin depender de servicios en la nube.
- Integración en cámaras inteligentes o domótica: etiquetado de escenas o objetos con un modelo CNN ligero y cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de los SoC Rockchip RK1820 y RK1828 (familia RK182X). No está pensado para GPU ni CPU genéricas.
- VRAM estimada: no aplica; el modelo se ejecuta en la NPU del SoC con cuantización w8a8.
- GPU recomendadas: no aplica (no hay soporte documentado para A100, H100, RTX 4090 ni similares).
- Cabe en hardware consumer: sí, en el sentido de que está orientado a SoC embebidos Rockchip, no a GPUs de consumo.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CNN-MobileNetV1-T20 (este) | no disponible | 224x224 | RKNN (w8a8) | Apache 2.0 | Hugging Face, revision v1.1.0 |
| MobileNetV1 original (tensorflow/models) | no disponible en la informacion | 224x224 | TensorFlow / SavedModel | Apache 2.0 | Repositorio tensorflow/models |
| Otras CNN de clasificacion para RKNN | no disponible | no disponible | RKNN | variable | no disponible |

La comparación se limita al modelo original de TensorFlow, del que este artefacto es una conversión cuantizada w8a8 para NPU RK182X. No se dispone de datos de benchmarks ni de parámetros para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a otras plataformas sin reconversión.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar versiones o configuraciones puede romper la inferencia.
- Es un clasificador de imágenes: no genera texto, no razona y no soporta tool calling ni agentes.
- El dominio de clasificación depende del dataset de entrenamiento del modelo original, que no se documenta; puede haber sesgos y errores de clasificación heredados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir etiquetas incorrectas con alta confianza.
- La licencia Apache 2.0 del modelo original se mantiene en los artefactos derivados; además aplican las licencias del RKNN Toolkit y RKNN Runtime, cuyas librerías no se incluyen en el repositorio.
- El repositorio tiene un tamaño de 0.0 GB según los metadatos, lo que sugiere que los pesos pueden no estar presentes o que el tamaño no se ha calculado; conviene verificar los ficheros antes de desplegar.
- No hay información sobre idiomas ni etiquetas de clase soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/CNN-MobileNetV1-T20
- Repositorio origen: https://github.com/tensorflow/models
- Documentación de configuración: `MobileNetV1-224x224-w8a8-1/README.md` (dentro del repositorio)
- Documentación en chino: `MobileNetV1-224x224-w8a8-1/README_CN.md` (dentro del repositorio)
- Licencia: `LICENSE` (dentro del repositorio)
- Atribución y conversión: `NOTICE` (dentro del repositorio)
