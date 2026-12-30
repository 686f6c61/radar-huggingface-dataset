# zugetor/Lyra-Car-Assistant-enth

## Resumen

Lyra Car Assistant (Thai + English) es un modelo de clasificación de intenciones para comandos de voz en el automóvil, desarrollado por el usuario de Hugging Face zugetor. Se trata de un ajuste fino (fine-tune) del modelo base convaiinnovations/laya-multilingual, orientado a convertir una frase hablada en una de 41 acciones discretas de control del vehículo, como `climate/temperature`, `tailgate` o `media`.

El modelo está diseñado para funcionar de forma totalmente offline, tanto en un dispositivo como en una pestaña del navegador mediante ONNX Runtime Web. Su enfoque no generativo (clasificación en una sola pasada) impide que el modelo invente controles inexistentes, ya que únicamente puede devolver una de las 41 etiquetas predefinidas, incluida la clase "no es un comando de coche". El repositorio ocupa 0,4 GB y los pesos cuantizados son de 131 MB.

Esta versión de diciembre de 2026 simplifica la arquitectura respecto a la anterior: reduce el modelo de 212 MB a 132 MB, elimina la doble pregunta por comando y consigue una latencia de aproximadamente 3 ms por comando en un Mac. El modelo soporta tailandés e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en mmBERT-base (encoder transformer) con cabeza de decisión de Laya; solo se usan las primeras 11 de las 22 capas del encoder |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (pesos cuantizados en `laya_onepass.onnx.data`, 131 MB) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`laya_onepass.onnx` + `laya_onepass.onnx.data`), tokenizer BPE en `tokenizer/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de Laya Multilingual (`convaiinnovations/laya-multilingual`), que combina mmBERT-base con la cabeza de decisión de Laya. El proceso de construcción constó de tres fases documentadas en la model card: en primer lugar, una poda de vocabulario que redujo el tokenizer Gemma BPE de 256.000 a 104.761 tokens (conservando tailandés, inglés cotidiano y lo necesario para los comandos de coche; el resto de alfabetos recurre a bytes); en segundo lugar, un ajuste fino con 4.448 frases sintéticas generadas a partir de un banco de frases, mitad en tailandés y mitad en inglés; y en tercer lugar, la conversión a una sola pasada (one pass).

En la fase final se emplean solo las primeras 11 capas del encoder (de 22), se promedia el vector de los tokens y se aplica una capa lineal sobre 41 respuestas. El entrenamiento de esta cabeza usó las mismas frases sintéticas más 240 pasos de temperatura, 913 frases que no son comandos, 1.001 comandos expresados en lenguaje coloquial y 176 frases sobre ventilación de asientos sin nivel especificado. Se entrenó durante cinco épocas.

El modelo incluye un mecanismo de "preguntar de nuevo" (`ask_again_margin` de 0,15): si la probabilidad de la mejor respuesta supera a la segunda en menos de ese margen, el sistema solicita confirmación en lugar de ejecutar la acción. Las respuestas que terminan en `|#` indican que el usuario mencionó un número, que se extrae del texto mediante la función `read_number`.

## Capacidades

- Clasificación de intenciones en una sola pasada sobre 41 etiquetas discretas de control del vehículo.
- Reconocimiento de comandos de voz en tailandés e inglés.
- Control de climatización: modo (`climate/mode`: on, auto, off), temperatura (`climate/temperature`, 17–33 °C o pasos relativos como "2 grados más caliente") y ventilador (`climate/fan_mode`, 0–7 o subir/bajar).
- Control de carrocería: ventanillas (`windows_all`), portón trasero (`tailgate`), techo solar (`sunroof`) y toldo (`sunshade`), con acciones OPEN, CLOSE y STOP.
- Ventilación de asientos (`seat_vent_driver`, `seat_vent_passenger`) con niveles off, low y high.
- Luces diurnas (`drl`: on/off) y cargador inalámbrico de teléfono (`wireless_charging`: on/off).
- Control multimedia (`media`: play, pause, next, previous, volume_up, volume_down, mute).
- Apertura de aplicaciones (`open_app`: carplay, android_auto).
- Detección de comandos fuera de dominio: frases como "Call mom" o "lock the doors" devuelven `none`.
- Decodificación con lectura de números y umbral de confirmación para evitar acciones erróneas.
- Inferencia en navegador mediante ONNX Runtime Web 1.30.0.

## Casos de uso

- Asistente de voz embarcado en el vehículo: el modelo procesa comandos como "เปิดแอร์ 23 องศา" y devuelve directamente `climate/temperature = 23`. Al funcionar offline y con latencia de ~3 ms, es apto para sistemas de infoentretenimiento sin conectividad.
- Integración en aplicaciones web o tableros del coche: mediante `web_browser/onepass.js` y ONNX Runtime Web, el modelo se ejecuta en la pestaña del navegador descargando los archivos del repositorio, sin servidor intermedio.
- Control manos libres de climatización y carrocería: gestiona comandos de ventanillas, portón, techo solar y ventilación de asientos con mapeo directo a acciones de la ECU.
- Control multimedia por voz: reproduce, pausa, salta pistas o ajusta el volumen mediante etiquetas discretas, sin generación de texto libre.
- Confirmación segura de comandos ambiguos: el mecanismo `ask_again_margin` permite solicitar repetición cuando la confianza es baja, reduciendo activaciones erróneas en entornos ruidosos.
- Detección de comandos fuera de dominio: frases que no son comandos de coche se clasifican como `none`, permitiendo derivar esas peticiones a otros asistentes o ignorarlas.
- Sistemas empotrados con recursos limitados: los 131 MB de pesos cuantizados en 8 bits y el uso de ONNX habilita su despliegue en hardware de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica una latencia aproximada de 3 ms por comando en un Mac y un tamaño de 132 MB en la versión actual, frente a los 212 MB y la doble pregunta por comando de la versión anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 131 MB de pesos en 8 bits más el overhead de ONNX Runtime; no se especifica el consumo total de memoria.
- GPU recomendadas: no disponible; el modelo está orientado a dispositivos y navegadores, no a GPU de servidor.
- Cabe en GPU de consumo (e incluso en CPU y navegador) gracias a su tamaño reducido, aunque no se han publicado requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime en Python (con `onnxruntime`, `tokenizers` y `numpy`) y ONNX Runtime Web 1.30.0 en navegador.
- Latencia estimada: ~3 ms por comando en un Mac (según el autor). El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyra Car Assistant (Thai + English) | Clasificador de intenciones (encoder + cabeza lineal) | No disponible (131 MB en 8 bits) | No disponible | Apache 2.0 | Hugging Face y demo web |
| convaiinnovations/laya-multilingual (modelo base) | Modelo multimodal/encoder con cabeza de decisión de Laya | No disponible | No disponible | No disponible en la información | Hugging Face |
| Modelos NER/clasificación ONNX de tamaño similar | Clasificadores de texto cuantizados | No disponible | No disponible | Variable | Variable |

No se dispone en la información proporcionada de comparativas con benchmarks frente a alternativas concretas de la misma categoría. La principal diferencia frente al modelo base es la poda de vocabulario, la reducción a 11 capas y la cabeza especializada en 41 comandos de coche.

## Limitaciones y advertencias

- El modelo solo puede devolver una de las 41 etiquetas predefinidas; cualquier comando no contemplado (por ejemplo, "lock the doors") se clasifica como `none`.
- Idiomas limitados a tailandés e inglés; otros alfabetos caen a bytes tras la poda de vocabulario, lo que puede degradar el reconocimiento.
- No se han publicado métricas de precisión, recall ni benchmarks en la información disponible, por lo que no es posible verificar su exactitud real.
- El umbral `ask_again_margin` de 0,15 introduce un comportamiento de confirmación que puede aumentar la fricción en entornos ruidosos o con acentos poco representados.
- Los archivos `.onnx` y `.onnx.data` deben mantenerse juntos en la misma carpeta; el uso de la caché por defecto de Hugging Face (con symlinks a blobs) provoca que ONNX Runtime no cargue el archivo de datos, por lo que se recomienda `local_dir`.
- Las respuestas con sufijo `|#` requieren extracción posterior del número desde el texto; no se devuelve el valor numérico directamente en la etiqueta.
- El modelo está entrenado con frases sintéticas de un banco de frases y comandos coloquiales generados; su cobertura ante variantes dialectales o expresiones fuera de ese dominio no se ha documentado.
- Licencia Apache 2.0, permisiva para uso comercial, pero no se documentan restricciones adicionales del modelo base más allá de las de su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zugetor/Lyra-Car-Assistant-enth
- Demo en navegador: https://gh.zugetor.com/Lyra-Car-Assistant/
- Repositorio en GitHub: https://github.com/zugetor/Lyra-Car-Assistant
- Revisión anterior de los archivos: https://huggingface.co/zugetor/Lyra-Car-Assistant-enth/tree/4de2ef1b
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
