# tysirai/CheXNet-DenseNet121-CXR

## Resumen

CheXNet-DenseNet121-CXR es una reconstrucción (rebuild) del modelo CheXNet publicado por TysirAI, una red DenseNet-121 entrenada para clasificación multilabel de 14 patologías en radiografías de tórax. El modelo original procede del artículo de Rajpurkar et al. (arXiv:1711.05225) y de la reimplementación de Weng, Zhuang, Tian y Liu (arnoweng/CheXNet), y aquí se redistribuye en el formato del ecosistema TysirAI con una interfaz estandarizada de entrada de imagen y salida de probabilidades por clase.

El modelo resuelve un problema clásico de visión por computador médica: detectar de forma simultánea hallazgos como atelectasia, cardiomegalia, derrame pleural, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia. Se entrenó sobre el dataset NIH ChestX-ray14 con una partición aleatoria 70/10/20, y declara un AUROC medio de 85,05 en el split de test.

Es relevante como referencia reproducible y ligera (DenseNet-121, sin datos de parámetros publicados en la ficha) para experimentos de clasificación de radiografías, aunque su licencia de pesos es desconocida y la partición de datos no es la oficial, lo que limita su uso como benchmark estricto o en producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas), clasificación multilabel |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Pesos: unknown; código: Apache-2.0; datos de entrenamiento: NIH Clinical Center terms |
| Formato de pesos | no disponible (los pesos no se publican en el repositorio; se reconstruyen a partir del archivo de los autores originales, con SHA-256 registrado en la card) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CheXNet: una DenseNet-121 preentrenada en ImageNet y adaptada a clasificación multilabel sobre radiografías de tórax. La salida es un tensor de probabilidades `Tensor(B, K)` con K clases correspondientes a los 14 hallazgos del dataset NIH ChestX-ray14. La inferencia aplica un test de diez recortes (ten-crop test) promediando las probabilidades de los diez recortes de cada imagen, tal como se describe en `model.py` del repositorio original.

El entrenamiento se realizó sobre `tysirai/NIH-ChestXray14-Cls` (split de train), con una partición aleatoria 70/10/20 de las imágenes según las etiquetas de arnoweng/CheXNet, no la partición oficial del dataset. No se documentan en la información disponible detalles sobre número de épocas, función de pérdida, aumentos de datos ni uso de técnicas de regularización. La fidelidad de la reconstrucción se verifica con un conjunto `fidelity` y tolerancias de `atol=1e-05` y `rtol=0` sobre la salida `multilabel:probs`.

## Capacidades

- Clasificación multilabel de 14 patologías torácicas en radiografías de tórax (atelectasia, cardiomegalia, consolidación, edema, derrame, enfisema, fibrosis, hernia, infiltración, masa, nódulo, engrosamiento pleural, neumonía, neumotórax).
- Salida de probabilidades por clase (`multilabel:probs`) apta para umbralización posterior o ranking.
- Inferencia por lotes (`Tensor(B, K)`) con entrada de imagen.
- Evaluación mediante AUROC por clase y AUROC medio.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen puro.
- No se documentan capacidades de visión general fuera de radiografía de tórax ni modos especiales (thinking, audio, vídeo).

## Casos de uso

- Triaje preliminar de radiografías en investigación: el modelo devuelve probabilidades por las 14 patologías, lo que permite priorizar estudios con alta probabilidad de hallazgos graves como neumotórax (AUROC 90,68) o cardiomegalia (AUROC 92,78) en flujos de revisión.
- Etiquetado asistido de datasets: usar las probabilidades como preetiquetas para acelerar la anotación de nuevas radiografías, con revisión humana posterior.
- Línea base en estudios de comparación: al ser una reconstrucción fiel de CheXNet con tolerancia 1e-05, sirve como referencia reproducible frente a modelos más recientes en tareas de clasificación CXR.
- Detección de hallazgos con alta prevalencia en cribado retrospectivo: clases como efusión (85,79) o enfisema (93,52) permiten construir filtros de cohortes para estudios epidemiológicos sobre datos NIH.
- Módulo de segunda opinión en pipelines de investigación clínica: integrado como componente de un sistema mayor que agregue otras modalidades, aportando una señal probabilística independiente por patología.
- Validación de pipelines de despliegue médico: por su tamaño reducido (DenseNet-121) y formato estandarizado TysirAI, es adecuado para probar infraestructura de inferencia de imagen médica antes de pasar a modelos mayores.
- Análisis de sensibilidad a umbrales: las probabilidades por clase permiten estudiar curvas ROC y elegir umbrales según el coste de falsos positivos y negativos en cada patología.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset NIH14, split test, revisión v1; no verificados):

| Metrica | Valor |
|---|---|
| AUROC medio | 85,05 |
| AUROC atelectasis | 81,40 |
| AUROC cardiomegaly | 92,78 |
| AUROC consolidation | 78,66 |
| AUROC edema | 87,00 |
| AUROC effusion | 85,79 |
| AUROC emphysema | 93,52 |
| AUROC fibrosis | 86,86 |
| AUROC hernia | 93,66 |
| AUROC infiltration | 74,01 |
| AUROC mass | 88,27 |
| AUROC nodule | 80,90 |
| AUROC pleural_thickening | 81,07 |
| AUROC pneumonia | 76,07 |
| AUROC pneumothorax | 90,68 |

Los mismos valores se reportan como media en el dataset `tysirai/Chest-X-ray-Leaderboard-results` (revisión 2026.2, run d15e4c85bcb03bb1). No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Al tratarse de una DenseNet-121, el requisito es bajo y cabe holgadamente en GPUs consumer, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. Cualquier GPU con soporte CUDA es suficiente en la práctica para una CNN de este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, aunque no se documenta el consumo exacto.
- Opciones de despliegue: el modelo se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/CheXNet-DenseNet121-CXR@v1")`). No se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | AUROC medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/CheXNet-DenseNet121-CXR | DenseNet-121 | no disponible | no aplica | 85,05 (NIH14 test, no verificado) | Pesos unknown; código Apache-2.0 | Hugging Face (reconstrucción, pesos no publicados en el repo) |
| CheXNet original (arnoweng/CheXNet) | DenseNet-121 | no disponible | no aplica | no disponible en la información proporcionada | Sin licencia | GitHub (código y pesos) |
| Otros clasificadores CXR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas (por ejemplo, modelos tipo TorchXRayVision o clasificadores basados en Vision Transformer); se indica como no disponible.

## Limitaciones y advertencias

- La partición de entrenamiento es aleatoria 70/10/20 y no la oficial del dataset NIH ChestX-ray14, por lo que imágenes del split de test oficial probablemente estén en los datos de entrenamiento. Los AUROC declarados no son comparables con los de la literatura que usa el split oficial.
- La licencia de los pesos es desconocida y el repositorio original (arnoweng/CheXNet) no tiene licencia; existe una consulta abierta al respecto (arnoweng/CheXNet#50). Esto impide asumir uso comercial sin aclaración legal.
- Los datos de entrenamiento están sujetos a los términos del NIH Clinical Center, que restringen su uso.
- Los pesos no se publican en el repositorio de Hugging Face: se reconstruyen a partir del archivo de los autores originales, verificado por SHA-256 en la card.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo por subgrupos (edad, sexo, etnia) ni calibración de probabilidades; en un modelo médico esto es una limitación relevante.
- No es un dispositivo médico ni está validado clínicamente; no debe usarse para diagnóstico sin supervisión profesional.
- La salida es probabilística por clase y requiere umbralización; no se documentan umbrales recomendados.
- El modelo solo acepta radiografía de tórax en proyección frontal según el dataset de origen; no se documenta generalización a otras modalidades.
- No hay soporte multilingüe ni de texto: cualquier integración debe añadir capas externas para explicaciones o informes.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CheXNet-DenseNet121-CXR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Paper original: https://arxiv.org/abs/1711.05225
- Código original: https://github.com/arnoweng/CheXNet
- Pesos originales: https://github.com/arnoweng/CheXNet/raw/63c159f973ecaef5c6de85597de60d6729fc87b4/model.pth.tar
- Issue sobre licencia: https://github.com/arnoweng/CheXNet/issues/50
