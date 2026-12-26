# tysirai/ResNet34-CIFAR-100

## Resumen

ResNet34-CIFAR-100 es un modelo de clasificacion de imagenes de 34 capas residuales, entrenado desde cero sobre el conjunto CIFAR-100 (100 clases, imagenes de 32 x 32 pixeles). Los pesos originales fueron entrenados y publicados por Eduardo Dadalto (edadaltocg en Hugging Face) y esta ficha corresponde a un empaquetado "hosted" de TysirAI (tysirai/ResNet34-CIFAR-100) que expone el modelo a traves de un grafo con interfaz tipada: entrada de imagen y salidas `cls:logits`, `cls:probs` y `cls:label`.

La arquitectura es la ResNet-34 descrita por He et al. en el articulo "Deep Residual Learning for Image Recognition" (CVPR 2016, arXiv:1512.03385), adaptada a imagenes de baja resolucion: la primera convolucion es 3 x 3 con stride 1 y sin max pooling, reduciendo el coste computacional respecto a la version de ImageNet. Con aproximadamente 21 millones de parametros y pesos bajo licencia MIT, el modelo alcanza una precision de 0,7978 sobre las 10 000 imagenes de test de CIFAR-100 (valor reportado en la model card original, con la salvedad de que la seleccion de checkpoint se hizo sobre el propio split de test).

Su relevancia practica es acotada pero clara: sirve como linea base reproducible para investigacion en clasificacion de imagenes de baja resolucion, como referencia para experimentos de cuantizacion y destilacion, y como componente de prototipado rapido en pipelines de vision. No es un modelo de proposito general: no es multimodal ni conversacional, y su dominio es estrictamente la clasificacion de 100 clases de CIFAR-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual; primera convolucion 3 x 3 stride 1 sin max pooling) |
| Parametros totales | No disponible explicitamente en la ficha; la ResNet-34 estandar tiene del orden de 21,3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: imagen de 32 x 32 pixeles) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en formato PyTorch `pytorch_model.bin`) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes) |
| Licencia | MIT (pesos); Apache-2.0 (codigo del empaquetado TysirAI) |
| Formato de pesos | `pytorch_model.bin` (checkpoint PyTorch); el repo se etiqueta como `safetensors`, pero los pesos externos se cargan desde `edadaltocg/resnet34_cifar100` en el commit `50cd2c2d5506e750dfbad7be7c80070515206137` |

Datos adicionales de la interfaz: entrada `images` de tipo `image`; salidas `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (int64, opcional). El preprocesado indicado en la model card es redimensionado bilineal a 32, recorte central a 32 y normalizacion, segun el `config.json` del repositorio original.

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional residual de 34 capas con conexiones skip identity, segun el diseno de He et al. (2016). Para imagenes de 32 x 32 se usa una primera convolucion de 3 x 3 con stride 1 y se elimina el max pooling inicial de la version de ImageNet, lo que preserva la resolucion espacial en las primeras etapas. El modelo produce logits sobre 100 clases, que la interfaz de TysirAI expone ademas como probabilidades y etiqueta argmax.

El entrenamiento se realizo sobre CIFAR-100 (datos referenciados como `tysirai/CIFAR-100@v1` para train y validacion) desde cero, segun la model card original y el script `scripts/train.py` del repositorio `edadaltocg/detectors`. No se documenta el numero de tokens/epocas, la composicion exacta del dataset ni el uso de tecnicas de regularizacion o aumento de datos en la informacion disponible. Tampoco consta RLHF, DPO ni ajuste por preferencias: no aplica en una tarea de clasificacion supervisada. El empaquetado TysirAI no copia los pesos: el grafo descarga `pytorch_model.bin` del repositorio original en un commit fijado y verifica su SHA-256. La model card reporta una fidelidad numerica de 0,0e+00 en los logits frente a una red construida con el codigo original sobre 8 imagenes sinteticas de 32 x 32, con tolerancias de 0,001 en `cls:logits` y `cls:probs`.

## Capacidades

- Clasificacion de imagenes en 100 clases de CIFAR-100 sobre imagenes de 32 x 32 pixeles.
- Salida de logits por clase, probabilidades (softmax) y etiqueta predicha.
- Inferencia por lotes (tensor de forma B x C en la salida).
- Verificacion de integridad de pesos mediante SHA-256 en la carga.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento, vision de alta resolucion ni audio.

## Casos de uso

- Linea base academica en clasificacion de imagenes de baja resolucion: util para comparar tecnicas de aumento de datos, regularizacion o inicializacion frente a una referencia reproducible con pesos MIT.
- Prototipado rapido de pipelines de vision en 32 x 32: por ejemplo, clasificacion de miniaturas, iconos o recortes de baja resolucion en una demo interna, aprovechando la interfaz tipada de TysirAI.
- Experimentos de cuantizacion y compresion: al ser una CNN de ~21 millones de parametros con arquitectura estandar, sirve para medir el impacto de int8 o pruning en precision sobre un dataset conocido.
- Destilacion de conocimiento: como teacher o student en ejercicios de destilacion sobre CIFAR-100, donde se dispone de etiquetas de 100 clases y de probabilidades de salida.
- Aprendizaje por transferencia: como extractor de caracteristicas congelado para tareas derivadas con imagenes de baja resolucion, aunque el dominio de origen es limitado a las 100 clases de CIFAR-100.
- Evaluacion de reproducibilidad de empaquetados: el par commit fijado + SHA-256 + fidelidad reportada permite auditar la cadena de custodia de los pesos en un entorno de investigacion o docencia.

## Benchmarks y rendimiento

Datos proporcionados en la informacion disponible:

| Conjunto | Metrica | Valor | Observaciones |
|---|---|---|---|
| CIFAR-100 test (10 000 imagenes) | Accuracy | 0,7978 | Valor de la model card original; checkpoint seleccionado sobre el test split, por lo que la cifra es optimista |
| Fidelidad sintetica (8 imagenes 32 x 32) | Diferencia maxima de logits frente a la red original | 0,0e+00 | atol = 0,001; rtol = 0 en `cls:logits` y `cls:probs` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 85 MB en pesos float32 (~21,3 millones de parametros) mas el coste de activaciones para el tamano de lote; no se proporcionan medidas exactas en la ficha.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote; por su tamano, modelos como RTX 4090, A100 o H100 no son necesarios y resultan sobredimensionados.
- Cabe holgadamente en GPU de consumo (Incluidas GPU integradas y CPU) para lotes pequenos o moderados.
- Opciones de despliegue: el empaquetado usa la libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet34-CIFAR-100@v1")`); los pesos originales son un checkpoint PyTorch estandar compatible con PyTorch, y pueden exportarse a ONNX posteriormente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de version: el nodo `cls.HubTimmClassifier@1` esta presente en TysirAI a partir de v0.1.6; hasta la siguiente release debe instalarse la rama main.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento CIFAR-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-34 CIFAR-100 (este modelo, empaquetado TysirAI) | ~21 millones | Imagen 32 x 32 | 0,7978 accuracy (test) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (grafo hosted, pesos externos) |
| `edadaltocg/resnet34_cifar100` (modelo original) | ~21 millones | Imagen 32 x 32 | 0,7978 accuracy (test) | MIT | Hugging Face |
| ResNet-18 / ResNet-50 CIFAR-100 (variantes del mismo linaje `edadaltocg/detectors`) | No disponible en esta informacion | Imagen 32 x 32 | No disponible | MIT (segun el repositorio original) | Hugging Face |
| Otras CNN clasicas para CIFAR-100 (VGG, DenseNet) | No disponible | Imagen 32 x 32 | No disponible | No disponible | No disponible |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el modelo empaquetado difiere del original solo en la interfaz de ejecucion y en la verificacion de integridad de los pesos.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo; el modelo hereda los sesgos del dataset CIFAR-100, con 100 clases y 600 imagenes por clase, lo que limita la diversidad de dominios y condiciones de captura.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en el sentido de asignar una de las 100 clases con alta confianza a imagenes fuera de distribucion; no existe mecanismo de rechazo o "clase desconocida".
- Preprocesado estricto: el modelo espera imagenes redimensionadas a 32 con interpolacion bilineal, recorte central a 32 y normalizacion; desviarse de este pipeline degrada la precision.
- Precision optimista: la model card original advierte de que el checkpoint se selecciono sobre el split de test (el script de entrenamiento valida sobre test), por lo que el 0,7978 no es una estimacion insesgada de generalizacion.
- Licencia: pesos MIT y codigo Apache-2.0, ambos permisivos para uso comercial; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que debe tenerse en cuenta en despliegues corporativos.
- Dependencia de pesos externos: el grafo hosted no aloja los pesos y los descarga en un commit fijado con verificacion SHA-256; si el repositorio original se retira o cambia, la carga puede fallar.
- Compatibilidad de libreria: el nodo `cls.HubTimmClassifier@1` requiere TysirAI v0.1.6 o superior; hasta entonces, instalacion desde la rama main.
- Dominio muy acotado: no es un clasificador de proposito general; para imagenes reales de mayor resolucion o clases fuera de CIFAR-100 no debe esperarse un rendimiento util.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/tysirai/ResNet34-CIFAR-100
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/resnet34_cifar100
- Checkpoint original (commit fijado): https://huggingface.co/edadaltocg/resnet34_cifar100/resolve/50cd2c2d5506e750dfbad7be7c80070515206137/pytorch_model.bin
- Codigo original de entrenamiento: https://github.com/edadaltocg/detectors
- Paper de la arquitectura: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: https://arxiv.org/abs/1512.03385
- Dataset referenciado en la model card: tysirai/CIFAR-100@v1 (no se proporciona URL directa en la informacion disponible)
