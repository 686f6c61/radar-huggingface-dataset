# SSAG-GAMJA/ADCtoKgf

## Resumen

ADCtoKgf es un modelo de regresion tabular publicado por SSAG-GAMJA que convierte la lectura mediana de un ADC de 10 bits (rango 0-1023) en fuerza estimada en kilogramos-fuerza (kgf) para un sensor de presion FSR UX400 Short. No es una red neuronal grande ni un modelo de lenguaje: es un perceptron multicapa de 137 parametros entrenado con PyTorch que actua como curva de calibracion para un montaje concreto (Arduino UNO R3 a 5 V, divisor de 10 kΩ, almohadilla de goma de menos de 1 mm y muestreo a 50 Hz).

El modelo resuelve un problema muy especifico de instrumentacion: traducir la señal cruda del ADC a una magnitud fisica interpretable en aplicaciones de agarre o "grip ramp". Su relevancia es practica y acotada: permite inferir fuerza con solo la biblioteca estandar de Python, sin GPU ni dependencias de aprendizaje profundo, y ofrece una tabla de consulta (`adc_to_kgf.csv`) para uso embebido. El rango valido de entrada es ADC 262-674, que corresponde aproximadamente a 0,113-4,265 kgf.

La ficha se basa unicamente en la informacion publicada en la model card; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) completamente conectado, 1 → 12 → 8 → 1, activacion Tanh |
| Parametros totales | 137 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de un unico valor: mediana de ADC) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye como `model.json` con pesos y valores de estandarizacion; no se documentan cuantizaciones) |
| Idiomas soportados | ko, en (documentacion y etiquetas; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | JSON (`model.json`); incluye tambien `adc_to_kgf.csv` como tabla de consulta y script `gripramp_kgf.py` |
| Pipeline | tabular-regression |
| Entrada valida | Mediana de ADC en ventana ±50 ms a 50 Hz; rango 262-674 |
| Salida | Fuerza en kgf (aprox. 0,113-4,265 kgf en rango valido) |
| Dependencias de inferencia | Solo biblioteca estandar de Python 3.9+ |

## Arquitectura y entrenamiento

El modelo es un MLP de tres capas ocultas con 137 parametros en total (1 → 12 → 8 → 1) y activacion Tanh en las capas ocultas. La entrada final es un unico valor: la mediana centrada de ±50 ms de muestras de ADC a 50 Hz. La configuracion incluye `history_length=15`, lo que indica que se compararon candidatos basados en series temporales, pero el modelo finalmente adoptado (`kind=torch`) solo consume la mediana.

El entrenamiento se realizo con PyTorch durante 400 epocas sobre 15 ensayos divididos de forma fija en tres conjuntos: 13 ensayos para entrenamiento, 1 para seleccion de candidatos y 1 para prueba independiente. Se igualo la suma de pesos de entrenamiento por ensayo y se eligio el candidato con menor MAE en el ensayo de validacion. Los datos provienen de las fases ascendentes de fuerza de agarre en las que el dinamometro actualizaba su lectura, asumiendo 0 ms de retardo de visualizacion en los 15 ensayos. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de regresion.

## Capacidades

- Regresion tabular de un unico valor: convierte una mediana de ADC (entero o medio entero) en fuerza en kgf.
- Procesamiento por lotes desde CSV con columnas `elapsed_us` y `adc`, generando un fichero de salida con `estimated_kgf` y estado (`ok`, `outside_calibration`, `insufficient_samples`).
- Inferencia en tiempo real mediante `predict_at`, que calcula la mediana en una ventana de ±50 ms alrededor de un instante objetivo.
- Modo de verificacion (`--check`) que valida 825/825 predicciones de referencia frente a la tabla almacenada.
- Consulta sin Python a traves de `adc_to_kgf.csv`, con resolucion de 0,5 unidades de ADC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No tiene modo de vision, audio ni "thinking mode".

## Casos de uso

- Calibracion de sensores FSR en prototipos de agarre: el modelo permite convertir directamente la lectura del ADC de un Arduino UNO R3 en kgf durante pruebas de fuerza de agarre, siempre que el montaje coincida con el documentado (divisor de 10 kΩ, goma de menos de 1 mm, 50 Hz).
- Integracion en firmware o scripts de adquisicion: al no requerir PyTorch, se puede consultar `adc_to_kgf.csv` o portar los 137 parametros a un microcontrolador para estimar fuerza en tiempo real.
- Analisis post-proceso de ensayos de "grip ramp": el script acepta CSV con `elapsed_us` y `adc` y genera estimaciones por muestra, util para comparar curvas ascendentes de fuerza entre sujetos o sesiones.
- Verificacion de repetibilidad de un sensor concreto: aplicando cargas conocidas en varios escalones y comparando con las estimaciones del modelo se detecta si la curva de calibracion se desvia.
- Deteccion de fuera de rango en pipelines de medida: el modelo devuelve `None` o estado `outside_calibration` en lugar de extrapolar, lo que permite marcar lecturas no fiables (ADC < 262 o > 674).
- Docencia y experimentacion con sensores de fuerza: sirve como ejemplo minimo de calibracion supervisada (MLP de 137 parametros) para ilustrar el flujo ADC → magnitud fisica con datos reales de Arduino.

## Benchmarks y rendimiento

| Conjunto | Ensayos | Evaluados / total | MAE (kgf) | RMSE (kgf) | R² |
|---|---:|---:|---:|---:|---:|
| Reajuste sobre datos de entrenamiento | 13 | 287/287 | 0,320 | 0,458 | 0,854 |
| Validacion para seleccion de candidato | 1 | 29/29 | 0,366 | 0,554 | 0,810 |
| Prueba independiente | 1 | 33/36 | 0,309 | 0,335 | 0,913 |

En la prueba independiente, 31 de 33 puntos quedaron dentro de ±0,5 kgf. Los tres puntos excluidos (ADC 675, 678 y 679) superaban el limite superior del rango de entrenamiento. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU. La inferencia usa solo la biblioteca estandar de Python 3.9 o superior.
- GPU recomendadas: ninguna; funciona en cualquier CPU, incluido un microcontrolador si se porta la tabla o los 137 parametros.
- Cabe en cualquier dispositivo consumer, desde un PC basico hasta una placa Arduino si se embebe la tabla `adc_to_kgf.csv`.
- Opciones de despliegue: script Python `gripramp_kgf.py` (modo CLI, modo `--check` y modo `--csv`), importacion como modulo (`predict_kgf`, `predict_at`) y consulta directa de la tabla CSV sin Python.
- Latencia y throughput: no se publican cifras; por el tamano del modelo (137 parametros) y el procesamiento por lotes sobre CSV, la latencia es despreciable frente al coste de lectura del sensor. La ventana de mediana exige al menos 3 muestras en ±50 ms y, en tiempo real, estima 50 ms por detras del ultimo sample.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados en Hugging Face para esta tarea concreta (calibracion ADC → kgf de un FSR UX400 Short). Como referencia conceptual, una calibracion clasica por regresion polinomica o por tabla de interpolacion cumpliria una funcion equivalente, pero no se dispone de datos de rendimiento de esas alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADCtoKgf (SSAG-GAMJA) | 137 | no aplica | MAE 0,309 kgf en prueba independiente | no disponible | Hugging Face |
| Alternativas de calibracion polinomica o tabla | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calibracion especifica de un montaje: cambiar el grosor o dureza de la goma, el area de contacto, el sensor individual o el divisor de 10 kΩ altera la relacion ADC-kgf. La model card recomienda verificar con cargas conocidas antes de usar en otro montaje.
- Rango valido restringido: solo ADC 262-674 (aprox. 0,113-4,265 kgf). Fuera de ese rango el modelo no extrapola y devuelve `None` o `outside_calibration`.
- Entrenado solo en fases ascendentes de fuerza de agarre con actualizacion del dinamometro y 0 ms de retardo asumido; no se valido en descenso, mantenimiento, saturacion ni cambios rapidos de señal.
- No se ha validado en vibracion dinamica ni en descarga; la model card advierte explicitamente que la fuerza instantanea durante vibracion o descompresion requiere validacion aparte.
- Prueba independiente limitada a un unico ensayo (33 puntos); no hay datos de rendimiento con nuevos medidores ni con otros sujetos.
- No se documento un experimento de control que aislase el efecto de la goma; su contribucion a la curva no esta cuantificada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar al autor antes de integrarlo en producto.
- El modelo no procesa texto ni imagenes; no debe confundirse con un LLM pese a estar alojado en Hugging Face.
- Los decimales de salida (por ejemplo 1,324187 kgf) son de reproduccion de calculo, no reflejan la precision real del sensor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SSAG-GAMJA/ADCtoKgf
- Archivos y versiones: https://huggingface.co/SSAG-GAMJA/ADCtoKgf/tree/main
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
