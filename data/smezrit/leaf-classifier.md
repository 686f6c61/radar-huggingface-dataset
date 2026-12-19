# smezrit/leaf-classifier

## Resumen

Leaf classifier es un modelo de clasificacion de imagenes basado en MobileNetV2, desarrollado por el usuario smezrit y publicado bajo licencia MIT. Su proposito es identificar hojas de judia (bean) a partir de fotografias, y esta explicitamente etiquetado como material de ensenanza ("teaching model"), no como herramienta para decisiones agricolas reales.

Se trata de la version v2 del modelo, reentrenada con aumento de datos orientado a condiciones de poca luz despues de que la precision cayese en fotografias otonales mas oscuras. El modelo tiene 2.261.827 parametros, un tamano de repositorio de 0,1 GB y se distribuye en formatos ONNX y safetensors, lo que facilita su despliegue en entornos ligeros de inferencia.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de clases ni la longitud de contexto (no aplica, al ser un modelo de vision). La model card solo reporta precision en fotos de prueba: 0,953 en verano y 0,914 con poca luz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red neuronal convolucional para clasificacion de imagenes) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional disenada para inferencia eficiente en dispositivos con recursos limitados. Con 2,26 millones de parametros, es un modelo muy compacto orientado a clasificacion de imagenes.

La model card indica que la version v2 se reentreno con "poor-light augmentation" (aumento de datos para poca luz) tras observar una caida de precision en fotografias mas oscuras de otono. No se especifica el numero de imagenes de entrenamiento, la composicion del dataset, el numero de clases ni si se aplicaron tecnicas de regularizacion o ajuste fino adicionales. Tampoco se documenta el proceso de validacion mas alla de las cifras de precision reportadas en fotos de prueba.

## Capacidades

- Clasificacion de imagenes de hojas de judia (bean leaf).
- Inferencia ligera apta para entornos con recursos limitados gracias a MobileNetV2.
- Exportacion a ONNX para despliegue en runtime multiplataforma.
- Pesos en safetensors para carga segura en frameworks de Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vision general mas alla de la clasificacion.

## Casos de uso

- Docencia y formacion en vision por computador: el modelo sirve como ejemplo practico de clasificacion de imagenes con una CNN ligera, ideal para talleres donde se ensena a entrenar, exportar a ONNX y desplegar modelos.
- Prototipado de aplicaciones agricolas: permite validar pipelines de captura y clasificacion de hojas en un entorno controlado antes de invertir en un modelo de produccion.
- Demostracion de aumento de datos: la version v2 ilustra el impacto del "poor-light augmentation" en la precision bajo condiciones de iluminacion adversas (0,914 frente a 0,953 en verano), util como caso de estudio.
- Inferencia en dispositivos de borde: con 2,26 millones de parametros y formato ONNX, puede ejecutarse en Raspberry Pi o moviles para pruebas de concepto de clasificacion en campo.
- Integracion en pipelines de CI/CD de vision: el modelo puede usarse como smoke test para verificar que un pipeline de preprocesado de imagenes produce salidas coherentes.
- Educacion sobre limitaciones de modelos: al estar etiquetado como "no para decisiones reales de cultivo", sirve para ensenar a documentar caveats y riesgos en model cards.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las precisiones en fotos de prueba reportadas en la model card:

| Conjunto de prueba | Precision |
|---|---|
| Fotos de verano | 0,953 |
| Fotos con poca luz | 0,914 |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,26 millones de parametros), y aun menor en ONNX o cuantizado.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en dispositivos de borde (Raspberry Pi, moviles) gracias a su tamano reducido.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite (previa conversion), PyTorch, y frameworks de inferencia ligeros compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia generica de la misma categoria (clasificadores de imagenes ligeros basados en MobileNetV2), podrian considerarse variantes estandar de MobileNetV2 de Keras o torchvision, pero no se han publicado comparativas directas con este modelo concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smezrit/leaf-classifier | 2.261.827 | no aplica | 0,953 verano / 0,914 poca luz | MIT | Hugging Face |
| MobileNetV2 estandar (referencia) | ~3,5 M | no aplica | no disponible | Apache 2.0 | Amplia |
| Alternativas especificas de clasificacion de hojas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que es un "teaching model, not for real crop decisions": no debe usarse para decisiones agricolas reales.
- Precision reducida en condiciones de poca luz (0,914 frente a 0,953 en verano), aunque la v2 mejora respecto a la v1 en ese escenario.
- No se documenta el numero de clases, la composicion del dataset ni la procedencia de las imagenes, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinacion de clasificacion: al ser un clasificador, puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en produccion agricola.
- No hay informacion sobre sesgos demograficos o geograficos del dataset de entrenamiento.
- Al ser un modelo de vision, no aplican limitaciones de idioma ni de contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/smezrit/leaf-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
