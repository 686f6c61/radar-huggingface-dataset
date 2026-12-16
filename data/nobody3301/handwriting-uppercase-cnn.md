# Nobody3301/handwriting-uppercase-cnn

## Resumen

`handwriting-uppercase-cnn` es un clasificador de imágenes basado en una red neuronal convolucional (CNN) compacta, desarrollado por el usuario Nobody3301, que reconoce símbolos manuscritos en mayúscula del alfabeto cirílico. Concretamente, clasifica 41 clases: 10 dígitos, 28 clases de letras mayúsculas cirílicas, un guion o menos (`minus`), una coma (`tire`, nombre histórico de la clase) y una celda vacía (`empty`). El modelo está pensado para la verificación de formularios de examen, donde cada celda contiene un único símbolo manuscrito en una imagen en escala de grises de 278×278 píxeles.

El modelo cuenta con 6.008.937 parámetros y fue entrenado desde cero con TensorFlow/Keras sobre un conjunto de 186.152 imágenes. Su relevancia radica en que aborda un problema muy específico del OCR manuscrito cirílico (la lectura de formularios de examen) con una arquitectura ligera, una licencia permisiva (MIT) y una precisión declarada del 99,98 % top-1 en la ejecución de entrenamiento. No es un modelo de lenguaje ni un OCR de documentos completos: es un clasificador de un solo símbolo por imagen.

Es importante señalar que el modelo no soporta letras minúsculas ni el reconocimiento de palabras o líneas completas, y que cinco pares de letras y dígitos visualmente idénticos se fusionan intencionadamente en una sola clase (por ejemplo, `Ч/4` y `О/0`), delegando su desambiguación a una capa de contexto externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) implementada en TensorFlow/Keras |
| Parametros totales | 6.008.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (cirílico, mayúsculas) |
| Licencia | MIT |
| Formato de pesos | HDF5 de Keras (`.h5`): `handwriting_model_full.h5` y `handwriting_model_278x278.h5` |

## Arquitectura y entrenamiento

El modelo es una CNN compacta entrenada desde cero con TensorFlow/Keras, sin indicios de uso de arquitecturas preentrenadas ni de técnicas de ajuste fino. La entrada es una imagen en escala de grises de 278×278 píxeles que representa un único símbolo manuscrito, y la salida es una distribución de probabilidad sobre 41 clases. El repositorio incluye un pipeline de preprocesamiento (`preprocess.py`) que realiza recorte, centrado, ecualización adaptativa de histograma con límites (CLAHE) e inversión, lo que sugiere que el modelo espera un formato de entrada muy controlado.

El entrenamiento se realizó sobre un conjunto de 186.152 imágenes etiquetadas en 41 clases, con 4.000 imágenes de celdas vacías para la clase `empty`. No se dispone de información sobre el número exacto de épocas, la función de pérdida, el optimizador, el uso de aumentación de datos ni de técnicas de regularización. Tampoco se indica si se empleó validación cruzada o un conjunto de test independiente; de hecho, la model card advierte explícitamente de que la partición original de entrenamiento y validación no se conservó, por lo que la muestra de control de 820 imágenes no constituye un conjunto de test independiente.

## Capacidades

- Clasificación de imágenes de un único símbolo manuscrito en mayúscula cirílica, con 41 clases de salida.
- Reconocimiento de 10 dígitos, 28 clases de letras mayúsculas cirílicas, guion o menos, coma y celda vacía.
- Detección de celdas vacías mediante la clase `empty`, lo que permite omitir celdas en blanco en lugar de tratarlas como errores.
- Fusión intencionada de cinco pares de símbolos visualmente idénticos (por ejemplo, `Ч/4`, `О/0`, `7/Т`, `1/Л`) para reducir la ambigüedad a nivel de símbolo.
- No soporta letras minúsculas.
- No soporta reconocimiento de palabras, líneas ni documentos completos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de visión más allá de la clasificación de imágenes de un solo símbolo.

## Casos de uso

- Verificación automatizada de formularios de examen: el modelo clasifica cada celda manuscrita de un formulario escaneado y, junto con una capa de contexto que desambigua los pares fusionados, permite reconstruir respuestas de exámenes con letras mayúsculas y dígitos. Es adecuado por su alta precisión a nivel de símbolo y su clase `empty` para celdas en blanco.
- Digitalización de formularios de respuestas con casillas: al procesar cada casilla como una imagen independiente de 278×278, el modelo puede integrarse en un pipeline de OCR que recorte, centre y aplique CLAHE antes de la inferencia.
- Clasificación de caracteres manuscritos en aplicaciones de escritorio: el repositorio incluye pesos compatibles con una aplicación de escritorio (`handwriting_model_278x278.h5`), lo que facilita su despliegue local sin conexión.
- Servicio de OCR para formularios administrativos en ruso: el modelo puede desplegarse como servicio FastAPI (la demo pública lo hace) para clasificar celdas de formularios en mayúscula, con la capa de contexto resolviendo las ambigüedades.
- Filtrado y limpieza de celdas vacías en pipelines de digitalización: la clase `empty` permite descartar automáticamente celdas en blanco antes de aplicar reglas de validación o corrección.
- Prototipado de sistemas de reconocimiento de caracteres cirílicos: al ser un modelo pequeño (6 M de parámetros) y con licencia MIT, sirve como base para experimentar con preprocesamiento, aumentación de datos o integración en pipelines de OCR más amplios.
- Clasificación de símbolos en tareas de investigación sobre escritura manuscrita: el conjunto de datos y el modelo pueden utilizarse como referencia para comparar enfoques de clasificación de caracteres cirílicos en mayúscula.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ejecución de entrenamiento) | 99,98 % |
| Top-1, muestra de control aleatoria de 820 imágenes | 99,88 % |
| Top-5, misma muestra de control | 100 % |
| Parámetros | 6.008.937 |
| Entrada | 278×278, escala de grises |
| Conjunto de datos | 186.152 imágenes, 41 clases |

La muestra de control de 820 imágenes (20 por clase) no es un conjunto de test independiente, ya que la partición original de entrenamiento y validación no se conservó. El único error de la muestra de control correspondió a la clase `11_alf` (19/20). La cifra del 99,98 % corresponde a precisión a nivel de símbolo sobre clases fusionadas, no a precisión de palabras completas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 6 M de parámetros, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: TensorFlow/Keras (`load_model` sobre `.h5`), servicio FastAPI incluido en el repositorio, y aplicación de escritorio con los pesos `handwriting_model_278x278.h5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con modelos alternativos en la información disponible. Los modelos comparables serían clasificadores CNN de dígitos o caracteres manuscritos (por ejemplo, variantes de LeNet o CNN entrenadas sobre MNIST o EMNIST), pero no se dispone de resultados numéricos para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nobody3301/handwriting-uppercase-cnn | 6.008.937 | no aplica | 99,98 % top-1 (entrenamiento); 99,88 % top-1 (control) | MIT | Hugging Face |
| Alternativas CNN para dígitos/caracteres | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo reconoce letras mayúsculas; las minúsculas no forman parte de la tarea.
- Procesa un único símbolo por imagen; no realiza reconocimiento de palabras, líneas ni documentos.
- Los pares visualmente similares pueden confundirse (`7/Т`, `1/Л`, `0/О`, `4/Ч`); la desambiguación depende de una capa de contexto externa.
- La cifra del 99,98 % proviene de la ejecución de entrenamiento; la muestra de control no es un conjunto de test independiente, por lo que la precisión real en producción podría ser inferior.
- El conjunto de datos contiene caracteres manuscritos individuales, no documentos ni metadatos personales.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a un clasificador) ni comportamiento con dominios distintos al de entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda revisar las notas del repositorio sobre el conjunto de datos antes de desplegarlo en producción.
- No se especifican requisitos de preprocesamiento más allá de los incluidos en `preprocess.py`; usar un pipeline distinto puede degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nobody3301/handwriting-uppercase-cnn
- Conjunto de datos: https://huggingface.co/datasets/Nobody3301/handwriting-uppercase
- Demo: https://nobody3301-handwriting-demo.static.hf.space/index.html
- Space: https://huggingface.co/spaces/Nobody3301/handwriting-demo
- Página de evidencia (métricas, auditoría, límites): https://nobody-fullstack.codeberg.page/handwriting.html
- Código fuente: https://codeberg.org/nobody-fullstack/handwriting-ai
- Pesos y activos de la release: https://codeberg.org/nobody-fullstack/handwriting-ai/releases/tag/v1.0.0
