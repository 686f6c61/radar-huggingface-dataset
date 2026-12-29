# tysirai/ResNet50-CIFAR-10

## Resumen

ResNet50-CIFAR-10 es un modelo de clasificacion de imagenes publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/ResNet50-CIFAR-10`. Se trata de un envoltorio ("hosted") de la arquitectura ResNet-50 entrenada especificamente sobre el conjunto CIFAR-10 (32 x 32 pixeles, 10 clases) por Eduardo Dadalto (edadaltocg). El modelo original procede del paper de He et al. "Deep Residual Learning for Image Recognition" (CVPR 2016, arXiv:1512.03385), y las pesos se cargan desde el repositorio `edadaltocg/resnet50_cifar10` en un commit fijado, sin copiarse en este repositorio.

Resuelve el problema de clasificacion de imagenes de baja resolucion en 10 categorias (avion, coche, pajaro, gato, ciervo, perro, rana, caballo, barco y camion). Su relevancia es practica: permite invocar un clasificador ResNet-50 entrenado en CIFAR-10 mediante una API declarativa (`tysirai.load("hf://tysirai/ResNet50-CIFAR-10@v1")`) con salidas tipadas (`cls:logits`, `cls:probs`, `cls:label`), lo que simplifica la integracion en pipelines de inferencia y reproduce fielmente los logits del codigo original.

La arquitectura es una ResNet-50 adaptada a imagenes de 32 x 32: primera convolucion 3 x 3 con stride 1 y sin max pooling, segun indica la model card. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su interes esta en servir de referencia reproducible para tareas de clasificacion de imagenes pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, variante para 32 x 32: conv 3 x 3 stride 1 sin max pooling) |
| Parametros totales | no disponible (ResNet-50 estandar ronda los 25,6 M, pero la model card no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 32 x 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de clasificacion de imagenes); el repo no declara idiomas |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento "none stated" |
| Formato de pesos | safetensors en el repo (tags); los pesos reales se cargan como `pytorch_model.bin` desde `edadaltocg/resnet50_cifar10` en el commit `057f6b2e8bfe5330818f3478389e87d7721bbb3a` con verificacion SHA-256 |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional residual con bloques de atajos (skip connections) que mitiga el problema de desvanecimiento del gradiente en redes profundas. En esta variante para CIFAR-10, la primera capa es una convolucion 3 x 3 con stride 1 y sin max pooling, en lugar de la configuracion 7 x 7 stride 2 + max pooling del ImageNet original, para no reducir en exceso una entrada de 32 x 32. La salida es un vector de 10 logits, uno por clase de CIFAR-10.

El preprocesado, segun la configuracion del repositorio original, redimensiona la imagen a 32 (interpolacion bilineal), aplica un center crop a 32 y normaliza. El entrenamiento se hizo sobre CIFAR-10 (conjunto de entrenamiento y validacion `tysirai/CIFAR-10@v1`) por Eduardo Dadalto con el codigo del repo `edadaltocg/detectors`. Un detalle importante: el script de entrenamiento del autor valida sobre el split de test de CIFAR-10 y conserva los pesos con mejor precision en test, por lo que la metrica reportada es optimista. La model card reporta una fidelidad de logits de 0,0e+00 frente a una red construida segun el codigo original sobre 8 imagenes sinteticas de 32 x 32, y tolerancias de fidelidad de atol 0,001 / rtol 0 para `cls:logits` y `cls:probs`.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10: avion, coche, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Salidas tipadas: logits (`cls:logits`, `Tensor(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Procesado por lotes (dimenson B en los tensores de salida) y ejecucion en CPU, segun el ejemplo de la model card (tysirai 0.1.8).
- Carga declarativa de pesos externos desde `edadaltocg/resnet50_cifar10` en un commit fijado con verificacion SHA-256.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision de alta resolucion, audio ni deteccion de objetos (solo clasificacion de imagen completa).

## Casos de uso

- Clasificacion rapida de imagenes de baja resolucion en prototipos: el modelo acepta tensores `(1, 3, H, W)`, redimensiona a 32 x 32 y devuelve la clase predicha, adecuado para validar pipelines de vision con datos tipo CIFAR-10.
- Referencia reproducible para investigacion: los logits coinciden con el codigo original dentro de 0,0e+00 sobre un conjunto de fidelidad, por lo que sirve para comparar implementaciones o reentrenamientos contra una linea base estable.
- Docencia y ejemplos de CNN residuales: al ser ResNet-50 con una licencia permisiva MIT en pesos y Apache-2.0 en codigo, es util para ensenar aprendizaje profundo con un modelo pequeno y bien conocido.
- Integracion en APIs de inferencia declarativas: la API `tysirai.load(...)` con slots de entrada/salida definidos permite incorporar el clasificador a un grafo de inferencia sin gestionar manualmente la carga de pesos.
- Validacion de datos y control de calidad visual: clasificar miniaturas de 32 x 32 en conjuntos etiquetados para detectar errores de etiquetado o duplicados antes de entrenar modelos mas grandes.
- Clasificacion en dispositivos con recursos limitados: un ResNet-50 sobre imagenes de 32 x 32 se ejecuta en CPU con latencia baja, segun demuestra el ejemplo de la model card, aunque no se publican cifras concretas de throughput.
- Benchmark de pipelines de vision: usar la precision de referencia (0,9465 en test de CIFAR-10, protocolo cls/cifar-10@v1 con 10.000 imagenes) como metrica para comprobar el correcto funcionamiento de un entorno de despliegue.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CIFAR-10 test set (protocolo cls/cifar-10@v1, 10.000 imagenes) | Accuracy 0,9465 | Valor de la model card original; el checkpoint se selecciono sobre el split de test, por lo que la cifra es optimista |
| Fidelidad de logits (8 imagenes sinteticas 32 x 32) | Diferencia maxima 0,0e+00 | Frente a una red construida segun el codigo original |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; un ResNet-50 en precision completa ocupa del orden de decenas de MB en pesos, pero el dato no esta declarado.
- GPU recomendadas: no disponibles; el ejemplo de la model card se ejecuto en CPU con tysirai 0.1.8.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna con al menos 2 GB de memoria, aunque la informacion disponible no lo confirma explicitamente.
- Opciones de despliegue: libreria `tysirai` (version 0.1.8 en el ejemplo, con la advertencia de que el nodo `cls.HubTimmClassifier@1` requiere la rama main hasta la siguiente release); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card solo indica una ejecucion de ejemplo en CPU sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ResNet50-CIFAR-10 | no disponible (ResNet-50) | Imagen 32 x 32 | no aplica | Accuracy CIFAR-10 0,9465 (optimista) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, 256 descargas, 0 likes |
| edadaltocg/resnet50_cifar10 | no disponible (ResNet-50) | Imagen 32 x 32 | no aplica | Accuracy CIFAR-10 0,9465 | MIT | Hugging Face (repositorio original de pesos) |
| Otras CNN pequenas para CIFAR-10 (ResNet-18, VGG) | no disponible | Imagen 32 x 32 | no aplica | no disponible | variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico comparable documentado es el repositorio original de pesos `edadaltocg/resnet50_cifar10`, del que este modelo depende.

## Limitaciones y advertencias

- Precision optimista: el checkpoint se selecciono sobre el split de test de CIFAR-10, por lo que el 0,9465 reportado no es una estimacion imparcial de generalizacion.
- Dependencia de pesos externos: los pesos no se alojan en el repositorio `tysirai/ResNet50-CIFAR-10`; se cargan desde `edadaltocg/resnet50_cifar10` en un commit fijado y se verifica su SHA-256, lo que introduce una dependencia de red y de disponibilidad del repositorio original.
- Licencia de datos de entrenamiento no declarada ("none stated"): conviene revisar los terminos de CIFAR-10 antes de usos comerciales.
- Ambito muy restringido: solo clasifica imagenes de 32 x 32 en 10 clases; no es adecuado para imagenes de alta resolucion ni para tareas fuera de CIFAR-10.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- Sin datos de sesgo ni de robustez: la model card no documenta sesgos conocidos ni evaluaciones de alucinacion (no aplica alucinacion textual, pero si errores de clasificacion).
- Versiones de libreria: el nodo `cls.HubTimmClassifier@1` solo esta en la rama main de TysirAI despues de la version 0.1.6, por lo que en produccion hay que fijar versiones o instalar desde main hasta la siguiente release.
- Tamano del repo reportado como 0.0 GB, coherente con que los pesos no se copian en el repositorio; no se debe interpretar como ausencia de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ResNet50-CIFAR-10
- Repositorio original de pesos: https://huggingface.co/edadaltocg/resnet50_cifar10
- Commit de pesos: https://huggingface.co/edadaltocg/resnet50_cifar10/resolve/057f6b2e8bfe5330818f3478389e87d7721bbb3a/pytorch_model.bin
- Paper: https://arxiv.org/abs/1512.03385
- Codigo original: https://github.com/edadaltocg/detectors
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cifar/cat.jpg
- Fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
