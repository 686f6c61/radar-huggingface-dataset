# phungthanhtu/rafdb-fer-adacm-100

## Resumen

Ada-CM en RAF-DB con 100 imagenes etiquetadas es un checkpoint de reconocimiento de expresiones faciales (FER) desarrollado por el usuario phungthanhtu y publicado en Hugging Face. Se trata de la variante de presupuesto reducido del metodo Adaptive Confidence Margin (Ada-CM), un enfoque de aprendizaje semisupervisado que combina 100 imagenes etiquetadas con 12.171 imagenes sin etiquetar del conjunto de entrenamiento de RAF-DB.

El modelo emplea un backbone ResNet-18 preentrenado en MS-Celeb-1M a resolucion 224x224 y clasifica cada rostro en una de siete emociones basicas: sorpresa, miedo, asco, felicidad, tristeza, enfado y neutralidad. Alcanza un 61,73 % de accuracy en test y un macro-F1 de 51,04 %, resultados que ilustran el limite practico de entrenar FER con etiquetas escasas.

Su relevancia es metodologica: sirve como referencia reproducible para investigar cuanta supervision minima hace falta en FER y como de calibradas quedan las predicciones (ECE de 0,303 con 10 bins). No es un modelo listo para produccion, sino un artefacto de investigacion para comparar presupuestos de etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional) con preentrenamiento en MS-Celeb-1M |
| Parametros totales | no disponible (ResNet-18 estandar, ~11,7 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas en ingles) |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clases y metricas) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet-18 preentrenada en MS-Celeb-1M y ajustada a clasificacion de 7 expresiones faciales. El entrenamiento semisupervisado de Ada-CM utiliza 100 imagenes etiquetadas junto con 12.171 imagenes sin etiquetar de RAF-DB, con aumentos de datos consistentes en random resized crops y RandAugment. La inferencia no aplica aumentos: redimensiona el lado corto a 224, convierte a tensor y normaliza con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225].

El checkpoint publicado corresponde a la semilla 5 y a los pesos EMA finales del metodo de margen de confianza adaptativo. En el repositorio se incluyen `model.pt` (sin clases serializadas con pickle), `model.py` con `load()` y `predict()`, y `example.py` como demo de linea de comandos. No se documentan detalles del bucle de entrenamiento, la funcion de perdida exacta ni el numero de epocas.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Procesamiento de imagenes de rostro alineadas similares a las de RAF-DB a 224x224.
- Inferencia en modo eval mediante `model.load()` y `model.predict()`.
- Entrenamiento semisupervisado con 100 etiquetas y 12.171 imagenes sin etiquetar.
- No soporta tool calling, agentes, generacion de texto, vision general ni razonamiento multi-paso; es un clasificador de imagen puro.

## Casos de uso

- Investigacion en aprendizaje semisupervisado: el checkpoint reproduce la fila de 100 etiquetas del estudio Ada-CM y permite comparar metodos con el mismo presupuesto.
- Analisis de calibracion de modelos: el ECE de 0,303 sirve como referencia para estudiar tecnicas de calibracion en clasificadores de emociones.
- Experimentos academicos de FER con datos escasos: se usa como linea base para medir cuanto mejora un metodo al pasar de 100 a 400, 2000 o 4000 etiquetas.
- Demos de validacion de pipelines: `example.py` permite comprobar el flujo completo (descarga de pesos, carga del modelo, prediccion) en un entorno de desarrollo.
- Aval de modelos de emociones: los resultados por clase muestran confusiones en miedo, tristeza y neutral, utiles para disenar clasificaciones mas robustas.
- Ensenanza de conceptos de ML: sirve como ejemplo compacto de ResNet-18 con preentrenamiento facial, EMA y clasificacion de 7 clases.
- Su uso en produccion con personas reales no es adecuado por la licencia de RAF-DB y la baja precision del checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test accuracy | 61,73 % |
| Macro-F1 | 51,04 % |
| ECE (10 bins) | 0,303 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable: ResNet-18 a 224x224 es ligero (~11,7 M de parametros no confirmados) y puede ejecutarse en cualquier CPU moderna.
- VRAM estimada: menos de 1 GB en FP32 para una imagen, sin cuantizacion documentada.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada; A100 o H100 no son necesarias.
- Despliegue: inferencia con PyTorch puro mediante `model.load()` y `model.predict()`. No se documentan exportaciones a ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Etiquetas | Contexto/entrada | Accuracy en RAF-DB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ada-CM (100 etiquetas), semilla 5 | ResNet-18 | 100 + 12.171 no etiquetadas | 224x224 | 61,73 % | other (no comercial) | Hugging Face |
| Ada-CM con otros presupuestos (400/2000/4000) | ResNet-18 | 400/2000/4000 + no etiquetadas | 224x224 | no disponible en la informacion | other | Hugging Face (`phungthanhtu/rafdb-fer-adacm-*`) |
| Otros checkpoints del estudio | ResNet-18 | varia por semilla | 224x224 | no disponible en la informacion | other | Hugging Face (`phungthanhtu/rafdb-fer-checkpoints`) |

No se dispone de resultados de modelos de terceros ni de cifras comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 imagenes etiquetadas: el author indica que es mas debil en miedo, tristeza y neutral, las clases mas confundidas en el informe.
- Fiabilidad limitada para uso real; el propio autor pide uso exclusivo en investigacion sobre rostros alineados similares a RAF-DB.
- RAF-DB tiene licencia solo para investigacion no comercial; no debe usarse el checkpoint sobre personas reales en produccion.
- ECE de 0,303 indica una calibracion pobre; las probabilidades no deben interpretarse como confianzas fiables.
- No se documentan sesgos por demografia, genero, edad ni tono de piel.
- No hay cuantizaciones publicadas ni artefactos para despliegues ligeros.
- El repositorio ocupa 0,0 GB segun el listado, por lo que puede estar vacio o incompleto en el momento de la consulta.
- No se especifica la naturaleza exacta de la licencia "other"; hay que revisar terminos antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-100
- Otros presupuestos: `phungthanhtu/rafdb-fer-adacm-{100,400,2000,4000}`
- Todos los checkpoints del estudio: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Paper o articulo del metodo Ada-CM: no disponible en la informacion proporcionada
- Demo o repositorio adicional: no disponible en la informacion proporcionada
