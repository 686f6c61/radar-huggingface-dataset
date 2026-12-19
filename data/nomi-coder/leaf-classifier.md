# Nomi-coder/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificacion de imagenes de hojas de judia (bean leaf) desarrollado por el usuario Nomi-coder y publicado bajo licencia MIT. Se trata de un clasificador basado en MobileNetV2, una arquitectura convolucional ligera disenada para inferencia en dispositivos con recursos limitados, con 2.261.827 parametros totales segun los metadatos del Hub. El modelo se distribuye en formatos ONNX y safetensors y esta etiquetado como material de ensenanza ("teaching"), no como herramienta para decisiones agricolas reales.

La version v2 fue reentrenada con aumento de datos para condiciones de poca luz despues de que la precision cayese en fotografias oscuras de otono. El autor reporta una precision de 0,922 en fotos de verano y 0,938 en condiciones de poca luz sobre su conjunto de prueba. Con 52 descargas y cero likes, es un modelo de nicho orientado a demostraciones educativas de clasificacion de imagenes en el ambito agricola.

Su relevancia es limitada fuera del contexto docente: sirve como ejemplo practico de fine-tuning de MobileNetV2, exportacion a ONNX y evaluacion bajo cambios de dominio (iluminacion estacional), pero no debe emplearse en produccion agricola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red neuronal convolucional) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una CNN con bloques residuales invertidos y convoluciones separables en profundidad, optimizada para inferencia de baja latencia en CPU y dispositivos moviles. El pipeline declarado en el Hub es `image-classification` y los tags incluyen `agriculture` y `teaching`.

El autor indica que la v2 se reentreno con "poor-light augmentation" tras una caida de precision en fotos oscuras de otono. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco se detalla si el entrenamiento partio de pesos preentrenados en ImageNet o de inicializacion aleatoria. No hay informacion sobre validacion cruzada ni sobre el tamano del conjunto de prueba que respalda las cifras de precision reportadas.

## Capacidades

- Clasificacion de imagenes de hojas de judia en categorias (el numero exacto de clases no esta disponible en la informacion proporcionada).
- Inferencia en formato ONNX, apta para despliegue en entornos con runtime ONNX (CPU, movil, edge).
- Pesos tambien en safetensors para carga con librerias de Python.
- Entrenado especificamente para robustez ante condiciones de poca luz (augmentation aplicada en v2).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de capacidades de vision mas alla de la clasificacion de imagen.

## Casos de uso

- Docencia en vision por computador: ejemplo practico para explicar fine-tuning de MobileNetV2, exportacion a ONNX y evaluacion de robustez ante cambios de iluminacion en un aula o taller.
- Prototipado de pipelines de clasificacion agricola: base para experimentar con preprocesado de imagenes, aumento de datos y comparacion de metricas antes de invertir en un modelo de produccion.
- Demostracion de despliegue en edge: al ser una CNN de 2,26 M de parametros en ONNX, permite ilustrar inferencia en Raspberry Pi o movil sin GPU.
- Estudio de deriva de dominio: el caso documentado (caida de precision en fotos de otono y mitigacion mediante augmentation) sirve como caso de estudio sobre data shift en vision.
- Integracion en notebooks educativos: carga sencilla desde el Hub con `transformers` o `onnxruntime` para ejercicios guiados.
- Evaluacion comparativa de arquitecturas ligeras: referencia de linea base frente a otros clasificadores moviles (MobileNetV3, EfficientNet-Lite) en tareas de clasificacion de hojas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las precisiones reportadas por el autor sobre su conjunto de prueba:

| Condicion | Precision |
|---|---|
| Fotos de verano | 0,922 |
| Poca luz | 0,938 |

No se han publicado resultados de benchmarks estandar (ImageNet, PlantVillage u otros) en la informacion disponible. No se especifica el tamano del conjunto de prueba ni la metrica exacta (accuracy top-1 u otra).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 para los 2,26 M de parametros, mas el buffer de activaciones de MobileNetV2 (tipicamente decenas de MB segun resolucion de entrada).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU moderna es suficiente.
- Cabe en GPU consumer y en dispositivos edge (Raspberry Pi, moviles) gracias al formato ONNX y al reducido numero de parametros.
- Opciones de despliegue: ONNX Runtime, `transformers` (via safetensors), y cualquier runtime compatible con ONNX. No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leaf-classifier (este) | 2,26 M | no aplica (vision) | 0,922 / 0,938 en test propio | MIT | Hugging Face (ONNX, safetensors) |
| MobileNetV2 estandar (ImageNet) | ~3,5 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Ampliamente disponible |
| EfficientNet-Lite0 | ~4,7 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Ampliamente disponible |

La comparativa con alternativas concretas de clasificacion de hojas de judia no esta disponible en la informacion proporcionada. Los datos de los modelos de referencia se incluyen solo como contexto de categoria y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- El propio autor advierte que es un "teaching model, not for real crop decisions": no debe usarse para diagnosticar enfermedades o tomar decisiones agricolas reales.
- Riesgo de alucinacion/clasificacion erronea: como todo clasificador, puede asignar etiquetas incorrectas con alta confianza; no se reportan curvas de calibracion ni matriz de confusion.
- Sesgo de dominio: entrenado con fotos de verano y condiciones de poca luz; el comportamiento ante otras condiciones (sombra dura, sobreexposicion, otras camaras) no esta documentado.
- Numero de clases y etiquetas no disponible en la informacion proporcionada.
- Sin datos sobre el conjunto de entrenamiento ni sobre posibles sesgos de muestreo.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor desaconseja explicitamente el uso en produccion agricola.
- Repo de tamano 0,0 GB y solo 52 descargas: ecosistema minimo, sin garantia de mantenimiento.
- No apto para tareas de texto, agentes ni razonamiento; es exclusivamente un clasificador de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/Nomi-coder/leaf-classifier
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
