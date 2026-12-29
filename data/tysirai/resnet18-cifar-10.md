# tysirai/ResNet18-CIFAR-10

## Resumen

`tysirai/ResNet18-CIFAR-10` es una publicación alojada (*hosted*) de un clasificador de imágenes ResNet-18 adaptado a CIFAR-10 (imágenes de 32 x 32 píxeles) y empaquetado por la plataforma TysirAI bajo el identificador `tysirai/ResNet18-CIFAR-10`, versión v1. Los pesos originales no se copian en el repositorio: el grafo de la plataforma carga `pytorch_model.bin` del repositorio `edadaltocg/resnet18_cifar10`, en el commit `ccacbae365101b9bfa45e1f17f4acac30c2601b2`, y verifica su SHA-256. El modelo original fue entrenado y publicado por Eduardo Dadalto (edadaltocg en Hugging Face).

Resuelve el problema de clasificación de imágenes en 10 clases (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) sobre el conjunto de evaluación CIFAR-10 de 10.000 imágenes, con una precisión declarada de 0,9498 según la model card del modelo original. Su relevancia es de infraestructura: sirve como referencia reproducible y verificable de inferencia de clasificación de imágenes dentro del ecosistema TysirAI, con una interfaz tipada (`images` de entrada; `cls:logits`, `cls:probs` y `cls:label` de salida) y una comprobación de fidelidad de logits con tolerancia `atol = 0,001` frente a una red construida según el código original.

La arquitectura es una CNN residual ResNet-18 adaptada a entradas de 32 x 32 (primera convolución de 3 x 3, stride 1 y sin *max pooling*), con pesos en formato safetensors y licencia MIT. El repositorio ocupa 0,0 GB porque únicamente contiene el grafo y los metadatos, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual), adaptada a entradas de 32 x 32: primera convolucion de 3 x 3 con stride 1 y sin max pooling |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes); la model card indica redimensionado bilineal a 32, recorte central a 32 y normalizacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (tarea de vision); la informacion de idiomas no esta disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: no especificada |
| Formato de pesos | safetensors en el repositorio; los pesos externos de `edadaltocg/resnet18_cifar10` se cargan como `pytorch_model.bin` |

## Arquitectura y entrenamiento

ResNet-18 es una red neuronal convolucional residual introducida en He et al., *Deep Residual Learning for Image Recognition* (CVPR 2016, arXiv:1512.03385), con bloques residuales de identidad y proyecciones para el cambio de dimensión entre etapas. En esta variante para CIFAR-10 se sustituye la primera capa habitual de 7 x 7 con stride 2 y el *max pooling* por una convolución de 3 x 3 con stride 1, de modo que la red opera sobre imágenes de 32 x 32 píxeles sin reducción inicial de resolución. El preprocesado, según el `config.json` del repositorio original, consiste en redimensionado bilineal a 32, recorte central a 32 y normalización.

El modelo se entrenó sobre CIFAR-10, referencia en la model card como `tysirai/CIFAR-10@v1` para entrenamiento y validación. La model card no proporciona el número de tokens, la composición detallada del *dataset* ni si se aplicaron técnicas de ajuste por refuerzo o preferencias; tampoco disponible el detalle de aumentos de datos o hiperparámetros. Se documenta una innovación de trazabilidad, no de arquitectura: el grafo verifica el SHA-256 de los pesos externos y la fidelidad numérica, declarando que las logits coinciden con una red construida según el código original con una diferencia de 0,0e+00 sobre 8 imágenes sintéticas de 32 x 32. El nodo `cls.HubTimmClassifier@1` está en TysirAI a partir de v0.1.6, por lo que la model card recomienda instalar la rama principal hasta la siguiente versión.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10, con etiqueta textual, *logits* y probabilidades (`cls:label`, `cls:logits`, `cls:probs`).
- Entrada tipada de tipo `image` y salida tensorial por lotes (`Tensor(B, C)` para logits y probabilidades, `Tensor(B) int64` para etiquetas), de modo que admite inferencia en *batch*.
- Ejecución en CPU: la model card muestra una ejecución completa con tysirai 0.1.8 en CPU.
- Verificación de integridad de pesos externos mediante SHA-256.
- No dispone de soporte de *tool calling*, capacidades de agentes, razonamiento multipaso, generación de texto, código, matemáticas, audio ni visión general más allá de la clasificación de imágenes de 32 x 32.
- Capacidades multilingües: no aplica (no es un modelo de lenguaje).

## Casos de uso

- Clasificación de imágenes de 32 x 32 en *pipelines* de investigación: reproducción de experimentos sobre CIFAR-10 como línea base de referencia, aprovechando que los *logits* coinciden con la implementación original dentro de la tolerancia declarada.
- Validación de infraestructuras de inferencia: el modelo sirve como caso de prueba de extremo a extremo para comprobar la corrección de una plataforma de despliegue, incluida la carga y verificación de pesos externos.
- Clasificación por lotes en CPU: al estar soportada la ejecución en CPU con salida en *batches*, puede usarse para etiquetar lotes de imágenes de bajo tamaño en entornos sin GPU.
- Educación y demostraciones de visión por computador: su tamaño reducido y su 95 % de precisión declarada lo hacen adecuado para ilustrar conceptos de CNNs residuales y residual learning en talleres y cuadernos reproducibles.
- Preetiquetado rápido en prototipos de clasificación: sobre imágenes pequeñas y de dominio cercano a CIFAR-10 puede servir para generar etiquetas iniciales que luego se revisen manualmente.
- *Benchmarking* de plataformas de modelos: comparar latencia y resultados con `cls:probs` frente a otras implementaciones (PyTorch nativa, torchvision) usando como referencia la salida publicada en la model card (`cat` con probabilidad 0,7080 en el ejemplo).

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Observacion |
|---|---|---|---|
| CIFAR-10 test (10.000 imagenes, protocolo `cls/cifar-10@v1`) | Accuracy | 0,9498 | Valor de la model card del modelo original; declarado optimista porque el checkpoint se selecciono sobre el propio conjunto de test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje ni de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la informacion proporcionada; por el tipo de arquitectura (ResNet-18 para 32 x 32) el modelo es de tamano reducido y cabe con holgura en cualquier GPU *consumer*, si bien no se publica una cifra concreta.
- GPU recomendadas: no se publican recomendaciones; la model card documenta ejecucion en CPU, por lo que el modelo es funcional sin GPU.
- GPU *consumer*: cabe previsiblemente en todas, pero el dato concreto no esta disponible.
- Opciones de despliegue: el ejemplo oficial usa la libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet18-CIFAR-10@v1")`) y requiere la rama principal de la libreria hasta la version siguiente a v0.1.6 por el nodo `cls.HubTimmClassifier@1`. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y no aplican a este tipo de modelo.
- Latencia y *throughput*: no disponibles. La model card solo muestra una ejecucion de ejemplo en CPU con tysirai 0.1.8 fechada el 2026-12-29, sin tiempos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tarea / contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ResNet18-CIFAR-10 | ResNet-18 para 32 x 32 | no disponible | Clasificacion CIFAR-10 | 0,9498 accuracy en test (optimista) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, hosted en TysirAI |
| edadaltocg/resnet18_cifar10 | ResNet-18 para 32 x 32 | no disponible | Clasificacion CIFAR-10 | misma fuente de pesos; accuracy 0,9498 | MIT | Hugging Face (pesos externos) |
| Otras CNN clasicas (p. ej. VGG o MobileNet) | CNN | no disponible | Clasificacion de imagenes | no disponible en la informacion proporcionada | no disponible | no disponible |

Los datos de otros modelos comparables no estan disponibles en la informacion proporcionada; la unica comparacion documentada es con el repositorio de origen `edadaltocg/resnet18_cifar10`, del que este modelo carga los pesos.

## Limitaciones y advertencias

- La accuracy de 0,9498 es optimista: el script de entrenamiento del autor (`scripts/train.py` de `detectors`) valida sobre el conjunto de test de CIFAR-10 y conserva los pesos con mejor accuracy en ese mismo conjunto, por lo que el valor no es una estimacion imparcial de generalizacion.
- Sesgos conocidos: no se documentan, pero el entrenamiento con CIFAR-10 hereda las limitaciones de dominio y desbalances de ese conjunto (10 clases, 32 x 32 píxeles).
- Riesgo de alucinacion en el sentido de clasificacion erronea con confianza alta: el modelo siempre devuelve una de las 10 clases, incluso para imagenes fuera de dominio o de resolucion mayor; no dispone de rechazo ni puntuacion de abstencion.
- Limitaciones de entrada: el modelo espera imagenes de 32 x 32 tras redimensionado bilineal, recorte central y normalizacion; imagenes grandes o dominios alejados de CIFAR-10 degradaran el resultado.
- Restricciones de licencia: pesos bajo MIT y codigo bajo Apache-2.0, ambos permisivos y aptos para uso comercial; la licencia de los datos de entrenamiento no se especifica en la model card.
- Caveats de produccion: el repositorio no aloja los pesos (depende de un repositorio externo en un commit concreto y de la verificacion SHA-256), el repositorio ocupa 0,0 GB y el nodo `cls.HubTimmClassifier@1` solo esta en la rama principal de tysirai tras v0.1.6, lo que exige vigilar los cambios de version.
- El modelo no tiene capacidades de lenguaje, agentes ni generacion; no es adecuado para tareas fuera de clasificacion de imagenes.
- No se publican idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet18-CIFAR-10
- Repositorio de pesos externos: https://huggingface.co/edadaltocg/resnet18_cifar10
- Pesos externos en el commit fijado: https://huggingface.co/edadaltocg/resnet18_cifar10/resolve/ccacbae365101b9bfa45e1f17f4acac30c2601b2/pytorch_model.bin
- Codigo original: https://github.com/edadaltocg/detectors
- Paper: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: https://arxiv.org/abs/1512.03385
- Ejemplo de entrada (cifar/cat.jpg): https://github.com/tysirai/examples/blob/samples-v1/samples/cifar/cat.jpg
- README y licencias de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
