# SafaaYaseer/rafeed-on-device

## Resumen

Rafeed on-device es un paquete de dos modelos ligeros en formato TensorFlow Lite publicados por SafaaYaseer para su uso embebido en una aplicación Flutter sin conexión a internet. No se trata de un modelo de lenguaje, sino de un conjunto de redes neuronales especializadas para el dominio de la diabetes: una LSTM de dos capas que predice la glucosa a 30 minutos vista a partir de 60 minutos de historial, y una CNN que reconoce dígitos de siete segmentos en fotografías de glucómetros. Ambos artefactos son de tamano muy reducido (60 KB y 34 KB respectivamente) y estan pensados para ejecutarse en el propio dispositivo movil.

El interes del modelo reside en su enfoque de despliegue en el borde: prioriza latencia, privacidad y funcionamiento offline sobre capacidad bruta. La LSTM de glucosa reporta un RMSE de 11,5 mg/dL en 35 personas no vistas, con un 93,9% de puntos en zona A de Clarke, lo que la situa a la par de XGBoost segun el autor. La CNN de digitos incorpora un mecanismo de prediccion selectiva que solo acepta respuestas con confianza igual o superior a 0,986.

La publicacion es reciente (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y no incluye informacion sobre idiomas soportados ni pipeline estandar de Hugging Face. Es un artefacto de nicho, orientado a desarrolladores de aplicaciones sanitarias que necesiten inferencia local de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (prediccion de glucosa) + CNN (OCR de digitos de siete segmentos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 pasos temporales x 3 canales (LSTM) y 40x24x1 (CNN) |
| Tipos de cuantizacion | no disponible (formato TFLite, posible cuantizacion post-entrenamiento no documentada) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | TensorFlow Lite (.tflite) |
| Tamano de artefactos | 60 KB (LSTM) y 34 KB (CNN) |
| Libreria | tf-keras |

## Arquitectura y entrenamiento

El primer componente es una red LSTM de dos capas que recibe una secuencia de 12 pasos temporales con tres canales por paso: la glucosa normalizada como `(glucosa - 102,28) / 23,22`, la diferencia entre pasos dividida por 10 y una posicion que va de -1 a 0. La salida es el cambio predicho dividido por 10, en mg/dL. La ventana de entrada corresponde a 60 minutos de historial y el horizonte de prediccion es de 30 minutos. No se documenta el numero de unidades por capa, la funcion de perdida ni el volumen del conjunto de entrenamiento.

El segundo componente es una CNN que procesa una imagen en escala de grises de 40x24 pixeles con valores entre 0 y 1, y clasifica en 11 clases (digitos del 0 al 9 mas una clase "blank"). Incorpora prediccion selectiva: solo emite respuesta cuando la confianza alcanza 0,986, derivando el resto al usuario para que repita la foto o introduzca el numero manualmente. Segun el autor, ambos modelos fueron entrenados y evaluados exclusivamente con imagenes sinteticas en el caso de la CNN, lo que constituye una limitacion explicita. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste fino adicionales; el dominio es de regresion y clasificacion supervisada, no de generacion de texto.

## Capacidades

- Prediccion de glucosa a 30 minutos vista a partir de 60 minutos de historial, en mg/dL.
- Reconocimiento optico de caracteres sobre digitos de siete segmentos en pantallas de glucometro.
- Prediccion selectiva en la CNN: rechaza respuestas con confianza inferior a 0,986 y las devuelve al usuario.
- Inferencia completamente offline en el dispositivo, integrada en una aplicacion Flutter.
- Modelos de tamano minimo (94 KB en total) aptos para moviles de gama baja.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Prediccion de glucosa en aplicaciones moviles de diabetes: la LSTM consume el historial reciente del sensor y muestra una estimacion a 30 minutos, util para alertar de hipoglucemias inminentes sin enviar datos a la nube.
- Digitalizacion de lecturas de glucometro mediante camara: la CNN reconoce el valor en pantalla y lo registra en la app, evitando la introduccion manual y reduciendo errores de transcripcion.
- Escenarios sin conectividad: pacientes en zonas rurales o en vuelos pueden seguir usando las funciones de prediccion y lectura gracias a la inferencia local.
- Privacidad de datos sanitarios: al no requerir conexion, los datos de glucosa no salen del dispositivo, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Integracion en dispositivos de bajo consumo: el tamano de 94 KB permite embeber ambos modelos en relojes inteligentes o wearables con recursos limitados.
- Validacion asistida por el usuario: el mecanismo de prediccion selectiva de la CNN deriva los casos dudosos a reintento de foto o entrada manual, lo que resulta adecuado en entornos clinicos donde un error de lectura es critico.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| RMSE prediccion de glucosa (35 personas no vistas) | 11,5 mg/dL | XGBoost: diferencia no significativa |
| Puntos en zona A de Clarke | 93,9% | no disponible |
| Puntos en zonas A+B de Clarke | 99,4% | no disponible |
| RMSE del baseline de persistencia | 13,6 mg/dL | ultimo valor observado |
| Precision de la CNN en fotos sinteticas dificiles | 63,5% de respuestas emitidas, 0,04% de errores | umbral de confianza 0,986 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos TFLite de 60 KB y 34 KB que se ejecutan en CPU o NPU movil.
- GPU recomendadas: no aplica; no requieren GPU de escritorio.
- Cabe en cualquier dispositivo movil moderno (Android e iOS) y en microcontroladores con suficiente memoria para el runtime de TensorFlow Lite.
- Opciones de despliegue: TensorFlow Lite runtime, integrado en Flutter mediante plugins de TFLite; tambien puede ejecutarse con el interprete TFLite en Python o C++ para pruebas.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano de los modelos se espera latencia de milisegundos en moviles, pero no se documenta.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Rafeed on-device (LSTM + CNN) | Series temporales + OCR | 94 KB total | 12 pasos x 3 canales; 40x24x1 | RMSE 11,5 mg/dL; 93,9% zona A | MIT |
| XGBoost (baseline citado por el autor) | Arboles de decision | no disponible | vector de caracteristicas | Diferencia no significativa frente a la LSTM | no disponible |
| Persistencia (ultimo valor) | Baseline trivial | 0 | 1 valor | RMSE 13,6 mg/dL | no aplica |

No se dispone de informacion sobre otros modelos comparables de prediccion de glucosa en formato TFLite o de OCR de siete segmentos en la informacion proporcionada.

## Limitaciones y advertencias

- La CNN de digitos fue entrenada y evaluada exclusivamente con imagenes sinteticas; el propio autor indica que debe validarse con fotografias reales de glucometros antes de usarse en produccion.
- La LSTM de glucosa se evaluo en 35 personas no vistas, una muestra reducida que puede no representar la variabilidad de poblaciones con diabetes tipo 1, tipo 2, embarazo o tratamientos con insulina.
- No se documentan sesgos demograficos, pero la ausencia de informacion sobre la composicion del dataset de entrenamiento impide descartarlos.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones erroneas de glucosa con consecuencias clinicas; el modelo no sustituye la medicion directa ni el criterio medico.
- La licencia MIT permite uso comercial, pero no exime del cumplimiento de la regulacion sanitaria aplicable (por ejemplo, marcado CE de dispositivos medicos en la Union Europea).
- No se especifican idiomas ni soporte multilingue porque los modelos no procesan texto.
- El repositorio tiene cero descargas y cero likes, y no consta pipeline de Hugging Face; se recomienda validacion independiente antes de adoptarlo.
- No se documenta el numero de parametros, la composicion del dataset ni los detalles de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-on-device
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
