# nxp/whenet-imx

## Resumen

WHENet es un modelo ligero de estimación de pose de cabeza que, a partir de una imagen RGB de un rostro, predice la orientación de la cabeza en forma de ángulos de Euler (yaw, pitch, roll). A diferencia de la mayoría de modelos de esta categoría, es capaz de regresar los 360 grados completos de yaw, lo que lo hace útil en escenarios de gran amplitud como conducción autónoma o análisis de atención en retail. La arquitectura se basa en una red EfficientNet-B0 y el modelo original fue desarrollado por Yijun Zhou y James Gregson, con licencia BSD-3-Clause.

Esta ficha corresponde a la variante publicada por NXP, que no es el modelo original sino un derivado cuantizado a int8 y compilado para las NPU de los procesadores i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El repositorio incluye los artefactos TFLite/LiteRT precompilados para cada plataforma, el script de regeneración (`recipe.sh`) y un ejemplo de inferencia (`example.py`). La relevancia actual está en el despliegue de visión embebida de bajo consumo: el modelo ocupa 5,0 MB en int8 y ejecuta 781 MFLOPs por inferencia, lo que permite estimación de pose en tiempo real en hardware de borde sin GPU dedicada.

Es importante subrayar que WHENet no realiza detección de rostros: espera recibir una imagen ya recortada y aproximadamente centrada en la cara. El modelo produce tres tensores (yaw, pitch y roll) que codifican distribuciones de ángulos en bins de 3 grados, cuya decodificación (softmax y suma ponderada) se realiza fuera del grafo, en `utils.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (regresión de ángulos de Euler) |
| Parametros totales | 4,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224x3) |
| Tipos de cuantizacion | int8 completa (entrada int8, salida int8), cuantización post-entrenamiento |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | MIT (derivado; modelo original BSD-3-Clause) |
| Formato de pesos | TFLite / LiteRT (`.tflite`), precompilado por plataforma |
| Entrada | RGB (1, 224, 224, 3), int8 |
| Salida | 3 tensores: yaw (1, 120), pitch (1, 66), roll (1, 66), int8 |
| FLOPs | 781 M |
| Tamano del fichero (int8) | 5,0 MB |
| Framework origen | TensorFlow (Keras) |

## Arquitectura y entrenamiento

WHENet emplea una columna vertebral EfficientNet-B0 sobre la que se añade una cabeza de regresión que predice distribuciones discretas de ángulos en lugar de valores continuos. Cada ángulo se reparte en bins de 3 grados: 120 bins para yaw (cubriendo los 360 grados) y 66 bins para pitch y roll. La predicción final se obtiene decodificando esas distribuciones con un softmax seguido de una suma ponderada, operación que NXP mantiene fuera del grafo TFLite. El modelo original se entrenó sobre el conjunto 300W-LP, según se desprende de la model card.

La modificación de NXP consiste en una conversión de Keras a TensorFlow Lite mediante `tf.lite.TFLiteConverter.from_concrete_functions` y una cuantización post-entrenamiento completa a int8. Dado que el dataset de calibración original (300W-LP) tiene licencia solo para investigación no comercial, NXP sustituyó la calibración por unas 100 imágenes muestreadas de un subconjunto comercialmente utilizable de ImageNetV2, redimensionadas a 224x224 y normalizadas con la media y desviación estándar de ImageNet que usa el preprocesado de WHENet (ver `create_calib_data.py`). Para i.MX 93 la compilación se hizo con Vela para la NPU Ethos-U65 (tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`); para i.MX 95 e i.MX 952 se usó el SDK eIQ Neutron (versiones 3.1.3, 3.2.1 y 3.2.3 para i.MX 95; 3.1.3 y 3.2.1 para i.MX 952).

## Capacidades

- Estimación de pose de cabeza en tiempo real a partir de una imagen RGB de rostro recortado.
- Regresión de los tres ángulos de Euler: yaw, pitch y roll.
- Rango completo de 360 grados en yaw, lo que cubre perfiles y orientaciones extremas.
- Predicción mediante distribuciones en bins de 3 grados, con decodificación externa al grafo.
- Inferencia int8 acelerada por NPU en las plataformas i.MX soportadas (VX en i.MX 8M Plus, Ethos-U en i.MX 93, Neutron en i.MX 95 e i.MX 952).
- No incluye detección de rostros: requiere entrada preprocesada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- **Sistemas de monitorización de atención al conductor**: integrado en la cadena de visión de un vehículo sobre i.MX 8M Plus, el modelo estima la orientación de la cabeza en tiempo real para detectar distracciones; el rango completo de 360 grados en yaw permite captar giros de cabeza laterales que otros modelos no cubren.
- **Analítica de retail y señalización digital**: sobre una cámara fija con detección de rostro previa, WHENet mide hacia dónde mira el público para estimar el interés en un escaparate o pantalla; su tamaño de 5,0 MB permite ejecutarlo en el propio dispositivo sin enviar vídeo a la nube.
- **Videoconferencia y corrección de mirada**: en aplicaciones de escritorio o embebidas, la orientación estimada se usa para corregir la mirada del interlocutor o para activar efectos de encuadre; la baja latencia en NPU lo hace viable por fotograma.
- **Interacción persona-máquina en paneles industriales**: en HMI sobre i.MX 93 o i.MX 95, el modelo detecta si el operario mira el panel y adapta la interfaz o activa avisos, aprovechando la NPU Ethos-U o Neutron para liberar la CPU.
- **Robótica social y kioscos interactivos**: un robot o tótem puede orientar su atención hacia la persona que le mira; la estimación de yaw permite decidir a quién dirigirse entre varias personas del campo de visión.
- **Análisis de accesibilidad y ergonomía**: procesando grabaciones con rostros recortados, se puede cuantificar la postura de la cabeza a lo largo del tiempo para estudios de fatiga o evaluación de puestos de trabajo, con todo el procesamiento en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de complejidad (781 MFLOPs, 4,4 M de parámetros, 5,0 MB en int8) y no incluye cifras de error angular (MAE de yaw/pitch/roll) ni comparaciones con otros modelos.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está pensado para NPU embebidas y no requiere GPU de escritorio.
- **Plataformas objetivo**: NXP i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65 vía Vela), i.MX 95 e i.MX 952 (Neutron NPU vía eIQ Neutron SDK).
- **GPU de consumo**: no es el caso de uso; podría ejecutarse en CPU/GPU genérica mediante el runtime LiteRT, pero no se documentan rendimientos en ese escenario.
- **Runtime**: eIQ LiteRT (TensorFlow Lite) con el delegado NPU correspondiente a cada SoC.
- **Artefactos precompilados**: variantes por BSP y versión de SDK (ver `release_manifest.json` y tabla de la model card).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Rango yaw | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WHENet (NXP, este repo) | 4,4 M | 360 grados | TFLite int8 precompilado | MIT (derivado) | Optimizado para NPU i.MX |
| WHENet original | 4,4 M | 360 grados | Keras / TF | BSD-3-Clause | Sin cuantizar, orientado a investigación |
| Modelos de pose de cabeza basados en ResNet | no disponible | típicamente ±90 grados | varía | varía | Mayor coste computacional, menor rango de yaw |

No se dispone de datos de benchmarks que permitan comparar el error angular frente a alternativas; la comparación se limita a parámetros, rango y licencia.

## Limitaciones y advertencias

- **Sin detección de rostro**: el modelo asume una cara recortada y centrada; si la entrada no cumple esta condición, la predicción será poco fiable.
- **Cuantización con calibración reducida**: la calibración se hizo con unas 100 imágenes de ImageNetV2 en lugar del dataset original 300W-LP, lo que puede introducir una degradación de precisión respecto al modelo original en dominios distintos al de calibración.
- **Dependencia de plataforma**: los artefactos precompilados están ligados a versiones concretas de BSP y SDK (Vela, Neutron); usar otra versión puede requerir recompilar.
- **Sesgos**: no documentados en la model card; al derivar de 300W-LP y calibrarse con ImageNetV2, puede heredar sesgos de esos conjuntos en cuanto a demografía y condiciones de iluminación.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas en poses extremas, oclusiones o rostros de perfil.
- **Licencia**: el derivado es MIT, pero el modelo original es BSD-3-Clause y el dataset de calibración original era de uso no comercial; conviene revisar los términos de ambos al redistribuir.
- **Idiomas**: no aplica; el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxp/whenet-imx
- Modelo original (GitHub): https://github.com/Ascend-Research/HeadPoseEstimation-WHENet
- Paper WHENet: https://arxiv.org/pdf/2005.10353.pdf
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Vela (compilador Ethos-U): https://github.com/nxp-imx/ethos-u-vela
- Artefacto i.MX 8M Plus: https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx8mplus/whenet.tflite
- Artefacto i.MX 93 (lf-6.18.20_2.0.0): https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx93/lf-6.18.20_2.0.0/whenet_vela.tflite
- Artefacto i.MX 93 (lf-6.18.37_2.1.0): https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx93/lf-6.18.37_2.1.0/whenet_vela.tflite
- Artefacto i.MX 95 (Neutron 3.1.3): https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx95/3.1.3/whenet_converted.tflite
- Artefacto i.MX 95 (Neutron 3.2.1): https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx95/3.2.1/whenet_converted.tflite
- Artefacto i.MX 95 (Neutron 3.2.3): https://huggingface.co/nxp/whenet-imx/blob/main/assets/imx95/3.2.3/whenet_converted.tflite
