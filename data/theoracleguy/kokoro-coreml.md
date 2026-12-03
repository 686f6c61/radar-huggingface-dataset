# theoracleguy/kokoro-coreml

## Resumen

Kokoro-coreml es una implementación optimizada del modelo de síntesis de voz Kokoro-82M (desarrollado originalmente por hexgrad) reempaquetada por theoracleguy para ejecutarse íntegramente en Apple Silicon mediante Core ML. El objetivo no es reentrenar el modelo, sino rediseñar el pipeline de inferencia para repartir cada etapa entre la Neural Engine (ANE), la GPU y la CPU del chip, eliminando la dependencia de Python, servidores o claves de API. El resultado es un motor TTS completamente on-device orientado a aplicaciones iOS y macOS.

La propuesta técnica central es el troceado del grafo en sus costuras naturales (G2P, duración, alineamiento, generador y vocoder) y la reformulación de cada subgrafo para que el motor adecuado lo acepte. Destaca el caso del vocoder, que la ANE rechaza de forma nativa porque una de sus dimensiones alcanza 720.000 muestras frente al límite de 16.384; mediante un reshape que preserva la matemática, el vocoder pasa a ejecutarse en la Neural Engine.

El modelo base Kokoro-82M es un TTS compacto de 82 millones de parámetros con salida a 24 kHz, y esta variante mantiene esa calidad acústica mientras reduce latencia y consumo de memoria de forma drástica frente a alternativas MLX en el mismo hardware. Está pensado para desarrolladores que necesitan síntesis de voz de baja latencia en dispositivos Apple sin conexión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (TTS neuronal) reempaquetado como pipeline Core ML híbrido (ANE + GPU + CPU) |
| Parametros totales | 82M (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; entrada por fonemas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos Core ML; el repo ocupa 1,9 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc), librería `coreml` |
| Frecuencia de muestreo de salida | 24 kHz |
| Modelo base | hexgrad/Kokoro-82M |
| Tamaño del repositorio | 1,9 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo subyacente, Kokoro-82M, es un sintetizador de voz neuronal de 82 millones de parámetros que transforma fonemas en audio a 24 kHz. Esta variante no modifica los pesos ni reentrena: lo que cambia es la topología de ejecución. El pipeline se descompone en etapas encadenadas: conversión grafema-fonema (Misaki G2P implementado en Swift), predicción de duración (parte BERT en la ANE y parte LSTM en la CPU), alineamiento, generador y vocoder. Cada etapa se asigna al motor de cómputo que mejor la ejecuta.

La innovación técnica principal es la adaptación de formas para la Neural Engine. La ANE acepta convoluciones de forma fija pero rechaza grafos con ejes demasiado largos; el vocoder, con 720.000 muestras en un eje frente al límite de 16.384, se reformula mediante un reshape que no altera el resultado matemático para poder compilarse en la ANE. Además, el generador dispone de dos variantes: una híbrida (más rápida, usada en clips de 7 s o más) y una totalmente en ANE (más lenta pero con menor pico de memoria), seleccionable mediante la variable `KOKORO_HYBRID_GENERATOR`. No se documentan en la información disponible detalles sobre el corpus de entrenamiento, número de tokens ni uso de RLHF/DPO del modelo base.

## Capacidades

- Síntesis de voz texto-a-habla en inglés con salida de audio a 24 kHz.
- Ejecución completamente on-device en Apple Silicon, sin Python, servidor ni API key.
- Uso combinado de Neural Engine, GPU y CPU para repartir la carga por etapa.
- Conversión grafema-fonema integrada en Swift (Misaki G2P).
- Generación de audio de hasta ~27,4 s de duración en una sola síntesis según las mediciones publicadas.
- Dos modos de generador (híbrido y todo-ANE) para equilibrar velocidad y memoria.
- SDK en Swift y código fuente disponibles en el repositorio de GitHub del autor.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Lectura por voz en aplicaciones iOS: integración del paquete Core ML en una app nativa para narrar texto sin conexión, con latencias de 62-319 ms en iPhone 15 Pro Max según duración del clip.
- Asistentes de accesibilidad: síntesis de voz para usuarios con discapacidad visual en dispositivos Apple, funcionando sin red y con consumo térmico nominal incluso en ejecuciones sostenidas.
- Audiolibros y contenido largo por fragmentos: generación de clips de hasta ~30 s con 57x de velocidad respecto al tiempo real, apto para procesar por lotes en Mac.
- Notificaciones y alertas habladas en macOS/iOS: clips cortos de 3 s resueltos en 74 ms en M2 Ultra y 62 ms en iPhone 15 Pro Max, adecuados para respuestas inmediatas.
- Prototipado de interfaces de voz en Mac: uso del SDK Swift en M1 Mini o M2 Ultra para iterar sobre diálogos y prompts sin infraestructura de servidor.
- Aplicaciones de privacidad estricta: al ejecutarse on-device, el texto del usuario no sale del dispositivo, útil en entornos sanitarios o corporativos con requisitos de confidencialidad.
- Sistemas embebidos de navegación por voz en iPhone 12 Pro: pico de memoria de 61 MB en clips de 3 s, viable en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Tiempos de extremo a extremo en mediana en caliente (token IDs de entrada, audio 24 kHz de salida), medidos el 23 de octubre de 2026 sobre el pipeline publicado y comparados con MLX en el mismo dispositivo:

| Audio | M2 Ultra | M1 Mini | iPhone 15 Pro Max | iPhone 12 Pro |
|---|---:|---:|---:|---:|
| 3 s | 74 ms | 95 ms | 62 ms | 98 ms |
| 7 s | 54 ms | 99 ms | 103 ms | 145 ms |
| 10 s | 71 ms | 124 ms | 156 ms | 186 ms |
| 15 s | 89 ms | 169 ms | 224 ms | 261 ms |
| 30 s (27,4 s entrada) | 159 ms | 309 ms | 319 ms | 480 ms |
| vs MLX | 3,5-4,8x | 8,1-9,8x | 8,9-15,1x | 9,3-15,2x |

Memoria pico por síntesis:

| Audio | M2 Ultra | M1 Mini | iPhone 15 Pro Max | iPhone 12 Pro |
|---|---:|---:|---:|---:|
| 3 s | 144 MB | 134 MB | 255 MB | 61 MB |
| 7 s | 235 MB | 177 MB | 551 MB | 282 MB |
| 10 s | 263 MB | 199 MB | 655 MB | 349 MB |
| 15 s | 275 MB | 247 MB | 869 MB | 500 MB |
| 30 s (27,4 s entrada) | 434 MB | 375 MB | 1.338 MB | 831 MB |
| vs MLX | 47-70% menos | 53-77% menos | 58-79% menos | 80-95% menos |

Estado térmico de iOS tras 14 síntesis consecutivas del mismo clip: el pipeline terminó en `nominal` en ambos iPhone; MLX alcanzó `serious` (throttling) a 30 s en iPhone 15 Pro Max y fue terminado por falta de memoria en iPhone 12 Pro. Advertencias del autor: las filas de Mac son cotas superiores (carga de fondo 2-7); los ratios A17 a partir de 10 s son cotas superiores; los clips de 3 s en M2 Ultra retrocedieron (74 ms frente a 64 ms en la ejecución de octubre). No se publican resultados de benchmarks estándar de TTS (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Apple Silicon (M1, M2 y posteriores; A14/A15/A16/A17 en iPhone). No funciona en GPUs NVIDIA ni en CPU x86.
- VRAM/memoria: pico de 61-255 MB en clips de 3 s; 434 MB en M2 Ultra y 1.338 MB en iPhone 15 Pro Max para 27,4 s. El modo todo-ANE reduce el pico a 780 MB en iPhone 15 Pro Max y 284 MB en iPhone 12 Pro a 30 s, a costa de 2,5-3,2x más tiempo.
- Cabe en cualquier dispositivo Apple Silicon moderno, incluidos iPhone 12 Pro y M1 Mini.
- Despliegue: Core ML nativo, con SDK Swift del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia: 62-480 ms para clips de 3-30 s según dispositivo; todos los dispositivos superan 57x el tiempo real en la entrada de 27,4 s.
- Throughput sostenido: 14 síntesis consecutivas sin throttling térmico en iPhone 15 Pro Max y iPhone 12 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kokoro-coreml (este) | 82M (base) | clips hasta ~27,4 s | 62-480 ms en Apple Silicon; 57x+ tiempo real | Apache 2.0 | Hugging Face + GitHub |
| hexgrad/Kokoro-82M (base) | 82M | no disponible | no disponible (referencia de calidad) | Apache 2.0 | Hugging Face |
| MLX (mlx-audio 0.4.3 / kokoro-ios 1.0.8) | 82M (base) | falla en entradas de 3 s en mlx-audio; sin memoria a 30 s en iPhone 12 Pro | 8,9-15,2x más lento que este pipeline en iPhone; 3,5-9,8x en Mac | según implementación | GitHub |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Exclusivo de Apple Silicon: no es desplegable en Linux, Windows ni GPUs NVIDIA.
- Las mediciones de Mac son cotas superiores por carga de fondo no controlada (2-7).
- Los ratios frente a MLX en iPhone 15 Pro Max a partir de 10 s son cotas superiores (MLX alcanzó temperatura elevada).
- Los tiempos en iPhone corresponden a carga sostenida; una petición aislada tras inactividad es más lenta.
- Regresión en clips de 3 s en M2 Ultra (74 ms frente a 64 ms en la ejecución anterior).
- El modo híbrido del generador consume más memoria; si la memoria es crítica, usar `KOKORO_HYBRID_GENERATOR=0` con penalización de 2,5-3,2x en latencia.
- El modelo base puede presentar sesgos y alucinaciones acústicas propias de los TTS; no se documentan evaluaciones de sesgo ni MOS en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base hexgrad/Kokoro-82M.
- El repositorio tiene 443 descargas y 0 likes; ecosistema y validación comunitaria aún limitados.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/kokoro-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio GitHub (código, SDK Swift, benchmarks): https://github.com/mattmireles/kokoro-coreml
- Paper: https://github.com/mattmireles/kokoro-coreml/blob/main/paper/main.pdf
- Notas de benchmarks: https://github.com/mattmireles/kokoro-coreml/blob/main/README/Notes/paper-cs1-hybrid-rerun-2026-10-23.md
- mlx-audio: https://github.com/Blaizzy/mlx-audio
- kokoro-ios: https://github.com/mlalma/kokoro-ios
- Documentación de `ProcessInfo.thermalState`: https://developer.apple.com/documentation/foundation/processinfo/thermalstate
