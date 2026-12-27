# SafaaYaseer/rafeed-on-device

## Resumen

Rafeed on-device es un conjunto de tres modelos pequenos en formato TensorFlow Lite desarrollados por SafaaYaseer para la aplicacion movil Rafeed, orientada al seguimiento de diabetes. Incluye dos modelos de prediccion de glucosa a 30 minutos vista (una LSTM de dos capas de 60 KB y un encoder Transformer de 38 KB con atencion multi-cabeza de cuatro cabezas) y un CNN de 34 KB para lectura OCR de digitos de siete segmentos en medidores de glucosa. Todo el paquete esta disenado para ejecutarse en el propio dispositivo sin conexion a internet.

El modelo de glucosa toma 12 pasos temporales (60 minutos de historial) con tres canales por paso y predice el cambio de glucosa a 30 minutos. Sobre 35 personas no vistas en entrenamiento, la LSTM obtiene un RMSE de 11.5 mg/dL, comparable a XGBoost y mejor que la persistencia (13.6 mg/dL), con un 93.9% de puntos en zona A de Clarke y un 99.4% en zonas A+B.

La relevancia practica reside en la combinacion de tamano minimo (los tres ficheros suman menos de 150 KB), ejecucion on-device y licencia MIT: permite integrar prediccion glucémica y digitalizacion de lecturas en aplicaciones moviles sin depender de la nube ni de conectividad. No obstante, el CNN de digitos solo se ha entrenado y evaluado con imagenes sinteticas y el autor advierte explicitamente de que debe validarse con fotos reales de medidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (forecast); Transformer encoder con self-attention de 4 cabezas y feed-forward (forecast alternativo); CNN (OCR de digitos) |
| Parametros totales | No disponible en la model card; tamanos de fichero TFLite: 60 KB (LSTM), 38 KB (Transformer), 34 KB (CNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (60 minutos de historial); salida de 1 paso a 30 minutos |
| Tipos de cuantizacion | No disponible; los artefactos distribuidos son TensorFlow Lite (post-entrenamiento o cuantizacion completa no especificada) |
| Idiomas soportados | Ingles (etiqueta `language: en`); los modelos son numericos y no procesan lenguaje natural |
| Licencia | MIT |
| Formato de pesos | TensorFlow Lite (`.tflite`); codigo fuente en Python con `tf-keras` |

Dimensiones de entrada y salida por modelo:

| Modelo | Entrada | Salida |
|---|---|---|
| `rafeed_glucose_lstm.tflite` | `1x12x3` | 1 valor escalar (cambio predicho / 10, en mg/dL) |
| `rafeed_glucose_transformer.tflite` | `1x12x3` (identica a la LSTM) | 1 valor escalar |
| `rafeed_digit_cnn.tflite` | `1x40x24x1` (escala de grises 0-1) | 11 clases (0-9 mas "blank") |

## Arquitectura y entrenamiento

El modelo de prediccion de glucosa de referencia es una LSTM de dos capas que recibe 12 observaciones consecutivas con tres canales: glucosa normalizada como `(glucosa - 102.28) / 23.22`, la diferencia entre pasos dividida entre 10 y la posicion normalizada entre -1 y 0. La salida es el cambio predicho dividido entre 10, expresado en mg/dL. Cada paso se proyecta a 32 unidades en el Transformer alternativo, que aplica un bloque de self-attention de cuatro cabezas seguido de una red feed-forward; comparte entrada y salida con la LSTM, por lo que puede sustituirla sin cambios en la aplicacion (la app sigue usando la LSTM).

El CNN de digitos clasifica digitos de siete segmentos a partir de una imagen en escala de grises de 40x24 pixeles y utiliza prediccion selectiva: solo acepta una respuesta cuando la confianza es al menos 0.986. Segun el autor, sobre fotos sinteticas dificiles respondio al 63.5% de las imagenes con una tasa de error del 0.04% en sus respuestas; el resto se devuelve al usuario para reintentar la foto o introducir el numero manualmente. El dataset de entrenamiento de glucosa es `SafaaYaseer/rafeed-glucose-data` y la evaluacion se realiza sobre 35 personas no vistas. No se especifican en la model card el numero de tokens o pasos de entrenamiento, la composicion detallada del dataset, el uso de tecnicas de alineacion como RLHF o DPO (no aplicables a modelos numericos) ni hiperparametros de entrenamiento. Si se indica que la diferencia frente a XGBoost no resulto significativa.

## Capacidades

- Prediccion de glucosa a 30 minutos vista a partir de 60 minutos de historial CGM, con dos arquitecturas intercambiables (LSTM y Transformer encoder).
- Salida calibrada en mg/dL mediante normalizacion fija (media 102.28, desviacion 23.22) y prediccion del delta dividido entre 10.
- OCR de un digito individual de medidor de siete segmentos mediante CNN, con 11 clases y prediccion selectiva por umbral de confianza 0.986.
- Ejecucion completamente on-device en TensorFlow Lite, sin dependencia de conexion a internet ni backend remoto.
- Integracion directa en aplicaciones moviles mediante el runtime de TFLite; los tres artefactos ocupan menos de 150 KB en total.
- Metricas de calidad clinica del pronostico: zona A de Clarke y zonas A+B, ademas de RMSE.
- No soporta generacion de texto, razonamiento linguístico, codigo, vision general ni tool calling; son modelos numericos de proposito especifico.

## Casos de uso

- Prediccion temprana de hipoglucemia en aplicacion movil: la LSTM consume 60 minutos de lecturas CGM y produce el valor esperado a 30 minutos, permitiendo lanzar avisos al usuario antes de que se produzca el episodio, sin enviar datos clinicos a un servidor.
- Digitalizacion manual de lecturas de glucómetro capilar: el CNN lee el digito de siete segmentos de una foto; cuando la confianza es inferior a 0.986 la interfaz solicita reintento o introduccion manual, lo que reduce la friccion del registro diario.
- Registro sin conectividad en zonas rurales o vuelos: al ejecutarse en TFLite sobre el propio dispositivo, el modelo funciona sin internet, escenario habitual en pacientes con diabetes que se desplazan o residen en zonas con cobertura intermitente.
- Investigacion clinica y estudios observacionales: el modelo permite a un grupo de investigacion generar pronosticos reproducibles sobre cohortes CGM sin infraestructura de servidor, gracias a la licencia MIT y a la disponibilidad del codigo de entrenamiento en Python.
- Evaluacion comparativa de arquitecturas para series temporales biomedicas: el par LSTM/Transformer con interfaz identica (`1x12x3` de entrada) sirve como banco de pruebas controlado para medir si la atencion aporta ventaja en datos CGM de baja cardinalidad (en este caso, RMSE 11.5 frente a 11.6).
- Seleccion de arquitectura bajo restricciones de almacenamiento en movil: con 38 KB el Transformer ocupa un 37% menos que la LSTM manteniendo precision equivalente, lo que lo convierte en la opcion preferente para aplicaciones con limites estrictos de tamano de APK.
- Modulo de referencia para desarrolladores de salud digital: el repositorio incluye scripts de preparacion, entrenamiento y conversion (`s01_prepare.py`, `s05_lstm_forecast.py`, `s05b_tflite.py`, `s06_cnn_digits.py`, `s07_transformer_forecast.py`) reutilizables como plantilla para desplegar modelos TFLite propios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (tarea: prediccion de glucosa a 30 minutos vista; dataset `SafaaYaseer/rafeed-glucose-data`; split `test` sobre 35 personas no vistas):

| Metrica | LSTM | Transformer | Referencia |
|---|---|---|---|
| RMSE (mg/dL) | 11.5 | 11.6 | Persistencia: 13.6; XGBoost: diferencia no significativa |
| Zona A de Clarke | 93.9% | 93.7% | No disponible |
| Zonas A+B de Clarke | 99.4% | 99.4% | No disponible |
| Tamano del fichero | 60 KB | 38 KB | No disponible |

El resultado de RMSE 11.5 mg/dL de la LSTM aparece en el model-index con `verified: false`, es decir, se trata de una metrica declarada por el autor y no verificada por un tercero.

Para el CNN de digitos, el autor reporta que sobre fotos sinteticas dificiles el modelo respondio al 63.5% de las imagenes aplicando el umbral de confianza 0.986, con una tasa de error del 0.04% entre las respuestas aceptadas. No se publican metricas de exactitud global ni resultados sobre imagenes reales de medidores.

## Requisitos de hardware

- Inferencia en CPU de movil o microcontrolador con runtime TensorFlow Lite; el paquete completo (LSTM + CNN + Transformer) ocupa menos de 150 KB, por lo que cabe en cualquier dispositivo Android/iOS actual.
- VRAM estimada: irrelevante; los modelos estan disenados para ejecutarse en CPU. Con tensores de entrada de `1x12x3` (36 valores) y `1x40x24x1` (960 valores), la huella de memoria es de decenas de kilobytes.
- GPU no necesarias. Funcionan en CPUs de sobremesa, Raspberry Pi y telefonos de gama baja sin aceleracion dedicada.
- Despliegue: TensorFlow Lite (Interpreter de `tflite-runtime`, `tf.lite.Interpreter` o `org.tensorflow:tensorflow-lite` en Android). No aplican vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Reentrenamiento con `tf-keras` y TensorFlow en CPU; los scripts del repositorio se ejecutan con `python` y `pip install -r requirements.txt`, sin requisitos de GPU declarados.
- Latencia y throughput estimados: no disponibles en la model card. Con estas dimensiones de entrada y numero de capas, la inferencia en CPU movil es sub-milisegundo en la practica, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rafeed glucose LSTM (este) | Pronostico de glucosa a 30 min | LSTM 2 capas | 60 KB (.tflite) | 12 pasos (60 min) | MIT | Hugging Face |
| Rafeed glucose Transformer (este) | Pronostico de glucosa a 30 min | Transformer encoder, 4 cabezas | 38 KB (.tflite) | 12 pasos (60 min) | MIT | Hugging Face |
| Rafeed digit CNN (este) | OCR de digito de 7 segmentos | CNN | 34 KB (.tflite) | imagen 40x24 | MIT | Hugging Face |
| XGBoost (referencia del autor) | Pronostico de glucosa | Arboles con boosting | No disponible | No disponible | No aplica | No disponible |
| Persistencia (ultimo valor) | Pronostico de glucosa | Regla trivial | 0 | 1 paso | No aplica | No disponible |
| CGM-JEPA Pretraining (dataset fuente) | Representacion de series CGM | No disponible | No disponible | No disponible | No disponible | Hugging Face |

El autor no proporciona comparativas con otros modelos on-device de pronostico glucémico ni con soluciones comerciales de lectura automatica de glucómetros; la unica comparacion publicada es frente a XGBoost y a la persistencia, con RMSE 11.5, 11.5 (diferencia no significativa) y 13.6 respectivamente.

## Limitaciones y advertencias

- El CNN de digitos solo se ha entrenado y evaluado con imagenes sinteticas; el propio autor advierte de que debe validarse con fotos reales de medidores antes de usarlo en produccion. Riesgo de perdida de exactitud con iluminacion, angulo o calidad de camara distintas a las sinteticas.
- La tasa de error del 0.04% del CNN se refiere solo a las respuestas aceptadas (63.5% de las imagenes dificiles), no al total; no se publica exactitud sobre fotos reales.
- El modelo de glucosa se evalua sobre 35 personas no vistas; falta evidencia de generalizacion a cohortes mayores o a subpoblaciones con condiciones clinicas distintas (diabetes tipo 1 frente a tipo 2, embarazo, etc.).
- La metrica principal (RMSE 11.5 mg/dL) esta marcada como `verified: false` en el model-index: es un dato declarado por el autor, no auditado de forma independiente.
- Dependencia de la normalizacion fija (media 102.28, desviacion 23.22) y del delta dividido entre 10; cualquier uso con unidades, sensores o rangos distintos obliga a recodificar la entrada.
- Ventana de contexto muy corta (60 minutos de historial, salida a 30 minutos). El modelo no contempla comidas, insulina ni actividad fisica, por lo que no debe emplearse como unico criterio de decision clinica.
- Los modelos no proporcionan incertidumbre calibrada por prediccion; la unica medida de fiabilidad es la confusion del CNN de digitos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin restricciones, pero sin garantia de idoneidad clinica. Cualquier despliegue en salud requiere validacion regulatoria independiente, que el repositorio no aporta.
- Los modelos no son multilingues ni generan texto; las etiquetas `en` describen la documentacion, no una capacidad linguística.
- El repositorio ocupa 0.0 GB y los ficheros se distribuyen como artefactos TFLite; no se publican pesos en safetensors ni checkpoints intermedios con los que reproducir el entrenamiento sin ejecutar los scripts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-on-device
- Dataset de glucosa: https://huggingface.co/datasets/SafaaYaseer/rafeed-glucose-data
- Dataset fuente CGM-JEPA: https://huggingface.co/datasets/CRUISEResearchGroup/CGM-JEPA-Pretraining
- CSV fuente de cohorte CGM: https://huggingface.co/datasets/CRUISEResearchGroup/CGM-JEPA-Pretraining/resolve/main/cgm_initial_cohort.csv
- Documentacion del runtime TensorFlow Lite: https://www.tensorflow.org/lite
- Repositorio `tf-keras` (framework de los scripts de entrenamiento): https://github.com/keras-team/tf-keras
- No se han encontrado paper, blog tecnico ni demo publicada en la informacion disponible.
