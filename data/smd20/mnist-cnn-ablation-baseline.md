# smd20/mnist-cnn-ablation-baseline

## Resumen

`mnist-cnn-ablation-baseline` es una red neuronal convolucional (CNN) de 421.834 parametros entrenada desde cero sobre el conjunto MNIST para clasificacion de digitos manuscritos (10 clases, imagenes de 28x28 en escala de grises). Lo publica el usuario `smd20` en Hugging Face y actua como linea base de un estudio de ablacion mas amplio sobre arquitecturas CNN.

No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de vision de proposito didactico y experimental, con una arquitectura clasica de dos bloques convolucionales con BatchNorm y ReLU, seguidos de MaxPooling y capas densas con Dropout de 0,5. Su relevancia es metodologica: sirve como punto de referencia reproducible para medir el efecto de eliminar Dropout, eliminar BatchNorm o anadir data augmentation.

El modelo se distribuye como pesos PyTorch (`.pth`) bajo licencia MIT, con un 98,95 % de precision en el conjunto de test de MNIST (105 errores sobre 10.000 imagenes). El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: 2 bloques Conv2d(3x3) + BatchNorm2d + ReLU + MaxPool2d(2x2), seguidos de Flatten, Linear(3136→128), Dropout(0,5) y Linear(128→10) |
| Parametros totales | 421.834 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 1x28x28 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`mnist_baseline_cnn.pth`) |
| Framework | PyTorch |
| Dataset de entrenamiento | MNIST |
| Tarea | Image classification (10 clases: digitos 0-9) |

## Arquitectura y entrenamiento

La red procesa tensores de entrada de forma `(N, 1, 28, 28)`. El primer bloque aplica `Conv2d(1, 32, kernel_size=3, padding=1)` seguido de `BatchNorm2d(32)`, `ReLU` y `MaxPool2d(kernel_size=2, stride=2)`, reduciendo la resolucion a 14x14. El segundo bloque repite el patron con `Conv2d(32, 64, kernel_size=3, padding=1)`, `BatchNorm2d(64)`, `ReLU` y `MaxPool2d(2, 2)`, dejando mapas de 64x7x7. Tras `Flatten` (3136 caracteristicas), una capa `Linear(3136, 128)` con `Dropout(0,5)` alimenta la capa de salida `Linear(128, 10)`.

El entrenamiento se realizo sobre MNIST con PyTorch. La model card no detalla el numero de epocas, el optimizador, el learning rate ni el tamano de batch, por lo que esos hiperparametros figuran como no disponibles. El autor si documenta el contexto de ablacion: la variante sin Dropout presento sobreajuste (precision de entrenamiento del 99,34 % con aumento de la perdida de validacion); la variante sin BatchNorm alcanzo el 99,18 % en test, la cifra mas alta del estudio, aunque el autor senala que BatchNorm es critica en redes mas profundas; y la variante con data augmentation obtuvo el 98,82 %, reduciendo el sobreajuste. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9) a partir de entradas de 1x28x28 en escala de grises.
- Extraccion de caracteristicas convolucionales intermedias (mapas de 32x14x14 y 64x7x7) reutilizables para tareas derivadas.
- Regularizacion mediante Dropout(0,5) y normalizacion por lotes mediante BatchNorm2d en ambas capas convolucionales.
- Reproducibilidad como linea base de ablacion: permite comparar el efecto de quitar Dropout, quitar BatchNorm o anadir data augmentation.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo de razonamiento extendido, vision general (solo digitos MNIST), audio ni otras modalidades.

## Casos de uso

- Docencia y formacion en vision por computador: el modelo y su codigo de definicion permiten ilustrar en un cuaderno PyTorch el ciclo completo de convolucion, normalizacion, pooling, regularizacion y clasificacion, con una arquitectura lo bastante pequena para entrenar en CPU en minutos.
- Linea base reproducible en estudios de ablacion: cualquier investigador que quiera medir el impacto de una modificacion arquitectonica sobre MNIST puede partir de estos pesos y de esta configuracion exacta (421.834 parametros, Dropout 0,5, BatchNorm en ambos bloques) en lugar de reimplementar una referencia.
- Validacion de pipelines de datos y entrenamiento: al ser un modelo diminuto con una metrica conocida (98,95 % en test), sirve para comprobar que un pipeline de carga de MNIST, aumento de datos, bucle de entrenamiento y evaluacion funciona correctamente antes de escalar a modelos mayores.
- Prototipado de lectores de digitos en formularios: en escenarios controlados con digitos segmentados y normalizados a 28x28, el modelo puede integrarse como clasificador de bajo coste en un pipeline de OCR de campos numericos.
- Pruebas de integracion de despliegue: por su tamano (menos de 2 MB de pesos en float32) es util para validar el empaquetado, la serializacion y la inferencia en entornos como TorchServe, ONNX Runtime o servicios embebidos antes de pasar a modelos de produccion.
- Referencia comparativa en articulos y cuadernos: los resultados de las cuatro variantes del estudio (98,95 % base, 99,18 % sin BatchNorm, 98,82 % con augmentation, sobreajuste sin Dropout) permiten discutir el compromiso entre precision y generalizacion en redes pequenas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| mnist-cnn-ablation-baseline | MNIST | Test Accuracy | 98,95 % | No |

Resultados de las variantes del estudio de ablacion, segun la model card:

| Variante | Resultado reportado | Observacion del autor |
|---|---|---|
| Baseline (con Dropout y BatchNorm) | 98,95 % en test (105 errores de 10.000) | Linea base |
| Sin Dropout | 99,34 % en entrenamiento | Sobreajuste; la perdida de validacion aumento |
| Sin BatchNorm | 99,18 % en test | Mejor cifra en MNIST, pero BatchNorm es critica en redes profundas |
| Con data augmentation | 98,82 % en test | Reduce el sobreajuste |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (421.834 parametros, aproximadamente 1,7 MB de pesos mas activaciones de unos pocos MB por lote). Cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU, en cualquier GTX/RTX, y en aceleradores integrados. Para entrenamiento, una GPU consumer de gama baja (por ejemplo, GTX 1650 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida la RTX 4090, la RTX 3060 o GPUs integradas con soporte CUDA.
- Opciones de despliegue: inferencia nativa en PyTorch cargando `mnist_baseline_cnn.pth`; exportacion a ONNX y ejecucion con ONNX Runtime; TorchScript; despliegue como servicio con TorchServe. No se proporcionan pesos GGUF ni formatos para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por lote en CPU y sub-milisegundo en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision en MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnist-cnn-ablation-baseline | 421.834 | 1x28x28 | 98,95 % (test, declarado) | MIT | Hugging Face, pesos `.pth` |
| Variante sin BatchNorm del mismo estudio | no disponible | 1x28x28 | 99,18 % (test, declarado) | MIT (mismo estudio) | No distribuida como repositorio independiente |
| Variante con data augmentation del mismo estudio | no disponible | 1x28x28 | 98,82 % (test, declarado) | MIT (mismo estudio) | No distribuida como repositorio independiente |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio estudio de ablacion.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos MNIST (28x28, escala de grises, centrados y normalizados). No generaliza a otros dominios visuales ni a digitos en condiciones de escaneo reales sin preprocesado.
- Precision declarada no verificada: el 98,95 % proviene del `model-index` del autor con `verified: false`; no hay evaluacion independiente.
- Riesgo de sobreajuste en configuraciones modificadas: el propio estudio muestra que eliminar Dropout degrada la generalizacion, por lo que reentrenar sin regularizacion puede producir modelos peores.
- Sin informacion de sesgos: la model card no documenta sesgos por estilo de escritura, procedencia de los datos ni subgrupos; MNIST tiene una distribucion de escritura concreta que puede no representar a todos los usuarios.
- Sin cuantizacion documentada: no se ofrecen pesos en int8, ONNX cuantizado ni otras variantes optimizadas; el usuario debe convertir el modelo si necesita reducir latencia o tamano.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el autor pide citar el repositorio de GitHub del estudio de ablacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No apto para produccion en tareas de vision general: es una linea base de investigacion, no un clasificador entrenado para datos del mundo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smd20/mnist-cnn-ablation-baseline
- Repositorio de GitHub del estudio de ablacion citado por el autor: no disponible como URL en la informacion proporcionada (la model card lo menciona como "Ablation Study of CNN Architectures on MNIST")
- Dataset MNIST: no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
