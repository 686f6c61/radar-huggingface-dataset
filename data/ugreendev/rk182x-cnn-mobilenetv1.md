# UGREENDEV/RK182X-CNN-MobileNetV1

## Resumen

RK182X-CNN-MobileNetV1 es un modelo de clasificación de imágenes en formato RKNN, convertido por UGREENDEV a partir de la implementación de MobileNetV1 de `tensorflow/models`. No es un modelo entrenado desde cero: es un artefacto de despliegue pensado para ejecutarse en la NPU de los SoC Rockchip RK1820 y RK1828, con el runtime RKNN v1.1.0.

La configuración publicada es una única variante: MobileNetV1 a 224x224 píxeles, cuantizada en pesos y activaciones a 8 bits (w8a8) y ejecutada sobre un núcleo NPU. Al tratarse de una CNN convolucional ligera clásica, el interés no está en su precisión sino en la eficiencia de inferencia en hardware de borde, con un coste computacional muy bajo por imagen.

Su relevancia es acotada pero práctica: permite a desarrolladores de dispositivos con RK1820/RK1828 disponer de un modelo de clasificación de imagen listo para desplegar, con checksums SHA-256 verificables y licencia Apache 2.0. El repositorio no incluye pesos en formato estándar (safetensors, GGUF, TFLite), ni información sobre el dataset de entrenamiento, el número de parámetros o el rendimiento medido en la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV1 (convoluciones separables en profundidad), convertida a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio no publica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una MobileNetV1, una red convolucional profunda que emplea convoluciones separables en profundidad como bloque básico, diseñada originalmente para inferencia eficiente en dispositivos móviles. La versión publicada trabaja con entradas de 224x224 píxeles y está compilada para el runtime RKNN v1.1.0, lo que implica la conversión desde el modelo fuente de TensorFlow a un grafo optimizado para la NPU de Rockchip.

No se aportan en el repositorio datos sobre el entrenamiento: no se indica el número de tokens (no aplica en visión), la composición del dataset, el número de épocas, ni si se aplicó ajuste fino. Tampoco se documenta el número de cabezas de salida ni las clases que predice el modelo; el nombre "T20" aparece como identificador del modelo, pero no se explica su significado. La única innovación técnica documentada es la cuantización w8a8 con ejecución en un único núcleo NPU.

## Capacidades

- Clasificación de imágenes de entrada de 224x224 píxeles, con salida de etiquetas de clase (el número exacto de clases no está documentado).
- Inferencia acelerada por NPU en los chips RK1820 y RK1828 mediante el runtime RKNN v1.1.0.
- Verificación de integridad de los artefactos mediante archivos SHA256SUMS incluidos en el repositorio.
- Descarga selectiva por configuración con `huggingface_hub.snapshot_download`.
- Sin capacidad de generación de texto, razonamiento, tool calling, agentes ni visión multimodal: es un clasificador de imagen puro.

## Casos de uso

- Clasificación de imagen en dispositivos de borde con RK1820/RK1828: el modelo se carga con el runtime RKNN y consume la salida de una cámara o de un pipeline de visión para etiquetar imágenes en local, sin enviar datos a la nube.
- Filtrado previo en aplicaciones de cámara de bajo consumo: al operar en una CNN ligera con cuantización w8a8 sobre un núcleo NPU, es adecuado para descartar o priorizar fotogramas antes de un modelo mayor.
- Prototipos de control de acceso o presencia basados en clasificación de imagen: si el modelo se reentrena o adapta a clases de interés, la variante w8a8 permite ejecución continua en el chip con un coste térmico reducido.
- Integración en pipelines de inspección visual de baja complejidad: clasificación de piezas o estados simples en una línea de producción, donde el modelo se despliega junto a los archivos `config.json`, `SHA256SUMS` y las instrucciones de verificación del repositorio.
- Módulo de clasificación dentro de una aplicación IoT: se usa el `snapshot_download` con `allow_patterns` para incluir únicamente la configuración `MobileNetV1-224x224-w8a8-1` en el paquete de despliegue del dispositivo.
- Banco de pruebas de conversión a RKNN: sirve como referencia mínima y reproducible para validar el runtime v1.1.0, comparar tiempos con `rknn-smi` y comprobar que la cuantización w8a8 funciona antes de convertir modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye exactitud en ImageNet, precisión top-1/top-5, latencia ni throughput medido en RK1820/RK1828.

## Requisitos de hardware

- Chips soportados: RK1820 y RK1828 (NPU con un núcleo según la configuración publicada).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; la versión del lado del dispositivo se comprueba con `rknn-smi -v`.
- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC, no en GPU.
- GPU recomendadas: no aplica. No cabe esperar ejecución con vLLM, llama.cpp, Ollama ni TGI, porque el formato es RKNN y no un formato de pesos general.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia |
|---|---|---|---|---|
| RK182X-CNN-MobileNetV1 | no disponible | 224x224 | RKNN (w8a8) | Apache 2.0 |
| MobileNetV2 (referencia) | no disponible en esta ficha | variable | TFLite / TensorFlow | Apache 2.0 (modelo base) |
| ResNet-50 (referencia) | no disponible en esta ficha | 224x224 | varios | Apache 2.0 (modelo base) |

No se dispone de datos de parámetros, contexto ni rendimiento suficiente para una comparativa numérica rigurosa; las alternativas se listan únicamente como categorías de referencia y los valores concretos quedan como no disponibles.

## Limitaciones y advertencias

- El modelo está atado al runtime RKNN v1.1.0 y a los chips RK1820/RK1828; no es portable a GPU, CPU genérica ni a otros runtimes sin reconversión.
- No se documenta el dataset de entrenamiento ni las clases de salida, por lo que no se puede evaluar su rendimiento real en una tarea concreta sin probarlo.
- La cuantización w8a8 introduce pérdida de precisión frente al modelo en punto flotante; no se publican métricas para cuantificar esa pérdida.
- Riesgo de sesgo y de error: al desconocerse el conjunto de entrenamiento, no hay información sobre sesgos demográficos o de dominio.
- La licencia Apache 2.0 aplica al modelo fuente, pero los artefactos son derivados convertidos a RKNN; además, las licencias del RKNN Toolkit y del RKNN Runtime también rigen su uso, y las librerías de runtime no se incluyen en el repositorio.
- Es obligatorio usar conjuntamente todos los archivos de la configuración `MobileNetV1-224x224-w8a8-1` y verificar los SHA256SUMS antes de desplegar; una mezcla de versiones puede provocar fallos de carga.
- No es un modelo para tareas de texto, razonamiento o generación; cualquier uso fuera de clasificación de imagen no está soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-MobileNetV1
- Modelo fuente (tensorflow/models): https://github.com/tensorflow/models
