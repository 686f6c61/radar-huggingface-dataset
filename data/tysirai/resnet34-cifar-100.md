# tysirai/ResNet34-CIFAR-100

## Resumen

tysirai/ResNet34-CIFAR-100 v1 es un nodo de clasificación de imágenes de tipo "hosted" publicado por TysirAI el 26 de diciembre de 2026. No entrena pesos propios: empaqueta el modelo `edadaltocg/resnet34_cifar100` de Eduardo Dadalto (ResNet-34 adaptada a CIFAR-100) detrás de la librería `tysirai`, cargándolo desde su repositorio original en un commit fijado (`50cd2c2d`) y verificando su SHA-256.

La arquitectura es una ResNet-34 clásica (arXiv:1512.03385) adaptada a imágenes de 32 x 32: primera convolución 3 x 3 con stride 1 y sin max pooling, entrenada sobre las 100 clases de CIFAR-100. El nodo expone tres salidas (`cls:logits`, `cls:probs` y `cls:label`) con un contrato de entrada/salida tipado (`images` de tipo imagen).

Su relevancia es de integración más que de innovación: sirve como ejemplo o pieza de pipelines de clasificación de imágenes de bajo coste dentro del ecosistema TysirAI, con fidelidad numérica verificada frente al código original (diferencia 0.0e+00 en logits sobre 8 imágenes sintéticas) y una precisión reportada de 0,7978 en el test de CIFAR-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual, arXiv:1512.03385) adaptada a entrada de 32 x 32 px |
| Parametros totales | No disponible de forma explicita en la model card (ResNet-34 estandar: ~21,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada 3 x 32 x 32) |
| Tipos de cuantizacion | No disponible; pesos externos en `pytorch_model.bin`, sin versiones cuantizadas publicadas en la ficha |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Codigo: Apache-2.0; pesos: MIT (del repositorio `edadaltocg/resnet34_cifar100`, commit `50cd2c2d`); datos de entrenamiento: "none stated" |
| Formato de pesos | Pesos externos en `pytorch_model.bin` (PyTorch), cargados desde el repositorio original; el repo de TysirAI es safetensors/hosted segun tags |

## Arquitectura y entrenamiento

El modelo es una ResNet-34 de He et al. (convolutional neural network con bloques residuales BasicBlock) configurada por Eduardo Dadalto para CIFAR-100. A diferencia de la implementación de ImageNet, la primera convolución es 3 x 3 con stride 1 y se elimina el max pooling inicial, de modo que la resolución espacial se mantiene hasta las capas residuales. Preprocesado declarado: redimensionado bilineal a 32 x 32, center crop a 32 y normalización, valores tomados del `config.json` original.

El entrenamiento se realizó con el script `scripts/train.py` del proyecto `edadaltocg/detectors` sobre los conjuntos de train y validación mapeados en TysirAI como `tysirai/CIFAR-100@v1`. La model card advierte de un punto metodológico importante: el checkpoint se seleccionó evaluando sobre el split de test de CIFAR-100, por lo que la precisión reportada (0,7978) es optimista. No se menciona RLHF, DPO ni refinamiento posterior; tampoco se dan el número de tokens/epochs ni detalles de aumentos de datos.

## Capacidades

- Clasificación de imágenes en 100 clases (CIFAR-100), con imágenes preprocesadas a 32 x 32 px.
- Salida de logits crudos (`cls:logits`) de forma `(B, 100)`.
- Salida de probabilidades por clase (`cls:probs`), opcional segun el contrato.
- Salida de etiqueta predicha entera int64 (`cls:label`), opcional.
- Procesamiento por lotes (batch) segun la forma `B` de las salidas.
- Integración mediante la librería `tysirai` con carga por URI `hf://tysirai/ResNet34-CIFAR-100@v1`.
- Ejemplo funcional verificado en CPU (tysirai 0.1.8, 2026-12-29) sobre la imagen `leopard.jpg`: clase 42 (`leopard`) con probabilidad 0,9898.
- No soporta texto, voz, vídeo, tool calling, agentes ni generación autoregresiva.

## Casos de uso

- Clasificación de miniaturas de bajo coste: el modelo opera sobre 32 x 32 px y puede clasificar cientos de imágenes por segundo en CPU, útil para etiquetar inventarios de datasets o galerías con un presupuesto de computo minimo.
- Prototipado de pipelines de vision dentro de TysirAI: sirve como nodo de referencia para probar definiciones de grafos (`tysirai_card.yaml`), contratos de entrada/salida y carga de pesos externos verificados por SHA-256.
- Pruebas de fidelidad y regresión numérica: al llevar un contrato declarado de fidelidad (`atol` 0,001, `rtol` 0 en `cls:logits` y `cls:probs`), es adecuado como fixture para validar el runtime `cls.HubTimmClassifier@1` antes de integrar un modelo de mayor tamaño.
- Prefiltrado en cascada: clasificar todo el trafico a 32 x 32 con este ResNet-34 y derivar a un modelo mayor solo las muestras con baja confianza, reduciendo coste total de inferencia.
- Educación y demostraciones de visión por computadora: un checkpoint de 100 clases con precisión cercana al 80 % y ejemplo reproducible en CPU es un caso practico para talleres sobre CNNs y métricas de clasificación.
- Sistemas embebidos sin GPU: la entrada de 3 x 32 x 32 y la arquitectura ResNet-34 (tamaño del repo reportado 0,0 GB porque no se copian los pesos) permiten ejecutar inferencia en dispositivos modestos sin aceleración dedicada.
- Etiquetado asistido y control de calidad de datasets: usar las probabilidades por clase para detectar muestras mal etiquetadas o ambiguas en conjuntos de 100 categorías.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Nota |
|---|---|---|---|
| CIFAR-100 test (protocolo cls/cifar-100@v1, 10.000 imágenes) | Accuracy | 0,7978 | Valor de la model card original; checkpoint seleccionado sobre el propio test, por lo que la cifra es optimista |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La model card aporta tambien un dato de fidelidad: sobre 8 imagenes sinteticas de 32 x 32 los logits coinciden con la red construida segun el codigo original con diferencia 0.0e+00.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamaño de arquitectura (ResNet-34 estandar, ~21,8 M parámetros), el modelo en FP32 ocupa del orden de 85-90 MB de pesos y es ejecutable en CPU.
- GPU recomendadas: cualquiera con mas de 1 GB de VRAM es suficiente; no se justifica el uso de A100 o H100 para esta carga.
- Cabe en GPU de consumo: si; segun el tamaño de arquitectura, funciona sin problemas en RTX 3060, RTX 4090 o GPUs de gama baja, y en Apple Silicon por CPU/MPS.
- Opciones de despliegue: la model card documenta la libreria `tysirai` >= 0.1.6 (necesita instalar el main branch hasta el siguiente release para disponer del nodo `cls.HubTimmClassifier@1`). No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card solo indica que el ejemplo de la imagen `leopard.jpg` se ejecuto en CPU con tysirai 0.1.8 el 2026-12-29, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ResNet34-CIFAR-100 | No disponible (ResNet-34 estandar, ~21,8 M) | 32 x 32 px. 3 canales | No aplica | 0,7978 acc en CIFAR-100 test (cifra optimista) | MIT (pesos), Apache-2.0 (co) | HF, hosted en TysirAI, 251 descargas |
| edadaltocg/resnet34_cifar100 | No disponible en la ficha | 32 x 32 px. 3 canales | No aplica | Mismo accuracy (0,7978) por ser el origen, commit `50cd2c2d` | MIT | HF |
| Otras CNN clasicas en CIFAR-100 (ResNet-18, WRN-28-10) | No disponible | 32 x 32 px | No aplica | No disponible | No disponible | No disponible |
| ResNet-34 ImageNet (torchvision) | No disponible en la informacion | 224 x 224 px | No aplica | No disponible | BSD (torchvision) | Amplia |

No se dispone de datos de benchmarks comparativos verificados en la informacion proporcionada; las filas sin dato explicito estan marcadas como no disponibles.

## Limitaciones y advertencias

- La precisión de 0,7978 se obtiene seleccionando el checkpoint sobre el split de test de CIFAR-100; es una estimación optimista y no valida como métrica de generalización.
- Modelo especializado en 100 clases concretas de CIFAR-100 y en imágenes de 32 x 32 px; usado con resoluciones, dominios o clases distintas puede degradar gravemente y no detecta "fuera de distribución".
- No hay información de sesgos conocidos ni de composición demográfica del dataset de entrenamiento; los riesgos de clasificación errónea quedan en manos del usuario.
- Riesgo de alucinación en el sentido clasico no aplica, pero si existe riesgo de asignar una clase con alta confianza a imágenes fuera de las 100 clases (comportamiento propio de una softmax de 100 salidas).
- Longitud de contexto y multilingüismo no aplican; no hay soporte de texto.
- Licencias: el codigo del nodo es Apache-2.0, los pesos son MIT del repositorio original; los datos de entrenamiento figuran como "none stated", por lo que no hay declaración de licencia sobre CIFAR-100 en esta ficha.
- Los pesos no se alojan en el repo de TysirAI: se descargan del repositorio externo `edadaltocg/resnet34_cifar100` en un commit fijado. Si el repositorio externo desaparece o cambia, la ejecución falla aunque la comprobación de SHA-256 protege contra desviaciones del hash.
- El nodo `cls.HubTimmClassifier@1` solo está disponible tras la versión 0.1.6 de TysirAI instalando la rama main; no hay release estable que lo incluya todavia.
- No se documentan cuantizaciones ni formatos de despliegue ligeros (GGUF, ONNX), lo que limita su integración fuera del runtime `tysirai`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/ResNet34-CIFAR-100
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/resnet34_cifar100 (commit `50cd2c2d5506e750dfbad7be7c80070515206137`)
- Paper de referencia (He et al., 2016): arXiv:1512.03385
- Codigo de entrenamiento original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen: https://github.com/tysirai/examples/blob/samples-v2/samples/cifar/leopard.jpg
- Licencia y fuente del ejemplo: https://github.com/tysirai/examples/blob/samples-v2/samples/README.md
