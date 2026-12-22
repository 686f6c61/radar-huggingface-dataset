# Shubhambelbase/MechEar

## Resumen

MechEar es un detector acústico ligero de alerta temprana para maquinaria doméstica e industrial de pequeño tamaño (bicicletas, bombas de agua, frigoríficos y ventiladores de refrigeración), desarrollado por el usuario de Hugging Face Shubhambelbase. Su función es identificar síntomas mecánicos anómalos —desbalanceo, rozamiento, vibraciones sueltas y chirridos de rodamiento— a partir de una ventana de audio de 0,5 segundos, con una latencia inferior a un segundo sobre CPU.

El proyecto se distribuye como un paquete de código y modelos con pesos en ONNX y safetensors, con un tamaño total de ficheros por debajo de 25 KB. Incluye tres modos de inferencia: una comprobación instantánea basada en reglas espectrales, un scorer estadístico de línea base en ONNX y un autoencoder espectral neuronal de 2.792 parámetros entrenado con el corpus de bombas Hitachi DCASE 2020.

Su relevancia radica en el enfoque de extrema eficiencia para mantenimiento predictivo en el borde: no requiere GPU ni infraestructura de servidor, y puede ejecutarse en dispositivos con recursos muy limitados. La versión publicada es v0.1.0 y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder espectral (48 -> 24 -> 8 -> 24 -> 48) y scorer estadístico de 151 características; preprocesado con STFT Hann (n_fft=1024, hop=256) y 48 bandas logarítmicas entre 25 Hz y 7,8 kHz |
| Parametros totales | 2.792 (mechear_pump_ae.onnx); el baseline es un scorer estadístico sin parámetros neuronales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 0,5 s a 16 kHz) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen ya en ONNX y safetensors de muy baja precisión de tamaño (22,4 KB y 12,0 KB) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors; también incluye un JSON legible con la línea base (78,5 KB) |

## Arquitectura y entrenamiento

El pipeline de audio normaliza la señal a 16.000 Hz mono en float32 con normalización RMS, extrae 48 bandas logarítmicas mediante STFT Hann (n_fft=1024, hop=256) y alimenta dos componentes principales. El autoencoder `mechear_pump_ae.onnx` tiene una topología 48 -> 24 -> 8 -> 24 -> 48 con 2.792 parámetros y se entrenó durante 20 épocas sobre 24.000 ventanas sanas de 0,5 segundos del corpus DCASE 2020 Task 2 / Hitachi Pump (solo ficheros `train/normal_*.wav`). El scorer `mechear_fan_baseline.onnx` utiliza 151 características estadísticas y devuelve cinco salidas: `health_score`, `anomaly_score`, `low_rumble`, `mid_grind` y `high_rattle`.

El enfoque es de detección de anomalías no supervisada: el modelo aprende la distribución de sonido sano y puntúa la desviación respecto a ella, lo que permite detectar fallos sin ejemplos etiquetados de cada tipo de avería. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste fino supervisado.

## Capacidades

- Clasificación de audio para detección de anomalías acústicas en maquinaria (bicicletas, bombas de agua, frigoríficos, ventiladores).
- Identificación de clases de síntoma: desbalanceo (wobble), rozamiento (grinding), vibraciones sueltas (rattle) y chirridos de rodamiento (squeal).
- Puntuación de salud en escala 0–100 con zonas de alerta (por ejemplo, 82–100 saludable, 0–30 alerta en el ejemplo de desbalanceo).
- Tres modos de inferencia: comprobación instantánea sin línea base, línea base ONNX y autoencoder neuronal ONNX.
- Ejecución en CPU con latencia inferior a un segundo por ventana de 0,5 s.
- Soporte de ficheros WAV, MP3, FLAC y OGG mediante la utilidad `load_audio`.
- API de Python (`predict_instant`, `predict_onnx_baseline`, `predict_pump_autoencoder`) y CLI (`python -m mechear.predict`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni capacidades multilingües de texto.

## Casos de uso

- Mantenimiento predictivo de bombas de agua: el autoencoder `mechear_pump_ae.onnx`, entrenado con el corpus Hitachi DCASE 2020, permite monitorizar bombas en funcionamiento y detectar desviaciones respecto al perfil acústico sano con ventanas de 0,5 s.
- Monitorización de ventiladores de refrigeración en equipos de climatización: el modo baseline con `mechear_fan_baseline.onnx` devuelve puntuaciones por zona (rumble bajo, grind medio, rattle alto) que ayudan a discriminar el tipo de síntoma.
- Detección de desbalanceo en bicicletas eléctricas o mecánicas: la comprobación instantánea puntúa el audio de rodadura y marca alertas cuando el score cae por debajo de 30, señalando posibles problemas de montaje o palas desequilibradas.
- Diagnóstico de frigoríficos en servicio técnico: el técnico graba 0,5 s del compresor con el móvil y obtiene una puntuación de salud y una recomendación, útil como triaje previo a la visita.
- Integración en dispositivos de borde (edge AI): al ocupar menos de 25 KB y ejecutarse en CPU, el modelo cabe en microcontroladores o gateways industriales para monitorización continua sin conexión a la nube.
- Sistemas de alerta temprana en líneas de producción: el modo instantáneo permite un primer filtrado de grabaciones de maquinaria antes de enviar solo las sospechosas a un análisis más profundo.
- Análisis offline de grabaciones de mantenimiento: la API de Python permite procesar lotes de ficheros WAV, MP3, FLAC u OGG y generar informes de salud por máquina.

## Benchmarks y rendimiento

| Modo / Benchmark | Dataset | Resultado |
|---|---|---|
| Instant Check (sin configuración) | Test limpio de motor/ventilador (25 sanos, 60 fallos) | 100,0 % de precisión |
| Baseline Mode (`mechear_fan_baseline.onnx`) | Test limpio de motor/ventilador (25 sanos, 60 fallos) | 98,8 % de precisión |
| Neural Autoencoder (`mechear_pump_ae.onnx`) | Bombas Hitachi DCASE 2020 (856 clips no vistos) | 67,2 % ROC-AUC medio (`id_04`: 75,1 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, pero no es su escenario objetivo; el despliegue previsto es en CPU y dispositivos de borde.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) para los ficheros `.onnx`, PyTorch para los `.safetensors`, y la CLI o API de Python del paquete `mechear`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: latencia inferior a un segundo por ventana de 0,5 s sobre CPU, según la model card; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el propio proyecto cita el corpus DCASE 2020 Task 2 (detección de anomalías acústicas no supervisada) como benchmark de entrenamiento y evaluación, pero no se incluyen resultados de otros sistemas en la información disponible.

## Limitaciones y advertencias

- El ruido de fondo fuerte (tráfico, voces) puede provocar falsas alertas en el modo Instant Check.
- Las aplicaciones de grabadora de voz del móvil con cancelación de ruido agresiva pueden suprimir el zumbido constante de los ventiladores; se recomienda grabar a 5–15 cm sin gating de ruido.
- El modelo identifica clases de síntoma acústico (desbalanceo, rozamiento, rattle/squeal) y no garantiza la identificación de una pieza concreta averiada.
- El ROC-AUC medio del autoencoder en el corpus DCASE es de 67,2 %, lo que indica un rendimiento moderado en detección no supervisada y aconseja validación adicional por máquina antes de usarlo en producción.
- La versión publicada es v0.1.0, con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se documentan sesgos conocidos ni comportamiento multilingüe, al tratarse de un modelo de audio.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantía de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shubhambelbase/MechEar
- Corpus DCASE 2020 Task 2 (Hitachi Pump, citado como fuente de entrenamiento): no se proporciona enlace en la información disponible.
- Repositorio de código, paper o demo adicionales: no disponible.
