# torchtsetlin/mnist-flat-tsetlin

## Resumen

mnist-flat-tsetlin es una Tsetlin machine plana (no convolucional) para clasificación de dígitos manuscritos, entrenada con la librería torchtsetlin y publicada por el autor del mismo proyecto. No es un transformer ni una red neuronal convencional: no tiene capas ocultas ni pesos en coma flotante, sino que decide por votación de cláusulas, donde cada cláusula es una regla legible en forma de conjunción de condiciones sobre píxeles fijos.

El modelo parte de la imagen de 28 × 28, la binariza con un umbral (píxel activo si pixel / 255 > 0.3) y genera 784 bits de entrada (1.568 literales contando cada píxel y su negación). Cada dígito dispone de 1.000 cláusulas ponderadas, la mitad a favor y la mitad en contra, y la predicción es el dígito con mayor suma de votos. Alcanza un 97,32 % de accuracy en el conjunto de test de MNIST con 15,69 millones de parámetros y un fichero de pesos de 15,7 MB.

Su relevancia es fundamentalmente práctica y educativa: demuestra que un modelo interpretable basado en reglas, entrenado en 51 segundos en una RTX 3090, puede resolver MNIST con precisión competitiva, y permite inspeccionar las reglas aprendidas directamente. Es un modelo de demostración de la librería torchtsetlin, no un estado del arte del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tsetlin machine plana (sin capas ocultas, basada en cláusulas y votos) |
| Parametros totales | 15.690.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 784 píxeles binarizados) |
| Tipos de cuantizacion | no disponible (los pesos se almacenan como estados de autómata, un byte por autómata) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una Tsetlin machine plana de la clase `torchtsetlin.TsetlinMachine`. La entrada son 784 píxeles binarizados (1.568 literales con sus negaciones). Cada una de las 10 clases dispone de 1.000 cláusulas ponderadas, 10.000 en total; cada cláusula es una conjunción de condiciones sobre píxeles fijos, con una mediana de 2 condiciones y una media de 3,5 (229 de las 10.000 cláusulas están vacías y nunca votan). Los hiperparámetros de especificidad y umbral son T = 100 y s = 10. La predicción se obtiene por suma de votos ponderados por clase.

El entrenamiento usó 55.000 imágenes de MNIST; otras 5.000 se reservaron para elegir época y configuración, y el test se evaluó una sola vez al final. La configuración (1.000 cláusulas por clase, T = 100) se seleccionó entre cuatro ejecuciones de 30 épocas (1.000 o 2.000 cláusulas, T 100 o 200), todas entre el 97,0 % y el 97,3 %; duplicar las cláusulas a 2.000 aumentaba el tamaño del fichero al doble a cambio de 0,2 puntos. El entrenamiento final fue de 60 épocas (mejor resultado en la época 54), batch de 32, feedback por lotes, semilla 0 y torchtsetlin 0.10.0, con un tiempo de 51 segundos en una NVIDIA RTX 3090. No hubo aumento de datos ni ensembling, y es una única ejecución con una sola semilla.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos estilo MNIST (10 clases, entrada de 784 píxeles).
- Interpretabilidad nativa: expone las cláusulas como reglas legibles mediante `model.rules()`, por ejemplo "píxel (12, 7) activo Y píxel (14, 9) inactivo".
- Ejecución en JavaScript puro: el Space de demostración descarga model.safetensors y reproduce las mismas sumas de votos que el modelo en Python sobre las 10.000 imágenes de test.
- Entrenamiento reproducible con el script `train.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, visión general ni audio.

## Casos de uso

- Docencia y divulgación de aprendizaje automático interpretable: el modelo permite mostrar reglas explícitas aprendidas sobre píxeles concretos y comparar su comportamiento con el de una CNN equivalente (mnist-conv-tsetlin).
- Clasificación de dígitos en formularios y documentos escaneados: con entradas preprocesadas al formato MNIST (dígito claro sobre fondo oscuro, escalado a una caja de 20 × 20 y centrado), sirve como clasificador ligero de dígitos aislados.
- Despliegue en entornos con recursos muy limitados: un fichero de 15,7 MB y una inferencia basada en conteo de votos enteros permiten ejecutarlo en CPU o incluso en JavaScript en el navegador.
- Auditoría de decisiones: al poder leer las cláusulas que votan por cada clase, es posible justificar por qué se predijo un dígito concreto, algo útil en entornos donde se exige trazabilidad.
- Pruebas de integración de la librería torchtsetlin: sirve como referencia reproducible (train.py, train.log, semilla 0) para validar versiones de la librería y del pipeline de entrenamiento.
- Prototipado rápido de clasificadores de imágenes binarizadas: el patrón de binarizar la entrada y aprender cláusulas por clase se puede trasladar a otros problemas de clasificación binaria de baja resolución.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Conjunto | Métrica | Valor |
|---|---|---|
| MNIST test (10.000 imágenes) | Accuracy | 97,32 % |
| MNIST validación (5.000 imágenes reservadas) | Accuracy | 97,16 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no realiza tareas de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 15,7 MB y la inferencia opera sobre bits y votos enteros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento de referencia se completó en 51 segundos en una NVIDIA RTX 3090.
- Cabe en cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3050, RTX 4090) y en CPU.
- Opciones de despliegue: Python con torch y torchtsetlin más safetensors; ejecución en navegador vía JavaScript en el Space de demostración. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante es la evaluación de 10.000 cláusulas sobre 784 bits de entrada, trivial en hardware moderno.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Accuracy MNIST | Licencia |
|---|---|---|---|---|---|
| mnist-flat-tsetlin | Tsetlin machine plana | 15,69 M | 784 píxeles binarizados | 97,32 % (test) | MIT |
| mnist-conv-tsetlin | Tsetlin machine convolucional (mismo autor) | no disponible | 784 píxeles binarizados | no disponible en esta ficha | MIT (según repositorio del autor) |
| CNN estándar para MNIST | Red neuronal convolucional | variable | 28 × 28 píxeles | típicamente > 99 % (referencia general, no de este autor) | variable |

La comparación con una CNN genérica es orientativa y no procede de los datos proporcionados; el propio autor indica que este modelo es una demostración de la librería y no el mejor resultado publicado de una Tsetlin machine en MNIST.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos más allá de los inherentes al conjunto MNIST (dígitos manuscritos de una distribución concreta).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en entradas fuera de distribución.
- Limitación de entrada: espera una imagen de un solo dígito, claro sobre fondo oscuro, escalada a una caja de 20 × 20 y centrada. Al usar cláusulas sobre posiciones de píxel fijas, un dígito desplazado rompe la predicción más fácilmente que en la versión convolucional.
- Solo clasificación de 10 clases de dígitos; no procesa texto, audio ni imágenes generales.
- Es un modelo de demostración, no un estado del arte; el resultado es de una única ejecución con una sola semilla, sin aumento de datos ni ensembling.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el trabajo original (Thambawita, Halvorsen y Granmo, arXiv:2611.28195) y las publicaciones sobre Tsetlin machines en las que se base el uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torchtsetlin/mnist-flat-tsetlin
- Demo Space: https://huggingface.co/spaces/torchtsetlin/mnist-flat-tsetlin-demo
- Versión convolucional: https://huggingface.co/torchtsetlin/mnist-conv-tsetlin
- Paper de torchtsetlin: https://arxiv.org/abs/2611.28195
- Conceptos de Tsetlin machine: https://torchtsetlin.org/concepts/tsetlin-machine/
- Página de citación: https://torchtsetlin.org/cite/
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
