# OpenVoiceOS-Model-Exports/distillmos-onnx

## Resumen

DistillMOS ONNX es la exportación a formato ONNX de DistillMOS, un modelo convolutional-transformer pequeno desarrollado por B. Stahl y H. Gamper (Microsoft) que predice la puntuación media de opinión (MOS, Mean Opinion Score) de la calidad de un fragmento de audio de voz. El modelo original se distribuye en el repositorio `microsoft/Distill-MOS` y en PyPI como `distillmos` 0.9.1; esta versión ONNX la publica OpenVoiceOS-Model-Exports para su uso en entornos de inferencia ligeros sin dependencia de PyTorch.

La relevancia principal del modelo reside en su enfoque: aplica destilación y poda sobre representaciones auto-supervisadas (SSR) para obtener un evaluador de calidad de voz escalable, según el artículo *Distillation and Pruning for Scalable Self-Supervised Representation-Based Speech Quality Assessment* (ICASSP 2025, arXiv:2502.05356). El modelo entrada audio mono a 16 kHz en ventanas de 7,68 segundos y devuelve un valor MOS entre 1 y 5.

Esta exportación concreta tiene licencia MIT y está pensada para pipelines de evaluación automática de calidad de voz, por ejemplo en sistemas de TTS, telefonía o asistentes de voz como los de OpenVoiceOS, donde se necesita medir calidad sin desplegar un modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvTransformer (convolucional + transformer), destilado y podado a partir de representaciones auto-supervisadas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; ventana de audio fija de 122880 muestras (7,68 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos float32 en ONNX) |
| Idiomas soportados | no disponible (entrenado principalmente con voz en inglés) |
| Licencia | MIT (Copyright Microsoft Corporation) |
| Formato de pesos | ONNX (opset 17), archivo `distillmos.onnx` |

## Arquitectura y entrenamiento

DistillMOS es un modelo híbrido convolucional-transformer (`ConvTransformerSQAModel`) que predice el MOS de un fragmento de voz. La entrada es un tensor `wave` de tipo float32 con forma `[windows, 122880]`, es decir, ventanas de 7,68 segundos de audio mono a 16 kHz. El propio grafo ONNX normaliza cada ventana por su pico y calcula el espectro internamente; en la exportación, `torch.stft` se escribe como una convolución con la base DFT.

El entrenamiento original se basa en destilación y poda de representaciones auto-supervisadas para evaluación de calidad de voz. Los datos de entrenamiento declarados por el editor son principalmente voz en inglés: DNS Challenge (voz y ruido), salida de sistemas text-to-speech, PSTN, ConferencingSpeech 2022, NISQA, VoiceMOS 2022 y envíos de dichos retos. Cada conjunto de datos tiene sus propios términos de uso, que no se trasladan necesariamente a la licencia MIT del modelo.

La salida es `mos`, float32, forma `[windows, 1]`, con un valor entre 1 y 5 por ventana. El editor calcula la puntuación de un clip completo rellenando con ceros si tiene menos de 122880 muestras y tomando la media de las puntuaciones de las ventanas solapadas. La paridad con la implementación original (`distillmos` 0.9.1, torch 2.11.0, torchaudio 2.11.1) medida con onnxruntime en CPU sobre 18 clips de 400 muestras a 30 s y de 8 a 48 kHz es de 6,7e-6 en 16 kHz y 1,9e-5 en otras frecuencias de muestreo.

## Capacidades

- Evaluación automática de calidad de voz: predice MOS (1-5) sobre ventanas de 7,68 s de audio mono a 16 kHz.
- Manejo de clips de duración variable mediante ventanas solapadas y promedio, con relleno de ceros para clips cortos.
- Conversión interna de espectro y normalización por pico dentro del grafo ONNX (no requiere preprocesado externo de espectrograma).
- Entrada a 8, 16, 24, 32, 48 kHz (el editor remuestrea con `torchaudio.transforms.Resample`; la exportación ONNX espera 16 kHz).
- Ejecución en CPU con onnxruntime, sin dependencia de PyTorch en inferencia.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües; su única tarea es regresión escalar de MOS.

## Casos de uso

- Evaluación de sistemas text-to-speech en producción: tras generar audio con un motor TTS, cada clip se trocea en ventanas de 7,68 s y se puntúa con DistillMOS para detectar regresiones de calidad antes de publicar una nueva voz o modelo.
- Monitorización de calidad en telefonía y VoIP: los clips PSTN o de conferencia se puntúan automáticamente para detectar caídas de calidad por red, códec o ruido ambiental.
- Control de calidad en datasets de voz: antes de entrenar un ASR o un TTS, se filtra el corpus eliminando grabaciones con MOS predicho por debajo de un umbral configurable.
- Selección de muestras en pipelines de aumentación de datos: comparar audio original frente a audio con ruido añadido o realce para medir la mejora o el deterioro mediante el delta de MOS.
- Integración en asistentes de voz open source como OpenVoiceOS: evaluar la salida de voz de las skills y de los motores TTS locales en tiempo de ejecución en entornos sin GPU.
- Benchmarking interno de modelos de mejora de voz (denoising, dereverberación): usar el MOS predicho como métrica objetiva complementaria a PESQ o STOI en pipelines de CI.
- Investigación en calidad de voz: replicar experimentos de evaluación perceptual con un modelo destilado de bajo coste frente a modelos SSR más grandes como NISQA o DNSMOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento subido por el editor es el de paridad numérica frente a la implementación de referencia en PyTorch: diferencia máxima de MOS de 6,7e-6 en 16 kHz y 1,9e-5 en otras frecuencias, sobre 18 clips de 400 muestras a 30 s y de 8 a 48 kHz con onnxruntime en CPU. No hay cifras de correlación (LCC, SRCC, MSE) frente a MOS humanos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0,0 GB en la información de Hugging Face y no se indica el número de parámetros; por la arquitectura ConvTransformer destilada y podada cabe holgadamente en CPU).
- GPU recomendadas: no aplica; el editor reporta inferencia en CPU con onnxruntime.
- GPU de consumo: el modelo cabe en cualquier GPU de consumo e incluso en CPU; no requiere aceleración.
- Opciones de despliegue: onnxruntime (Python, C++, C#), integrable en vLLM, TGI, Ollama o llama.cpp no aplicables (no es un LLM); sí es desplegable en cualquier entorno que soporte ONNX Runtime, incluyendo servidores web, aplicaciones móviles y embebidos.
- Latencia y throughput estimados: no disponible. El procesado por ventanas de 7,68 s con `ceil(over / 16000) + 1` ventanas implica que clips muy largos son lineales en duración.
- Remuestreo: si el audio no está a 16 kHz, el editor necesita `torchaudio.transforms.Resample` o un remuestreador externo (soxr, resampy) antes de entrar al grafo ONNX.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DistillMOS ONNX (este) | MOS de voz | no disponible (pequeño, destilado y podado) | 7,68 s a 16 kHz | MIT | Hugging Face, PyPI `distillmos` |
| NISQA (Mittag et al.) | MOS multidimensional de voz | no disponible | variable | MIT (repositorio original) | GitHub `gabrielmittag/NISQA` |
| DNSMOS P.835 | MOS de voz en ruido | no disponible | segmentos cortos | no disponible | Repositorio Microsoft DNS Challenge |
| UTMOS (UTokyo) | MOS de voz natural | no disponible | 10 s aprox. | no disponible | Hugging Face `sarulab-speech/UTMOS22` |

DistillMOS se posiciona como una alternativa más ligera y destilada que NISQA, DNSMOS o UTMOS, con exportación ONNX oficial mantenida por OpenVoiceOS, lo que facilita la integración sin PyTorch. No hay datos de benchmarks en la información proporcionada para comparar precisión frente a esas alternativas.

## Limitaciones y advertencias

- Entrenado principalmente con voz en inglés; el comportamiento en otros idiomas no está documentado y puede degradarse.
- El MOS predicho es una aproximación automática; puede presentar sesgo frente a ciertos códecs, condiciones de ruido o características de hablantes no representadas en los datos de entrenamiento (DNS Challenge, VoiceMOS, NISQA, etc.).
- Riesgo de puntuaciones infladas o descalibradas en audios con música, voces sintéticas nuevas o grabaciones con fuerte procesado no visto en entrenamiento.
- Los conjuntos de datos de entrenamiento tienen sus propios términos de uso, independientes de la licencia MIT del modelo; para uso comercial conviene revisar las condiciones de DNS Challenge, ConferencingSpeech 2022, VoiceMOS 2022, NISQA y los envíos de cada reto.
- La ventana es fija de 7,68 s a 16 kHz; audios de otra frecuencia de muestreo requieren remuestreo externo (el grafo ONNX no lo hace).
- Clips de menos de 122880 muestras se rellenan con ceros, lo que puede afectar a la puntuación de clips muy cortos.
- El repositorio de esta exportación es reciente (creado el 24 de diciembre de 2026), con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.
- No dispone de puntuación multidimensional (colapso, ruido, reverberación como NISQA); solo devuelve un MOS global 1-5 por ventana.
- No usar como sustituto de pruebas de escucha humana para decisiones críticas de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/distillmos-onnx
- Repositorio original Microsoft Distill-MOS: https://github.com/microsoft/Distill-MOS (commit `f676ccec11ab6205073b2689448a32f8d76a8083`)
- Paquete PyPI: `distillmos` 0.9.1
- Artículo (ICASSP 2025): https://arxiv.org/abs/2502.05356
- Repositorio del script de exportación: https://github.com/TigreGotico/speechonnxmetrics (`conversion/export_distillmos.py`, opset 17)
- ONNX Runtime: https://onnxruntime.ai/
