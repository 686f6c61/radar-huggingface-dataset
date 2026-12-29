# tysirai/XRV-DenseNet121-NIH-CXR

## Resumen

XRV-DenseNet121-NIH-CXR es un modelo de clasificación multilabel de radiografías de tórax en proyección PA, publicado por TysirAI (versión v3) y derivado de los pesos de TorchXRayVision para DenseNet-121 entrenados sobre NIH ChestX-ray14. Su cometido es asignar, a partir de una imagen de entrada, una probabilidad independiente a cada una de las 14 patologías del conjunto NIH14 (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia). Se distribuye como modelo alojado (`hosted`) que se carga mediante la librería `tysirai` con la referencia `hf://tysirai/XRV-DenseNet121-NIH-CXR@v3`.

Con 7.049.682 parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU, como demuestra el ejemplo de la model card ejecutado con `tysirai 0.1.8` el 29 de diciembre de 2026. Su relevancia actual es la de una línea base reproducible y ligera para pipelines de cribado asistido: expone logits y probabilidades por etiqueta, está entrenado con una partición paciente a paciente y publica sus resultados en un tablero de comparación (TysirAI cxr board 2026.2).

La información disponible es escasa en cuanto a detalles de entrenamiento (hiperparámetros, aumentos de datos, calibración) y no incluye idiomas ni datos de contexto, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN de clasificación de imágenes, derivada de TorchXRayVision) |
| Parametros totales | 7.049.682 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las etiquetas de salida son nombres de patología en inglés) |
| Licencia | CC-BY-4.0 para los pesos; Apache-2.0 para el código; datos de entrenamiento con licencia mixta |
| Formato de pesos | safetensors (repo en el Hub con `library_name: tysirai`) |

Datos adicionales del Hub: pipeline `image-classification`, etiquetas `medical/classification/multilabel`, dataset asociado `tysirai/NIH-ChestXray14-Cls`, 853 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional con bloques densos donde cada capa recibe las salidas de todas las capas anteriores, lo que reduce el número de parámetros frente a una ResNet de profundidad comparable (7,05 M de parámetros en este modelo). La cabeza es multilabel: una salida independiente por patología, con probabilidades obtenidas mediante función sigmoide y logits expuestos tal cual en la interfaz de salida (`multilabel:probs` y `multilabel:logits`).

El entrenamiento se realizó sobre NIH ChestX-ray14 con una partición aleatoria paciente a paciente 80/20 según los scripts de TorchXRayVision (`scripts/train_model.py`, `GroupShuffleSplit`, semilla 0). La model card advierte explícitamente que no se usó la partición oficial del dataset NIH14, de modo que es probable que imágenes del split de test oficial estén presentes en el entrenamiento; esto condiciona la interpretabilidad de la métrica AUROC reportada. Los pesos originales provienen del release de TorchXRayVision (`nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt`), cuyo nombre sugiere rotación de 45 grados, traslación de 15 y escalado de 15 como aumentos de datos, aunque la model card no detalla el procedimiento. No se documenta uso de RLHF, DPO ni técnicas de ajuste posteriores.

## Capacidades

- Clasificación multilabel de radiografías de tórax en 14 patologías de NIH14, con salida de probabilidades y logits por etiqueta.
- Entrada de imagen RGB en formato `Tensor(B, 3, H, W)` mediante la interfaz de `tysirai`.
- Ejecución en CPU documentada con la versión `tysirai 0.1.8`, sin necesidad de GPU para inferencia puntual.
- Soporte de procesado por lotes (dimensión B en la salida).
- No dispone de generación de texto, razonamiento, tool calling, agentes, visión general fuera de radiografía de tórax ni capacidades multilingües.

## Casos de uso

- Priorización de lecturas en servicios de radiología: el modelo produce probabilidades calibradas por patología y puede ordenar las colas de trabajo para que los casos con mayor probabilidad de hallazgo se revisen antes por un facultativo, sin interferir en el diagnóstico final.
- Preprocesado y filtrado de cohortes de investigación: al ser multilabel y de inferencia rápida en CPU, permite etiquetar grandes retos retrospectivos de radiografías PA y seleccionar subconjuntos por patología (por ejemplo, casos de cardiomegalia con AUROC relatado de 80,78) para estudios epidemiológicos.
- Control de calidad de pipelines de datos sanitarios: detecta imágenes desplazadas o con distribución atípica comprobando la coherencia entre las probabilidades devueltas y las etiquetas clínicas de origen.
- Diligencia debida de modelos comerciales: constituye una línea base ligera y de licencia permisiva (CC-BY-4.0 en pesos, Apache-2.0 en código) frente a la cual medir otros clasificadores de radiografía de tórax en el mismo esquema de etiquetas.
- Investigación sobre generalización entre dominios: es un punto de partida reproducible (semilla 0 incluida en el nombre de los pesos originales) para estudiar cómo el modelo se degrada al pasar de NIH a otro dominio, en línea con el artículo arXiv:2002.02497 sobre los límites de la generalización entre dominios.
- Prototipado de herramientas docentes: con 7,05 M de parámetros y ejecución en CPU, permite demostrar en entornos de formación el funcionamiento de un clasificador medico multilabel y sus métricas AUROC patología a patología sin infraestructura de GPU.
- Integración vía API de `tysirai`: el ejemplo oficial carga el modelo desde `hf://tysirai/XRV-DenseNet121-NIH-CXR@v3`, de modo que puede incrustarse en cuadernos o servicios de validación con una sola llamada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` sobre el split `test` de `tysirai/NIH-ChestXray14-Cls` (revisión v1), con origen en TysirAI cxr board 2026.2 (ejecución `f5ed1b4bb140519f`). Ninguna de las métricas está marcada como verificada (`verified: false`).

| Metrica (AUROC) | Valor |
|---|---|
| Media (14 patologías) | 67.18 |
| Cardiomegalia | 80.78 |
| Derrame (effusion) | 74.66 |
| Edema | 73.5 |
| Hernia | 73.39 |
| Masa (mass) | 70.86 |
| Engrosamiento pleural | 68.16 |
| Fibrosis | 67.07 |
| Consolidación | 66.35 |
| Atelectasia | 66.2 |
| Infiltración | 63.1 |
| Nódulo | 62.71 |
| Neumonía | 62.12 |
| Neumotórax | 59.98 |
| Enfisema | 51.59 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que no aplican a este tipo de modelo. Tampoco se han facilitado matrices de confusión, sensibilidad a umbrales ni intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,05 M de parámetros y cuantización no documentada, el tamaño de pesos por lotes pequeños es del orden de decenas de megabytes en float32, pero no hay cifra oficial.
- GPU recomendadas: no disponible; la model card demuestra ejecución en CPU con `tysirai 0.1.8`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con soporte estándar, dado el reducido número de parámetros, aunque no hay valores de VRAM publicados.
- Opciones de despliegue: librería `tysirai` (carga mediante `hf://tysirai/XRV-DenseNet121-NIH-CXR@v3`); no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles; la única referencia temporal es que el ejemplo de la model card se ejecutó en CPU el 29 de diciembre de 2026 sin indicar duración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/XRV-DenseNet121-NIH-CXR v3 | 7,05 M | no aplica (visión) | AUROC medio 67,18 en NIH14 (autor, no verificado) | Pesos CC-BY-4.0; código Apache-2.0 | Hub de Hugging Face, alojado vía `tysirai` |
| DenseNet-121 de TorchXRayVision (origen de los pesos) | Del mismo orden (arquitectura idéntica) | no aplica | No disponible en la información proporcionada | No disponible en la información proporcionada | GitHub de mlmed (release v1) |
| Otros modelos de la familia TorchXRayVision (por ejemplo, otras arquitecturas CNN) | No disponible | no aplica | No disponible en la información proporcionada | No disponible en la información proporcionada | Repositorio público de TorchXRayVision |

No se dispone de datos detallados de modelos alternativos en la información suministrada; la comparativa se limita a la filiación declarada (deriva de los pesos `nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt` de TorchXRayVision).

## Limitaciones y advertencias

- La partición de entrenamiento no es la oficial de NIH14: se usó un 80/20 aleatorio paciente a paciente con semilla 0 (GroupShuffleSplit), por lo que es probable que imágenes del test oficial estén en entrenamiento y los AUROC reportados estén optimistas.
- Las métricas del `model-index` están marcadas como no verificadas (`verified: false`); deben tratarse como declaraciones del autor.
- Rendimiento muy desigual por patología: enfisema con AUROC 51,59 está cerca del azar, y neumotórax (59,98), neumonía (62,12) y nódulo (62,71) son también bajos en términos absolutos.
- El propio autor advierte en el ejemplo que los resultados son un ejemplo de software y no constituyen un diagnóstico; no debe usarse como dispositivo médico en flujos clínicos reales sin validación normativa.
- No hay información sobre sesgos por subgrupo (sexo, edad, etnia, tipo de centro) ni sobre calibración de probabilidades.
- Licencia: pesos CC-BY-4.0 (exige atribución) y código Apache-2.0; la licencia de los datos de entrenamiento se declara como mixta, lo que impone cautela en uso comercial de productos derivados.
- Idiomas no disponibles: las etiquetas son nombres de patología en inglés.
- No se documentan requisitos de versión de la librería `tysirai` más allá del ejemplo con 0.1.8, ni garantías de compatibilidad futura al ser un modelo alojado.
- Tamaño del repositorio declarado como 0.0 GB en los metadatos, lo que sugiere que los pesos no están almacenados en el propio repo del Hub sino resueltos por la librería `tysirai`; la reproducibilidad offline no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-NIH-CXR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Resultados del tablero CXR: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Imagen de ejemplo (Galería de ejemplos de TysirAI): https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Guía de licencias de ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Artículo TorchXRayVision (MIDL 2022): arXiv:2111.00595
- Artículo sobre generalización entre dominios en rayos X (MIDL 2020): arXiv:2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
