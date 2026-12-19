# phungthanhtu/rafdb-fer-adacm-blur-2000

## Resumen

`rafdb-fer-adacm-blur-2000` es un checkpoint de un modelo de reconocimiento de expresiones faciales (FER) entrenado con el metodo Ada-CM, una aproximacion semi-supervisada que combina 2000 imagenes etiquetadas con 10 271 imagenes no etiquetadas del conjunto de datos RAF-DB. Lo publica el usuario `phungthanhtu` en Hugging Face dentro de una familia de checkpoints con distintos presupuestos de etiquetas (100, 400, 2000 y 4000 imagenes), y corresponde a la fila "2000" del informe asociado al estudio.

El modelo usa un backbone ResNet-18 preentrenado en MS-Celeb-1M a resolucion 224x224, con una perturbacion de desenfoque gaussiano (sigma entre 0,1 y 1,0, probabilidad 0,5) aplicada a la vista fuerte de las imagenes no etiquetadas. Es relevante porque demuestra que con solo 2000 imagenes etiquetadas se alcanza un 80,35 % de exactitud en test en RAF-DB, un resultado competitivo para un problema de clasificacion de 7 clases con datos escasos.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imagenes de caras alineadas, con pesos en formato PyTorch (`model.pt`) y codigo Python autonomo para carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (backbone preentrenado en MS-Celeb-1M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (clasificador de imagenes; etiquetas en ingles) |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clase y metricas) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes basado en ResNet-18 con entrada de 224x224, preentrenado en MS-Celeb-1M y ajustado sobre RAF-DB. El entrenamiento sigue el esquema Ada-CM (semi-supervisado), con 2000 imagenes etiquetadas y 10 271 imagenes no etiquetadas del split de entrenamiento de RAF-DB. En la vista fuerte de las imagenes no etiquetadas se aplica un desenfoque gaussiano con sigma uniforme en [0,1; 1,0] y probabilidad 0,5, como tecnica de aumento/perturbacion para la rama no supervisada.

El checkpoint publicado corresponde a los pesos finales con media exponencial (EMA) de la semilla 5. El preprocesado de inferencia consiste en redimensionar el lado corto a 224, aplicar `ToTensor` y normalizar con media [0,485; 0,456; 0,406] y desviacion [0,229; 0,224; 0,225]. Durante el entrenamiento se usaron random resized crops y RandAugment, que no se aplican en inferencia.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Inferencia sobre caras alineadas del mismo tipo que las de RAF-DB, a resolucion 224x224.
- Carga autonoma mediante `model.load(...)` y prediccion con `model.predict(net, ruta_imagen)`, sin dependencias del pipeline de entrenamiento.
- Incluye un script de linea de comandos (`example.py`) para probar una imagen suelta.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general: solo clasificacion de emociones faciales.

## Casos de uso

- Investigacion academica en FER semi-supervisado: el checkpoint sirve como referencia reproducible para comparar metodos con presupuesto de 2000 etiquetas sobre RAF-DB, dado que se publican metricas (exactitud, macro-F1, ECE) y semilla.
- Analisis de emociones en estudios de interaccion persona-ordenador: se puede usar para etiquetar caras alineadas en conjuntos de investigacion y medir la distribucion de emociones por condicion experimental.
- Validacion de tecnicas de aumento de datos: al incluir el desenfoque gaussiano en la vista fuerte, permite estudiar el efecto de perturbaciones en la rama no supervisada frente a los otros checkpoints de la familia.
- Calibracion y analisis de incertidumbre: el ECE de 0,138 publicado permite evaluar si el modelo es util en escenarios donde importa la confianza de la prediccion, como filtrado de muestras dudosas.
- Prototipado de demos de reconocimiento emocional en entornos controlados (laboratorio, dataset propio alineado), usando `example.py` para pruebas rapidas.
- Generacion de pseudoetiquetas para otros conjuntos de caras alineadas en investigacion, aprovechando la rama semi-supervisada del metodo.

## Benchmarks y rendimiento

Metricas publicadas en la model card del checkpoint (semilla 5, 2000 imagenes etiquetadas):

| Metrica | Valor |
|---|---|
| Exactitud en test (RAF-DB) | 80,35 % |
| Macro-F1 | 72,37 % |
| ECE (10 bins) | 0,138 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; ResNet-18 con entrada 224x224 ocupa del orden de cientos de MB en float32, aunque el dato exacto no esta disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA y en CPU.
- Opciones de despliegue: PyTorch nativo (`model.py` + `model.pt`), exportacion a TorchScript u ONNX no publicada pero factible; no hay versiones GGUF, Ollama ni vLLM porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia contextual, el propio autor publica los checkpoints `rafdb-fer-adacm-blur-{100,400,2000,4000}` con el mismo backbone y metodo, variando solo el presupuesto de etiquetas; este checkpoint corresponde al de 2000.

| Modelo | Backbone | Etiquetas | Exactitud test | Licencia |
|---|---|---|---|---|
| rafdb-fer-adacm-blur-2000 (este) | ResNet-18 | 2000 | 80,35 % | other (no comercial por RAF-DB) |
| rafdb-fer-adacm-blur-100 | ResNet-18 | 100 | no disponible | other |
| rafdb-fer-adacm-blur-400 | ResNet-18 | 400 | no disponible | other |
| rafdb-fer-adacm-blur-4000 | ResNet-18 | 4000 | no disponible | other |

## Limitaciones y advertencias

- Entrenado con solo 2000 imagenes etiquetadas: es mas debil en las clases Fear, Sadness y Neutral, que son las mas confundidas segun el informe del autor.
- Sesgos potenciales derivados del dataset RAF-DB (demografia, condiciones de captura e iluminacion del conjunto original); no se documentan analisis de sesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de predicciones erroneas con alta confianza; el ECE de 0,138 indica calibracion moderada.
- Restriccion de licencia: RAF-DB esta licenciado solo para investigacion no comercial; la model card indica explicitamente no usar el checkpoint sobre personas en produccion.
- Requiere caras alineadas del mismo tipo que RAF-DB y el preprocesado exacto indicado (redimensionado del lado corto a 224 y normalizacion ImageNet); no se garantiza rendimiento con otras distribuciones.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni contexto largo.
- El repositorio tiene tamano 0.0 GB reportado y 0 descargas, lo que sugiere un artefacto de investigacion sin mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-2000
- Checkpoints de la familia: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-100 , https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-400 , https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-4000
- Repositorio de semillas del estudio: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
