# tysirai/ResNet18-CIFAR-100

## Resumen

tysirai/ResNet18-CIFAR-100 es un modelo de clasificacion de imagenes publicado por TysirAI (repositorio `tysirai/ResNet18-CIFAR-100`) con la libreria `tysirai`, que encapsula una ResNet-18 entrenada especificamente para CIFAR-100 (100 clases, imagenes de 32 x 32 pixeles). Segun la model card, las capacidades de clasificacion de imagenes provienen de una ResNet-18, arquitectura propuesta por He et al. en "Deep Residual Learning for Image Recognition" (CVPR 2016, arXiv:1512.03385). El modelo resuelve tareas de clasificacion de imagenes de baja resolucion en un conjunto de 100 clases, un problema clasico de vision por computador para prototipado rapido e investigacion.

No se trata de un modelo de lenguaje ni de un modelo fundacional de proposito general: es una red neuronal convolucional con entrenamiento supervisado para una tarea concreta. Su relevancia es practica: ofrece una interfaz de clasificacion de imagenes via la libreria `tysirai` (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`), con cifras de fidelidad numerica verificadas y la particularidad de que el checkpoint no se aloja en TysirAI sino que se descarga de un repositorio externo.

La cifra de referencia es una exactitud de 0,7926 en el conjunto de test de CIFAR-100 (10.000 imagenes), segun el protocolo `cls/cifar-100@v1` y la model card original. La model card advierte de que el checkpoint se selecciono usando el propio test set, por lo que la metrica esta sesgada al alza. El modelo tiene 248 descargas y 0 likes en el momento de la consulta, y el repositorio pesa 0,0 GB porque no almacena los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional residencial (ResNet-18) para clasificacion de imagenes |
| Parametros totales | no disponible (no se indica el recuento exacto en la informacion proporcionada) |
| Parametros activos | no disponible (no aplicable: no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (safetensors/PyTorch binario sin informacion de cuantizacion) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: no etiquetados ("none stated") |
| Formato de pesos | safetensors (reportado en las etiquetas); los pesos reales se cargan como `pytorch_model.bin` desde el repositorio externo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ResNet-18 original: 18 capas residuales con conexiones de bypass. Para adaptar la arquitectura a las imagenes de 32 x 32 del dataset CIFAR-100, la primera convolucion es de 3 x 3 con stride 1 y sin max pooling, segun se indica en las notas de la model card. La entrada se redimensiona a 32 (interpolacion bilineal), se recorta al centro a 32 x 32 y se normaliza conforme a la configuracion del repositorio original dentro entre parrafos: bilineal, center crop, normalizacion; sin mas detalles del preprocesado.

El entrenamiento se realizo sobre CIFAR-100 con los conjuntos `tysirai/CIFAR-100@v1` (train) y `tysirai/CIFAR-100@v1` (validation). Importante: la model card indica que el script original del autor (`scripts/train.py` de `edadaltocg/detectors`) valida usando el split de test de CIFAR-100 y conserva los pesos con mejor exactitud en dicho split, por lo que la exactitud reportada es optimista y no equivale a una evaluacion ciega. No se mencionan fases de RLHF, DPO, aumento de datos adicional ni recetas de entrenamiento mas alla de lo expuesto. La fidelidad numerica declarada es exacta: en 8 imagenes sinteticas de 32 x 32 los logits coinciden con los de la red construida segun el codigo original dentro de 0,0e+00.

## Capacidades

- Clasificacion de imagenes de baja resolucion (32 x 32) en 100 clases de CIFAR-100.
- Salida de logits, probabilidades por clase (`cls:probs`) e indice de clase (`cls:label`).
- Compatibilidad con el pipeline `image-classification` de Hugging Face (etiqueta de pipeline).
- Capacidad multilingue: no aplica (no es modelo de lenguaje).
- Generacion de texto, codigo, matematicas: no aplica.
- Tool calling, function calling, agentes: no aplica.
- Modo thinking: no disponible.
- Vision mas alla de clasificacion (deteccion, segmentacion, OCR): no disponible.

## Casos de uso

- Prototipado de pipelines de vision en investigacion: entrenamiento y evaluacion de referencia sobre CIFAR-100 para comparar contra una linea base de arquitectura ResNet-18 con una reproduccion cuasi-exacta (fidelidad 0,0e+00 en logits sobre imagenes sinteticas).
- Clasificacion de miniaturas de baja resolucion: datasets de imagenes de 32 x 32 (por ejemplo, muestras de imagenes aereas o satelite de baja resolucion) donde una CNN ligera es suficiente y se requiere un checkpoint pequeño de una sola red.
- Auditoria de fugas de datos en experimentos: el modelo sirve como caso de estudio de seleccion de checkpoint sobre el split de test y de su efecto en la estimacion de exactitud, util para diseno de protocolos de evaluacion.
- Aprendizaje y docencia: ejemplo de interfaz declarativa (slots de entrada y salida) de la libreria `tysirai` con un clasificador CNN, ejecutable en CPU para demostraciones de 100 clases.
- Deteccion de imagenes sinteticas o clasificacion rapida en pipelines sin GPU: al ser una ResNet-18 para 32 x 32, el coste computacional es muy bajo y puede ejecutarse en CPU en entornos sin acelerador.
- Empaquetado y despliegue con pesos remotos: util si se desea una tarjeta de modelo minima (0,0 GB en el repositorio) que delega la descarga de pesos a un repositorio externo verificado por SHA-256, con control de versiones de commit.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud (accuracy) | 0,7926 | CIFAR-100 test (10.000 imagenes), protocolo `cls/cifar-100@v1` |
| Fidelidad de logits | atol 0,001 / rtol 0 (comprobado 0,0e+00) | 8 imagenes sinteticas 32 x 32 |
| Fidelidad de probs | atol 0,001 / rtol 0 | 8 imagenes sinteticas 32 x 32 |

La model card advierte expresamente que el checkpoint se selecciono sobre el split de test, por lo que la exactitud de 0,7926 es optimista. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de modelo de lenguaje porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion (una ResNet-18 es una red de tamano moderado, pero no se proporcionan cifras de memoria; el repositorio no cuenta con pesos locales).
- GPU recomendadas: no disponible. El ejemplo de la model card se ejecuto en CPU con `tysirai 0.1.8` el 2026-12-29.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos; por la arquitectura simple es previsible, pero no se confirma en la informacion).
- Opciones de despliegue: libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet18-CIFAR-100@v1")`). No se documentan en la informacion opciones como vLLM, llama.cpp u Ollama (no aplicables a una CNN de clasificacion).
- Latencia y throughput estimados: no disponible. El ejemplo muestra una ejecucion en CPU sin medir tiempos; no se reportan latencies ni throughput.

## Comparativa con modelos similares

| Aspecto | tysirai/ResNet18-CIFAR-100 | edadaltocg/resnet18_cifar100 | ResNet-18 CIFAR (referencia del paper) |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible (arquitectura original) |
| Contexto | no aplica | no aplica | no aplica |
| Exactitud CIFAR-100 | 0,7926 (protocolo @v1, sesgada por seleccion en test) | no disponible en la informacion; exchange externo del que se toman los pesos | no disponible en la informacion |
| Licencia | MIT (pesos), Apache-2.0 (codigo) | MIT | MIT (codigo del paper, segun modelos de referencia habituales; no consta en la informacion disponible) |
| Disponibilidad | Repositorio TysirAI, 248 descargas, 0 likes | Repositorio HF externo referenciado (commit `9aafc08f`) | Repositorio publico de codigo referenciado (`edadaltocg/detectors`) |
| Formato | safetensors en etiqueta, pesos externos `pytorch_model.bin` | `pytorch_model.bin` | no aplica |

## Limitaciones y advertencias

- Exactitud sesgada: el checkpoint se selecciono validando sobre el split de test de CIFAR-100; la cifra 0,7926 no es una estimacion imparcial de generalizacion.
- Alcance reducido: el modelo solo clasifica 100 clases de CIFAR-100 sobre imagenes de 32 x 32; no es un clasificador general ni un modelo de lenguaje.
- Preprocesado obligatorio: los resultados solo son validos si se aplica bilinear a 32, center crop a 32 y normalizacion; cambios en el preprocesado degradan la salida.
- Pesos remotos: los pesos no se alojan en el repositorio y se descargan de `edadaltocg/resnet18_cifar100` en un commit concreto con verificacion SHA-256; la disponibilidad del nodo depende de ese repositorio externo.
- Compatibilidad de versiones: el nodo `cls.HubTimmClassifier@1` solo esta disponible en `tysirai` main a partir de la version 0.1.6, con recomendacion de instalar la rama main hasta la siguiente release.
- Dependencia de una ejecucion de example: la unica comprobacion de ejemplo es una sola imagen (leopardo, clase 42); como senala la propia model card, una imagen no mide un modelo.
- Licencias: pesos con licencia MIT y codigo con licencia Apache-2.0; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que supone una incertidumbre para uso comercial del dataset.
- Sin datos de sesgo, alucinacion en sentido generativo ni multilingue: no aplican, pero la informacion no incluye estudios de sesgo o robustez de la CNN.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/ResNet18-CIFAR-100
- Pesos externos originales: https://huggingface.co/edadaltocg/resnet18_cifar100/resolve/9aafc08f99538685c54941ee8a54e942e5d8980e/pytorch_model.bin
- Repositorio externo de pesos: https://huggingface.co/edadaltocg/resnet18_cifar100 (commit `9aafc08f99538685c54941ee8a54e942e5d8980e`)
- Codigo original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v2/samples/cifar/leopard.jpg
- Origen y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v2/samples/README.md
- Paper: https://arxiv.org/abs/1512.03385 (He et al., Deep Residual Learning for Image Recognition, CVPR 2016)
