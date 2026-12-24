# OpenVoiceOS-Model-Exports/hifiganbwe

## Resumen

HiFi-GAN+ bandwidth extension (ONNX) es una exportación a ONNX del WaveNet de `hifi-gan-bwe`, una implementación en PyTorch de HiFi-GAN+ (Su et al., ICASSP 2021) orientada a la extensión de ancho de banda de audio. El modelo toma audio remuestreado a 48 kHz y reconstruye las componentes de alta frecuencia que faltan en señales con ancho de banda limitado, devolviendo audio a 48 kHz. Lo publica la organización OpenVoiceOS-Model-Exports como parte del ecosistema `audiosronnx`, con el objetivo de ofrecer un motor de superresolución de audio ligero y portable.

El artefacto principal es un único fichero `hifiganbwe_wavenet.onnx` de 4.217.287 bytes (aproximadamente 4,2 MB en disco), lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, como asistentes de voz locales o pipelines de audio en tiempo real. La arquitectura es una red WaveNet convolucional con ejes de tiempo libres, exportada en opset 17, y la licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que la extensión de ancho de banda es una etapa habitual en pipelines de TTS y de mejora de audio de bajo coste: permite generar audio de 48 kHz a partir de fuentes de 16 kHz o 24 kHz sin necesidad de un modelo generativo grande. Al estar en ONNX y con un tamaño de 4,2 MB, se integra fácilmente en entornos de inferencia ligeros (ONNX Runtime, audiosronnx) y es una alternativa práctica a implementaciones en PyTorch más pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WaveNet convolucional (HiFi-GAN+ bandwidth extension), exportado a ONNX opset 17 |
| Parametros totales | no disponible (el fichero ONNX ocupa 4.217.287 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; eje de tiempo libre, sin ventana fija) |
| Tipos de cuantizacion | no disponible (pesos en float32 en el grafo ONNX) |
| Idiomas soportados | no aplica (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`hifiganbwe_wavenet.onnx`) |
| Entrada | `audio`, forma `[batch, 1, samples]`, dtype float32 |
| Salida | `wavenet_out`, forma `[batch, 1, samples]`, dtype float32 |
| Frecuencia de salida | 48 kHz |
| Libreria | audiosronnx |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

El modelo es una red WaveNet convolucional que implementa la etapa de extensión de ancho de banda de HiFi-GAN+ según Su et al. (ICASSP 2021). La exportación se realiza desde el modelo TorchScript upstream de `brentspell/hifi-gan-bwe`: el script `conversion/export_hifiganbwe.py` copia los pesos a un WaveNet sin weight normalization, añade padding explícito a cada convolución "same" y exporta con opset 17 y eje de tiempo libre. Esto permite procesar secuencias de longitud arbitraria sin recompilar el grafo.

El pipeline de inferencia requiere tres pasos: remuestrear la entrada a 48 kHz con un resampler de banda limitada (Kaiser), añadir ceros de la mitad del campo receptivo del WaveNet en cada extremo, y ejecutar el grafo aplicando `tanh` a la salida y eliminando el padding. El script de exportación imprime el campo receptivo y valida la equivalencia con el modelo upstream sobre un segundo de ruido, considerando un test superado cuando la diferencia absoluta máxima es inferior a 5e-3.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de ajuste como RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Extensión de ancho de banda de audio: reconstruye componentes de alta frecuencia ausentes en señales de banda limitada, con salida a 48 kHz.
- Superresolución de audio: mejora la calidad percibida de grabaciones de baja frecuencia de muestreo.
- Procesamiento de audio a audio con eje de tiempo libre: admite lotes (`batch`) y secuencias de longitud arbitraria.
- Entrada y salida mono (`[batch, 1, samples]`, float32).
- Ejecución mediante ONNX Runtime a través del motor `hifiganbwe` de `audiosronnx`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo puramente de audio.
- No dispone de capacidades multilingües (independiente del idioma).
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Mejora de audio en asistentes de voz locales: integrar el modelo en un pipeline de TTS que genere audio a 16 kHz o 24 kHz y extenderlo a 48 kHz antes de la reproducción, mejorando la nitidez percibida con un coste de 4,2 MB de pesos y sin depender de GPU.
- Restauración de grabaciones telefónicas o de voz sobre IP: las llamadas suelen limitarse a 8 kHz o 16 kHz; el modelo reconstruye las frecuencias altas para mejorar la inteligibilidad en transcripción o reproducción.
- Postprocesado en pipelines de podcasting y grabación: aplicar la extensión de ancho de banda a fuentes de baja calidad para igualar la respuesta en frecuencia con el resto de la mezcla.
- Preprocesado para modelos de reconocimiento de voz: mejorar la señal de entrada antes de pasarla a un ASR, especialmente en entornos con micrófonos de banda limitada.
- Generación de audio sintético de alta frecuencia: usar el modelo como etapa final en pipelines de TTS o de conversión de voz que producen audio a menor frecuencia de muestreo.
- Despliegue en dispositivos embebidos: al ser un ONNX de 4,2 MB con eje de tiempo libre, puede ejecutarse en Raspberry Pi o dispositivos similares mediante ONNX Runtime para aplicaciones de audio en tiempo real.
- Evaluación y benchmarking de motores de audio: servir como referencia reproducible para comparar el rendimiento de `audiosronnx` frente a otras implementaciones de HiFi-GAN+.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación proporcionado es que la exportación se considera correcta cuando la diferencia absoluta máxima frente al modelo upstream en un segundo de ruido es inferior a 5e-3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un fichero ONNX de 4,2 MB en float32, el uso de memoria es muy reducido (del orden de decenas de MB incluyendo buffers de activación, dependiendo de la longitud de la secuencia).
- GPU recomendadas: no se especifican; el modelo es lo suficientemente pequeño para ejecutarse en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) mediante ONNX Runtime.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime a través del motor `hifiganbwe` de `audiosronnx`; también es posible usar ONNX Runtime directamente en Python, C++ o en entornos móviles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frecuencia | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HiFi-GAN+ BWE (ONNX, este modelo) | no disponible (4,2 MB en disco) | 48 kHz de salida, eje de tiempo libre | MIT | ONNX | Hugging Face (OpenVoiceOS-Model-Exports) |
| hifi-gan-bwe (upstream, PyTorch) | no disponible | 48 kHz de salida | MIT | TorchScript | GitHub (brentspell/hifi-gan-bwe) |
| Otras implementaciones de HiFi-GAN+ | no disponible | 48 kHz de salida | MIT (según implementación) | PyTorch | Repositorios académicos y de la comunidad |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de audio, puede introducir artefactos en señales con características fuera de la distribución de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede reconstruir componentes de alta frecuencia inexistentes en la señal original, lo que puede percibirse como artefactos o contenido espectral inventado.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual; el modelo procesa audio mono a 48 kHz y requiere el preprocesado descrito (remuestreo Kaiser, padding y `tanh`).
- Restricciones de licencia: licencia MIT, sin restricciones para uso comercial, siempre que se conserve el aviso de copyright y la licencia.
- Caveats para producción: el pipeline de inferencia debe respetar el orden de operaciones (remuestreo, padding, ejecución del grafo, `tanh`, eliminación de padding); no se proporcionan métricas de latencia ni de calidad objetiva (PESQ, STOI, etc.) en la información disponible; el repositorio tiene 0 descargas y 1 like, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/hifiganbwe
- Repositorio upstream hifi-gan-bwe: https://github.com/brentspell/hifi-gan-bwe
- Licencia upstream: https://github.com/brentspell/hifi-gan-bwe/blob/6fd6323dde721fa4a4fc81b69a341a4ae74682d5/LICENSE
- Motor audiosronnx: https://github.com/TigreGotico/audiosronnx
- Script de exportación: https://github.com/TigreGotico/audiosronnx/blob/dev/conversion/export_hifiganbwe.py
- Paper de referencia (Su et al., ICASSP 2021): no disponible como enlace directo en la información proporcionada.
