# SafaaYaseer/rafeed-on-device

## Resumen

Rafeed on-device es un paquete de dos modelos ligeros en formato TensorFlow Lite desarrollados por SafaaYaseer para su uso dentro de una aplicación Flutter sin conexión a internet, orientada a la gestión de la diabetes. El primero es una LSTM de dos capas que predice la glucosa 30 minutos hacia delante a partir de 60 minutos de historial, y el segundo es una CNN que reconoce un dígito de un medidor de siete segmentos a partir de una imagen en escala de grises.

Ambos modelos están diseñados para ejecutarse íntegramente en el dispositivo (on-device), con tamaños de 60 KB y 34 KB respectivamente, lo que los hace aptos para móviles de gama baja sin acceso a red. El modelo de glucosa se entrena sobre el dataset propio `SafaaYaseer/rafeed-glucose-data` y reporta un RMSE de 11,5 mg/dL en 35 personas no vistas, con un 93,9 % de puntos en zona A de Clarke. El modelo OCR se apoya en predicción selectiva con umbral de confianza 0,986 para reducir errores en la lectura de medidores.

La relevancia actual radica en su enfoque de IA de borde (edge AI) para salud: inferencia local, sin datos clínicos saliendo del dispositivo, con licencia MIT y artefactos muy pequeños. No obstante, la documentación pública es escasa y el modelo OCR solo se ha validado con imágenes sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (glucosa) y CNN (OCR de dígitos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 1x12x3 para LSTM; 1x40x24x1 para CNN) |
| Tipos de cuantizacion | no disponible (artefactos TFLite ya empaquetados; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite (`rafeed_glucose_lstm.tflite`, `rafeed_digit_cnn.tflite`) |

## Arquitectura y entrenamiento

El modelo de glucosa es una red recurrente LSTM de dos capas con entrada `1x12x3`: doce pasos temporales (60 minutos de historial a intervalos de 5 minutos) y tres canales por paso (glucosa normalizada como `(glucosa - 102,28) / 23,22`, la diferencia entre pasos dividida por 10 y una posición normalizada de -1 a 0). La salida es el cambio predicho dividido por 10, en mg/dL, que se suma al último valor para obtener la glucosa a 30 minutos. Se entrenó sobre el dataset `SafaaYaseer/rafeed-glucose-data`; no se detalla el número de tokens, sujetos de entrenamiento ni si hubo técnicas de regularización o aumento de datos.

El modelo OCR es una CNN que recibe una imagen en escala de grises de 40x24 píxeles normalizada entre 0 y 1 y clasifica en 11 clases (dígitos 0-9 más "blank"). Incorpora predicción selectiva: solo acepta la respuesta si la confianza es al menos 0,986; en caso contrario, devuelve el control al usuario para reintentar la foto o introducir el número manualmente. Se entrenó y evaluó exclusivamente con imágenes sintéticas de medidores de siete segmentos. No se especifica la composición del dataset ni el número de épocas.

## Capacidades

- Predicción de glucosa a 30 minutos vista a partir de 60 minutos de historial, con salida en mg/dL.
- Reconocimiento de un dígito de medidor de siete segmentos a partir de imagen en escala de grises de 40x24.
- Predicción selectiva en el OCR: rechazo explícito cuando la confianza es inferior a 0,986.
- Ejecución completamente local en Flutter mediante TensorFlow Lite, sin conexión a internet.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión general, audio ni otras modalidades más allá de la lectura de dígitos.

## Casos de uso

- Predicción de glucosa en aplicaciones móviles de diabetes: la LSTM consume 60 minutos de lecturas de un sensor continuo de glucosa (CGM) y muestra una estimación a 30 minutos, útil para avisos tempranos de hipoglucemia o hiperglucemia sin enviar datos a la nube.
- Registro manual de mediciones con medidor de glucosa: la CNN lee el dígito del display del medidor a partir de una foto; si la confianza es inferior a 0,986, la app pide reintentar o teclear el valor, lo que reduce errores de transcripción.
- Aplicaciones offline en zonas con conectividad limitada: al ejecutarse en TFLite con 60 KB y 34 KB, ambos modelos caben en cualquier móvil y funcionan sin red, lo que resulta adecuado para entornos rurales o clínicas sin infraestructura.
- Investigación clínica con datos locales: al no requerir conexión, el historial de glucosa y las imágenes permanecen en el dispositivo, lo que facilita cumplir requisitos de privacidad en estudios piloto.
- Integración en asistentes de adherencia terapéutica: la predicción a 30 minutos puede alimentar recordatorios o recomendaciones de conducta (por ejemplo, avisar de posible hipoglucemia) dentro de la app Flutter.
- Digitalización de registros en papel o medidores antiguos: la CNN permite capturar lecturas de medidores de siete segmentos en fotos tomadas con el móvil, como paso previo a la construcción de series temporales para el modelo LSTM.
- Validación como componente de bajo coste en prototipos: por su tamaño y licencia MIT, ambos modelos son adecuados para pruebas de concepto en aplicaciones de salud digital antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado | Referencia |
|---|---|---|---|
| `rafeed_glucose_lstm.tflite` | RMSE (35 personas no vistas) | 11,5 mg/dL | Persistencia (último valor): 13,6 mg/dL |
| `rafeed_glucose_lstm.tflite` | Clarke zona A | 93,9 % | — |
| `rafeed_glucose_lstm.tflite` | Clarke zonas A+B | 99,4 % | — |
| `rafeed_glucose_lstm.tflite` | Comparación con XGBoost | Diferencia no significativa | — |
| `rafeed_digit_cnn.tflite` | Cobertura en fotos sintéticas difíciles | 63,5 % respondidas | — |
| `rafeed_digit_cnn.tflite` | Tasa de error entre respuestas | 0,04 % | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, dado que no son modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; ambos artefactos son de 60 KB y 34 KB, por lo que la huella en memoria es mínima (del orden de kilobytes a unos pocos megabytes con el runtime de TFLite).
- GPU recomendadas: no aplica; están pensados para CPU de móvil mediante TensorFlow Lite.
- Compatibilidad con GPU de consumo: sí, en cualquier dispositivo con soporte TFLite (Android, iOS, Linux embebido); no requiere GPU dedicada.
- Opciones de despliegue: TensorFlow Lite dentro de Flutter; también es posible usar el intérprete TFLite en Python, C++ o Android/iOS de forma directa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rafeed on-device (LSTM glucosa) | LSTM 2 capas | 60 KB | 1x12x3 (60 min de historial) | RMSE 11,5 mg/dL; 93,9 % zona A | MIT | Hugging Face |
| XGBoost (referencia del autor) | Árboles gradient boosted | no disponible | no disponible | Diferencia no significativa frente a la LSTM | no disponible | no disponible |
| Persistencia (último valor) | Baseline trivial | 0 | último valor | RMSE 13,6 mg/dL | no aplica | no aplica |
| Rafeed on-device (CNN OCR) | CNN | 34 KB | 1x40x24x1 | 63,5 % cobertura; 0,04 % error entre respuestas | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables de predicción de glucosa on-device ni de OCR de dígitos de siete segmentos en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo OCR se entrenó y evaluó únicamente con imágenes sintéticas; debe validarse con fotos reales de medidores antes de usarse en producción.
- La predicción de glucosa se ha evaluado en 35 personas no vistas; el tamaño de la muestra es reducido y no se detalla la variabilidad por subgrupos (por ejemplo, diabetes tipo 1 frente a tipo 2).
- No se documenta el esquema de cuantización ni el número de parámetros de ninguno de los dos modelos.
- Al ser modelos específicos de tarea, no ofrecen generación de texto, razonamiento, tool calling ni capacidades multilingües.
- La licencia MIT permite uso comercial y modificación, pero no se especifican garantías ni avisos adicionales sobre uso clínico; no debe considerarse un dispositivo médico regulado sin las validaciones oportunas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones erróneas en glucosa y de lecturas incorrectas en OCR cuando la confianza supera el umbral en condiciones fuera de distribución.
- El modelo de glucosa asume una entrada con la normalización exacta indicada (`(glucosa - 102,28) / 23,22`); usar otra escala produciría salidas inválidas.
- La documentación pública es escasa: no se detallan datos de entrenamiento, composición del dataset ni métricas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-on-device
- Dataset asociado: https://huggingface.co/datasets/SafaaYaseer/rafeed-glucose-data
