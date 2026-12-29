# tysirai/RAD-DINO-NIH-CXR

## Resumen

RAD-DINO-NIH-CXR es un modelo de clasificación multilabel de radiografías de tórax publicado por TysirAI (usuario `tysirai`) en Hugging Face. No es un modelo entrenado desde cero: es un *rebuild* que combina el encoder RAD-DINO (procedente de Microsoft Research, descrito en Perez-Garcia et al., *Nature Machine Intelligence*, 2025) con una cabeza lineal de regresión logística ajustada sobre el conjunto NIH ChestX-ray14 para predecir 14 hallazgos radiológicos. El encoder se mantiene congelado; solo se entrena la cabeza.

El modelo resuelve una tarea concreta de visión médica: dada una radiografía de tórax, devolver logits y probabilidades por cada uno de los 14 hallazgos del etiquetado NIH ChestX-ray14 (entre ellos atelectasia, cardiomegalia, efusión, neumonía o neumotórax). La relevancia práctica es que permite reproducir con un pipeline mínimo (carga del encoder más inferencia de la cabeza) una línea base de clasificación torácica con un AUROC medio publicado de 0,809 sobre el split de test oficial.

La versión actual es la v3 (republicada el 21 de diciembre de 2026 y actualizada el 29 de diciembre de 2026), con 650 descargas y un tamaño de repositorio de 0,3 GB. El repositorio no almacena los pesos originales del encoder: en la primera carga se descargan desde el repositorio de `microsoft/rad-dino` y se reconstruye el `model.safetensors` con el mismo SHA-256; la cabeza se guarda aparte en `head.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO (ViT con preentrenamiento DINOv2, segun la documentacion de Microsoft) congelado + cabeza lineal de regresion logistica por hallazgo (14 clasificadores binarios independientes) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado y el repo no contiene los pesos del encoder) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (tarea de imagen; no hay idiomas de texto declarados) |
| Licencia | MIT para los pesos del rebuild; Apache-2.0 para el codigo; los datos de entrenamiento se rigen por los terminos del NIH Clinical Center; el RAD-DINO original se comparte solo para investigacion |
| Formato de pesos | `safetensors` (`model.safetensors` reconstruido desde el original de Microsoft y `head.safetensors` con los tensores de la cabeza) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes de dos etapas. La primera etapa es el encoder RAD-DINO, un transformer de vision preentrenado con el objetivo DINOv2 (autosupervisado, sin etiquetas) sobre 882.775 radiografias de torax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14 (las 112.120 imagenes, incluido el split de test oficial), PadChest y BRAX. La segunda etapa es una cabeza lineal formada por 14 regresiones logisticas de scikit-learn, una por hallazgo, aplicadas sobre características estandarizadas (la estandarizacion se integra en la cabeza). El encoder permanece congelado durante todo el ajuste.

El ajuste de la cabeza se realizo con el protocolo `probe/1` de TysirAI sobre el split `train_val` oficial de `tysirai/NIH-ChestXray14-Cls@v1` (86.524 imagenes). La regularizacion se selecciono mediante busqueda sobre C en el conjunto {1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 1e-2, 1e-1, 1, 10}, eligiendo C = 0,0003 a partir de la media de AUROC sobre un 10 % de los pacientes de entrenamiento (8.652 filas, `auroc_mean` 0,8426, agrupando por identificador de paciente con el patron `(\d{8})_`), con semilla 0, `max_iter` 1000 y lote de 64. El entrenamiento se ejecuto en una NVIDIA A100-SXM4-40GB con CUDA 12.8, PyTorch 2.10.0+cu128 y Python 3.12.16.

Como innovacion tecnica destacable, el diseno evita almacenar los pesos del encoder en el repo: la primera carga descarga el archivo original de `microsoft/rad-dino` y reconstruye `model.safetensors` de forma bit a bit identica (mismo SHA-256), lo que reduce el peso del repositorio y garantiza trazabilidad de la procedencia. La version v3 requiere una release de TysirAI posterior a la v0.1.6; las release anteriores cargan la v2. El conjunto de fidelidad `fidelity` documenta tolerancias de `atol` 0,001 y `rtol` 0 para `multilabel:logits` y `atol` 0,0001 y `rtol` 0 para `multilabel:probs`.

## Capacidades

- Clasificacion multilabel de radiografias de torax en 14 hallazgos del etiquetado NIH ChestX-ray14.
- Salida simultanea de `multilabel:logits` de forma `(B, K)` con K = 14 y, opcionalmente, `multilabel:probs`.
- Procesado por lotes de imagenes (`images` de tipo imagen con forma `(B, 3, H, W)`).
- Inferencia con el encoder congelado y una cabeza lineal, lo que permite recalibrar o reentrenar la cabeza sobre otros conjuntos manteniendo el encoder.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales de texto: es exclusivamente un clasificador de imagen.
- Capacidades linguisticas: no aplica (modelo de vision).

## Casos de uso

- Filtrado automatizado en research de cohortes: clasificar grandes conjuntos de radiografias disponibles en repositorios publicos para seleccionar pacientes con hallazgos concretos antes de estadisticas o revision manual, usando el AUROC medio de 0,809 como referencia de calidad.
- Linea base reproducible en estudios academicos: comparar metodos nuevos contra una linea base estandarizada que combina un encoder fundacional (RAD-DINO) y una cabeza logistica ajustada sobre NIH ChestX-ray14.
- Prototipado rapido de tareas de etiquetado debil: como la cabeza es lineal y separable del encoder, permite sustituirla por un clasificador propio sobre etiquetas distintas (por ejemplo, nuevas categorias anotadas en un hospital) reutilizando las características de `enc:features`.
- Preanotacion en servicios de gestion de datos: ordenar una cola de estudios por probabilidad de un hallazgo concreto para priorizar la revision de un radiologo, siempre en un entorno de investigacion y no de diagnostico.
- Extraccion de características para modelos aguas abajo: usar el encoder congelado como extractor de embeddings de imagenes para tareas de recuperacion, clustering o clasificacion de radiografias.
- Docencia y reproduccion: el ejemplo de carga con `tysirai.load("hf://tysirai/RAD-DINO-NIH-CXR@v3")` sirve para explicar pipelines de clasificacion medica y el protocolo de reconstruccion de pesos en entornos docentes.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| AUROC medio en NIH ChestX-ray14 (test oficial) | 0,809 (intervalo 95 %: 0,805 a 0,813) | Protocolo `cxr/nih14@v1`, 14 hallazgos |
| AUROC medio en la validacion interna (10 % de pacientes) | 0,8426 | Usado para elegir C = 0,0003 |

No se han publicado resultados de benchmarks en la informacion disponible para otras metricas (por ejemplo AUROC por clase, F1, sensibilidad o especificidad) ni comparaciones formales frente a modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamaño del encoder RAD-DINO, que no figura en la informacion proporcionada. El repositorio pesa 0,3 GB, pero la primera carga descarga los pesos originales desde Hugging Face, por lo que el requisito real sera el del encoder ViT completo.
- GPU recomendadas: NVIDIA A100-SXM4-40GB usada en el ajuste de la cabeza. Para inferencia, dado que el encoder es un ViT y la cabeza es logistica, cabe esperar que cualquier GPU con memoria suficiente para el encoder funcione, pero no hay datos concretos para afirmarlo.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `tysirai` (ejemplo oficial con `tysirai.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a un modelo de vision con cabezas logisticas en scikit-learn.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / modalidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-NIH-CXR v3 | Clasificador multilabel de radiografias de torax (encoder RAD-DINO + cabeza lineal) | Imagen de torax; 14 hallazgos | AUROC medio 0,809 en NIH ChestX-ray14 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |
| microsoft/rad-dino | Encoder fundacional de radiologia (sin cabeza de clasificacion) | Imagen de torax | No disponible en la informacion proporcionada | Solo uso en investigacion segun su README | Hugging Face |
| Alternativas de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion mas relevante es con `microsoft/rad-dino`, del cual hereda el encoder; este rebuild anade la cabeza de 14 clasificadores binarios y la evaluacion sobre el split oficial de NIH ChestX-ray14. No se dispone de datos sobre otros modelos comparables.

## Limitaciones y advertencias

- Fuga de datos en la evaluacion: el encoder se preentreno sobre las 112.120 imagenes de NIH ChestX-ray14, incluido el split de test oficial. Por tanto, el AUROC de 0,809 no es comparable al de un encoder que nunca haya visto esas imagenes; asi lo advierte explicitamente la model card.
- Uso no clinico: RAD-DINO se comparte solo para investigacion segun su README y la model card indica que el modelo no es para uso clinico. No debe emplearse como diagnostico.
- Riesgo de falsos positivos y negativos en hallazgos raros: la cabeza es una regresion logistica sobre características congeladas y no se han publicado metricas por clase, calibracion ni curvas ROC por hallazgo.
- Sesgos de los datasets: entrenado con MIMIC-CXR, CheXpert, NIH ChestX-ray14, PadChest y BRAX, con posibles sesgos demograficos y de centro hospitalario no evaluados en la informacion proporcionada.
- Restricciones de licencia: los terminos del NIH Clinical Center se aplican a los datos de entrenamiento; el codigo es Apache-2.0; los pesos del rebuild son MIT, pero los pesos originales de RAD-DINO estan restringidos a investigacion.
- Dependencia de version: la v3 necesita una release de TysirAI posterior a la v0.1.6; versiones anteriores cargan la v2.
- La cabeza fue ajustada con el codigo no registrado en un commit que contuviera el codigo del fit, lo que limita la reproducibilidad exacta del procedimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RAD-DINO-NIH-CXR
- Repositorio original de RAD-DINO (Microsoft): https://huggingface.co/microsoft/rad-dino
- Pesos originales de RAD-DINO: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Receta de entrenamiento (probe/1): https://github.com/tysirai/tysirai/blob/25bf7b3cd7ae83b72efc29d785b06e455c6e1bed/src/tysirai/packs/cxr/recipes/rad-dino-nih14-v1.yaml
- Ejemplo de uso e imagen de muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg y https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
