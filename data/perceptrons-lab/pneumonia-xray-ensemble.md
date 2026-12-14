# perceptrons-lab/Pneumonia-Xray-ensemble

## Resumen

Pneumonia-Xray-ensemble es un conjunto de tres redes neuronales convolucionales (ResNet-18, una CNN pequena de 2,4 millones de parametros y ConvNeXt-Tiny) publicadas por perceptrons-lab para clasificar radiografias de torax infantiles en dos clases: Normal y Neumonia. El modelo fue entrenado sobre el conjunto de datos pediatrico de Kermany et al. (2018) y los pesos publicados son exactamente los evaluados en el articulo *What a 0.98 AUC hides: a shortcut audit of a paediatric pneumonia classifier* (Muhammadi, 2026).

El interes de esta ficha no reside en su rendimiento bruto, sino en que el propio autor documenta de forma explicita los atajos de aprendizaje (shortcut learning) detectados: existe una diferencia en la compresion JPEG entre clases en los datos de entrenamiento y los mapas de oclusion apuntan a la zona del mediastino en lugar de a los pulmones. El repositorio ocupa 0,2 GB e incluye los tres pesos en formato TorchScript, el codigo de inferencia, el contrato de preprocesado y el mapa de etiquetas.

Se trata de un modelo de investigacion y docencia, no de un dispositivo medico, y no ha sido validado fuera de los datos de un unico hospital con pacientes pediatricos de uno a cinco anos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres CNN: ResNet-18 (fine-tuned desde ImageNet), CNN pequena de 2,4 M de parametros entrenada desde cero y ConvNeXt-Tiny con hiperparametros ajustados con Optuna |
| Parametros totales | No disponible de forma agregada; la CNN pequena tiene 2,4 M de parametros, ResNet-18 y ConvNeXt-Tiny no especifican recuento en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 256 x 256 redimensionada, tres vistas de 224 px por modelo) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en TorchScript (float32 presumiblemente) |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | MIT (pesos y codigo); datos de Kermany et al. bajo CC BY 4.0 |
| Formato de pesos | TorchScript (.pt): `01_final_resnet_18_imagenet.torchscript.pt` (45 MB), `02_final_small_cnn_scratch.torchscript.pt` (10 MB), `03_final_convnext_tiny_optuna_tuned.torchscript.pt` (112 MB) |

## Arquitectura y entrenamiento

El ensemble combina tres arquitecturas convolucionales de distinta naturaleza: una ResNet-18 inicializada con pesos de ImageNet y afinada, una CNN pequena de 2,4 millones de parametros entrenada desde cero y una ConvNeXt-Tiny cuyos hiperparametros se ajustaron mediante Optuna. La inferencia convierte la imagen a escala de grises, la redimensiona a 256 x 256 sin preservar el ratio de aspecto y genera tres vistas de 224 px (centro, completa y zoom) por cada modelo. Las nueve salidas softmax resultantes se promedian. La normalizacion se realiza dentro de cada modelo TorchScript, por lo que no se necesitan definiciones de clase externas.

El entrenamiento utilizo 5.824 imagenes tras eliminar 32 duplicados, divididas por paciente en 4.452 de entrenamiento y 754 de validacion. El split de test oficial se dividio en 310 imagenes de calibracion y 308 de evaluacion. Se empleo AdamW, label smoothing de 0,1, pesos de clase, precision mixta bfloat16 y aumentos suaves de rotacion y escalado sin volteos horizontales. La seleccion de los miembros del ensemble se hizo sobre la parte de calibracion porque la AUC de validacion estaba entre 0,994 y 0,999 para todas las redes y no permitia ordenarlas. El entrenamiento se realizo en una NVIDIA RTX PRO 6000 con PyTorch 2.11.

La calibracion de probabilidades usa temperature scaling con T = 0,473, un umbral de cribado de 0,8998 sobre la probabilidad de neumonia y un conjunto conforme condicional por clase (LAC, objetivo del 95%). El indicador `defer_to_human` se activa cuando la probabilidad maxima cae por debajo de 0,909, lo que ocurrio en 56 de las 308 imagenes de evaluacion.

## Capacidades

- Clasificacion binaria de radiografias de torax pediatricas en Normal (0) y Neumonia (1).
- Salida de probabilidad calibrada mediante temperature scaling.
- Conjunto de prediccion conforme (conformal prediction set) que indica incertidumbre cuando contiene dos etiquetas.
- Mecanismo de derivacion a revision humana (`defer_to_human`) basado en umbral de confianza.
- Inferencia autocontenida en TorchScript sin necesidad de codigo de definicion de clases.
- Preprocesado integrado (normalizacion dentro del modelo) y contrato de preprocesado en JSON.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador de imagenes puro.

## Casos de uso

- Docencia e investigacion sobre shortcut learning: el modelo y su articulo asociado sirven como caso de estudio para ensenar como una AUC de 0,98 puede ocultar atajos de compresion JPEG y sesgos de adquisicion en datos medicos.
- Auditoria de pipelines de datos medicos: el contrato de preprocesado y el analisis de bytes JPEG por pixel permiten reproducir la auditoria y aplicar la misma metodologia a otros conjuntos de datos propios.
- Prototipado de sistemas de cribado en entornos academicos: el codigo `inference.py` y el formato TorchScript permiten integrar el clasificador en un cuaderno o script sin dependencias de definicion de clases, util para validar hipotesis en un entorno controlado.
- Evaluacion de calibracion y conjuntos conformes: el modelo implementa temperature scaling y prediccion conforme LAC al 95%, por lo que es un ejemplo practico para comparar metodos de cuantificacion de incertidumbre en clasificacion medica.
- Estudio de robustez ante ruido: el autor reporta que la precision balanceada cae a 0,53 con ruido gaussiano anadido, lo que convierte al modelo en un banco de pruebas para tecnicas de aumento y regularizacion.
- Analisis de mapas de oclusion: al documentarse que los mapas apuntan al mediastino en lugar de a los pulmones, el modelo sirve para ilustrar tecnicas de interpretabilidad y sus limitaciones en imagenes medicas.
- No debe usarse como dispositivo medico ni en decisiones clinicas reales; cualquier uso en produccion sanitaria requeriria validacion externa, ajuste de umbral por prevalencia y supervision profesional.

## Benchmarks y rendimiento

Resultados sobre las 308 imagenes de evaluacion del split de test oficial, no utilizadas para entrenamiento, seleccion de modelo ni eleccion de umbral:

| Metrica | Valor | IC 95% |
|---|---|---|
| ROC AUC | 0,983 | 0,968 a 0,994 |
| AUC a nivel de paciente | 0,987 | No disponible |
| Sensibilidad con umbral 0,90 | 0,927 (178 de 192) | 0,881 a 0,956 |
| Especificidad con umbral 0,90 | 0,922 (107 de 116) | 0,859 a 0,959 |
| Error de calibracion esperado (ECE) | 0,027 | No disponible |
| Precision balanceada con ruido gaussiano anadido | 0,53 | No disponible |

El umbral se fijo para al menos un 95% de sensibilidad en la otra mitad del split de test (donde alcanzo 95,4%), pero en la mitad de evaluacion se quedo en 92,7% y dejo pasar 14 casos de neumonia. Con umbral 0,5 no se perdio ningun caso pero se marcaron 20 de 116 imagenes normales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en float32 para los tres modelos combinados (45 MB + 10 MB + 112 MB de pesos). El cuello de botella es el preprocesado y la generacion de tres vistas por modelo, no la memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor uso una NVIDIA RTX PRO 6000 para entrenamiento, pero la inferencia cabe en GPUs consumer de gama baja.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: TorchScript con PyTorch nativo (via `torch.jit.load`), el script `inference.py` incluido en el repo, o exportacion adicional a ONNX si se requiere. No hay soporte oficial de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la model card; por el tamano de los modelos (ResNet-18, CNN de 2,4 M y ConvNeXt-Tiny) se espera latencia de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pneumonia-Xray-ensemble (este) | Ensemble de 3 CNN | 2,4 M (CNN pequena) + ResNet-18 + ConvNeXt-Tiny | Imagen 256 x 256, 3 vistas de 224 px | ROC AUC 0,983; sensibilidad 0,927; especificidad 0,922 | MIT | Hugging Face |
| ResNet-18 estandar fine-tuned en Kermany | CNN unica | ~11,7 M | Imagen 224 x 224 | No disponible en la informacion | MIT / BSD segun implementacion | Amplia |
| ConvNeXt-Tiny estandar | CNN | ~28 M | Imagen 224 x 224 | No disponible en la informacion | MIT | Amplia |
| Modelos de radiologia pediatrica genericos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparativas directas con otros modelos de neumonia pediatrica en la informacion disponible. La comparativa anterior se limita a las arquitecturas base que componen el ensemble.

## Limitaciones y advertencias

- El umbral no alcanzo su objetivo: se fijo para 95% de sensibilidad pero en evaluacion logro 92,7% y dejo pasar 14 casos de neumonia.
- Existe un atajo de formato de archivo en los datos de entrenamiento: las imagenes normales tenian aproximadamente tres veces mas bytes JPEG por pixel que las de neumonia. Aunque el split de test no presenta esa brecha, el tamano de imagen sigue separando las clases alli (AUC de 0,77 a 0,81 solo con metadatos), por lo que parte de la AUC de test puede deberse a este atajo.
- Los mapas de oclusion para los casos de neumonia son mas brillantes sobre el mediastino que sobre los pulmones, lo que sugiere que el modelo no esta mirando la region anatomica relevante.
- Entrenado con datos de un unico hospital y pacientes pediatricos de uno a cinco anos; el rendimiento en adultos, otros escaneres o vistas laterales es desconocido.
- La prevalencia del split de test es del 62% de neumonia; en una clinica real el valor predictivo positivo seria muy inferior al 0,95 medido.
- La precision balanceada cae a 0,53 con ruido gaussiano anadido, lo que indica fragilidad ante perturbaciones de imagen.
- No es un dispositivo medico y no ha sido probado fuera de los datos de un hospital; no debe usarse en decisiones clinicas.
- Restricciones de licencia: los pesos y el codigo son MIT, pero los datos de Kermany et al. son CC BY 4.0, lo que exige atribucion en cualquier uso derivado.
- El modelo no ha sido validado para uso comercial en entornos sanitarios; cualquier despliegue real requeriria validacion externa, ajuste de umbral por prevalencia local y supervision de profesionales.

## Enlaces

- Hugging Face: https://huggingface.co/perceptrons-lab/Pneumonia-Xray-ensemble
- Articulo citado: Muhammadi, M. E. (2026). *What a 0.98 AUC hides: a shortcut audit of a paediatric pneumonia classifier* (sin URL disponible en la informacion proporcionada)
- Conjunto de datos: Kermany D, Zhang K, Goldbaum M. Mendeley Data v3, 2018, https://data.mendeley.com/datasets/rscbjbr9sj/3 (CC BY 4.0)
- Resultado de busqueda web no relevante: https://liora.io/perceptron (articulo generico sobre perceptrones, no relacionado con el modelo)
