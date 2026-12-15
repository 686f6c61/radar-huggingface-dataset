# TriPrism/PrismMed

## Resumen

PrismMed (Five-Finding v1) es un prototipo de investigacion de clasificacion de imagenes radiograficas de torax desarrollado por TriPrism. Se basa en una red convolucional DenseNet121 de torchvision, adaptada a una tarea de clasificacion multi-etiqueta con cinco salidas independientes (atelectasia, cardiomegalia, derrame, nodulo y masa) mediante funciones de activacion sigmoide. El modelo se entrena sobre el conjunto de datos publico NIH ChestX-ray14 y acepta imagenes RGB de 224 x 224 pixeles.

El modelo es relevante como ejemplo reproducible y ligero (repositorio de 0,1 GB) de un pipeline de clasificacion medica multi-etiqueta con arquitectura estandar, licencia Apache 2.0 y pesos en PyTorch. No obstante, el propio autor lo etiqueta explicitamente como prototipo de investigacion no validado clinicamente, por lo que su interes es academico y experimental, no clinico ni de produccion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch, torchvision) |
| Entrada | Imagen RGB 224 x 224 |
| Salida | 5 puntuaciones sigmoide (multi-etiqueta) |
| Tamano del repositorio | 0,1 GB |
| Tarea (pipeline) | image-classification |

## Arquitectura y entrenamiento

El modelo emplea DenseNet121, una red convolucional con conexiones densas entre capas, implementada a traves de torchvision. La cabeza de clasificacion se sustituye por cinco salidas con activacion sigmoide para permitir que una misma radiografia reciba varias etiquetas positivas simultaneamente. Las cinco clases objetivo son Atelectasis, Cardiomegaly, Effusion, Nodule y Mass.

El entrenamiento se realizo sobre el dataset NIH ChestX-ray14 durante 4 epocas, con la mejor epoca en la numero 3. La evaluacion se llevo a cabo sobre 6.000 imagenes del split oficial de test de NIH. No se especifican en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset, ni si se aplicaron tecnicas de aumento de datos, balanceo de clases o ajuste fino diferencial. Tampoco se documenta el uso de tecnicas como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion multi-etiqueta de radiografias de torax en cinco hallazgos: atelectasia, cardiomegalia, derrame, nodulo y masa.
- Salida de puntuaciones sigmoide independientes por clase, permitiendo predicciones positivas simultaneas.
- Procesamiento de imagenes RGB de 224 x 224 pixeles.
- Inferencia sobre lotes (el autor reporta una salida de forma (6000, 5) en la evaluacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Docencia e investigacion en vision medica: el modelo sirve como referencia reproducible para estudiar pipelines de clasificacion multi-etiqueta con DenseNet121 sobre NIH ChestX-ray14, comparando curvas AUC y AP por clase.
- Prototipado de sistemas de triaje experimental: en un entorno de laboratorio, se puede integrar como componente de un pipeline de investigacion para analizar como se comportan las puntuaciones sigmoide en distintos umbrales operativos (por ejemplo, 0,55 para atelectasia o 0,94 para cardiomegalia).
- Evaluacion de tecnicas de calibracion y umbralizacion: al disponer de metricas por clase (AUC, AP, precision, recall, F1 y umbral), es util para estudiar el impacto del ajuste de umbrales en problemas con clases desbalanceadas.
- Benchmarking de arquitecturas ligeras: con 0,1 GB de repositorio, permite comparar DenseNet121 frente a otras CNN o Vision Transformers en tareas de radiografia de torax en entornos con recursos limitados.
- Analisis de sesgo y robustez en datasets medicos: el modelo puede emplearse para estudiar el comportamiento frente a subgrupos del dataset NIH y detectar posibles sesgos de etiquetado o de adquisicion.
- Base para experimentos de transferencia: los pesos pueden servir como punto de partida para fine-tuning en conjuntos de datos mas pequenos o en tareas relacionadas, siempre en contexto de investigacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 6.000 imagenes del split oficial de test de NIH ChestX-ray14:

| Hallazgo | AUC | AP | Accuracy | Precision | Recall | F1 | Umbral |
|---|---|---|---|---|---|---|---|
| Atelectasis | 0,7346 | 0,3162 | 0,7553 | 0,2861 | 0,5299 | 0,3716 | 0,55 |
| Cardiomegaly | 0,8959 | 0,4130 | 0,9525 | 0,4703 | 0,3480 | 0,4000 | 0,94 |
| Effusion | 0,8016 | 0,4636 | 0,7613 | 0,4128 | 0,6566 | 0,5069 | 0,73 |
| Nodule | 0,7237 | 0,1788 | 0,8460 | 0,1760 | 0,3718 | 0,2389 | 0,68 |
| Mass | 0,7790 | 0,2434 | 0,8855 | 0,2748 | 0,4000 | 0,3258 | 0,81 |
| Macro promedio | 0,7870 | no disponible | no disponible | no disponible | no disponible | 0,3686 | no disponible |

Mejor AUC macro de validacion: 0,8244 (epoca 3). El autor advierte que estas metricas son especificas del dataset y no constituyen rendimiento diagnostico clinico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; DenseNet121 en precision FP32 con entrada 224 x 224 suele requerir del orden de 1-2 GB de VRAM, aunque el autor no lo documenta.
- GPU recomendadas: no disponible. Al ser un modelo ligero, es compatible con GPU consumer (RTX 3060, RTX 4090) y con GPU de datacenter (A100, H100) sin problemas esperados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: inferencia directa con PyTorch y torchvision; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia cualitativa, el modelo se posiciona frente a otros clasificadores de NIH ChestX-ray14 basados en CNN (por ejemplo, DenseNet121 de CheXNet o variantes con ResNet), pero no se dispone de datos comparativos oficiales en la informacion proporcionada.

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismMed | DenseNet121 | no disponible | no aplica | Macro AUC 0,7870 en test | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado clinicamente: el autor indica explicitamente que el modelo no debe usarse para diagnosticar, triar ni tomar decisiones medicas.
- No evaluado en flujo clinico real: las metricas proceden de un split de investigacion, no de un entorno hospitalario.
- Las salidas son puntuaciones del modelo, no probabilidades clinicas calibradas; los umbrales (0,55 a 0,94) se seleccionaron en validacion y no son cortes medicos universales.
- Riesgo de alucinacion y falsos positivos: la precision por clase es baja (entre 0,1760 y 0,4703), lo que implica una proporcion elevada de falsos positivos en varias clases.
- Desbalanceo de clases: el AP bajo en Nodule (0,1788) y Mass (0,2434) sugiere dificultad con clases poco frecuentes.
- Entrenamiento corto (4 epocas) y sin documentacion de estrategias de aumento, balanceo o calibracion.
- Sesgos potenciales derivados del dataset NIH ChestX-ray14 (composicion demografica, sesgos de adquisicion y etiquetado), no analizados en la informacion disponible.
- Limitaciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a fines educativos y experimentales por motivos de seguridad clinica.
- No dispone de soporte multilingue ni de texto; es exclusivamente un clasificador de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/TriPrism/PrismMed
- Dataset: https://huggingface.co/datasets/timm/nih-chest-xray-14
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
