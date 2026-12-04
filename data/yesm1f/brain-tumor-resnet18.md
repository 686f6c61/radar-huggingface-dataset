# yesm1f/brain-tumor-resnet18

## Resumen

`yesm1f/brain-tumor-resnet18` es un clasificador de imagenes de resonancia magnetica (RM) cerebral que distingue entre tres tipos de tumor: meningioma, glioma y tumor pituitario. Lo desarrolla el usuario yesm1f como proyecto educativo de MLOps, publicado bajo licencia MIT, y se apoya en una ResNet-18 preentrenada en ImageNet y afinada en dos etapas sobre el dataset publico Figshare de tumores cerebrales. El modelo no es un dispositivo medico y no ha sido validado clinicamente.

Tecnicamente es una red convolucional residual de 11,18 millones de parametros que opera sobre cortes 2D de RM potenciada en T1 con contraste, redimensionados a 224 x 224 pixeles. Se distribuye en formato PyTorch (`best.pt`) y ONNX (`model.onnx`), con un repositorio de 0,1 GB y una demo web que ejecuta la inferencia en el navegador mediante ONNX Runtime Web. Su relevancia es la de un ejemplo reproducible de pipeline MLOps en imagen medica: split a nivel de paciente, seleccion de checkpoint por macro-F1 de validacion, test-time augmentation y mapas Grad-CAM.

No hay informacion sobre idiomas soportados (es un modelo de vision, no de lenguaje) ni sobre datos de entrenamiento mas alla del dataset Figshare. La ficha se limita a los datos publicados en la model card y en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual), preentrenada en ImageNet y afinada en dos etapas |
| Parametros totales | 11,18 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224) |
| Tipos de cuantizacion | no disponible (se distribuye en fp32 PyTorch y ONNX) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | `best.pt` (PyTorch), `model.onnx` (ONNX), `model.json`, `manifest.json` |
| Clases | 0 = meningioma, 1 = glioma, 2 = pituitario |
| Entrada | corte 2D de RM T1 con contraste, 224 x 224, 3 canales (gris replicado) |
| Preprocesado | clipping percentiles 0,5 y 99,5, min-max a [0,1], resize area, normalizacion ImageNet |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estandar con conexiones residuales, inicializada con pesos de ImageNet y afinada en dos fases: primero solo la cabeza de clasificacion y despues toda la red con learning rates discriminativos. La entrada es un unico corte 2D de RM potenciada en T1 con contraste, procesado con clipping de intensidad en los percentiles 0,5 y 99,5, escalado min-max a [0,1], redimensionado a 224 x 224 con interpolacion por area y normalizacion con media y desviacion tipica de ImageNet. El checkpoint ganador corresponde a la ejecucion `resnet18-aug`, mejor epoca 16, con commit de codigo `202ade1d6286c787908351fac344c982c964d53e`.

El entrenamiento usa el dataset Figshare de tumores cerebrales (articulo 1512427; Cheng et al., PLoS ONE 2015 y 2016): 3.064 cortes T1 con contraste de 233 pacientes, con 708 meningiomas, 1.426 gliomas y 930 pituitarios. El split es a nivel de paciente, 70/15/15 estratificado por clase, con 163 pacientes en train, 35 en validacion y 35 en test (420 imagenes). El autor documenta que un split a nivel de imagen habria metido cortes del mismo paciente en train y test en el 99,6 % de las imagenes de test, inflando la metrica. La seleccion del checkpoint se hizo por macro-F1 de validacion, nunca sobre test. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de un corte 2D de RM cerebral T1 con contraste en una de tres clases: meningioma, glioma o pituitario.
- Salida de probabilidades por clase y etiqueta predicha con nivel de confianza.
- Generacion de mapas Grad-CAM por clase a partir del modelo ONNX (mapas de 7 x 7, gruesos).
- Inferencia en navegador con ONNX Runtime Web sin subir la imagen a ningun servidor.
- Inferencia en Python mediante la clase `Predictor` del repositorio, que lee la configuracion de preprocesado del propio checkpoint.
- Soporte de test-time augmentation (media con el flip horizontal) en la evaluacion, aunque la demo no lo aplica.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Docencia y formacion en imagen medica: el modelo sirve para ilustrar un pipeline completo de clasificacion de RM con split a nivel de paciente, Grad-CAM y despliegue ONNX, sin riesgo para pacientes al ser un proyecto educativo.
- Prototipado de demos interactivas: la demo en Hugging Face Spaces ejecuta `model.onnx` con ONNX Runtime Web, de modo que se puede mostrar un flujo de inferencia en navegador sin backend ni subida de datos.
- Evaluacion de pipelines MLOps: el repositorio incluye manifest con run, metricas, validacion cruzada 5-fold y commit de codigo, util para comparar estrategias de versionado y seleccion de checkpoint.
- Pruebas de integracion de inferencia ONNX: con una entrada 1 x 1 x 224 x 224 y salida de probabilidades y mapa Grad-CAM, es un banco de pruebas barato para medir latencia y portabilidad entre runtimes.
- Investigacion metodologica sobre fuga de datos: el autor documenta explicitamente la diferencia entre split a nivel de imagen y a nivel de paciente, lo que lo convierte en un caso de estudio para discutir sesgos de evaluacion.
- Generacion de explicaciones visuales de bajo coste: los mapas Grad-CAM de 7 x 7 permiten experimentar con tecnicas de interpretabilidad en un modelo pequeno y rapido (2,5 ms por imagen en T4 con batch 1).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test held-out de 420 imagenes de 35 pacientes no vistos:

| Metrica | Valor |
|---|---|
| Exactitud en test | 0,921 |
| Macro-F1 en test | 0,916 |
| Recall meningioma | 0,929 |
| Recall glioma | 0,947 |
| Recall pituitario | 0,875 |
| Macro-F1 de validacion (seleccion) | 0,957 |
| Tiempo de inferencia (ms/imagen, T4, batch 1) | 2,5 |
| Validacion cruzada 5-fold a nivel de paciente, macro-F1 en test | 0,921 ± 0,017 |
| Validacion cruzada 5-fold a nivel de paciente, exactitud en test | 0,926 ± 0,016 |

Las metricas de test usan test-time augmentation (media con flip horizontal); la demo no la aplica. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en fp32 para un modelo de 11,18 M de parametros con entrada 224 x 224; el ONNX en el navegador funciona sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor reporta 2,5 ms por imagen en una T4 con batch 1. Una RTX 4090 o A100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), PyTorch nativo, y cualquier runtime que acepte el grafo ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,5 ms por imagen en T4 con batch 1 segun el autor; no se publican cifras de throughput agregado ni de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la propia model card cita el dataset Figshare (Cheng et al., 2015 y 2016) como base de entrenamiento, pero no se aportan resultados de otros clasificadores sobre el mismo split.

| Modelo | Parametros | Contexto/entrada | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yesm1f/brain-tumor-resnet18 | 11,18 M | 224 x 224, corte 2D | 0,916 | MIT | Hugging Face + ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Proyecto educativo: no es un dispositivo medico, no ha sido validado clinicamente ni aprobado por ningun regulador; no debe usarse para diagnostico, triaje ni decisiones sobre pacientes.
- Una sola secuencia de RM (T1 con contraste) de un unico dataset publico recogido en China; el rendimiento en otros escaneres, protocolos o poblaciones es desconocido.
- Solo cortes 2D; el modelo siempre responde una de las tres clases, sin opcion de "sin tumor" ni "otro".
- Test pequeno (35 pacientes): el autor advierte de varios puntos de incertidumbre y recomienda la media ± desviacion de la validacion cruzada como estimacion mas fiable.
- Los mapas Grad-CAM son gruesos (7 x 7) y muestran correlacion, no causalidad.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos: no se publican matrices de confusion completas ni calibracion de probabilidades.
- Restricciones de licencia: MIT permite uso comercial, pero el disclaimer del autor y la ausencia de validacion clinica hacen inadecuado cualquier uso en produccion sanitaria.
- Nunca subir imagenes de pacientes identificables; la demo procesa en navegador, pero el flujo Python envia la imagen al entorno local del usuario.
- No se documentan sesgos demograficos, de edad ni de equipo de adquisicion mas alla de la advertencia sobre la procedencia unica de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yesm1f/brain-tumor-resnet18
- Repositorio de codigo y pipeline: https://github.com/Yassminefeki/brain-tumor-mlops
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/yesm1f/brain-tumor-mri-classifier
- Dataset Figshare (articulo 1512427): https://figshare.com/articles/dataset/brain_tumor_dataset/1512427
- Referencia del dataset: Cheng et al., PLoS ONE 2015 y 2016 (citado en la model card)
