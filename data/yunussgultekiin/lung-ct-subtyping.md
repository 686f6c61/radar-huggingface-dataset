# yunussgultekiin/lung-ct-subtyping

## Resumen

El modelo `yunussgultekiin/lung-ct-subtyping` es un clasificador de imagenes de tomografia computarizada (TC) de pulmon, construido mediante fine-tuning de EfficientNet-B0 sobre el dataset `Kabil007/LungCancer4Types`. Distingue cuatro categorias: `adenocarcinoma`, `large.cell.carcinoma`, `normal` y `squamous.cell.carcinoma`. Lo desarrolla el usuario de Hugging Face yunussgultekiin como proyecto de investigacion, no como producto clinico.

Su relevancia no reside tanto en la arquitectura (un EfficientNet-B0 estandar preentrenado en ImageNet) como en la metodologia de preparacion de datos: el autor audita el dataset original, detecta duplicados masivos en la clase `normal` y fuga de informacion entre particiones, deduplica a 824 imagenes unicas y reconstruye particiones agrupadas por cluster de duplicados. Sobre esa base entrena con fine-tuning en dos etapas y validacion cruzada de 5 folds agrupada, obteniendo 0,9333 de accuracy y 0,8863 de macro F1 en un conjunto de test reservado de 165 imagenes.

El modelo es de proposito muy acotado: clasificacion de imagen medica en cuatro clases, con entrada RGB de 224x224. No es un modelo de lenguaje, no genera texto, no soporta tool calling ni razonamiento multi-paso. Su interes para desarrolladores e investigadores es como referencia de buenas practicas de auditoria de datasets medicos pequenos y de evaluacion libre de fuga, mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (torchvision), backbone preentrenado en ImageNet con cabeza `Dropout -> Linear(num_classes)` |
| Parametros totales | no disponible (EfficientNet-B0 tiene aproximadamente 5,3 millones, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagen) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria pytorch; el repositorio figura como 0.0 GB, sin pesos publicados visibles) |

## Arquitectura y entrenamiento

La arquitectura es un EfficientNet-B0 de torchvision, preentrenado en ImageNet, con la cabeza de clasificacion reconstruida como `Dropout` seguido de `Linear(num_classes)` para las cuatro clases. La entrada es de 224x224 RGB normalizada con media y desviacion tipica estandar de ImageNet. El aumento de datos en entrenamiento es deliberadamente suave dado el dominio medico: volteo horizontal aleatorio, rotacion de mas o menos 10 grados, traslacion y escala afines de mas o menos 5 por ciento y 90-110 por ciento, y jitter de brillo y contraste de mas o menos 15 por ciento. No se aplica volteo vertical ni cutout, para no ocultar regiones diagnosticas.

El entrenamiento sigue un esquema de fine-tuning en dos etapas con tasas de aprendizaje discriminativas: la etapa 1 congela el backbone y entrena solo la cabeza; la etapa 2 descongela toda la red con una tasa menor para el backbone y mayor para la cabeza. El scheduler por defecto es warmup con decaimiento coseno, con opcion de `ReduceLROnPlateau` o tasa constante. La validacion cruzada de 5 folds entrena cinco modelos independientes desde pesos ImageNet frescos, agrupando por identificador de cluster de duplicados (no existe agrupacion por paciente porque el dataset no contiene identificadores de paciente ni de estudio). El conjunto de test reservado se evalua una sola vez.

El trabajo de datos es el componente tecnico mas destacable: la auditoria con MD5 y hash perceptual (`imagehash.phash`) revelo que solo 49 de los 215 archivos de la clase `normal` eran imagenes distintas (duplicacion de 4,39x), que el 85 por ciento de las imagenes `normal` del test original eran copias exactas o casi exactas de train/valid, y que una imagen aparecia etiquetada a la vez como `large.cell.carcinoma` y `squamous.cell.carcinoma` (ambas copias excluidas). Tras deduplicar quedan 824 imagenes unicas: 165 en test reservado y 659 en el pool de desarrollo para los 5 folds.

## Capacidades

- Clasificacion de imagenes de TC de pulmon en cuatro clases: `adenocarcinoma`, `large.cell.carcinoma`, `normal` y `squamous.cell.carcinoma`.
- Salida de probabilidades por clase mediante la cabeza lineal (clasificacion multiclase estandar).
- Procesamiento de imagenes RGB de 224x224 con normalizacion ImageNet.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Investigacion en clasificacion de subtipos de cancer de pulmon: el modelo sirve como linea base reproducible para comparar tecnicas de aumento de datos, schedulers o backbones en un dataset publico pequeno, con particiones libres de fuga ya definidas.
- Docencia en auditoria de datasets medicos: el pipeline `audit-data` ilustra como detectar duplicados y fuga entre particiones con hashing exacto y perceptual, un caso practico para cursos de ML aplicado a salud.
- Prototipado de pipelines de vision medica: el script unico `run.sh` encadena auditoria, particiones, validacion cruzada, entrenamiento final y evaluacion, y sirve como plantilla de referencia para proyectos similares.
- Estudio de transferencia de aprendizaje con pocos datos: con solo 824 imagenes unicas, el esquema de dos etapas con tasas discriminativas es un ejemplo concreto de fine-tuning eficiente sobre EfficientNet-B0.
- Evaluacion de tecnicas de deduplicacion: investigadores pueden reutilizar los clusters de duplicados y el par con etiquetas cruzadas para medir el impacto de la limpieza de datos en metricas de test.
- Referencia de despliegue ligero: al ser EfficientNet-B0 (unos 5 millones de parametros), es adecuado para experimentar con inferencia en CPU o GPU de consumo dentro de entornos de investigacion, nunca en decision clinica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test reservado, 165 imagenes) | 0,9333 |
| Macro F1 (test reservado) | 0,8863 |

No se han publicado en la informacion disponible resultados desglosados por clase, matrices de confusion ni comparaciones con otros modelos sobre el mismo conjunto de test. Las metricas de validacion cruzada de 5 folds no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. EfficientNet-B0 en FP32 ocupa del orden de decenas de MB de pesos; la VRAM total depende del tamano de lote y de la resolucion de entrada (224x224). No se han publicado cifras exactas.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060 o superior sobra para inferencia. Para entrenamiento, una RTX 4090 o una A100 aceleran los 5 folds, pero el modelo es pequeno y cabe en GPUs de consumo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos unos pocos GB de VRAM, e incluso en CPU para inferencia individual.
- Opciones de despliegue: al ser un modelo PyTorch de torchvision, se puede servir con TorchServe, FastAPI mas PyTorch, ONNX Runtime tras exportacion, o dentro de un pipeline de Hugging Face. No se mencionan integraciones con vLLM, llama.cpp ni Ollama (no aplican a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lung-ct-subtyping (este) | EfficientNet-B0 | no disponible (aprox. 5,3 M) | 224x224 RGB | 0,9333 accuracy / 0,8863 macro F1 en test propio | MIT | Hugging Face |
| EfficientNet-B0 ImageNet (base) | EfficientNet-B0 | aprox. 5,3 M | 224x224 RGB | No entrenado para subtipos de cancer de pulmon | Apache-2.0 (torchvision) | Amplia |
| Otros clasificadores sobre LungCancer4Types | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones publicadas con otros modelos sobre el mismo conjunto de test depurado, por lo que la comparativa cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor declara explicitamente que no es un dispositivo medico y que no debe usarse para diagnostico ni decisiones sanitarias.
- Dataset muy pequeno tras deduplicar (824 imagenes unicas), con riesgo alto de sobreajuste y de generalizacion limitada a otras fuentes, escaneres o protocolos de adquisicion.
- Sin agrupacion por paciente: el dataset carece de identificadores de paciente o estudio, por lo que la validacion cruzada agrupa por cluster de duplicados como aproximacion; puede persistir fuga residual no detectada.
- Sesgos desconocidos: no se documenta la procedencia demografica ni clinica de las imagenes, por lo que no se puede evaluar el sesgo poblacional.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero el modelo puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- El repositorio figura como 0.0 GB: no se confirma que los pesos entrenados esten publicados; verificar antes de intentar cargar el modelo.
- No hay informacion sobre cuantizacion, formato de pesos ni latencia, lo que dificulta planificar un despliegue.
- Restricciones de licencia: MIT permite uso comercial del codigo y pesos, pero el aviso de "solo investigacion" y la ausencia de validacion clinica desaconsejan cualquier uso en produccion sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunussgultekiin/lung-ct-subtyping
- Dataset de origen: https://huggingface.co/datasets/Kabil007/LungCancer4Types
- Repositorio torchvision (EfficientNet): https://github.com/pytorch/vision
- Paper de EfficientNet: https://arxiv.org/abs/1905.11946
- Paper de ULMFiT (receta de tasas discriminativas): https://arxiv.org/abs/1801.06146
- Libreria imagehash (hash perceptual): https://github.com/JohannesBuchner/imagehash
