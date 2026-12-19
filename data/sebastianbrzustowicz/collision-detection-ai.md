# sebastianbrzustowicz/collision-detection-ai

## Resumen

Collision Detection AI es una red neuronal convolucional unidimensional (1D CNN) de 1.313 parametros entrenada para clasificar ventanas de 500 muestras de un acelerometro de un solo canal como colision o no colision. Lo desarrolla Sebastian Brzustowicz y se publica en Hugging Face con licencia CC BY 4.0. El modelo resuelve un problema de deteccion de impactos en senales de sensores, con una huella computacional minima que permite ejecutarlo en CPU.

El modelo se entrena y evalua integramente con senales sinteticas generadas proceduralmente (tendencias lineales, ondas sinusoidales, paseos aleatorios suavizados y ruido, con impactos simulados como escalones, impulsos decrecientes y movimiento de volteo). La red produce un unico logit por ventana que, tras una sigmoide, se compara con un umbral de 0,3684 para asignar la etiqueta binaria.

Su relevancia actual es mas metodologica que de produccion: es un ejemplo compacto y reproducible de pipeline completo (generador de datos sinteticos, entrenamiento, evaluacion con conjuntos de distinta dificultad y exportacion a SafeTensors) para clasificacion de series temporales en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 1D CNN (dos convoluciones 1D, ReLU, max pooling, global average pooling y capa lineal) |
| Parametros totales | 1.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 500 muestras de acelerometro de un canal |
| Tipos de cuantizacion | no disponible; pesos en SafeTensors en precision de entrenamiento |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | CC BY 4.0 (pesos); codigo de entrenamiento en GitHub bajo CC BY-NC-ND 4.0 |
| Formato de pesos | SafeTensors (model.safetensors) |

## Arquitectura y entrenamiento

La red tiene dos bloques convolucionales 1D con 8 y 16 canales de salida, tamanos de kernel 15 y 9 y strides 4 y 2, cada uno seguido de ReLU. Tras el primer bloque hay un max pooling; al final, un global average pooling y una capa lineal producen un unico logit. La entrada es una ventana de forma `(500,)` o un lote `(N, 500)`, normalizada por ventana con `(x - mean) / (std + 1e-8)` usando desviacion tipica poblacional.

El entrenamiento usa 10.000 ventanas, de las cuales 2.500 son colisiones. El generador combina tendencias lineales, ondas sinusoidales y paseos aleatorios suavizados con ruido; los impactos simulados incluyen escalones, impulsos decrecientes y movimiento de volteo. La optimizacion emplea Adam con tasa de aprendizaje 0,001, lotes de 64 y entropia cruzada binaria ponderada. Se exporto el checkpoint con menor perdida de validacion. El umbral de decision (aproximadamente 0,3684) se selecciona para maximizar F1 en un conjunto de validacion separado de 2.000 ventanas.

## Capacidades

- Clasificacion binaria de ventanas de 500 muestras de acelerometro de un canal en colision o no colision.
- Inferencia en CPU con un unico score por ventana.
- Procesamiento por lotes de ventanas de forma `(N, 500)`.
- Normalizacion interna por ventana, sin necesidad de preprocesado externo.
- Entrada desde arrays NumPy o ficheros CSV (una ventana por fila, sin cabecera, timestamps ni etiquetas).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No localiza el instante del impacto dentro de la ventana: clasifica la ventana completa.

## Casos de uso

- Prototipado de deteccion de impactos en sensores de bajo coste: el modelo cabe en cualquier microcontrolador o CPU y sirve para validar rapidamente si una senal de acelerometro contiene un evento de colision antes de invertir en un modelo mayor.
- Benchmarking de pipelines de series temporales: su tamano (1.313 parametros) y su codigo de entrenamiento reproducible lo convierten en linea base para comparar arquitecturas 1D CNN frente a alternativas mas grandes.
- Generacion de datos sinteticos como referencia: el generador del proyecto GitHub puede reutilizarse para crear conjuntos etiquetados de senales de acelerometro en entornos donde no hay datos reales disponibles.
- Educacion y formacion: ejemplo didactico completo de clasificacion de series temporales con PyTorch, desde la generacion de datos hasta la exportacion a SafeTensors y la evaluacion con matrices de confusion.
- Deteccion preliminar en dispositivos edge: en escenarios de prototipo (por ejemplo, wearables o sensores IoT) puede ejecutarse en CPU para filtrar ventanas candidatas antes de enviarlas a un modelo mayor o a un servidor.
- Analisis offline de registros de acelerometro: procesar ficheros CSV de sensores para etiquetar ventanas y revisar manualmente los falsos positivos y negativos antes de definir un umbral operativo.

## Benchmarks y rendimiento

Los dos conjuntos de test contienen 2.000 ventanas con un 25% de ejemplos positivos. El umbral se optimiza para F1 en un conjunto de validacion separado de 2.000 ventanas.

| Conjunto de test sintetico | Accuracy | Precision | Recall | F1 | ROC AUC |
|---|---:|---:|---:|---:|---:|
| Estandar | 96,85% | 95,43% | 91,80% | 0,936 | 0,988 |
| Mas dificil (held out) | 91,60% | 89,71% | 75,00% | 0,817 | 0,924 |

En el conjunto mas dificil, que anade mas ruido, impactos mas debiles y un patron de oscilacion ausente en entrenamiento, el modelo detecto 375 de 500 colisiones simuladas y genero 43 falsas alarmas en 1.500 ventanas sin colision. Los fallos por colision no detectada pasaron de 41 a 125. Los detalles completos y las matrices de confusion estan en `metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 1.313 parametros y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en microcontroladores o dispositivos edge con PyTorch o una implementacion equivalente.
- Opciones de despliegue: PyTorch (script `predict.py` incluido), exportacion a otros formatos no documentada; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras; el ejemplo de la model card indica que la inferencia en CPU sobre dos ventanas de ejemplo es inmediata.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un modelo especifico de clasificacion de series temporales de acelerometro, no de un modelo de lenguaje, por lo que las comparativas habituales de LLM no aplican.

## Limitaciones y advertencias

- Entrenado y evaluado solo con senales sinteticas; no hay validacion con datos reales de sensores.
- No tiene colocacion de sensor, frecuencia de muestreo ni rango operativo validados.
- Clasifica la ventana completa y no localiza el impacto dentro de ella.
- Los scores no estan calibrados como probabilidades reales de colision.
- El rendimiento cae notablemente en el conjunto mas dificil (recall del 75% frente al 91,80%), lo que sugiere sensibilidad al ruido y a patrones no vistos en entrenamiento.
- No debe usarse para decisiones criticas de seguridad.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribucion, enlace a la licencia e indicacion de cambios. El codigo de entrenamiento en GitHub tiene una licencia distinta, CC BY-NC-ND 4.0, que restringe el uso comercial y las obras derivadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/sebastianbrzustowicz/collision-detection-ai
- Proyecto de entrenamiento en GitHub: https://github.com/sebastianbrzustowicz/Collision-Detection-AI/tree/6bf2fde675854d2d212ebac1819c1a17fe6b6fe7
- Licencia del codigo de entrenamiento: https://github.com/sebastianbrzustowicz/Collision-Detection-AI/blob/6bf2fde675854d2d212ebac1819c1a17fe6b6fe7/LICENSE.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
