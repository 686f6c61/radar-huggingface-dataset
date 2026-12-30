# Pekatarina/KiwifoldTTS-Nano-v2

## Resumen

KiwifoldTTS-Nano v2 es un modelo de síntesis de voz (text-to-speech) en inglés, mono-hablante y a 24 kHz, desarrollado por Pekatarina. Su rasgo diferencial es que se distribuye como binarios físicos empaquetados a nivel de bit en formato `.kfw`, con un tamaño total en disco de entre 5,89 y 9,15 MiB, lo que supone entre 34 y 53 veces menos espacio que Kokoro-82M (312,1 MiB). El modelo es completamente no autorregresivo y prescinde de mecanismos de atención, lo que reduce la complejidad computacional a O(1) por paso.

La arquitectura se apoya en un frontend acústico `KiwifoldNanoV2DenseAcoustic` de 4,68 M de parámetros (aproximadamente 2,8 MiB en INT4) basado en `Bi-GatedDeltaNet` con escaneo Hillis-Steele a prueba de desbordamiento y una red `ConvNeXt` dilatada que predice coordenadas latentes PCA de 96 dimensiones, F0, VUV y duraciones a 80 fps. El vocoder es una versión podada y saneada del generador NSF iSTFT de Kokoro-82M, cuantizada con TQL QEP-GPTQ-CD en INT3/INT4/INT8 con grupo 64. El modelo está pensado para edge AI, con soporte de ONNX y WASM, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva, sin atención; frontend Bi-GatedDeltaNet + ConvNeXt dilatado y vocoder NSF iSTFT |
| Parametros totales | 4,68 M en el frontend acústico (tier Default); el tier Ultra-Lite sustituye el frontend por un componente heurístico de 221 KB más un corrector ConvNeXt de 775 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT3, INT4 e INT8 con grupo 64 (TQL QEP-GPTQ-CD); empaquetado a nivel de bit en formato KFW2 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.kfw` (binarios empaquetados a nivel de bit), exportación ONNX y ejecución WASM |

## Arquitectura y entrenamiento

El modelo es completamente no autorregresivo y sin atención. El frontend acústico `KiwifoldNanoV2DenseAcoustic` (4,68 M de parámetros, unos 2,8 MiB en INT4) sustituye a 62,1 M de parámetros (236,9 MiB en FP32) de BERT, predictor LSTM, TextEncoder y decodificador acústico de una arquitectura tipo Kokoro. Utiliza un `Bi-GatedDeltaNet` de una sola pasada con escaneo Hillis-Steele a prueba de desbordamiento, combinado con una red `ConvNeXt` dilatada, para predecir coordenadas latentes PCA de 96 dimensiones, F0, VUV y duraciones a 80 fps (hop = 300). El tier Ultra-Lite reemplaza todo el frontend por un componente heurístico de 221 KB (cascada Ridge de dos etapas, sin red neuronal) más un corrector residual `ConvNeXt` dilatado en INT4 de 775 KB.

El vocoder deriva del generador NSF iSTFT de Kokoro-82M (`af_heart`, Apache-2.0, adaptado originalmente de StyleTTS 2). Se aplicaron podas selectivas: el embedding de hablante `s_mean` se pliega en un `FoldedAdaIN1d` estático, se elimina `noise_res.0` (2,77 M de parámetros) y se elimina `resblocks.2` (4,34 M de parámetros) con saneado de fase en los tiers Default y Ultra-Lite. Después se cuantiza con TQL QEP-GPTQ-CD y se empaqueta físicamente en KFW2. Existe un modo opcional de prosodia expresiva (`expressive_tql_hl.json`, unos 5 KB, sin parámetros neuronales) con curvas de delta de prosodia destiladas de Qwen3-TTS o reglas ToBI para mejorar la entonación en interrogaciones y exclamaciones. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Síntesis de voz en inglés a 24 kHz, mono-hablante, con salida WAV sin comprimir.
- Generación no autorregresiva en una sola pasada, con latencia reducida y coste computacional O(1) por paso.
- Control de prosodia opcional mediante los modos `neutral` (por defecto), `qwen` (curvas destiladas de Qwen3-TTS) y `tobi` (reglas lingüísticas ToBI) para interrogaciones y exclamaciones.
- Ejecución en navegador mediante WASM SIMD sin servidor, y en CPU mediante ONNX Runtime.
- Soporte de cuantización agresiva (INT3/INT4/INT8) con empaquetado a nivel de bit.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Síntesis de voz en el navegador: el modelo puede ejecutarse íntegramente en cliente con WASM SIMD y sin servidor, lo que permite integrar lecturas de texto o avisos hablados en aplicaciones web sin enviar datos a un backend.
- Asistentes de voz en dispositivos edge: con 5,89–9,15 MiB en disco y ejecución en CPU de 4 hilos a 4,36–4,72× tiempo real, cabe en dispositivos con memoria muy limitada y sin GPU dedicada.
- Anuncios y avisos en sistemas embebidos: mensajes de estado, confirmaciones de pedido o alertas de mantenimiento generados localmente en dispositivos industriales o de automoción con presupuesto de almacenamiento reducido.
- Lectura de contenido en aplicaciones móviles: la ventana de tamaño reducido permite empaquetar el modelo dentro de la propia aplicación sin descargas adicionales en tiempo de ejecución.
- Generación de audio para pruebas y prototipado: la velocidad de 72–93× tiempo real en GPU (RTX 3060) permite sintetizar lotes grandes de clips para evaluación o aumento de datos.
- Sistemas de accesibilidad: lectura de texto en pantalla para personas con discapacidad visual en entornos con recursos restringidos, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados medidos en `PROD_SUITE_20` con cargadores `.kfw` independientes (sin dependencia de Kokoro). UTMOS con SpeechMOS v1.2.0, WER con `openai/whisper-small` y similitud de hablante con `microsoft/wavlm-base-plus-sv`. Hardware: RTX 3060 12 GB (GPU) y ONNX Runtime FP32 en CPU de 4 hilos.

| Tier | Fichero `.kfw` | Tamano en disco | UTMOS ↑ | WER ↓ | Sim. hablante ↑ | Velocidad (GPU / CPU-4T) | 8,5 h de audio nuevo (GPU / CPU-4T) |
|---|---|---|---|---|---|---|---|
| Default (Studio Winner) | `kiwifold_nano_v2_default.kfw` | 7,45 MiB (41,9× menor) | 4,478 | 0,45% | 0,9812 | 72,4× / 4,72× RT | 7,0 min / 108 min |
| Hi-Fi Studio | `kiwifold_nano_v2_hifi.kfw` | 9,15 MiB (34,1× menor) | 4,490 | 0,45% | 0,9825 | 72,8× / 4,36× RT | 7,0 min / 117 min |
| Ultra-Lite | `kiwifold_nano_v2_ultralite.kfw` | 5,89 MiB (53,0× menor) | 4,451 | 0,45% | 0,9809 | 93,8× / 4,68× RT | 5,4 min / 109 min |
| Referencia: Kokoro-82M (`af_heart`) | Profesor FP32 (82 M params) | 312,10 MiB (1,0×) | 4,509 | 0,45% | 1,0000 | 45,3× / 2,73× RT | 11,3 min / 186 min |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de los tiers; el modelo completo ocupa menos de 10 MiB en disco y el frontend acústico ronda los 2,8 MiB en INT4.
- GPU recomendadas: cualquier GPU moderna sirve; los datos publicados se obtuvieron en una RTX 3060 12 GB, donde se alcanzan 72–94× tiempo real.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en CPU sin GPU dedicada (4,36–4,72× tiempo real en CPU de 4 hilos con ONNX Runtime).
- Opciones de despliegue: cargadores `.kfw` independientes, ONNX Runtime (CPU y GPU), WASM SIMD en navegador y el Space de demostración KiwifoldTTS Studio.
- Latencia y throughput: 72,4–93,8× tiempo real en GPU y 4,36–4,72× en CPU de 4 hilos; 8,5 horas de audio nuevo se generan en 5,4–7,0 minutos en GPU y 108–117 minutos en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | UTMOS | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KiwifoldTTS-Nano v2 (Default) | 4,68 M (frontend) | 7,45 MiB | 4,478 | 0,45% | Apache-2.0 | Hugging Face, ONNX, WASM |
| KiwifoldTTS-Nano v2 (Hi-Fi) | 4,68 M (frontend) | 9,15 MiB | 4,490 | 0,45% | Apache-2.0 | Hugging Face, ONNX, WASM |
| KiwifoldTTS-Nano v2 (Ultra-Lite) | 221 KB heurístico + 775 KB corrector | 5,89 MiB | 4,451 | 0,45% | Apache-2.0 | Hugging Face, ONNX, WASM |
| Kokoro-82M (`af_heart`) | 82 M | 312,10 MiB (FP32) | 4,509 | 0,45% | Apache-2.0 | Hugging Face |
| KiwifoldTTS-Nano v1 (Jenny) | No disponible | 14,70 MiB | 4,259 | No disponible | Apache-2.0 | Hugging Face |

KiwifoldTTS-Nano v2 reduce el tamaño en disco entre 34 y 53 veces respecto a Kokoro-82M manteniendo un UTMOS prácticamente equivalente (diferencia de 0,019–0,058 puntos) y el mismo WER del 0,45%, con una velocidad entre 1,6 y 2,1 veces superior en GPU. Frente a su predecesor v1, es aproximadamente la mitad de grande y mejora 0,22 puntos de UTMOS.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Es mono-hablante: no permite clonación de voz ni selección de hablante.
- El WER y el UTMOS se han medido en un conjunto de evaluación propio (`PROD_SUITE_20`); no hay resultados publicados en benchmarks estándar como LJSpeech o LibriTTS.
- El tier Ultra-Lite sustituye el frontend neuronal por heurísticas, lo que puede degradar la naturalidad en textos fuera de distribución.
- El vocoder deriva de Kokoro-82M y conserva su licencia Apache-2.0; cualquier redistribución debe mantener la atribución correspondiente.
- El modelo no incluye mecanismos de seguridad para filtrar contenido; la salida depende íntegramente del texto de entrada.
- La información disponible no detalla el dataset de entrenamiento ni posibles sesgos de pronunciación o acento.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Pekatarina/KiwifoldTTS-Nano-v2)
- [Space de demostración KiwifoldTTS Studio](https://huggingface.co/spaces/Pekatarina/KiwifoldTTS-Studio)
- [Versión anterior KiwifoldTTS-Nano](https://huggingface.co/Pekatarina/KiwifoldTTS-Nano)
- [Kokoro-82M (modelo base del vocoder)](https://huggingface.co/hexgrad/Kokoro-82M)
