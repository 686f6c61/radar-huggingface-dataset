# OneScience-Group/deep-learning-weather-prediction

## Resumen

DLWP-CS (Deep Learning Weather Prediction on Cubed Sphere) es una implementación de referencia en PyTorch de una red neuronal convolucional diseñada para predicción meteorológica global sobre una malla de esfera cúbica (cubed sphere). El paquete publicado por OneScience-Group bajo el identificador `deep-learning-weather-prediction` reproduce la estructura arquitectónica descrita en el artículo de Weyn et al. (2020), "Improving Data-Driven Global Weather Prediction Using Deep Convolutional Neural Networks on a Cubed Sphere", y se distribuye como utilidad de investigación para ciencias de la Tierra.

El problema que aborda es la distorsión geométrica que sufren las mallas latitud-longitud convencionales en las regiones polares, donde la convergencia de meridianos provoca artefactos en las convoluciones. La esfera cúbica reparte la superficie terrestre en seis caras cuadradas con vecindad bien definida, lo que permite aplicar convoluciones estándar con relleno entre caras (cross-face padding) sin singularidades en los polos.

Es importante subrayar que esta publicación no es una reproducción del modelo entrenado del artículo ni de su entrenamiento sobre ERA5. La model card del autor lo describe explícitamente como una "smoke implementation" estructural: un esqueleto funcional con U-Net simplificada, convoluciones con relleno entre caras y activación leaky ReLU con tope, pensado para verificar la topología de seis caras y el flujo de entrenamiento e inferencia con datos sintéticos. No incluye pesos entrenados ni artefactos de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre esfera cúbica (cubed sphere), U-Net simplificada con relleno entre caras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de predicción meteorológica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentación y model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints de entrenamiento); no se distribuyen pesos entrenados |

## Arquitectura y entrenamiento

La arquitectura se basa en una U-Net convolucional adaptada a una malla de esfera cúbica. La entrada se organiza como un tensor de forma `[C, 6, H, W]`, donde la dimensión 6 corresponde a las seis caras del cubo. El elemento técnico distintivo es el relleno entre caras (cross-face padding), que gestiona la adyacencia y la orientación (flipping) de las caras vecinas para que las convoluciones mantengan continuidad espacial a través de las aristas del cubo. La activación empleada es una leaky ReLU con tope (capped leaky ReLU), tal como describe el artículo original.

La implementación publicada entrena con un dataset sintético determinista que genera muestras de forma `[C, 6, H, W]` a partir de un índice, sin semántica física. El bucle de entrenamiento ejecuta múltiples épocas con validación sobre un conjunto sintético independiente, planificación de la tasa de aprendizaje, parada temprana y pérdida MSE de un solo paso. No se implementan las innovaciones del artículo original: ni la U-Net de dos niveles, ni la pérdida combinada sobre dos pasos autorregresivos, ni las entradas auxiliares (radiación solar, máscara tierra-mar, topografía), ni la normalización y desnormalización en unidades físicas. La propia model card reconoce que las métricas RMSE y ACC producidas son solo comprobaciones de conectividad sobre tensores sintéticos.

## Capacidades

- Predicción meteorológica global sobre malla de esfera cúbica: la arquitectura está diseñada para pronóstico determinista a corto plazo (pasos de 6 y 12 horas en el artículo original).
- Verificación de topología de seis caras: utilidad para validar adyacencia, orientación y flipping entre caras del cubo.
- Entrenamiento e inferencia autorregresiva: el flujo `train.py -> inference.py -> result.py` permite ejecutar ciclos completos con datos sintéticos.
- Soporte de reanudación de entrenamiento mediante `--resume` sobre checkpoints `latest.pth`.
- Interfaz prevista con ERA5 mediante remapeo offline con Tempest-Remap (no implementada en esta versión).
- Documentación bilingüe en inglés y chino.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigación sobre arquitecturas de esfera cúbica: permite comprobar experimentalmente la implementación de relleno entre caras, la gestión de vecindad y el flipping antes de portar el diseño a un modelo completo.
- Verificación rápida local en CPU: el flujo de entrenamiento e inferencia con datos sintéticos se ejecuta en CPU con la configuración mínima, útil para validar entornos antes de escalar a GPU.
- Prueba de integración en pipelines de AI4S: sirve como banco de pruebas para la plataforma OneScience y su entorno `onescience[earth-gpu]` o `onescience[earth-dcu]` antes de abordar experimentos con datos reales.
- Desarrollo de un pipeline ERA5 completo: el esqueleto sirve de base para añadir la implementación del dataset ERA5, el remapeo CS48, las cuatro variables dinámicas (Z500, Z1000, espesor geopotencial 300–700 hPa y temperatura a 2 m) y las estadísticas de normalización.
- Docencia y formación: útil para explicar cómo se construye una U-Net sobre una malla no cartesiana y por qué la esfera cúbica evita los artefactos polares de las mallas latitud-longitud.
- Reproducción incremental del artículo: punto de partida para incorporar la U-Net de dos niveles y la pérdida combinada de dos pasos autorregresivos que sí emplea el trabajo original.
- Validación de métricas: entorno controlado para implementar y depurar RMSE ponderado por latitud y ACC con anomalía climatológica diaria antes de aplicarlos a predicciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas `rmse` y `spatial_acc` generadas por `result.py` son comprobaciones de conectividad sobre tensores sintéticos y no aplican desnormalización, promedio ponderado por latitud, mapeo inverso de esfera cúbica ni anomalía climatológica, por lo que no son comparables con los resultados del artículo.

## Requisitos de hardware

- CPU: suficiente para ejecutar la configuración mínima actual (entrenamiento e inferencia con datos sintéticos de forma `[C, 6, 8, 8]`).
- GPU: recomendada para entrenamiento con datos reales; la model card no especifica modelos concretos ni VRAM mínima.
- VRAM estimada: no disponible; al no publicarse el número de parámetros ni pesos entrenados, no puede calcularse.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamaño reducido del esqueleto sugiere que la configuración de prueba actual sí cabría, pero no hay cifras oficiales.
- Opciones de despliegue: scripts propios `scripts/train.py`, `scripts/inference.py` y `scripts/result.py`; entorno conda con Python 3.11 y el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Malla | Pesos entrenados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLWP-CS (esta publicación) | CNN U-Net simplificada | Esfera cúbica `[6, H, W]` | No | GPL-3.0 | Hugging Face, esqueleto funcional |
| DLWP-CS original (Weyn et al., 2020) | U-Net de dos niveles, dos pasos autorregresivos | Esfera cúbica CS48 | Sí (código oficial) | Según repositorio original | GitHub `jweyn/DLWP-CS` |
| FourCastNet | Transformer con atención espectral | Malla latitud-longitud de alta resolución | Sí | No disponible en la información proporcionada | No disponible |
| Pangu-Weather | Transformer 3D con jerarquía de presión | Malla latitud-longitud 3D | Sí | No disponible en la información proporcionada | No disponible |

La comparación con FourCastNet y Pangu-Weather se incluye por categoría de tarea (predicción meteorológica global basada en aprendizaje profundo); los datos concretos de parámetros, contexto y rendimiento de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: se distribuye sin pesos ni artefactos de resultados; la model card lo califica de implementación de humo estructural.
- No reproduce la arquitectura experimental del artículo: falta la U-Net de dos niveles, la pérdida combinada de dos pasos y las entradas auxiliares (radiación solar, máscara tierra-mar, topografía).
- Los datos de entrenamiento son sintéticos y deterministas, sin semántica física ni continuidad temporal; no representan una serie meteorológica real.
- Las métricas RMSE y ACC generadas no son válidas científicamente: no aplican desnormalización, ponderación por latitud ni anomalía climatológica.
- La malla de prueba es `[6, 8, 8]` frente a la `[6, 48, 48]` del artículo, por lo que no se ejercitan los regímenes de resolución reales.
- La entrada real requiere ERA5 con variables Z500, Z1000, espesor geopotencial 300–700 hPa y temperatura a 2 m, además de pesos de remapeo Tempest-Remap, ninguno incluido.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas, lo que condiciona su integración en productos propietarios.
- Idiomas de documentación limitados a inglés y chino; no hay documentación en castellano.
- Sin benchmarks publicados: no es posible evaluar su calidad predictiva frente a alternativas.
- Riesgo de interpretación errónea: al conservar el nombre y la forma de la esfera cúbica, puede confundirse con el modelo del artículo, cuando su alcance es únicamente estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/deep-learning-weather-prediction
- Artículo original (DOI): https://doi.org/10.1029/2020MS002109
- Código oficial DLWP-CS: https://github.com/jweyn/DLWP-CS
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills OneScience en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode (experiencia interactiva): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
