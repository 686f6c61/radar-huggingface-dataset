# tysirai/FLAIR-IDRiD-DME

## Resumen

tysirai/FLAIR-IDRiD-DME v2 es un modelo de clasificación multiclase de imagenes de fondo de ojo para estimar el riesgo de edema macular diabetico (DME) en tres grados (0 a 2). Lo publica TysirAI como un modelo de tipo "rebuild": combina el codificador congelado FLAIR (A Foundation Language-Image Model of the Retina, Silva-Rodriguez et al., Medical Image Analysis 2025) con una cabeza lineal de regresión logística ajustada sobre las 413 imagenes del split oficial de entrenamiento del dataset IDRiD.

Es relevante porque demuestra una via de bajo coste para adaptar un modelo fundacional de retina a una tarea clinica concreta sin reentrenar el codificador: el repositorio ocupa 0,1 GB, la licencia es Apache-2.0 y la inferencia se limita a un forward del encoder mas una capa logística. Los resultados publicados en el split de test de IDRiD son quadratic kappa 0,753 (IC 95 %: 0,614-0,864), accuracy 0,825, balanced accuracy 0,662 y macro F1 0,682.

Se trata de un artefacto de investigacion, no de un dispositivo medico: la propia model card indica "research use only; not for diagnosis". La version v2 elimina la copia de los pesos del encoder y descarga el fichero original de Hugging Face en la primera carga, manteniendo el mismo SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR congelado (modelo fundacional vision-lenguaje de retina) + cabeza lineal de regresion logistica multiclase (3 clases) |
| Parametros totales | no disponible (el recuento no esta verificado; repo de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios de los datasets publicos del paper FLAIR y CC-BY-4.0 para IDRiD |
| Formato de pesos | safetensors (`model.safetensors` del encoder original + `head.safetensors` con los tensores de la cabeza) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador `tysirai/FLAIR@v1`, cargado desde el repositorio original de jusiro2/FLAIR (Apache-2.0), y le anade una cabeza de clasificacion. La cabeza es una regresion logistica de scikit-learn aplicada sobre las caracteristicas estandarizadas del encoder (`enc:features`), con la estandarizacion plegada dentro de la propia cabeza. El hiperparametro de regularizacion es C = 0,1, elegido entre {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} mediante quadratic kappa sobre un 10 % de las filas de entrenamiento (41 imagenes, semilla 0), ya que el split oficial de IDRiD no incluye particion de validacion.

El entrenamiento se realizo con la receta `probe/1` (fichero `flair-idrid-dme-v1.yaml`) sobre `tysirai/IDRiD-Cls@v1` (split train, 413 filas), con el encoder congelado, `max_iter` 1000 y batch size 32, en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hay RLHF, DPO ni ajuste fino del encoder. La version v2 no almacena los pesos del codificador: en la primera carga se descarga el fichero original de Hugging Face y se reconstruye el mismo `model.safetensors` (mismo SHA-256); `head.safetensors` contiene solo los tensores no presentes en el fichero original.

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en tres grados de riesgo de edema macular diabetico (0 a 2), segun la escala de IDRiD.
- Salida con logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional, int64).
- Procesamiento por lotes: las salidas tienen forma `Tensor(B, C)` con B imagenes.
- Uso mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR-IDRiD-DME@v2")`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.
- No se documentan capacidades multilingues ni de vision mas alla de la clasificacion de imagen retiniana.

## Casos de uso

- Triaje asistencial en cribado de retinopatia diabetica: clasificar imagenes de fondo de ojo en grados de riesgo de DME para priorizar la revision por un oftalmologo, aprovechando la salida de probabilidades para ordenar la cola.
- Investigacion epidemiologica: etiquetar de forma automatica cohortes de imagenes retinales con una escala de 3 clases validada frente a IDRiD, con quadratic kappa 0,753 como referencia de concordancia.
- Validacion de pipelines de imagen medica: usar el modelo como linea base reproducible (receta `probe/1`, semilla 0, hiperparametros documentados) para comparar preprocesados, aumentos de datos u otros codificadores.
- Prototipado de herramientas de apoyo a la decision: integrar la salida `cls:probs` en una interfaz que muestre el grado estimado y la confianza, siempre con revision humana obligatoria.
- Benchmarking de modelos fundacionales de retina: comparar FLAIR frente a otros encoders en la tarea DME de IDRiD con las mismas particiones y la misma metrica (quadratic kappa).
- Docencia y reproduccion cientifica: reproducir el ajuste de una sonda lineal sobre caracteristicas congeladas en un portatil o una GPU de gama media, dado el tamano de 0,1 GB y el uso de regresion logistica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IDRiD (protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,753 (IC 95 %: 0,614-0,864) |
| Accuracy | 0,825 |
| Balanced accuracy | 0,662 |
| Macro F1 | 0,682 |
| Quadratic kappa en la seleccion de C (41 imagenes de train) | 0,8008 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 0,1 GB y la carga incluye la descarga del codificador FLAIR original mas una cabeza logistica de 3 clases, por lo que el consumo es reducido.
- GPU de referencia usada en el ajuste: NVIDIA L4 (CUDA 13.0, PyTorch 2.14.1+cu130).
- Compatibilidad con GPU de consumo: no documentada; por el tamano del artefacto es esperable que quepa en GPU de consumo, pero no hay cifras publicadas.
- Opciones de despliegue: no disponible; la unica via documentada es la libreria `tysirai` (requiere una version posterior a v0.1.6; las versiones anteriores cargan v1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-IDRiD-DME v2 | no disponible | no aplica | kappa 0,753 en IDRiD test | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica "research use only; not for diagnosis". No debe emplearse como dispositivo medico ni para decisiones clinicas sin validacion regulatoria.
- Muestra de ajuste muy pequena: 413 imagenes de entrenamiento y 41 para la seleccion del hiperparametro C; los intervalos de confianza del kappa son amplios (0,614-0,864).
- Balanced accuracy de 0,662 frente a accuracy de 0,825: el rendimiento es desigual entre clases, con clases minoritarias peor detectadas.
- Mono-dominio: entrenado solo en IDRiD; no hay evidencia de generalizacion a otras poblaciones, camaras, resoluciones o protocolos de adquisicion.
- Sin informacion sobre sesgos demograficos, etnicos ni de distribucion de edades del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si el de falsos positivos y falsos negativos en la clasificacion.
- Dependencia de la libreria `tysirai` y de la descarga en primera carga del fichero original del encoder desde Hugging Face; la version v2 exige una release posterior a v0.1.6.
- La model card advierte de que el ajuste no registro un commit que contenga su codigo; la receta se referencia a un commit concreto del repositorio de TysirAI.
- Renuencia a la cuantizacion: no se documentan formatos GGUF, ONNX ni cuantizaciones para inference optimizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-IDRiD-DME
- Codigo original de FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales del encoder FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Receta de ajuste (probe/1): https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/flair-idrid-dme-v1.yaml
- Paper: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025 (no se proporciona URL directa en la informacion disponible)
