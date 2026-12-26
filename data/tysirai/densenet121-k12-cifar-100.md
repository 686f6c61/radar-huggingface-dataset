# tysirai/DenseNet121-k12-CIFAR-100

## Resumen

DenseNet121-k12-CIFAR-100 es un modelo de clasificacion de imagenes publicado por el usuario tysirai en Hugging Face bajo el formato de su propia libreria (tysirai). No es un entrenamiento original de tysirai: se trata de un wrapper "hosted" que carga los pesos externos de `edadaltocg/densenet121_cifar100` (commit `745a9ffe`), entrenados por Eduardo Dadalto, y los expone a traves de un grafo de inferencia con validacion de SHA-256.

La arquitectura es una DenseNet-121 reducida para imagenes de 32 x 32: growth rate de 12 en lugar de 32, primera convolucion de 3 x 3 y sin max pooling, lo que la hace bastante mas pequena que la DenseNet-121 del paper original (Huang et al., CVPR 2017, arXiv:1608.06993). El modelo clasifica en las 100 clases de CIFAR-100 y reporta una accuracy de 0,7619 sobre el conjunto de test (10.000 imagenes).

Su relevancia es limitada pero concreta: sirve como ejemplo de publicacion reproducible de un modelo pequeno de vision con pesos enlazados externamente, verificacion de fidelidad numerica (atol 0,001 en logits y probs) y trazabilidad de licencias. Es un modelo de investigacion o de bajo coste computacional, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 reducida (growth rate 12, conv 3x3 inicial, sin max pooling) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 32 x 32 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles estandar de CIFAR-100) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento "none stated" |
| Formato de pesos | pesos externos en `pytorch_model.bin` (no copiados al repo); repo con `safetensors` segun tags |

## Arquitectura y entrenamiento

DenseNet es una red convolucional donde cada capa concatena sus salidas con las de todas las capas anteriores del mismo bloque, lo que favorece la reutilizacion de caracteristicas y reduce el numero de parametros frente a resnets de profundidad comparable. En esta variante concreta, pensada para CIFAR-100, el growth rate se reduce de 32 a 12 y se elimina el max pooling tras la primera convolucion (que pasa a ser de 3 x 3), adaptando la red a la resolucion nativa de 32 x 32.

El preprocesado, segun el `config.json` del repositorio original, redimensiona la imagen a 36 con interpolacion bilineal, aplica un center crop a 32 y normaliza. El entrenamiento se realise con el script `scripts/train.py` del repositorio `edadaltocg/detectors` sobre los splits de `tysirai/CIFAR-100@v1` (train y validation). Un detalle relevante: el script original valida sobre el split de test de CIFAR-100 y selecciona los pesos con mejor accuracy en ese split, por lo que la cifra reportada (0,7619) es optimista. No se documenta el uso de RLHF, DPO ni tecnicas de destilacion.

## Capacidades

- Clasificacion de imagenes de 32 x 32 RGB en 100 clases de CIFAR-100.
- Devuelve logits (`cls:logits`, tensor B x C), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Inferencia por lotes (dimensión B en los tensores de salida).
- Integracion con la libreria `tysirai` mediante `tysirai.load("hf://tysirai/DenseNet121-k12-CIFAR-100@v1")`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni vision de alta resolucion.

## Casos de uso

- Prototipado rapido de clasificadores de baja resolucion: permite validar pipelines de image classification en entornos de recursos limitados sin entrenar desde cero, a partir del checkpoint de Dadalto.
- Docencia y experimentacion con DenseNet: sirve para explicar el mecanismo de concatenacion de caracteristicas y el efecto del growth rate sobre el numero de parametros comparando k=12 frente a k=32.
- Verificacion de fidelidad numerica: el grafo declara tolerancias (atol 0,001, rtol 0) sobre logits y probs frente a la red original, lo que permite usar el modelo como referencia en pruebas de reimplementaciones.
- Clasificacion de miniaturas o crops pequenos en sistemas embebidos: el coste de una DenseNet con growth rate 12 es bajo y cabe en CPU; adecuado para demos de clasificacion de objetos o categorias CIFAR en dispositivos sin GPU.
- Benchmark interno de librerias de inferencia: al cargar pesos externos con comprobacion SHA-256, es util como caso de prueba de motores de despliegue en cuanto a gestion de pesos remotos y cache.
- Base para fine-tuning academico: partiendo del checkpoint con accuracy 0,7619 en CIFAR-100, se puede reentrenar la cabeza de clasificacion para subconjuntos de clases o datasets de 32 x 32 similares.
- Trazabilidad de licencias: util en auditorias de modelos donde se requiere separar licencias de codigo (Apache-2.0), pesos (MIT) y datos (no especificada).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Nota |
|---|---|---|---|
| CIFAR-100 test (10.000 imagenes, protocolo cls/cifar-100@v1) | Accuracy | 0,7619 | Valor de la model card original; ponderado de forma optimista por seleccion de checkpoint sobre test |
| Fidelidad numerica (8 imagenes sinteticas 32 x 32) | Diferencia maxima en logits | 0,0e+00 | Coincidencia exacta con la red del codigo original |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en imagenes de mayor resolucion o en tareas de transferencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; una DenseNet con growth rate 12 opera en el rango de decenas de MB de pesos, compatible con GPU consumer de 4-8 GB y con ejecucion en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 o superior) es sobrada; tambien A100/H100 para lotes grandes, aunque el modelo no las aprovecha.
- Cabe en GPU consumer: si, practicamente todas las GPU consumer recientes.
- Opciones de despliegue: la libreria `tysirai` (con el nodo `cls.HubTimmClassifier@1` para versiones posteriores a v0.1.6, rama main hasta la siguiente release); exportacion a otros runtimes (ONNX, TorchScript, etc.) no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy CIFAR-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DenseNet121-k12-CIFAR-100 | no disponible (DenseNet-121 reducida, k=12) | 32 x 32 | 0,7619 (test, optimista) | MIT (pesos) | Hugging Face, via tysirai |
| edadaltocg/densenet121_cifar100 | fuente original de los pesos | 32 x 32 | 0,7619 | MIT | Hugging Face |
| DenseNet-121 original (ImageNet, Huang et al.) | ~8 M | 224 x 224 | no aplica (ImageNet) | BSD-3 en codigo original | Varias implementaciones |
| ResNet-18 reducida para CIFAR-100 | no disponible en la informacion | 32 x 32 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La accuracy reportada (0,7619) es optimista: el checkpoint se selecciono sobre el propio split de test de CIFAR-100, lo que introduce sesgo de seleccion.
- Los pesos no estan alojados en este repositorio: la inferencia depende de que `edadaltocg/densenet121_cifar100` en el commit `745a9ffe` siga disponible y de que el SHA-256 coincida.
- La licencia de los datos de entrenamiento no esta declarada ("none stated"), aunque CIFAR-100 tiene su propia licencia y condiciones de uso que deben respetarse.
- El nodo `cls.HubTimmClassifier@1` solo esta en `tysirai` a partir de la rama main posterior a v0.1.6; en versiones anteriores el modelo no cargara sin instalar main.
- No es un modelo multilingue ni de proposito general: solo clasifica imagenes de 32 x 32 en las 100 clases de CIFAR-100; entradas de otra resolucion o dominio requieren reescalado y probablemente degradaran.
- Sin cuantizaciones ni formatos alternativos documentados; el despliegue fuera de la libreria tysirai requiere exportacion manual.
- Sin datos publicados de sesgos, robustez adversarial o rendimiento por clase; la evaluacion debe hacerse localmente antes de cualquier uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/DenseNet121-k12-CIFAR-100
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/densenet121_cifar100
- Commit de los pesos: https://huggingface.co/edadaltocg/densenet121_cifar100/tree/745a9ffec95bce9c2a51b55319d93fe31bbd7342
- Paper DenseNet (arXiv): https://arxiv.org/abs/1608.06993
- Codigo original (detectors): https://github.com/edadaltocg/detectors
