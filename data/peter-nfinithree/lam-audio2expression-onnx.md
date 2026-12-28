# peter-nfinithree/lam-audio2expression-onnx

## Resumen

LAM Audio2Expression ONNX es una conversión no oficial a ONNX del modelo LAM Audio2Expression, desarrollado originalmente por el equipo 3DAIGC (Alibaba) y publicado en el artículo "LAM: Large Avatar Model for One-shot Animatable Gaussian Head" (arXiv:2502.17796). El modelo resuelve el problema de convertir audio de voz en movimientos faciales: recibe una ventana de audio de 2,13 segundos a 16 kHz mono y devuelve 52 valores de blendshapes ARKit por frame a 30 fps, lo que permite animar una cabeza parlante (talking head) en tiempo real.

La conversión la firma el usuario `peter-nfinithree` y no está avalada por los autores originales. El archivo es un único `lipsync.onnx` de ~402 MB en float32 (opset 17), sin cuantizar ni reentrenar: los pesos son los originales y la diferencia numérica frente al modelo PyTorch es de como máximo 6e-6 en entrada aleatoria. El interés actual radica en que ejecuta en CPU (aproximadamente 0,06 s por segundo de audio en un equipo de 16 núcleos), eliminando la dependencia de CUDA del código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio wav2vec 2.0 (facebook/wav2vec2-base-960h) seguido de cabezal de predicción de expresiones; arquitectura interna detallada no disponible en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de audio de 34.133 muestras (2,13 s a 16 kHz), 64 frames de salida por ventana |
| Tipos de cuantizacion | no disponible (el artefacto publicado está en float32; no se distribuyen versiones cuantizadas) |
| Idiomas soportados | no disponible oficialmente; el autor de la conversión solo lo ha probado con voz sintética en inglés y húngaro |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lipsync.onnx`, 402.396.608 bytes, float32, opset 17) |

## Arquitectura y entrenamiento

El modelo original LAM Audio2Expression emplea un encoder de audio wav2vec 2.0 basado en `facebook/wav2vec2-base-960h` que alimenta un módulo de predicción de expresiones faciales. La salida son 52 blendshapes ARKit normalizados entre 0 y 1, producidos a 30 fps. La conversión ONNX fija el estilo de habla al número 0 (el original ofrece 12 estilos configurables) y la longitud de salida a 64 frames por ventana, mientras que el número de ventanas es libre.

La conversión se realizó sin reentrenamiento ni cuantización, con ligeras modificaciones sobre el código PyTorch original para eliminar dependencias de CUDA y permitir ejecución portable mediante ONNX Runtime. El repositorio incluye un script `convert.py` que reproduce el archivo byte a byte con las versiones de dependencias especificadas. Los datos de entrenamiento del modelo original no están documentados en la información disponible, y no se indica si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Conversión de audio de voz en expresiones faciales: 52 blendshapes ARKit por frame a 30 fps.
- Generación de movimiento bucal (jawOpen, mouthFunnel, mouthSmile, tongueOut, etc.) y movimiento ocular (eyeBlinkLeft/Right, eyeLookUp/Down/In/Out).
- Inferencia en streaming: procesamiento ventana a ventana (saltos de 1 s) preservando los últimos 30 frames para causalidad temporal.
- Ejecución en CPU mediante ONNX Runtime (proveedor `CPUExecutionProvider`); portabilidad a cualquier backend compatible con ONNX.
- No incluye suavizado temporal, cierre de boca en silencio ni parpadeo artificial: esos postprocesos se implementan en `models/utils.py` del repositorio original.
- No soporta tool calling ni razonamiento agéntico (no es un modelo de lenguaje).

## Casos de uso

- Animación de avatares en aplicaciones de videollamada: el modelo sustituye al pipeline PyTorch/CUDA original y permite animar una cabeza 3D en un cliente sin GPU dedicada, con latencia de ~0,06 s por segundo de audio en un equipo de 16 núcleos.
- Doblaje y localización de vídeo: generar movimientos faciales sincronizados para voz doblada en producciones donde el actor original no está disponible y se necesita reanimación de blendshapes ARKit.
- Producción de contenido con personajes virtuales: pipelines de generación de vídeo donde la cara de un personaje 3D se anima a partir de una pista de audio locutada, usando los 52 canales ARKit estándar para compatibilidad con motores como Unity o Unreal.
- Accesibilidad en comunicación asistida: generación de expresión facial en tiempo real para voces sintéticas en aplicaciones de accesibilidad, donde la predicción se hace sobre la marcha con ventanas solapadas de 1 s.
- Prototipado de investigación en audio-to-expression: al ser un ONNX autocontenido de un solo archivo, facilita reproducir el modelo original en entornos sin CUDA y comparar resultados frente al código PyTorch.
- Integración en pipelines de renderizado offline: uso batch para animar un vídeo completo a partir de un WAV 16 kHz mono, procesando todas las ventanas en una sola llamada a `ort.InferenceSession.run`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo de rendimiento es la fidelidad de la conversión: en entrada aleatoria, los valores difieren del modelo PyTorch en como máximo 0,000006, y el rendimiento en CPU es de aproximadamente 0,06 s por segundo de audio en un equipo de 16 núcleos.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución CPU; el archivo ONNX ocupa ~402 MB en memoria. En GPU, la estimación mínima razonable sería del orden de 1-2 GB, aunque el autor no proporciona cifras concretas.
- GPU recomendadas: no disponible; el modelo está pensado y probado para CPU.
- Cabe en PC de sobremesa de gama media: con ~400 MB de RAM para los pesos, ejecuta en cualquier portátil o estación de trabajo moderna.
- Despliegue: ONNX Runtime (probado con `CPUExecutionProvider`); otros backends ONNX son compatibles por especificación, pero no se documentan pruebas.
- Latencia y throughput: ~0,06 s por segundo de audio en CPU de 16 núcleos; equipos más lentos no medidos. No hay datos de GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de benchmarks ni comparativas con otros conversores audio-to-expression (como FaceFormer, Wav2Vec2-base para blendshapes de otros fabricantes o el propio LAM Audio2Expression en PyTorch). La tabla siguiente recoge únicamente la comparación directa con el modelo base del que deriva:

| Modelo | Formato | Ejecución | Ventana | Salida | Licencia |
|---|---|---|---|---|---|
| peter-nfinithree/lam-audio2expression-onnx | ONNX (float32) | CPU / ONNX Runtime | 2,13 s (34.133 muestras) | 64 frames × 52 blendshapes ARKit | Apache 2.0 |
| 3DAIGC/LAM_audio2exp (original) | PyTorch (CUDA) | GPU NVIDIA | variable | 52 blendshapes ARKit, 10 estilos | Apache 2.0 |

## Limitaciones y advertencias

- Conversión no oficial: los autores del modelo original no participan ni avalan esta versión.
- Idiomas: solo se ha probado con voz sintética en inglés y húngaro; el comportamiento con otras lenguas, voces reales o canto es desconocido.
- Datos de entrenamiento no documentados por el modelo original, por lo que no se pueden evaluar sesgos demográficos o de idioma con rigor.
- Salida "en crudo": no incluye suavizado temporal, cierre de boca en silencio, parpadeos ni movimientos de cejas; el usuario debe aplicar el postproceso del repo original si los necesita.
- Estilo fijo: la conversión fuerza el estilo 0 de los 12 disponibles en el original, por lo que no es posible variar la expresividad mediante ese parámetro.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivamiento `NOTICE` por las atribuciones de wav2vec 2.0 y del trabajo original.
- El modelo original es de 2025 y el repo de la conversión tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su mantenimiento y soporte comunitario no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peter-nfinithree/lam-audio2expression-onnx
- Modelo base original: https://huggingface.co/3DAIGC/LAM_audio2exp
- Código original: https://github.com/aigc3d/LAM_Audio2Expression
- Postproceso de referencia: https://github.com/aigc3d/LAM_Audio2Expression/blob/main/models/utils.py
- Artículo (arXiv): https://arxiv.org/abs/2502.17796
- Encoder de audio wav2vec 2.0: https://huggingface.co/facebook/wav2vec2-base-960h
- Documentación de blendshapes ARKit: https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation
