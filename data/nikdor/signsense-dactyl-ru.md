# nikdor/signsense-dactyl-ru

## Resumen

SignSense Dactyl RU es un conjunto de clasificadores tabulares muy pequenos que reconocen una letra del alfabeto dactilologico manual ruso (dactil) a partir de los 42 valores flotantes de los 21 puntos de la mano (21 puntos x 2 coordenadas) extraidos con MediaPipe Hand Landmarker en un unico fotograma. Lo desarrolla nikdor (con creditos a shroom y duckysmacky) como parte de SignSense, una aplicacion Android creada como proyecto escolar entre 2023 y 2024, y hoy archivada como prueba de concepto.

El modelo no es un transformer ni un modelo de lenguaje: es un perceptron multicapa (MLP) con capas ocultas de 256 y 128 neuronas (o 128 y 64 en la version v4.0) que recibe directamente coordenadas normalizadas al tamano del fotograma y devuelve una puntuacion cruda por clase, sin softmax. La version principal del repositorio tiene unos 15.710 parametros en pesos completos y clasifica entre 30 y 33 clases segun la etiqueta del repositorio.

Su relevancia es acotada pero clara: sirve como referencia minima, reproducible y ligera para reconocimiento de dactilologico ruso en dispositivos moviles, y como ejemplo de evaluacion honesta de un modelo con datos limitados (7 personas y 453 clips de entrenamiento), donde el propio autor documenta una caida fuerte de rendimiento fuera del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) sobre vector tabular de 42 caracteristicas |
| Parametros totales | 15.710 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de un unico fotograma; 42 valores flotantes) |
| Tipos de cuantizacion | No disponible (Pytorch Mobile / safetensors en precision original) |
| Idiomas soportados | Ruso (alfabeto dactilologico manual; codigo `ru`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (convertido) y `.pt` original de PyTorch Mobile |

Capas ocultas por version:

| Etiqueta | Capas ocultas | Clases | Letras |
|---|---|---|---|
| v1.0 | 256, 128 | 33 | Alfabeto completo |
| v2.0 | 256, 128 | 31 | Fusiona и/й y ш/щ |
| v3.0 | 256, 128 | 30 | Ademas fusiona е/ё; version por defecto en la app |
| v4.0 | 128, 64 | 30 | Mismas clases que v3.0, red mas pequena |

## Arquitectura y entrenamiento

La arquitectura es un MLP de tres capas para v4.0: 42 entradas, 128 neuronas ocultas, 64 neuronas ocultas y 30 salidas, con activacion ReLU. Las versiones v1.0 a v3.0 usan 256 y 128 neuronas ocultas. La entrada son los 21 puntos de la mano devueltos por MediaPipe Hand Landmarker, en el orden `x0, y0, x1, y1, ..., x20, y20`, normalizados al tamano del fotograma tal como los entrega MediaPipe. La salida es una puntuacion cruda por clase sin softmax aplicado.

Los puntos de la mano proceden de los clips de dactilologico del conjunto de datos Slovo (A. Kapitanov, K. Kvanchiani, A. Nagaev y E. Petrova). El entrenamiento conocido de v4.0 usa 453 clips, con cada fotograma etiquetado con la letra de su clip, perdida de entropia cruzada, optimizador Adam con tasa de aprendizaje 0.01, 1500 epocas a lote completo y una division aleatoria 80/20 sobre fotogramas. El codigo de entrenamiento de v1.0 a v3.0 no se conservo. Los pesos convertidos a safetensors producen la misma clase predicha que los ficheros originales, que ya no cargan en versiones recientes de PyTorch.

## Capacidades

- Clasificacion de una letra dactilologica rusa a partir de los landmarks de una sola mano en un fotograma.
- Entrada tabular de 42 flotantes compatible con MediaPipe Hand Landmarker.
- Salida de una puntuacion cruda por clase (30 o 33 clases segun version), apta para aplicar softmax o argmax aguas abajo.
- Ejecucion en Android mediante el flujo original de PyTorch Mobile, o en Python con `torch`, `safetensors` y `huggingface_hub`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision por imagen completa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado docente de reconocimiento de dactilologico ruso: usar el modelo como linea base minima para validar un pipeline de extraccion de landmarks con MediaPipe antes de invertir en un modelo mayor.
- Aplicacion movil de aprendizaje del alfabeto manual: integracion en una app Android con PyTorch Mobile para dar retroalimentacion inmediata letra a letra en la practica del dactil.
- Filtrado previo en pipelines de vision: descartar fotogramas con manos fuera de configuracion dactilologica antes de ejecutar un reconocedor de lenguaje de signos completo.
- Extraccion de caracteristicas para analisis de datos: usar las puntuaciones por clase como descriptores de bajo coste en estudios de variabilidad de la ejecucion de signos entre personas.
- Demostracion de evaluacion honesta en docencia de machine learning: reproducir la comparativa entre versiones y la caida de precision en clips no vistos como caso practico de sobreajuste.
- Pruebas de integracion continua de aplicaciones moviles: comprobar con 2000 entradas aleatorias que el modelo convertido a safetensors produce las mismas predicciones que el `.pt` original.
- Prueba de concepto de clasificacion tabular de muy baja latencia: 15.710 parametros permiten ejecucion en CPU sin GPU en entornos embebidos.

## Benchmarks y rendimiento

Evaluacion de diciembre de 2026 sobre los 660 clips de dactilologico de Slovo (33 letras, 20 clips por letra), con los landmarks publicados con el conjunto de datos. Una clase fusionada cuenta como correcta para cualquiera de sus letras, de modo que las versiones con menos clases tienen una tarea mas facil. Los "otros clips" son los 207 clips fuera de los 453 usados para entrenar v4.0 y se consideran el resultado principal.

| Version | Otros clips, por fotograma | Otros clips, por clip | Los 453 clips, por fotograma | Todos los 660, por fotograma |
|---|---|---|---|---|
| v1.0 | 48,0% | 53,6% | 79,1% | 69,5% |
| v2.0 | 52,0% | 58,5% | 73,2% | 66,7% |
| v3.0 | 53,7% | 58,9% | 83,0% | 74,0% |
| v4.0 | 60,4% | 68,6% | 82,7% | 75,8% |

"Por clip" toma la prediccion mas frecuente sobre los fotogramas del clip. Los fotogramas sin mano detectada se omiten. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general, dado que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los 15.710 parametros en precision completa; el modelo cabe integramente en cualquier CPU, GPU o telefono Android actual.
- GPU recomendadas: ninguna necesaria; funciona en CPU. Cualquier GPU (A100, H100, RTX 4090 o integrada) es sobredimensionada.
- Compatibilidad con GPU de consumo: si, en todas, incluidas GPU integradas y moviles; la inferencia es viable en CPU de un solo nucleo.
- Opciones de despliegue: PyTorch Mobile (formato `.pt` original como se distribuia en la app), safetensors mas el cargador `signsense_dactyl.py` en Python, o exportacion a ONNX/TFLite si se necesita, aunque no esta documentada en el repositorio. No hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma explicita en la documentacion; con 15.710 parametros y una entrada de 42 flotantes cabe esperar orden de microsegundos en CPU y una sola operacion `predict` por fotograma.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no cita alternativas ni publica metricas de terceros. Como referencia dentro del propio repositorio, las cuatro versiones comparan del siguiente modo:

| Version | Capas ocultas | Clases | Otros clips, per clip | Licencia |
|---|---|---|---|---|
| v1.0 | 256, 128 | 33 | 53,6% | GPL-3.0 |
| v2.0 | 256, 128 | 31 | 58,5% | GPL-3.0 |
| v3.0 | 256, 128 | 30 | 58,9% | GPL-3.0 |
| v4.0 | 128, 64 | 30 | 68,6% | GPL-3.0 |

## Limitaciones y advertencias

- **Rendimiento bajo en datos nuevos.** La precision cae de forma acusada fuera de los clips de entrenamiento: 60,4% por fotograma frente a 82,7% dentro de los clips de entrenamiento de v4.0.
- Los clips de entrenamiento de v4.0 provienen de solo 7 personas, lo que limita la generalizacion a otras manos, camaras e iluminaciones.
- La division 80/20 se hizo sobre fotogramas, por lo que fotogramas del mismo clip pueden aparecer simultaneamente en entrenamiento y test.
- Cada fotograma de un clip se etiqueta con la letra del clip, incluidos los tramos de entrada y salida del signo, lo que introduce ruido en las etiquetas.
- Las letras que requieren movimiento se juzgan a partir de un unico fotograma, lo que impide distinguir signos con la misma postura estatica.
- La entrada no esta normalizada respecto a posicion ni tamano de la mano, de modo que la escala o la posicion en el encuadre afectan a la prediccion.
- Los otros 207 clips no son completamente independientes: 42 provienen de personas que tambien aparecen entre los 453 clips de entrenamiento. Ademas, no se sabe con que clips se entrenaron v1.0 a v3.0.
- **Riesgo de alucinacion de clase.** El modelo siempre emite una puntuacion por letra, incluso cuando la mano no forma ninguna letra dactilologica, por lo que sin filtrado externo puede asignar letras arbitrarias.
- Sesgos: el conjunto de datos esta limitado a ruso y a un grupo reducido de firmantes; no hay evaluacion por sexo, edad, tono de piel ni condicion de iluminacion.
- Riesgo de licencia: **GPL-3.0 aplica al modelo**. Su integracion en productos propietarios puede obligar a liberar el codigo derivado; revisar con asesoria legal antes de usarlo comercialmente.
- Es un proyecto archivado y no mantenido; los ficheros `.pt` originales no cargan en versiones recientes de PyTorch y debe usarse la conversion a safetensors.
- No hay guia de los autores para medir o estabilizar el pipeline de captura; la calidad del resultado depende de la version de MediaPipe Hand Landmarker empleada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nikdor/signsense-dactyl-ru
- Codigo de la app y del modelo: https://github.com/duckysmacky/signsense
- Descargas del APK: https://github.com/duckysmacky/signsense/releases
- Conjunto de datos Slovo: https://github.com/hukenovs/slovo
- Perfil del autor de diseno y entrenamiento: https://huggingface.co/shroomwastaken
