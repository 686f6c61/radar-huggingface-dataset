# phungthanhtu/rafdb-fer-adacm-4000

## Resumen

Ada-CM sobre RAF-DB con 4000 imagenes etiquetadas es un checkpoint de investigacion para reconocimiento de expresiones faciales (FER) entrenado con un metodo semisupervisado de margen de confianza adaptativo (Ada-CM). Lo publica el usuario phungthanhtu como parte de un estudio sistematico sobre el efecto del presupuesto de etiquetas en RAF-DB, con variantes para 100, 400, 2000 y 4000 imagenes etiquetadas.

El modelo emplea una ResNet-18 preentrenada en MS-Celeb-1M a resolucion 224x224 y clasifica cada rostro alineado en siete clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral. Con 4000 imagenes etiquetadas y 8271 sin etiquetar alcanza un 83,08 % de accuracy en test y un macro-F1 de 76,12 %, con una ECE de 0,116 en 10 bins.

Es relevante como referencia reproducible para estudiar aprendizaje semisupervisado con pocas etiquetas en vision por computador: el repositorio incluye pesos, codigo de red independiente y un script de demostracion, y todas las semillas del estudio se publican por separado. No es un modelo de lenguaje ni un sistema multimodal general; es un clasificador de imagenes de un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional) preentrenada en MS-Celeb-1M, entrada 224x224 |
| Parametros totales | no disponible (no se indica el recuento en la model card; ResNet-18 estandar ronda 11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (la model card restringe a uso no comercial por la licencia de RAF-DB) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clase y metricas; sin clases serializadas con pickle) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estandar con backbone preentrenado en MS-Celeb-1M, adaptada a clasificacion de 7 clases de expresion facial sobre recortes de 224x224. El entrenamiento usa el metodo Ada-CM (margen de confianza adaptativo), una tecnica semisupervisada que asigna pseudoetiquetas a las imagenes no etiquetadas ponderando la confianza de forma adaptativa, de modo que las predicciones mas fiables contribuyen con mayor peso a la perdida supervisada.

El checkpoint corresponde a la semilla 5 y al presupuesto de 4000 imagenes etiquetadas, combinado con 8271 imagenes sin etiquetar del split de entrenamiento de RAF-DB. Se publican pesos EMA finales. El preprocesado de entrenamiento incluye random resized crops y RandAugment; en inferencia se redimensiona el lado corto a 224, se aplica `ToTensor` y se normaliza con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`. No se documenta el numero de epocas, el optimizador, el learning rate ni el numero de tokens (no aplica).

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Inferencia sobre imagenes de rostro alineadas del mismo tipo que RAF-DB, a resolucion 224x224.
- Carga autocontenida mediante `model.load`, que descarga los pesos, reconstruye la red y la devuelve en modo eval sin depender del pipeline de entrenamiento.
- Prediccion por linea de comandos con `example.py` y por API de Python con `model.predict`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni capacidades multilingues.

## Casos de uso

- Investigacion sobre aprendizaje semisupervisado: el checkpoint sirve como punto de comparacion reproducible para medir el efecto del presupuesto de etiquetas (100, 400, 2000, 4000) en RAF-DB bajo el mismo protocolo.
- Reproduccion de resultados academicos: permite verificar la fila de 4000 imagenes del informe del autor con la semilla 5 y contrastar con el resto de semillas publicadas en `rafdb-fer-checkpoints`.
- Analisis de calibracion y confianza: la ECE de 0,116 en 10 bins hace util el modelo para estudiar la fiabilidad de las probabilidades en clasificacion de emociones con pocos datos.
- Estudio de confusiones entre clases: al ser mas debil en Fear, Sadness y Neutral, resulta adecuado para analizar que pares de emociones se confunden mas en regimen de baja supervision.
- Prototipado de pipelines de vision en laboratorio: `model.py` y `example.py` permiten integrar el clasificador en un script de analisis de imagenes de rostro alineadas sin reentrenar.
- Docencia y formacion: ejemplo autocontenido de carga de pesos desde Hugging Face Hub, red independiente y evaluacion en modo eval para explicar flujos de trabajo con PyTorch.
- No debe usarse para reconocimiento emocional de personas reales en produccion, segun la propia model card.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy en test (RAF-DB) | 83,08 % |
| Macro-F1 | 76,12 % |
| ECE (10 bins) | 0,116 |
| Presupuesto de etiquetas | 4000 imagenes etiquetadas + 8271 sin etiquetar |
| Semilla | 5 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni metricas por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; una ResNet-18 a 224x224 con lotes pequenos cabe holgadamente en menos de 2 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU para inferencia por imagen.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante `model.load` y `model.predict`; no se documentan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con vLLM, llama.cpp u Ollama (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phungthanhtu/rafdb-fer-adacm-4000 | no disponible (ResNet-18) | no aplica | 83,08 % accuracy, 76,12 % macro-F1 en RAF-DB | other (uso no comercial por RAF-DB) | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-100 | no disponible (ResNet-18) | no aplica | no disponible en esta ficha | other | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-400 | no disponible (ResNet-18) | no aplica | no disponible en esta ficha | other | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-2000 | no disponible (ResNet-18) | no aplica | no disponible en esta ficha | other | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 4000 imagenes etiquetadas: es mas debil en Fear, Sadness y Neutral, las clases que mas se confunden segun el informe del autor.
- Uso previsto exclusivamente de investigacion sobre rostros alineados del mismo tipo que RAF-DB; no esta pensado para imagenes en condiciones arbitrarias.
- RAF-DB tiene licencia solo para investigacion no comercial; la model card prohibe explicitamente usar el checkpoint sobre personas en produccion.
- Riesgo de alucinacion no aplica como tal, pero si hay riesgo de predicciones erroneas con alta confianza; la ECE de 0,116 indica una calibracion imperfecta.
- No se documentan sesgos demograficos, de genero, edad o etnia; al entrenarse con RAF-DB hereda los sesgos de ese dataset.
- No hay informacion sobre cuantizacion, exportacion a otros formatos ni soporte multilingue (no aplica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-4000
- Checkpoints de todas las semillas: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Variante con 100 imagenes etiquetadas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-100
- Variante con 400 imagenes etiquetadas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-400
- Variante con 2000 imagenes etiquetadas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-2000
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
