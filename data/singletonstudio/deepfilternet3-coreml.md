# singletonstudio/DeepFilterNet3-CoreML

## Resumen

DeepFilterNet3-CoreML es una conversión a Core ML de DeepFilterNet3, un modelo de mejora de voz (speech enhancement) y supresión de ruido en tiempo real desarrollado originalmente por Hendrik Schroeter y colaboradores en el proyecto Rikorose/DeepFilterNet. Esta variante concreta, publicada por el usuario singletonstudio, es una copia del repositorio iky1e/DeepFilterNet3-Streaming-CoreML y empaqueta un grafo Core ML con estado (stateful) de forma fija para procesar audio a 48 kHz en plataformas Apple.

El modelo no es un modelo de lenguaje: es una red neuronal de procesamiento de señal de audio que consume tramas de 480 muestras (10 ms) y expone explícitamente todo su estado recurrente como entradas y salidas. Con 2.167.954 parámetros, está diseñado para ejecutarse en tiempo real con una latencia algorítmica fija de 1.440 muestras (30 ms), lo que lo hace adecuado para videollamadas, asistentes de voz y aplicaciones de captura de audio en dispositivos Apple.

Su relevancia radica en que permite integrar supresión de ruido de calidad en apps Swift nativas sin depender de frameworks de Python, manteniendo una correlación de 0,999993 con la salida oficial de PyTorch y procesando audio a 34,9 veces la velocidad real en un Mac con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepFilterNet3 (red neuronal para mejora de voz en tiempo real, conversión Core ML stateful) |
| Parametros totales | 2.167.954 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de 480 muestras (10 ms) con estado recurrente explícito |
| Tipos de cuantizacion | no disponible (el repo distribuye el grafo Core ML y safetensors sin indicar cuantizaciones alternativas) |
| Idiomas soportados | no disponible (independiente del idioma; procesa señal de audio) |
| Licencia | Apache-2.0 (el repo conserva además LICENSE-MIT del proyecto original, dual Apache-2.0 OR MIT) |
| Formato de pesos | Core ML (.mlpackage), safetensors, auxiliary.npz / auxiliary.json |

## Arquitectura y entrenamiento

DeepFilterNet3 es una arquitectura neuronal diseñada específicamente para mejora de voz en tiempo real, con un enfoque perceptualmente motivado descrito en el paper arXiv:2305.08227. Combina un front-end de procesamiento de señal (filterbank, normalización) con una red recurrente que opera sobre el espectro de la señal. La conversión a Core ML preserva el estado recurrente como entradas y salidas explícitas del grafo, lo que permite un procesamiento streaming trama a trama sin recomputar el histórico.

Esta ficha corresponde a una conversión, no al entrenamiento original. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens o composición de datos (no aplica en el sentido habitual, al tratarse de audio). El repositorio incluye `config.json` y `model.safetensors` con la configuración y los datos de DSP/filterbank que usa el runtime Swift, así como `auxiliary.npz` (y su equivalente `auxiliary.json`) con el estado de normalización validado.

## Capacidades

- Mejora de voz en tiempo real: elimina ruido de fondo y mejora la inteligibilidad de la señal de voz.
- Procesamiento streaming: consume tramas de 480 muestras (10 ms) con estado recurrente explícito, apto para llamadas y captura en vivo.
- Supresión de ruido (noise suppression) sobre audio a 48 kHz.
- Integración nativa en Apple platforms mediante Core ML y un runtime Swift (`DeepFilterNetCoreML`).
- Latencia algorítmica fija de 30 ms (1.440 muestras), separada del tiempo de ejecución del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio, no un LLM.

## Casos de uso

- Videollamadas y reuniones virtuales: integrado en una app Swift, el modelo limpia la señal del micrófono trama a trama con 30 ms de latencia algorítmica, suficiente para conversación en tiempo real.
- Asistentes de voz en dispositivos Apple: preprocesa la entrada de audio antes del reconocimiento de voz, mejorando la precisión del ASR en entornos ruidosos.
- Grabación de podcasts y notas de voz: post-procesa o procesa en streaming audio capturado en movilidad para reducir ruido ambiental sin edición manual.
- Aplicaciones de accesibilidad: mejora la inteligibilidad para usuarios con dificultades auditivas o en entornos con ruido de fondo elevado.
- Herramientas de transcripción: se coloca como etapa previa a pipelines de ASR para reducir errores provocados por ruido.
- Procesamiento por lotes en macOS: gracias a su throughput (34,9x tiempo real en el Mac de desarrollo), permite limpiar archivos de audio largos rápidamente.
- Integración en apps de terceros: el runtime Swift permite cargar el modelo desde Hugging Face, local o bundle, facilitando su distribución dentro de productos iOS/macOS.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Correlación con salida oficial PyTorch (ruta streaming Swift) | 0,999993 |
| Correlación end-to-end desde fuente estéreo original (con downmix/resampling en Swift) | 0,999969 |
| Signal-to-error ratio (end-to-end) | 42,13 dB |
| Cómputo por trama Core ML (sin pacing, Mac Apple Silicon de desarrollo) | 0,264 ms |
| Clip de validación de 52,13 s procesado en | 1,494 s (34,9x tiempo real) |

No se han publicado resultados de benchmarks estándar de mejora de voz (PESQ, STOI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 2,17 M de parámetros y está pensado para ejecución en CPU/GPU/Neural Engine de Apple, no para GPUs de servidor.
- GPU recomendadas: no aplica en el sentido convencional; el destino es Apple Silicon (CPU, GPU o Neural Engine vía Core ML). No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en cualquier dispositivo Apple moderno con soporte Core ML; no requiere GPU dedicada.
- Opciones de despliegue: Core ML (`DeepFilterNet3-Streaming.mlpackage`) a través del runtime Swift `DeepFilterNetCoreML`; también se distribuyen `config.json` y `model.safetensors` para el runtime MLX del proyecto de conversión.
- Latencia y throughput: 0,264 ms de cómputo por trama de 10 ms en el Mac de desarrollo; 34,9x tiempo real en el clip de validación. La latencia percibida depende del dispositivo, del sistema operativo y de la carga concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepFilterNet3-CoreML (esta ficha) | 2,17 M | Mejora de voz streaming, Core ML | Apache-2.0 / MIT | Hugging Face (singletonstudio) |
| DeepFilterNet3 original (Rikorose) | no disponible en la información | Mejora de voz en tiempo real, PyTorch | Apache-2.0 / MIT | GitHub y Hugging Face |
| DeepFilterNet3-Streaming-CoreML (iky1e) | no disponible en la información | Conversión Core ML streaming | Apache-2.0 / MIT | Hugging Face (repo de origen) |

No se dispone en la información proporcionada de datos comparativos de rendimiento (PESQ/STOI) frente a alternativas como RNNoise o Demucs, por lo que la comparativa se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Es una conversión, no un modelo entrenado desde cero: su comportamiento hereda las limitaciones del DeepFilterNet3 original.
- No se han publicado métricas objetivas de calidad de mejora de voz (PESQ, STOI) en la información disponible; la validación se basa en correlación con la salida de PyTorch y en el SNR de error.
- El rendimiento y la latencia dependen del dispositivo, del sistema operativo y de la carga concurrente, según advierte el autor.
- La latencia algorítmica fija de 30 ms se suma al tiempo de ejecución y al buffering de la aplicación.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB; conviene verificar la integridad de los artefactos antes de usarlo en producción.
- La licencia es Apache-2.0 (con LICENSE-MIT del proyecto original); el uso comercial está permitido bajo los términos de dichas licencias, pero se debe conservar la atribución al proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/singletonstudio/DeepFilterNet3-CoreML
- Repo de origen de la conversión: https://huggingface.co/iky1e/DeepFilterNet3-Streaming-CoreML
- Proyecto original: https://github.com/Rikorose/DeepFilterNet
- Paper: https://arxiv.org/abs/2305.08227
- Runtime Swift y conversión: https://github.com/kylehowells/DeepFilterNet-mlx
- Script de conversión: https://github.com/kylehowells/DeepFilterNet-mlx/blob/feature/deepfilternet4/Scripts/Conversion/convert_deepfilternet_to_coreml.py
