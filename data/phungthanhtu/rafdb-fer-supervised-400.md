# phungthanhtu/rafdb-fer-supervised-400

## Resumen

`phungthanhtu/rafdb-fer-supervised-400` es un checkpoint de reconocimiento de expresiones faciales (FER) desarrollado por el usuario phungthanhtu, consistente en una ResNet-18 preentrenada en MS-Celeb-1M y ajustada de forma puramente supervisada sobre 400 imagenes etiquetadas del dataset RAF-DB. Forma parte de un estudio comparativo sobre aprendizaje semi-supervisado en el que se publican distintos presupuestos de etiquetas (100, 400, 2000 y 4000 imagenes) y varios checkpoints por semilla.

El modelo resuelve la clasificacion de una cara alineada en una de siete emociones basicas (sorpresa, miedo, asco, felicidad, tristeza, ira y neutral). Es relevante como control supervisado de referencia: permite medir la ganancia real de los metodos semi-supervisados frente a entrenar solo con etiquetas, con una precision de test del 70,80 % y un macro-F1 del 62,30 % cuando solo se dispone de 400 imagenes etiquetadas.

La arquitectura es una CNN clasica (ResNet-18) con entrada de 224x224, sin mecanismos de atencion ni decodificacion generativa. Su interes practico es acotado: sirve como linea base reproducible en investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN), preentrenada en MS-Celeb-1M, entrada 224x224 |
| Parametros totales | no disponible (ResNet-18 estandar, del orden de 11,7 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificador de imagenes) |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clase y metricas) |

## Arquitectura y entrenamiento

El backbone es una ResNet-18 preentrenada en MS-Celeb-1M y ajustada a 224x224 sobre el conjunto de entrenamiento de RAF-DB. El entrenamiento es exclusivamente supervisado con perdida de entropia cruzada, usando 400 imagenes etiquetadas; la model card menciona tambien 11.871 imagenes sin etiquetar del split de entrenamiento de RAF-DB, pero en este checkpoint no se emplean (es el control supervisado puro). La semilla es la 5.

Como aumento de datos durante el entrenamiento se usan random resized crops y RandAugment; en inferencia no se aplica ninguno. El preprocesado de inferencia consiste en redimensionar el lado corto a 224, convertir a tensor y normalizar con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225]. El repositorio incluye `model.py` con funciones `load()` y `predict()`, y `example.py` como demo de linea de comandos; no hay clases serializadas con pickle.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Entrada de imagen RGB de 224x224 con cara alineada, del mismo tipo que las imagenes de RAF-DB.
- Inferencia en modo eval mediante `model.load()` y `model.predict()`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.
- Salida limitada a etiqueta de clase y, segun la implementacion de `predict()`, probabilidades asociadas (no detallado en la model card).

## Casos de uso

- Linea base en investigacion semi-supervisada: sirve como control supervisado para comparar frente a los checkpoints `rafdb-fer-adacm-*` y medir la mejora atribuible al uso de datos sin etiquetar con el mismo backbone y presupuesto de 400 etiquetas.
- Reproduccion de experimentos: al publicarse todas las semillas en `phungthanhtu/rafdb-fer-checkpoints`, permite replicar la fila 400 del informe y calcular intervalos de confianza entre semillas.
- Estudio de calibracion: su ECE de 0,256 (10 bins) lo convierte en un caso de analisis de sobreconfianza en clasificadores entrenados con pocas etiquetas, util para evaluar tecnicas de calibracion (temperature scaling, etc.).
- Analisis de confusion entre clases: al ser mas debil en fear, sadness y neutral, permite estudiar que clases se confunden mas cuando el presupuesto de etiquetas es muy reducido.
- Prototipado academico de pipelines FER: integrable en scripts de investigacion que necesiten un clasificador de 7 emociones sobre caras alineadas sin depender de modelos grandes.
- Evaluacion comparativa de aumentos de datos: dado que el entrenamiento usa random resized crops y RandAugment, sirve para analizar el efecto de estos aumentos con solo 400 etiquetas.
- Docencia y demos: el script `example.py` permite ejecutar una demo de clasificacion sobre una imagen `face.jpg` con tres dependencias (torch, torchvision, pillow).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de test (test accuracy) | 70,80 % |
| Macro-F1 | 62,30 % |
| ECE (10 bins) | 0,256 |
| Presupuesto de etiquetas | 400 imagenes |
| Semilla | 5 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; solo se indican las metricas propias del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de una ResNet-18 (del orden de 11,7 M de parametros, no confirmado en la model card) cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta actual (RTX 3060, RTX 4090, etc.), aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: inferencia directa con PyTorch mediante `model.load()` y `model.predict()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Etiquetas | Precision de test | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `phungthanhtu/rafdb-fer-supervised-400` | ResNet-18 | 400 | 70,80 % | 62,30 % | other (RAF-DB, solo investigacion) | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-100` | ResNet-18 | 100 | no disponible | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-2000` | ResNet-18 | 2000 | no disponible | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-supervised-4000` | ResNet-18 | 4000 | no disponible | no disponible | other | Hugging Face |
| `phungthanhtu/rafdb-fer-adacm-400` | ResNet-18 | 400 (semi-supervisado) | no disponible | no disponible | other | Hugging Face |

Los modelos comparables directos son los propios checkpoints del mismo autor con distintos presupuestos de etiquetas y el metodo semi-supervisado AdaCM; las metricas de esos otros checkpoints no aparecen en la informacion proporcionada. No se dispone de comparativas con modelos FER externos.

## Limitaciones y advertencias

- Entrenado con solo 400 imagenes etiquetadas: la model card indica que es mas debil en fear, sadness y neutral, las clases mas confundidas en el informe.
- ECE de 0,256 (10 bins): indica una calibracion pobre, con riesgo de probabilidades sobreconfiadas; conviene calibrar antes de usar las salidas como confianza.
- Uso previsto unicamente en investigacion sobre caras alineadas similares a RAF-DB; la model card advierte explicitamente de no usarlo en produccion sobre personas.
- Licencia `other` sujeta a las restricciones de RAF-DB, que es solo para investigacion no comercial; no se permite uso comercial del checkpoint.
- No hay datos sobre sesgos demograficos, de genero, edad o etnia en la informacion disponible.
- No se especifica el comportamiento con caras no alineadas, baja resolucion, oclusiones o iluminacion adversa.
- No se proporcionan datos de cuantizacion ni de despliegue fuera de PyTorch.
- El repositorio tiene un tamano de 0.0 GB reportado y 0 descargas/0 likes, lo que sugiere que el artefacto puede no estar completo o no haber sido validado por terceros.
- La model card incluye un fragmento de codigo de ejemplo que referencia `phungthanhtu/rafdb-fer-adacm-400` en lugar del propio checkpoint supervisado; conviene verificar el identificador correcto al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-400
- Checkpoints del estudio (mencionado en la model card): https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Otros presupuestos: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-100 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-2000 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-4000
- Variante semi-supervisada AdaCM: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-400
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
