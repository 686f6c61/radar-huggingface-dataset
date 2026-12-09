# TheRealDude002/crop-disease-detector-dinov2s

## Resumen

crop-disease-detector-dinov2s es un clasificador de imagenes de enfermedades de cultivos publicado por el usuario TheRealDude002 en Hugging Face. Combina un backbone DINOv2-small congelado (`vit_small_patch14_dinov2.lvd142m`, embeddings de 384 dimensiones) con una cabeza lineal entrenada por el autor, seguida de temperature scaling y softmax, todo exportado como un unico grafo ONNX de 82,7 MB. Cubre 38 clases de enfermedad/sano repartidas en 14 cultivos, derivadas del dataset PlantVillage.

El modelo resuelve una tarea acotada de vision por computador: clasificacion de imagenes de hojas en una de 38 categorias. Su interes practico esta en la documentacion honesta del autor sobre la brecha entre laboratorio y campo: obtiene un 98,7 % de accuracy en el test de PlantVillage (imagenes de laboratorio) pero solo un 37,3 % en el test de PlantDoc (imagenes de campo), con intervalos de confianza del 95 % calculados por bootstrap agrupado a nivel de hoja.

Es relevante ahora como ejemplo de evaluacion rigurosa en modelos pequenos de dominio especifico: separacion agrupada por hoja para evitar fuga de datos, seleccion de la cabeza en un conjunto de validacion de campo distinto del test bloqueado, calibracion de probabilidades y prediccion selectiva con umbrales de abstención. No es un modelo de proposito general ni un LLM: es un clasificador de imagenes ONNX sin capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small, `vit_small_patch14_dinov2.lvd142m`) congelado + cabeza lineal + temperature scaling + softmax, exportado a ONNX |
| Parametros totales | no disponible (backbone ViT-small, aproximadamente 22 M; cabeza lineal de 384 a 38 clases) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico grafo ONNX de 82,7 MB) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`); adicionalmente `head.pt` y `artifacts/meta.json` en el repositorio |

## Arquitectura y entrenamiento

El modelo usa un backbone DINOv2-small preentrenado (`vit_small_patch14_dinov2.lvd142m`) mantenido congelado, del que se extraen embeddings de 384 dimensiones. Sobre esos embeddings se entrena una cabeza lineal con weight decay de 1e-4, a la que se aplica temperature scaling y softmax. Todo el pipeline se exporta como un unico grafo ONNX. El repositorio incluye `artifacts/meta.json` con las clases, la temperatura y los umbrales de abstención, ademas de `head.pt`.

El entrenamiento se realizo exclusivamente sobre el split de train de PlantVillage, con una vista de recorte central y una vista aumentada de tipo campo por imagen. El split es agrupado por hoja (leaf-grouped): no se comparte ninguna hoja entre train y test, y se descartaron 56 imagenes de test por esta restriccion. La cabeza se selecciono sobre el train de PlantDoc (conjunto de seleccion de tipo campo) y no sobre los conjuntos de test bloqueados. La temperatura desplegada (0,326) se ajusto sobre datos de tipo campo (PlantDoc train).

## Capacidades

- Clasificacion de imagenes de hojas en 38 clases de enfermedad o estado sano, repartidas en 14 cultivos.
- Salida de probabilidades calibradas mediante temperature scaling (ECE de 0,084 en campo; 0,016 en laboratorio con temperatura ajustada a laboratorio).
- Prediccion selectiva: reglas de abstención configurables mediante umbrales en `meta.json`.
- Extraccion de embeddings de 384 dimensiones con el backbone DINOv2-small (utilizable para tareas derivadas).
- Inferencia via ONNX Runtime en CPU o GPU, sin dependencias de frameworks de deep learning pesados.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Triaje de fotos de laboratorio: clasificacion de imagenes controladas de hojas para catalogacion de datasets o control de calidad de colecciones fitopatologicas, donde el modelo alcanza un 98,7 % de accuracy con ECE de 0,016 usando temperatura ajustada a laboratorio.
- Asistencia al diagnostico en campo con cultivo preseleccionado: si la aplicacion obliga al usuario a indicar el cultivo, el modelo acepta el 29,2 % de las fotos de campo con un 82,6 % de accuracy, lo que permite derivar solo los casos de alta confianza a un especialista.
- Prefiltrado en aplicaciones moviles: el grafo ONNX de 82,7 MB se ejecuta en dispositivos con ONNX Runtime, permitiendo descartar imagenes no informativas antes de enviarlas a un servicio remoto.
- Etiquetado asistido de nuevos datasets: uso de las predicciones y probabilidades como punto de partida para anotacion humana, con abstención en los casos de baja confianza.
- Investigacion sobre calibracion y prediccion selectiva: el repositorio documenta temperaturas, ECE y umbrales de abstención, lo que lo convierte en una referencia reproducible para estudiar la brecha laboratorio-campo.
- Deteccion de confusiones sistematicas: las confusiones documentadas (por ejemplo, roya comun del maiz confundida con tizon norteño, o mildiu temprano del tomate con mildiu tardio) permiten disenar reglas de negocio o revisiones especificas por par de clases.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test bloqueados, puntuados una sola vez, con intervalos de confianza del 95 % por bootstrap agrupado a nivel de hoja:

| Conjunto | Metrica | Valor | IC 95 % |
|---|---|---|---|
| PlantVillage test (laboratorio, n=10.653, 4.227 hojas) | accuracy | 0,987 | 0,984-0,990 |
| | macro-F1 | 0,983 | 0,978-0,987 |
| | ECE con temperatura ajustada a laboratorio (temperatura desplegada: 0,326) | 0,016 | no disponible |
| PlantDoc test (campo, n=236, 27 clases) | accuracy (38 clases) | 0,373 | 0,314-0,432 |
| | top-3 accuracy | 0,678 | 0,619-0,737 |
| | accuracy con cultivo conocido | 0,555 | 0,496-0,619 |
| | azar con cultivo conocido | 0,360 | no disponible |
| | macro-F1 | 0,362 | no disponible |
| | ECE | 0,084 | no disponible |

Prediccion selectiva en PlantDoc test: con las 38 clases, el umbral elegido acepta el 0,4 % de las fotos y ninguna es correcta. Con el cultivo seleccionado, acepta el 29,2 % de las fotos con un 82,6 % de accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; el grafo ONNX ocupa 82,7 MB y el backbone ViT-small es ligero.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona igualmente en CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) e incluso en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en aplicaciones moviles o web mediante ONNX Runtime Web/Mobile.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en campo | Licencia | Formato |
|---|---|---|---|---|---|
| crop-disease-detector-dinov2s | ViT-small (~22 M) + cabeza lineal | 38 clases, 14 cultivos | 0,373 (PlantDoc) | no disponible | ONNX |
| Clasificadores PlantVillage tipicos (ResNet/MobileNet) | variable | 38 clases PlantVillage | no disponible | variable | PyTorch/ONNX |
| Modelos de vision generalistas (p. ej. CLIP) | cientos de millones | zero-shot generico | no disponible | variable | safetensors/ONNX |

No se dispone de datos comparativos publicados para alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Gran brecha laboratorio-campo: 98,7 % en laboratorio frente a 37,3 % en campo. El numero de laboratorio no debe interpretarse como rendimiento en campo.
- El test de PlantDoc es pequeno (236 imagenes), por lo que los intervalos en campo son amplios.
- Confusiones frecuentes en campo: roya comun del maiz hacia tizon norteño, mildiu temprano del tomate hacia mildiu tardio, mildiu temprano de la patata hacia mildiu tardio del tomate, fresa sana hacia frambuesa sana.
- Mancha bacteriana y moho de la hoja del tomate obtienen recall cero en el conjunto de campo.
- Solo 38 clases: cultivos o enfermedades no vistos se fuerzan a la clase mas cercana.
- La temperatura desplegada esta ajustada a datos de tipo campo, por lo que en fotos limpias de laboratorio el modelo es poco confiado (ECE de laboratorio de 0,326 con la temperatura desplegada frente a 0,016 con una ajustada a laboratorio).
- La regla de abstención solo es util cuando el usuario selecciona el cultivo; la aplicacion deberia exigirlo o solicitarlo de forma destacada.
- En la validacion cruzada agrupada, `Raspberry___healthy` solo tiene 2 `cv_group`, por lo que en un pliegue no tiene imagenes de entrenamiento; las cifras de ese pliegue son ligeramente pesimistas y el test `tests/test_splits.py::test_grouped_cv_folds_do_not_share_groups` falla de forma intencionada.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion en el sentido de clasificacion forzada: el modelo siempre asigna una de las 38 clases salvo que se aplique la regla de abstención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheRealDude002/crop-disease-detector-dinov2s
- Backbone DINOv2-small (`vit_small_patch14_dinov2.lvd142m`): https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Dataset PlantVillage: no disponible enlace directo en la informacion proporcionada
- Dataset PlantDoc: no disponible enlace directo en la informacion proporcionada
