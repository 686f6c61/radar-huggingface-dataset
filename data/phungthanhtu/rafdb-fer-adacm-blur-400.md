# phungthanhtu/rafdb-fer-adacm-blur-400

## Resumen

Ada-CM + blur sobre RAF-DB (presupuesto de 400 imagenes etiquetadas) es un modelo de reconocimiento de expresiones faciales (FER) entrenado en regimen semi-supervisado por el autor phungthanhtu. Utiliza un backbone ResNet-18 preentrenado en MS-Celeb-1M y combina 400 imagenes etiquetadas con 11.871 imagenes no etiquetadas del conjunto de entrenamiento de RAF-DB, aplicando un desenfoque gaussiano (sigma 0,1-1,0, probabilidad 0,5) a la vista fuerte de las imagenes no etiquetadas.

El checkpoint publicado corresponde a la semilla 5 del estudio y alcanza un 73,76 % de accuracy en test y un macro-F1 de 64,65 % con una ECE de 0,188 (10 bins). Esta pensado para investigacion sobre aprendizaje semi-supervisado con pocas etiquetas en imagenes de caras alineadas del mismo tipo que RAF-DB.

Su relevancia actual radica en que demuestra que con solo 400 etiquetas se puede entrenar un clasificador de 7 emociones de uso practico para experimentacion, aunque con limitaciones claras en clases minoritarias como miedo, tristeza y neutral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone) con Ada-CM semi-supervisado y augmentacion blur gaussiano |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | other (restricciones heredadas de RAF-DB, uso no comercial en investigacion) |
| Formato de pesos | `model.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ResNet-18 preentrenado en MS-Celeb-1M y adaptado a clasificacion de 7 clases de emociones: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral. La entrada es de 224x224 con normalizacion estandar ImageNet (mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]).

El entrenamiento es semi-supervisado con el metodo Ada-CM, usando 400 imagenes etiquetadas y 11.871 imagenes no etiquetadas de RAF-DB. Sobre la vista fuerte de las imagenes no etiquetadas se aplica un desenfoque gaussiano con sigma entre 0,1 y 1,0 y probabilidad 0,5. Durante el entrenamiento se usaron random resized crops y RandAugment; en inferencia no se aplican. Se publican las pesos EMA finales. El estudio cubre varios presupuestos de etiquetas (100, 400, 2000, 4000) y multiples semillas, con este repositorio dedicado a la semilla 5.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Inferencia sobre imagenes de caras alineadas con preprocesado especifico: resize del lado corto a 224, ToTensor y normalizacion ImageNet.
- Carga sencilla mediante `model.load()` y prediccion con `model.predict()`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No incluye modo thinking ni procesamiento de audio o video.

## Casos de uso

- Investigacion academica en aprendizaje semi-supervisado: sirve como punto de comparacion reproducible (semilla 5, 400 etiquetas) frente a otros metodos de FER con pocas etiquetas.
- Prototipado de demos de analisis de emociones: permite construir rapidamente un clasificador funcional de 7 emociones usando `example.py` sobre imagenes de caras alineadas.
- Experimentos de robustez a perturbaciones: el checkpoint incorpora augmentacion blur, util para estudiar el efecto del desenfoque en la clasificacion.
- Estudio de calibracion: la ECE de 0,188 (10 bins) lo hace adecuado como referencia de calibracion en modelos de vision con pocos datos.
- Evaluacion comparativa de presupuestos de etiquetado: al existir checkpoints para 100, 400, 2000 y 4000 etiquetas, permite analizar el impacto del numero de etiquetas en accuracy y macro-F1.
- lineas base para clasificacion de emociones en datasets tipo RAF-DB: util como baseline para nuevos metodos que quieran superar el 73,76 % de accuracy con solo 400 etiquetas.

## Benchmarks y rendimiento

Datos reportados en la model card para el checkpoint de 400 etiquetas (semilla 5):

| Metrica | Valor |
|---|---|
| Accuracy en test | 73,76 % |
| Macro-F1 | 64,65 % |
| ECE (10 bins) | 0,188 |
| Imagenes etiquetadas de entrenamiento | 400 |
| Imagenes no etiquetadas de entrenamiento | 11.871 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por ser ResNet-18 con entrada 224x224, el uso es reducido y cabe en GPUs consumer.
- GPU recomendadas: no se indica ninguna en la model card; por tamano de backbone, cualquier GPU con unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (no se especifica modelo concreto).
- Opciones de despliegue: PyTorch con `model.load()` y `model.predict()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han incluido resultados de modelos comparables en la informacion disponible. El estudio publica checkpoints propios para otros presupuestos de etiquetas en `phungthanhtu/rafdb-fer-adacm-blur-{100,400,2000,4000}` y todas las semillas en `phungthanhtu/rafdb-fer-checkpoints`, pero no con modelos externos.

## Limitaciones y advertencias

- Entrenado con solo 400 imagenes etiquetadas: es mas debil en las clases Fear, Sadness y Neutral, que son las que mas se confunden segun la model card.
- Pensado para uso en investigacion sobre imagenes de caras alineadas del mismo tipo que RAF-DB; no se garantiza su generalizacion a otros dominios o condiciones de captura.
- RAF-DB tiene licencia para investigacion no comercial: no debe usarse este checkpoint sobre personas en produccion.
- La licencia se declara como `other`; existen restricciones heredadas del dataset que impiden uso comercial.
- ECE de 0,188 indica una calibracion moderada; las probabilidades de salida no deben interpretarse como fiables sin recalibracion.
- No se documentan sesgos demograficos ni rendimiento por subgrupos; no hay garantia de equidad entre grupos etnicos, edades o generos.
- No se dispone de datos de parametros totales, cuantizaciones ni despliegue en formatos alternativos (GGUF, ONNX).

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-400
- Repositorio con todas las semillas: phungthanhtu/rafdb-fer-checkpoints
- Repositorios por presupuesto de etiquetas: phungthanhtu/rafdb-fer-adacm-blur-{100,400,2000,4000}
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion disponible.
