# Xylolabs/openpilot-driver-monitoring-MLX

## Resumen

openpilot-driver-monitoring-MLX es un port a MLX (el framework de Apple para ejecución de modelos en silicio Apple) del modelo de monitorización del conductor (driver monitoring, DM) de openpilot v0.11.2 de comma.ai. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal convolucional compacta de aproximadamente 3,6 millones de parámetros que procesa fotogramas de la cámara interior del vehículo para estimar el estado de atención del conductor. El repositorio incluye los pesos FP16 originales, código de inferencia y archivos de paridad, y omite los ficheros ONNX originales.

El interés del artefacto es de ingeniería más que de investigación: permite ejecutar el modelo de seguridad de openpilot de forma nativa en macOS con Apple Silicon, sin depender de ONNX Runtime ni de un backend CUDA. El autor documenta además un histórico de versiones que mapea cada release de openpilot (desde v0.8.15 hasta v0.11.2) con el SHA-256 del ONNX de origen y el del paquete MLX resultante, lo que facilita la trazabilidad y la verificación de paridad numérica.

Es relevante para desarrolladores que trabajan en sistemas de monitorización de fatiga o distracción al volante, para quienes quieren estudiar la arquitectura de los modelos de percepción de openpilot, y para quienes necesitan una referencia de conversión ONNX a MLX con verificación de checksums. Su licencia MIT y su tamaño reducido lo hacen desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) de percepción; arquitectura interna no documentada en la model card |
| Parametros totales | 3.617.087 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por fotograma, no secuencial) |
| Tipos de cuantizacion | Pesos publicados en FP16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (no procesa texto; opera sobre imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime MLX); los originales eran ONNX y DLC |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el contexto (modelo `dmonitoring_model` de openpilot) se trata de una red convolucional que consume fotogramas de la cámara de cabina y produce salidas de estado del conductor, incluyendo en algunas versiones una salida de sueño (sleep output) según se indica en la tabla de versiones. El número de parámetros (3,6 M) y el tamaño del repo (1,0 GB, que incluye pesos, código y archivos de paridad de múltiples versiones) confirman que es un modelo de borde, diseñado para ejecutarse en tiempo real en el dispositivo de cómputo del vehículo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de ajuste fino con refuerzo o preferencias. La innovación técnica documentada por el autor no está en el modelo sino en el port: conversión de pesos ONNX a safetensors para MLX, con verificación de paridad numérica mediante `parity.py` y trazabilidad criptográfica de cada versión mediante SHA-256. Se requiere MLX 0.32.5 o superior y Python 3.14.

## Capacidades

- Monitorización del estado del conductor a partir de imágenes de la cámara interior: estimación de atención, somnolencia y distracción según las salidas del modelo original de openpilot.
- Procesamiento de fotogramas individuales (no es un modelo generativo ni mantiene estado conversacional).
- Ejecución nativa en Apple Silicon mediante MLX, sin ONNX Runtime.
- Verificación de paridad numérica frente al modelo ONNX original mediante el script incluido.
- Histórico de versiones con checksums para auditar la correspondencia entre releases de openpilot y paquetes MLX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de sistemas de monitorización de fatiga en macOS: permite cargar el modelo en un Mac con Apple Silicon y alimentarlo con fotogramas de una webcam para experimentar con la lógica de alerta sin montar un entorno ONNX.
- Investigación sobre percepción en cabina: sirve como referencia reproducible de un modelo de producción real de comma.ai, con pesos y checksums verificables, para estudiar su comportamiento ante distintas condiciones de iluminación y pose.
- Validación de pipelines de conversión ONNX a MLX: el repositorio incluye `parity.py` y comparativas de checksums, lo que lo convierte en un caso de estudio para quien necesite portar modelos de visión a MLX con garantías numéricas.
- Integración en aplicaciones de flotas o telemática: al ser un modelo de 3,6 M de parámetros y licencia MIT, puede incrustarse en un servicio local que analice grabaciones de cabina por lotes sin coste de licencia.
- Educación y demos: su tamaño reducido permite ejecutarlo en portátiles y explicar el flujo completo de un modelo de seguridad automotriz, desde la captura hasta la salida de estado.
- Base para fine-tuning o destilación: al estar en safetensors y con licencia permisiva, puede servir de punto de partida para adaptar la tarea de monitorización a dominios específicos (por ejemplo, cabinas de transporte público), aunque no se documenta ningún proceso de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la existencia de archivos de paridad (`parity.py`) para comparar las salidas del port MLX con las del ONNX original, pero no incluye métricas numéricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 3,6 M de parámetros en FP16, los pesos ocupan aproximadamente 7 MB; el consumo real depende del tamaño de los fotogramas de entrada y de los buffers intermedios, pero es del orden de decenas de MB.
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4) es suficiente; el modelo está pensado para ejecutarse en el dispositivo.
- Cabe en GPU de consumo: sí, con enorme margen; también en CPU, aunque MLX está optimizado para GPU unificada de Apple.
- Opciones de despliegue: MLX (runtime oficial del port). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-driver-monitoring-MLX (este) | 3,6 M | No aplica | Monitorización de conductor | MIT | Hugging Face, MLX |
| openpilot dmonitoring_model original (comma.ai) | 3,6 M (misma red) | No aplica | Monitorización de conductor | MIT (openpilot) | GitHub, ONNX/DLC |
| Otros modelos de driver monitoring comerciales | No disponible | No aplica | Monitorización de conductor | Propietaria | No disponible |

La comparación relevante es con el modelo original de comma.ai del que deriva: comparten arquitectura y pesos, y la diferencia está en el formato (safetensors/MLX frente a ONNX/DLC) y en el ecosistema de ejecución. No se dispone de información sobre alternativas de terceros con la que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso conversacional es inválido.
- La model card no documenta sesgos, tasas de error ni condiciones de degradación; no hay garantías de robustez fuera del dominio de entrenamiento original de comma.ai.
- Riesgo de falsos negativos y positivos en la detección de distracción o somnolencia: al ser un componente de seguridad, no debe usarse como único mecanismo de alerta sin validación propia.
- La licencia MIT del port no exime de cumplir las condiciones del proyecto openpilot original ni de las normativas aplicables a sistemas de asistencia al conductor.
- El repositorio omite los ficheros ONNX originales, por lo que la reproducibilidad completa depende de descargarlos desde los enlaces de GitHub indicados en la tabla de versiones.
- Requiere MLX 0.32.5 o superior y Python 3.14; versiones anteriores pueden no ser compatibles.
- No se documentan los idiomas ni el comportamiento del modelo ante distintos tipos de cabina, etnias, gafas o iluminación; la ausencia de esta información es un caveat importante para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-MLX
- openpilot v0.11.2 (commit de referencia): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Modelo ONNX original v0.11.2: https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/openpilot/selfdrive/modeld/models/dmonitoring_model.onnx
- Repositorio openpilot: https://github.com/commaai/openpilot
- Documentación de MLX: https://ml-explore.github.io/mlx/
