# oldtensor/resnet18-legacy-gpu

## Resumen

resnet18-legacy-gpu es un repositorio alojado en Hugging Face por el usuario oldtensor que se presenta como una alternativa convolucional compacta para comparar configuraciones de inferencia en GPU antiguas. El propio autor declara en la model card que se trata de un "fixture" ficticio: no se ha entrenado ni publicado ningun modelo derivado, y el modelo de referencia real es microsoft/resnet-18, del que se indica como base.

Se trata, por tanto, de una ResNet-18, una red neuronal convolucional de 18 capas (17 de convolucion mas una capa fully connected) introducida originalmente en el paper "Deep Residual Learning for Image Recognition" (He et al., 2015). Su proposito es la clasificacion de imagenes en las 1000 clases de ImageNet, y su relevancia actual radica en ser un punto de partida ligero y bien conocido para tareas de vision por computador y para pruebas de infraestructura de inferencia.

La informacion disponible sobre este repositorio concreto es minima: no hay pipeline declarado, ni licencia especificada, ni idiomas, ni metricas publicadas. Cualquier uso en produccion deberia remitirse al repositorio upstream microsoft/resnet-18 y a su licencia y condiciones de acceso originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet-18), 18 capas |
| Parametros totales | no disponible en la informacion proporcionada (ResNet-18 estandar: ~11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-18: una red convolucional con conexiones residuales organizada en cuatro etapas de bloques basicos (dos convoluciones 3x3 por bloque), seguida de average pooling global y una capa fully connected de 1000 salidas. Las conexiones residuales permiten entrenar redes mas profundas mitigando el problema del gradiente desvaneciente, y el modelo estandar tiene aproximadamente 11,7 millones de parametros.

No hay informacion en la model card sobre el entrenamiento de este repositorio: el autor indica explicitamente que es un fixture ficticio y que no se entreno ni publico ningun modelo derivado. No se dispone de datos sobre tokens, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones de decodificacion, ya que no aplican a un modelo de vision de este tipo.

## Capacidades

- Clasificacion de imagenes en 1000 clases (ImageNet) segun la arquitectura ResNet-18 upstream.
- Extraccion de caracteristicas visuales (embeddings) para tareas downstream.
- Fine-tuning para clasificacion de imagenes en dominios especificos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.
- El repositorio concreto no declara pipeline ni pesos verificables; las capacidades reales deben confirmarse en el repositorio upstream.

## Casos de uso

- Clasificacion de imagenes en produccion: usar la ResNet-18 upstream como clasificador ligero de 1000 clases para catalogar imagenes en pipelines de moderacion o etiquetado, gracias a su bajo coste computacional.
- Extraccion de embeddings visuales: emplear las activaciones de las capas convolucionales como representaciones para busqueda por similitud o clustering de imagenes.
- Pruebas de infraestructura de inferencia: el proposito declarado del repositorio es comparar configuraciones de GPU antiguas, por lo que encaja como carga de trabajo de referencia en benchmarks de hardware.
- Fine-tuning en dominios verticales: ajustar el modelo con un dataset propio (por ejemplo, inspeccion industrial o clasificacion medica) partiendo de los pesos preentrenados.
- Deteccion de contenido en dispositivos con recursos limitados: su tamano reducido permite desplegarlo en GPUs de gama baja o en el borde.
- Educacion y prototipado: servir como ejemplo canonico de CNN residual para docencia o para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- Baseline en investigacion: usar sus metricas como referencia al comparar arquitecturas de vision mas recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio concreto. Para una ResNet-18 estandar en FP32, el modelo ocupa del orden de 45 MB de pesos, por lo que la VRAM necesaria es minima (por debajo de 1 GB incluyendo activaciones de un lote pequeno).
- GPU recomendadas: cualquier GPU moderna es suficiente; el repositorio esta orientado a comparar configuraciones de GPU antiguas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo de los ultimos anos.
- Opciones de despliegue: PyTorch, TorchScript, ONNX Runtime, TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18-legacy-gpu (este repositorio) | no disponible | Clasificacion de imagenes | no aplica | no disponible | Hugging Face (fixture) |
| microsoft/resnet-18 | ~11,7 M | Clasificacion de imagenes | no aplica | no disponible en la informacion | Hugging Face |
| ResNet-50 | ~25,6 M | Clasificacion de imagenes | no aplica | no disponible en la informacion | Amplia (varios hubs) |
| ViT-Base | ~86 M | Clasificacion de imagenes | no aplica | no disponible en la informacion | Amplia (varios hubs) |

Los datos de parametros de los modelos alternativos corresponden a las arquitecturas estandar publicadas; no se dispone de comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un fixture ficticio segun su propio autor: no contiene un modelo entrenado ni publicado, por lo que no debe usarse como fuente de pesos.
- No se especifica licencia; antes de cualquier uso comercial debe consultarse la licencia del modelo upstream microsoft/resnet-18.
- No hay informacion sobre sesgos del modelo; una ResNet-18 entrenada en ImageNet hereda los sesgos de ese dataset (clases desequilibradas, sesgos culturales y geograficos).
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitado a las 1000 clases de ImageNet salvo fine-tuning.
- No procesa texto ni soporta interacciones conversacionales.
- Para produccion, verificar la procedencia y la integridad de los pesos en el repositorio upstream, no en este fixture.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oldtensor/resnet18-legacy-gpu
- Modelo upstream: https://huggingface.co/microsoft/resnet-18
- Ficheros del modelo upstream: https://huggingface.co/microsoft/resnet-18/tree/main
