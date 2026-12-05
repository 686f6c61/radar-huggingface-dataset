# nxp/inceptionv4-imx

## Resumen

Inception v4 es un clasificador de imágenes de la familia Inception, publicado originalmente por Christian Szegedy et al. (Google) en 2016. Este repositorio de NXP no contiene el modelo en su formato original de TensorFlow, sino una versión cuantizada a int8 y compilada específicamente para los aceleradores NPU de los procesadores NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El modelo clasifica una imagen RGB de 299x299 píxeles en una de las 1000 clases de ImageNet.

La relevancia de esta ficha no está en la arquitectura del modelo (que tiene una década) sino en el empaquetado para despliegue en el borde: NXP distribuye los binarios `.tflite` ya compilados para Vela (Ethos-U65 en i.MX 93) y para eIQ Neutron (i.MX 95 e i.MX 952), además del recetario `recipe.sh` y un ejemplo de inferencia `example.py`. Esto permite ejecutar clasificación de imágenes sobre NPU de bajo consumo sin pasar por un pipeline de conversión propio.

El modelo tiene aproximadamente 43 millones de parámetros, un coste de 24,6 GOPs por inferencia y un peso de 40,9 MB en int8. La entrada es uint8 (valores 0-255) y la salida es un vector de 1001 logits cuantizados en uint8, que hay que desquantizar con la escala y el punto cero del tensor. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Inception v4 (modulos Inception con convoluciones factorizadas) |
| Parametros totales | ~43 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija 299x299x3) |
| Tipos de cuantizacion | int8 (entrada uint8, salida uint8 cuantizada) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), compilado para NPU Vela y eIQ Neutron |
| Entrada | (1, 299, 299, 3) uint8 |
| Salida | (1, 1001) uint8 cuantizado (indice 0 = clase de fondo sin uso) |
| Coste computacional | ~24,6 GOPs por inferencia |
| Tamano del archivo int8 | 40,9 MB |
| Framework origen | TensorFlow (TF-Slim) |
| Runtime | eIQ LiteRT (TensorFlow Lite) con delegado NPU |

## Arquitectura y entrenamiento

Inception v4 es una red neuronal convolucional pura que sustituye los bloques Inception originales por una versión más uniforme y simplificada, con mayor número de módulos Inception y convoluciones factorizadas (1xN y Nx1) para reducir el coste computacional. La red toma una imagen de 299x299 y produce 1001 logits, donde el índice 0 corresponde a una clase de fondo no utilizada y los 1000 restantes mapean a las clases de ImageNet. El modelo original fue entrenado por Google sobre ImageNet; la model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de la referencia a ImageNet.

NXP no reentrena el modelo: descarga el checkpoint int8 pre-cuantizado publicado por los autores de TensorFlow en Kaggle y lo compila para cada plataforma. Para i.MX 93 usa Vela con las etiquetas `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`; para i.MX 95 e i.MX 952 usa el SDK eIQ Neutron en versiones 3.1.3, 3.2.1 y 3.2.3. El asset de i.MX 8M Plus es el TFLite int8 sin compilación específica de NPU adicional. No hay datos publicados sobre RLHF, DPO ni ajuste fino posterior; es un clasificador supervisado estándar.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a partir de una imagen RGB de 299x299.
- Inferencia acelerada por NPU en i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65 vía Vela) e i.MX 95 / i.MX 952 (eIQ Neutron).
- Ejecución en runtime LiteRT (TensorFlow Lite) con delegado de hardware.
- Salida cuantizada uint8 lista para post-procesado ligero en el propio dispositivo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Inspección visual en línea de fabricación: el modelo clasifica piezas o productos en la propia línea sobre un i.MX 95, con 24,6 GOPs por inferencia y NPU dedicada, lo que permite descartar defectos sin enviar imágenes a la nube.
- Vigilancia y control de accesos en el borde: clasificación de escenas o presencia de objetos en cámaras IP con SoC i.MX 8M Plus, aprovechando el delegado VX y el bajo consumo del SoC.
- Preprocesado en pipelines de visión industrial: usar la salida de 1000 clases como señal de enrutado (por ejemplo, distinguir tipos de material o envase) antes de un modelo más especializado.
- Clasificación de imágenes en dispositivos médicos o de laboratorio con i.MX 93: el binario compilado para Ethos-U65 permite ejecutar el modelo en un MCU/NPU de bajo consumo sin sistema operativo completo.
- Etiquetado automático y triaje de imágenes en aplicaciones de campo (agricultura, logística) donde no hay conectividad y se requiere un clasificador genérico de ImageNet como primera etapa.
- Pruebas de integración y validación de la cadena de herramientas eIQ: el repositorio incluye `recipe.sh` y `example.py`, útiles para verificar que el delegado NPU y las versiones de BSP/SDK funcionan antes de desplegar modelos propios.
- Prototipado rápido en robótica educativa o de bajo coste basada en i.MX 8M Plus, usando el TFLite int8 estándar sin compilación específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el coste computacional (~24,6 GOPs) y el tamaño (43 M de parámetros, 40,9 MB en int8), sin precisar accuracy top-1/top-5 en ImageNet para esta versión cuantizada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU integrada en el SoC, no en GPU dedicada. El peso del modelo es de 40,9 MB en int8.
- Hardware objetivo: NXP i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65, compilado con Vela), i.MX 95 e i.MX 952 (eIQ Neutron, SDK 3.1.3 / 3.2.1 / 3.2.3).
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para A100/H100; es un modelo de borde.
- Despliegue: runtime eIQ LiteRT (TensorFlow Lite) con el delegado NPU correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del SoC, la versión de BSP y el delegado NPU utilizado.
- Requiere emparejar el binario con la versión de BSP y SDK indicada en `release_manifest.json`; mezclar versiones puede impedir la ejecución en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Orientacion |
|---|---|---|---|---|---|
| Inception v4 (este repo, NXP) | ~43 M | 299x299x3 uint8 | int8 | Apache-2.0 | NPU i.MX 8M Plus / 93 / 95 / 952 |
| Inception v3 (TF-Slim) | ~23 M | 299x299x3 | float / int8 | Apache-2.0 | Propósito general, sin compilación NPU específica |
| MobileNetV2 (TF) | ~3,4 M | 224x224x3 | float / int8 | Apache-2.0 | Móvil y borde, menor coste computacional |
| ResNet-50 (TF) | ~25 M | 224x224x3 | float / int8 | Apache-2.0 | Propósito general, referencia clásica de clasificación |

No se dispone de datos de accuracy comparada en la información proporcionada; la comparativa se limita a parámetros, formato y orientación de despliegue.

## Limitaciones y advertencias

- Modelo de 2016: su precisión en ImageNet es inferior a la de arquitecturas más recientes (EfficientNet, ConvNeXt, ViT), por lo que no es adecuado si se busca el estado del arte en clasificación.
- Solo clasifica en las 1000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- La salida está cuantizada en uint8 y requiere desquantización con la escala y el punto cero del tensor; un post-procesado incorrecto produce etiquetas erróneas.
- El índice 0 de la salida es una clase de fondo sin uso; hay que desplazar los índices al mapear a las etiquetas de ImageNet.
- Los binarios están compilados para versiones concretas de BSP y SDK (Vela `lf-6.18.20_2.0.0` / `lf-6.18.37_2.1.0`; Neutron 3.1.3 / 3.2.1 / 3.2.3); usar otra versión puede degradar el rendimiento o impedir la ejecución en NPU.
- Riesgo de sesgo heredado de ImageNet: el dataset contiene clases y distribuciones desequilibradas, y el modelo puede fallar en dominios visuales alejados de fotografías de objetos cotidianos.
- No se documentan métricas de robustez, calibración ni comportamiento ante imágenes fuera de distribución.
- Licencia Apache-2.0: permite uso comercial y modificación, pero se debe conservar el aviso de licencia y la atribución a los autores originales (Google / TensorFlow Authors) y a NXP por las modificaciones.
- No hay soporte de texto ni de instrucciones en lenguaje natural; no debe evaluarse como un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxp/inceptionv4-imx
- Paper original de Inception v4: https://arxiv.org/abs/1602.07261
- Modelo base TF-Slim: https://github.com/tensorflow/models/tree/master/research/slim
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Ejemplo de imagen de entrada (dominio público): https://commons.wikimedia.org/wiki/File:A_pure_and_female_Boxer_dog_in_Iran_10.jpg
