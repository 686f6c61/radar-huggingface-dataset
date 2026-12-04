# thefynnbe/spotiflow-general

## Resumen

Spotiflow general es un modelo de deteccion de puntos (spot detection) en imagenes de microscopia de fluorescencia 2D, empaquetado para el ecosistema bioimage.io por Fynn Beuttenmueller a partir de los pesos oficiales de Spotiflow. No es un modelo de lenguaje: es una red neuronal convolucional de tipo U-Net que predice un mapa de calor de probabilidad de puntos y las coordenadas subpixel de cada punto detectado. Resuelve el problema clasico del analisis de imagenes de fluorescencia (FISH, imagenes de celulas vivas, transcriptomica espacial), donde la identificacion precisa de puntos es el cuello de botella de todo el pipeline.

El modelo se distribuye como paquete bioimage.io con pesos en formato PyTorch State Dict y exportacion ONNX, con un tamano de 37,90 MB. Acepta imagenes de un solo canal con ejes `batch, channel, y, x`, donde las dimensiones espaciales deben ser multiplos de 16 con un minimo de 144 pixeles, y devuelve un mapa de calor de probabilidad junto con las detecciones subpixel.

Es relevante porque envuelve los pesos de la publicacion original en Nature Methods (2025) con la normalizacion y el post-procesado propios de Spotiflow, algo que otras exportaciones de terceros no incluyen. La licencia BSD 3-Clause permite uso comercial sin restricciones de tipo copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional (regresion de flujo estereografico, Spotiflow) |
| Parametros totales | no disponible (tamano de pesos: 37,90 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos float32; exportacion ONNX disponible) |
| Idiomas soportados | no aplica (ingles solo como metadato de la ficha) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch State Dict, ONNX |
| Entrada | Imagen 2D monocanal float32, ejes `batch, channel, y, x`, dimensiones espaciales multiplos de 16 con minimo 144 |
| Salida | Mapa de calor de probabilidad (sigmoide) y coordenadas de puntos con offsets subpixel |
| Libreria | bioimageio (bioimageio.spec >= 0.5.12.0, bioimageio.core >= 0.11.0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una U-Net que implementa el metodo de regresion de flujo estereografico descrito en Spotiflow (Dominguez Mantes et al., Nature Methods, 2025). En lugar de predecir directamente las coordenadas de los puntos, el modelo aprende un campo de flujo que apunta hacia el centro de cada punto, lo que permite obtener precision subpixel incluso con puntos solapados o de baja intensidad. La salida de mapa de calor es la sigmoide del mapa de mayor resolucion de la U-Net.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, numero de imagenes) no estan disponibles en la informacion proporcionada: la model card indica explicitamente "missing" en la seccion de datos de entrenamiento. El modelo se entrena sobre imagenes de microscopia de fluorescencia con puntos limitados por difraccion, incluyendo datos de FISH e imagenes de celulas vivas. El paquete incluye la normalizacion de entrada y el post-procesado de deteccion de picos propios de Spotiflow, que son necesarios para reproducir los resultados del paper. No se menciona RLHF ni DPO, ya que no es un modelo generativo de texto.

## Capacidades

- Deteccion de puntos subpixel en imagenes 2D de microscopia de fluorescencia.
- Generacion de mapas de calor de probabilidad de punto (salida sigmoide).
- Extraccion de coordenadas de puntos con offsets subpixel.
- Procesamiento por lotes (eje `batch` en la entrada).
- Compatible con imagenes de FISH (hibridacion in situ fluorescente) y de celulas vivas.
- Integracion con el ecosistema bioimage.io mediante `bioimageio.core` y la CLI `bioimageio`.
- Exportacion ONNX para despliegue fuera de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Cuantificacion de transcritos en FISH: el modelo detecta cada punto fluorescente como una molecula de ARN y devuelve coordenadas subpixel, lo que permite contar transcritos por celula con precision en experimentos de expresion genica.
- Transcriptomica espacial: en pipelines de imagenes de tejido con sondas fluorescentes, Spotiflow general actua como paso de deteccion de puntos antes de la asignacion de transcritos a coordenadas celulares.
- Imagenes de celulas vivas: la deteccion rapida y la precision subpixel permiten seguir puntos (particulas, foci nucleares) a lo largo de series temporales, ya que el modelo procesa cada fotograma de forma independiente y consistente.
- Analisis de foci de reparacion del ADN: la deteccion de foci fluorescentes en el nucleo se puede automatizar con este modelo, sustituyendo el umbralado manual y reduciendo la variabilidad entre operadores.
- Preprocesado en pipelines de microscopia de alto contenido: al ser un modelo pequeno (37,90 MB) y exportable a ONNX, se puede integrar en un pipeline de cribado que procese miles de imagenes por experimento con latencia baja en CPU o GPU.
- Validacion cruzada de metodos de deteccion: como implementacion de referencia de Spotiflow, sirve para comparar contra detectores clasicos (LoG, umbralado) en nuevos datasets antes de entrenar un modelo especifico.
- Docencia y prototipado en bioimage analysis: el paquete bioimage.io permite cargar el modelo con una sola llamada a `predict` y obtener el mapa de calor como array de numpy, lo que facilita demostraciones y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (F1, precision, recall, error de localizacion) para este paquete concreto; el paper original de Spotiflow reporta las evaluaciones del metodo, pero no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (37,90 MB) y el lote de imagenes; el consumo dominante es el de las activaciones de la U-Net, que depende del tamano de la imagen de entrada (minimo 144x144, multiplos de 16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para lotes grandes o imagenes de alta resolucion, una RTX 4090 o A100 acelera el procesamiento pero no es necesaria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para imagenes individuales.
- Opciones de despliegue: `bioimageio.core` (Python), CLI `bioimageio`, ONNX Runtime para la exportacion ONNX, y PyTorch directamente con los pesos State Dict.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo, se espera una latencia de decenas de milisegundos por imagen en GPU, pero no se aporta ninguna cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotiflow general (este) | U-Net + flujo estereografico | no disponible (37,90 MB) | no aplica | BSD 3-Clause | Hugging Face, bioimage.io |
| keejkrej/spotiflow-onnx | Exportacion ONNX de los mismos pesos | no disponible | no aplica | no disponible | Hugging Face |
| Detectores clasicos (LoG, umbralado) | Algoritmos no aprendidos | no aplica | no aplica | variable | Abiertos (scikit-image, etc.) |

La comparativa con alternativas de la misma categoria es limitada: la model card solo menciona la exportacion de terceros `keejkrej/spotiflow-onnx`, que contiene los mismos pesos pero sin descripcion bioimage.io ni post-procesado. No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete generado por IA: la model card indica explicitamente que el empaquetado bioimage.io fue creado por un asistente (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no fue revisado por los autores originales de Spotiflow.
- No apto para diagnostico: la model card advierte que probablemente no es adecuado para fines diagnosticos.
- Generalizacion limitada: no validado para modalidades de imagen distintas de las presentes en los datos de entrenamiento; puede sufrir sesgos por protocolo de imagen, tipo celular y especie.
- Riesgo de sobreconfianza: los mapas de calor de probabilidad pueden parecer seguros en condiciones no vistas; se recomienda validar siempre sobre los datos propios del usuario.
- Datos de entrenamiento no documentados: la seccion de training data esta marcada como "missing", lo que impide evaluar la cobertura del dataset.
- Restricciones de licencia: BSD 3-Clause permite uso comercial, pero requiere mantener el aviso de copyright y la clausula de no endorsamiento; no hay restricciones adicionales conocidas.
- Dependencia de version: requiere bioimageio.spec >= 0.5.12.0 y bioimageio.core >= 0.11.0; versiones anteriores pueden no cargar el paquete correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefynnbe/spotiflow-general
- Repositorio de Spotiflow: https://github.com/weigertlab/spotiflow
- Pesos originales (release 0.6.0): https://github.com/weigertlab/spotiflow-models/releases/tag/0.6.0
- Paper en Nature Methods: https://www.doi.org/10.1038/s41592-025-02662-x
- Datos de entrenamiento y benchmark (Zenodo): https://www.doi.org/10.5281/zenodo.14914082
- Exportacion ONNX de terceros: https://huggingface.co/keejkrej/spotiflow-onnx
- Documentacion de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Perfil de Albert Dominguez Mantes: https://github.com/AlbertDominguez
- Perfil de Martin Weigert: https://github.com/maweigert
