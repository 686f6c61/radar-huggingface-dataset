# Noor-Khan/traffic-sign-classification

## Resumen

El modelo `Noor-Khan/traffic-sign-classification` es una red neuronal convolucional (CNN) implementada en Keras/TensorFlow que clasifica imagenes de senales de trafico alemanas en 43 categorias distintas, siguiendo el benchmark GTSRB (German Traffic Sign Recognition Benchmark). Lo desarrolla Noorullah Zamindar como proyecto de aprendizaje, y su relevancia practica radica en que reproduce un caso realista de percepcion visual para sistemas de asistencia a la conduccion, con codigo de entrenamiento reproducible y un demo ejecutable en navegador.

Con 1.035.627 parametros, la arquitectura es deliberadamente compacta: dos bloques convolucionales con 64 filtros cada uno, seguidos de una capa densa de 128 unidades y una salida softmax de 43 clases. La entrada se normaliza a imagenes RGB de 50x50 pixeles con valores en el rango [0, 1]. Alcanza una precision de validacion del 97,19% sobre 7.841 imagenes retenidas, lo que lo convierte en una referencia util y ligera para tareas de clasificacion de senales en entornos controlados.

El modelo no es un modelo de lenguaje ni un transformer: es un clasificador de imagenes puro, sin capacidades de generacion de texto, razonamiento o tool calling. Su interes para desarrolladores reside en su simplicidad, su licencia MIT y la disponibilidad de scripts de entrenamiento e inferencia, no en un rendimiento de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (Keras/TensorFlow): Conv2D 64 (3x3, ReLU, same) + MaxPool 2x2 + Dropout 0.5; Conv2D 64 (3x3, ReLU) + MaxPool 2x2 + Dropout 0.5; Flatten; Dense 128 (ReLU) + Dropout 0.5; Dense 43 (softmax) |
| Parametros totales | 1.035.627 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 50x50x3) |
| Tipos de cuantizacion | no disponible (formato Keras nativo; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes de senales de trafico alemanas) |
| Licencia | MIT |
| Formato de pesos | `.keras` (TensorFlow/Keras); no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial disenada para clasificacion multiclase de imagenes pequenas. El primer bloque convolucional aplica 64 filtros de 3x3 con padding `same` y activacion ReLU, seguido de max pooling 2x2 y dropout del 50%. El segundo bloque repite la convolucion de 64 filtros 3x3 con ReLU, max pooling 2x2 y dropout 0.5. La salida se aplana y pasa por una capa densa de 128 neuronas con ReLU y dropout 0.5, terminando en una capa softmax de 43 unidades. El optimizador es Adam y la funcion de perdida es entropia cruzada categorica dispersa (`sparse_categorical_crossentropy`).

El entrenamiento se realizo sobre el split de entrenamiento del GTSRB, con 39.209 imagenes repartidas en 43 clases. Se reservo un 20% (7.841 imagenes) para validacion mediante un shuffle con semilla fija (42), quedando 31.368 imagenes para entrenamiento. Se ejecutaron 5 epocas con tamano de lote de 128. No se documenta el uso de tecnicas de aumento de datos, RLHF, DPO ni decodificacion especulativa, ya que no aplican a este tipo de modelo. La unica innovacion destacable es la reproducibilidad completa: el script `train.py` del repositorio permite replicar el entrenamiento exacto.

## Capacidades

- Clasificacion de imagenes de senales de trafico alemanas en 43 clases (limites de velocidad de 20 a 120 km/h, prohibido adelantar, stop, ceda el paso, carretera prioritaria, curvas peligrosas, obras, peatones, ninos, rotonda, etc.).
- Salida de probabilidades por clase mediante softmax, permitiendo umbrales de confianza.
- Inferencia sobre imagenes individuales recortadas y centradas, redimensionadas a 50x50 pixeles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- No detecta ni localiza senales en escenas completas: requiere que la imagen de entrada sea una unica senal ya recortada.

## Casos de uso

- Prototipado de sistemas de asistencia a la conduccion: el modelo puede integrarse en un pipeline que reciba recortes de senales detectadas por un detector previo y clasifique su tipo, sirviendo como prueba de concepto para funciones de aviso de limite de velocidad o prohibicion de adelantamiento.
- Educacion y docencia en vision por computador: por su tamano reducido (1,03 M de parametros) y su receta de entrenamiento reproducible, es adecuado para ensenar conceptos de CNN, dropout y validacion en cursos de deep learning.
- Benchmark de referencia para comparar arquitecturas: al estar entrenado sobre GTSRB con un split documentado y semilla fija, permite comparar de forma justa variantes de CNN o tecnicas de aumento de datos.
- Demo interactivo en navegador: el modelo puede desplegarse en TensorFlow.js o en un backend ligero para demostraciones de clasificacion de senales en tiempo real desde la camara del usuario.
- Filtrado previo en pipelines de datos de trafico: puede usarse para etiquetar automaticamente recortes de senales en conjuntos de datos internos y reducir el trabajo manual de anotacion.
- Pruebas de robustez y analisis de sesgos: sirve para estudiar como afectan la oclusion, el angulo extremo o la iluminacion nocturna a un clasificador convolucional sencillo, informando el diseno de sistemas mas robustos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision de validacion | 0,9719 (97,19%) | 7.841 imagenes retenidas del split de entrenamiento GTSRB |
| Precision de entrenamiento final | 0,8399 (83,99%) | 31.368 imagenes de entrenamiento |
| Precision de validacion (ejecucion original en Colab) | 0,9740 (97,40%) | 7.841 imagenes retenidas, misma receta, 5 epocas |
| Precision en test oficial GTSRB | no disponible | El test oficial no tiene etiquetas publicas |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1,03 M de parametros y acepta entradas de 50x50x3, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por imagen. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles o entornos sin GPU.
- Opciones de despliegue: TensorFlow/Keras nativo (`keras.models.load_model`), TensorFlow Serving, TensorFlow.js para navegador, o conversion a TFLite para movil. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede comparar con otros clasificadores entrenados sobre GTSRB, pero no se aportan numeros verificables para una tabla comparativa.

| Modelo | Parametros | Contexto | Precision GTSRB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor-Khan/traffic-sign-classification | 1.035.627 | no aplica (50x50x3) | 97,19% (validacion) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes del split de entrenamiento del GTSRB: senales alemanas, mayoritariamente limpias, centradas y en condiciones de luz diurna. El rendimiento cae con senales de otros paises, oclusion severa, noche, mal tiempo o angulos extremos.
- Requiere que la entrada sea una unica senal recortada y centrada; no detecta ni localiza senales en una escena completa.
- El GTSRB presenta desbalanceo de clases (algunas con unas 200 imagenes y otras con mas de 2.000), por lo que las senales raras se reconocen con menos fiabilidad.
- No se reporta precision sobre el test oficial del GTSRB porque sus etiquetas no son publicas; la cifra de validacion es la unica medida honesta disponible.
- No es apto para uso critico de seguridad: no debe emplearse como unico sistema de percepcion en un vehiculo.
- Riesgo de alucinacion: como todo clasificador softmax, siempre asigna una de las 43 clases con cierta probabilidad, incluso ante imagenes que no contienen senales; es necesario aplicar umbrales de confianza y validacion externa.
- Sesgos conocidos: no documentados explicitamente, pero derivados del dataset (predominio de condiciones diurnas y senales alemanas).
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, la limitacion de seguridad anterior prevalece sobre cualquier uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/traffic-sign-classification
- Demo en navegador: https://noorullahzamindar-007.github.io/Portfolio/traffic-sign-demo/
- Codigo fuente en GitHub: https://github.com/NoorullahZamindar-007/Traffic-Sign-Classification
- Dataset GTSRB (referencia del benchmark): no se proporciona enlace directo en la informacion disponible.
