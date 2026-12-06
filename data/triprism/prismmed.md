# TriPrism/PrismMed

## Resumen

PrismMed es un prototipo de investigacion de clasificacion multietiqueta de radiografias de torax desarrollado por TriPrism. Se basa en una red convolucional DenseNet121 preentrenada (via torchvision) y ajustada sobre el conjunto de datos publico NIH ChestX-ray14. El modelo predice cinco hallazgos toracicos simultaneos: atelectasia, cardiomegalia, derrame pleural, nodulo y masa. No es un modelo de lenguaje ni un sistema multimodal: es un clasificador de imagen pura que recibe una radiografia RGB de 224 x 224 y devuelve cinco puntuaciones sigmoides independientes.

El modelo se entrenó durante solo 4 epocas (mejor epoca: la 3) y se evaluó sobre 6.000 imagenes del split de test oficial de NIH, obteniendo un macro AUC de 0,7870 y un macro F1 de 0,3686. El autor lo etiqueta explicitamente como prototipo de investigacion no validado clinicamente, por lo que su relevancia es exclusivamente academica y experimental, no clinica.

El repositorio es muy pequeno (0,1 GB) y la licencia Apache 2.0 permite reutilizacion, pero el modelo no debe emplearse bajo ninguna circunstancia para diagnostico, triaje ni decisiones medicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (CNN, torchvision) |
| Parametros totales | no disponible (DenseNet121 estandar, ~8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo PyTorch, 0,1 GB) |

## Arquitectura y entrenamiento

PrismMed utiliza una DenseNet121 estandar de torchvision como extractor de caracteristicas, con una cabeza de clasificacion de cinco salidas sigmoides independientes (una por hallazgo), lo que permite predicciones multietiqueta sobre una misma imagen. La entrada es una radiografia de torax en formato RGB de 224 x 224 pixeles.

El entrenamiento se realizo sobre NIH ChestX-ray14 durante 4 epocas, seleccionando la epoca 3 como mejor modelo segun macro AUC de validacion (0,8244). No se documenta en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo aumento de datos, balanceo de clases o tecnicas de regularizacion adicionales. Tampoco se especifica el optimizador, la tasa de aprendizaje ni el tamano de lote. No se menciona RLHF, DPO ni ninguna innovacion tecnica destacable mas alla del ajuste fino supervisado estandar.

## Capacidades

- Clasificacion multietiqueta de radiografias de torax en cinco hallazgos: atelectasia, cardiomegalia, derrame pleural, nodulo y masa.
- Salida de cinco puntuaciones sigmoides independientes por imagen, permitiendo multiples positivos simultaneos.
- Procesamiento de imagenes de entrada de 224 x 224 RGB.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.
- No genera texto: es exclusivamente un clasificador de imagen.

## Casos de uso

- Investigacion academica en clasificacion de radiografias de torax: el modelo sirve como linea base reproducible para experimentos sobre NIH ChestX-ray14, permitiendo comparar tecnicas de aumento de datos o balanceo de clases frente a un punto de partida documentado.
- Docencia en vision por computador medica: util para ilustrar el flujo completo de ajuste fino de una CNN preentrenada sobre un dataset medico publico, incluyendo la interpretacion de metricas como AUC y AP en contextos multietiqueta.
- Experimentos de evaluacion de calibracion: dado que el autor advierte que las salidas no son probabilidades clinicas calibradas, el modelo es util para estudiar tecnicas de calibracion (Platt scaling, temperature scaling) sobre clasificadores medicos.
- Analisis de sensibilidad a umbrales: los umbrales de operacion documentados por hallazgo (0,55 a 0,94) permiten investigar el compromiso precision-recall en escenarios de clases desbalanceadas.
- Reproduccion de resultados: con 6.000 imagenes de test y metricas detalladas por hallazgo, sirve para validar pipelines de inferencia y comprobar la reproducibilidad de las cifras reportadas.
- Estudio de limitaciones de datasets publicos: el bajo macro F1 (0,3686) y la variabilidad entre hallazgos (AUC de 0,7237 en nodulo frente a 0,8959 en cardiomegalia) lo convierten en un caso practico para analizar el impacto de etiquetas ruidosas y desbalanceo en NIH ChestX-ray14.

## Benchmarks y rendimiento

Resultados sobre 6.000 imagenes del split de test oficial de NIH ChestX-ray14:

| Hallazgo | AUC | AP | Accuracy | Precision | Recall | F1 | Umbral |
|---|---|---|---|---|---|---|---|
| Atelectasis | 0,7346 | 0,3162 | 0,7553 | 0,2861 | 0,5299 | 0,3716 | 0,55 |
| Cardiomegaly | 0,8959 | 0,4130 | 0,9525 | 0,4703 | 0,3480 | 0,4000 | 0,94 |
| Effusion | 0,8016 | 0,4636 | 0,7613 | 0,4128 | 0,6566 | 0,5069 | 0,73 |
| Nodule | 0,7237 | 0,1788 | 0,8460 | 0,1760 | 0,3718 | 0,2389 | 0,68 |
| Mass | 0,7790 | 0,2434 | 0,8855 | 0,2748 | 0,4000 | 0,3258 | 0,81 |
| Macro promedio | 0,7870 | no disponible | no disponible | no disponible | no disponible | 0,3686 | no disponible |

Mejor macro AUC de validacion: 0,8244 (epoca 3). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para DenseNet121 a 224 x 224 en precision FP32 (modelo de ~8 M de parametros).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime tras exportacion, o integracion en pipelines de torchvision. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Macro AUC (NIH test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismMed | DenseNet121 | no disponible (~8 M) | 224 x 224 RGB | 0,7870 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo no validado clinicamente: no debe usarse para diagnostico, triaje ni ninguna decision medica. El propio autor lo etiqueta como prototipo de investigacion.
- Las salidas son puntuaciones del modelo, no probabilidades clinicas calibradas.
- Los umbrales de operacion fueron seleccionados en validacion y no son puntos de corte medicos universales.
- Rendimiento modesto: macro F1 de 0,3686 y AP baja en nodulo (0,1788) y masa (0,2434), lo que refleja dificultad con clases poco frecuentes.
- Entrenamiento muy corto (4 epocas), lo que sugiere posible infraajuste o falta de exploracion de hiperparametros.
- Sesgos potenciales derivados de NIH ChestX-ray14: dataset con etiquetas extraidas de informes mediante NLP, lo que introduce ruido y posibles sesgos demograficos y de adquisicion.
- Sin informacion sobre composicion del dataset, balanceo de clases ni tecnicas de mitigacion de sesgos.
- Licencia Apache 2.0 permite uso comercial del codigo y pesos, pero ello no exime de las responsabilidades regulatorias en el ambito medico.
- No apto para produccion clinica bajo ninguna circunstancia.

## Enlaces

- Hugging Face: https://huggingface.co/TriPrism/PrismMed
- Dataset NIH ChestX-ray14 (referencia): https://nihcc.app.box.com/v/ChestXray-NIHCC
- Dataset en Hugging Face (timm/nih-chest-xray-14): https://huggingface.co/datasets/timm/nih-chest-xray-14
- DenseNet121 en torchvision: https://pytorch.org/vision/stable/models/densenet.html
