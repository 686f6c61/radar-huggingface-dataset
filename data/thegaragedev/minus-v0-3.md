# TheGarageDev/Minus-v0.3

## Resumen

Minus-v0.3 es un modelo de visión especializado en la detección de anuncios televisivos, desarrollado por TheGarageDev como componente del proyecto Minus, un dispositivo HDMI (basado en una placa Rock 5B+) que bloquea la publicidad en televisión analizando la imagen en pantalla. El modelo parte de LiquidAI/d1-omni-600M, un modelo de decisión de Liquid AI, y se ha ajustado finamente para responder dos preguntas sobre un fotograma de TV en una sola pasada hacia delante, sin generar tokens: si el fotograma es un anuncio (sí/no) y en qué estado se encuentra la pantalla (reproduciendo, pausado, diálogo, menú o salvapantallas).

La relevancia principal de esta versión reside en el cambio de plataforma: mientras que Minus-v0.2 requería una tarjeta NPU Axera AX650 adicional, Minus-v0.3 se ejecuta directamente en la NPU RK3588 integrada en la placa Rock 5B+ (núcleo 2, junto a OCR en el núcleo 0 y reconocimiento de voz en el núcleo 1). Esto elimina la necesidad de hardware extra y reduce el coste del dispositivo.

El modelo tiene 587 millones de parámetros, procesa entradas de 320×320 píxeles y se distribuye tanto en pesos PyTorch (safetensors) como en grafos RKNN en fp16 optimizados para el chip RK3588. La licencia es la LFM Open License v1.0 de Liquid AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión basado en LiquidAI/d1-omni-600M (encoder de visión + tronco + cabezas de decisión) |
| Parámetros totales | 587.161.089 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto generativo) |
| Tipos de cuantización | fp16 (RKNN); int8 no viable para el grafo de decisión según el autor |
| Idiomas soportados | No disponible (modelo visual; las preguntas se formulan en inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (PyTorch), RKNN (fp16, para RK3588) |

## Arquitectura y entrenamiento

Minus-v0.3 se construye sobre d1-omni-600M de Liquid AI, un modelo de decisión que responde a preguntas leyendo la respuesta directamente de la cabeza de clasificación, sin decodificación autoregresiva de tokens. La entrada visual se procesa como parches de 16×16 en orden (fila, columna, canal) tras redimensionar el fotograma completo a 320×320 con interpolación bilineal (sin letterbox) y escalarlo al rango [-1, 1]. El encoder de visión produce un prefijo de (1, 100, 1024) a partir de parches (1, 400, 768). Para el despliegue en el dispositivo, el texto de la pregunta, la máscara y las posiciones quedan fijados dentro de cada grafo RKNN `decide_*`, de modo que la inferencia solo recibe el prefijo visual.

El ajuste fino congeló el encoder de visión y entrenó el tronco y la cabeza de decisión (lr 2e-5 para el tronco, 1e-4 para la cabeza) con entropía cruzada sobre las opciones de cada pregunta. Los datos de entrenamiento son las mismas 101.080 filas que en v0.2 (capturas del dispositivo hasta el 26 de octubre de 2026, incluyendo 5.670 ejemplos de estado de pantalla), más los fotogramas de noviembre de 2026 en los que el dispositivo y v0.2 coinciden, repetidos dos veces. Se entrenó durante 1,5 épocas, con el mejor checkpoint en el paso 5.500 según el conjunto de prueba de 800 imágenes. La resolución de 320 se eligió frente a 384 (98,75% de precisión, 1,5 s) y 256 (98,4%, 0,55 s) por mantener la precisión de 384 con aproximadamente la mitad de latencia.

## Capacidades

- Clasificación binaria de fotogramas de TV como anuncio o no anuncio (detección de publicidad).
- Clasificación del estado de la pantalla en cinco categorías: PLAYING, PAUSED, DIALOG, MENU y SCREENSAVER.
- Respuesta en una sola pasada hacia delante sin generación de tokens (modelo de decisión, no generativo).
- Ejecución en NPU RK3588 integrada mediante grafos RKNN fp16.
- Convivencia con otros modelos en la misma NPU (OCR en el núcleo 0, reconocimiento de voz en el núcleo 1, este modelo en el núcleo 2).
- Soporte de inferencia en PyTorch con `transformers` (requiere `trust_remote_code=True`).
- No dispone de tool calling, capacidades de agente, multilingüismo ni modos de razonamiento extendido; su alcance es exclusivamente la clasificación visual descrita.

## Casos de uso

- Bloqueo automático de publicidad en televisión en directo: el modelo clasifica cada fotograma como anuncio o no anuncio y el dispositivo Minus sustituye la imagen o la silencia cuando detecta publicidad, con una latencia de ~0,8 s por decisión en el hardware objetivo.
- Automatización del control del televisor: la clasificación del estado de pantalla (PLAYING, PAUSED, DIALOG, MENU, SCREENSAVER) permite que el modo autónomo del dispositivo decida cuándo pausar, reanudar o navegar por menús sin intervención del usuario.
- Despliegue en dispositivos de borde con NPU integrada: al ejecutarse en la NPU RK3588 de una Rock 5B+, el modelo demuestra un patrón de inferencia de visión de bajo consumo y sin tarjeta aceleradora adicional, replicable en otros productos embebidos.
- Investigación en modelos de decisión visual: sirve como ejemplo de ajuste fino de un modelo de decisión (d1-omni-600M) para una tarea de clasificación binaria y multiclase con lectura directa de la cabeza, sin generación de texto.
- Pipeline de conversión PyTorch a RKNN: los scripts de `conversion/` (entrenamiento, exportación a ONNX, conversión a RKNN y evaluación) constituyen una referencia para llevar modelos de visión a la NPU RK3588 en fp16.
- Filtrado de contenido en grabaciones o emisiones diferidas: el modelo puede procesar fotogramas capturados para etiquetar segmentos publicitarios en archivos de vídeo, aprovechando su precisión del 99,5% en recall de anuncios sobre el conjunto de prueba de 800 imágenes.
- Complemento de sistemas de OCR y audio: al ejecutarse junto a OCR y reconocimiento de voz en la misma NPU, el modelo aporta la señal visual que confirma o descarta la detección de anuncios cuando las insignias pequeñas de "Advertisement" no son legibles a 320×320.

## Benchmarks y rendimiento

| Prueba | Minus-v0.2 | Minus-v0.3 |
|---|---|---|
| Precisión en test de 800 imágenes | 99,1% | 98,6% |
| Recall de anuncios | 99,8% | 99,5% |
| Recall de no anuncios | 98,5% | 97,75% |
| Comprobación de estado de pantalla (193 fotogramas) | 95,9% | 93,8% |
| Fotogramas de noviembre de 2026 (3.185, etiquetas donde dispositivo y v0.2 coinciden) | (referencia) | 99,65% |
| Tiempo por decisión en el dispositivo | ~0,37 s | ~0,8 s (visión 320 ms + decisión 448 ms) |
| RAM del dispositivo para el modelo | — | 2,8 GB |

Los grafos RKNN fp16 emiten la misma llamada sí/no que PyTorch en 40 de 40 fotogramas de control, con una diferencia máxima de probabilidad de 0,04. En una ejecución en vivo con OCR y ASR ocupando los otros núcleos, v0.3 funcionó a 0,8 s por decisión sin timeouts ni fallos.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: no disponible de forma explícita; el modelo tiene 587 M de parámetros y se ejecuta en fp16 (`dtype=torch.float16`), lo que sugiere un consumo de memoria moderado, pero el autor no publica la cifra.
- GPU recomendadas para PyTorch: no disponible; el autor solo documenta la ejecución en CUDA con fp16 sin especificar modelos de GPU.
- Hardware objetivo de producción: NPU RK3588 integrada en la placa Rock 5B+, con 2,8 GB de RAM del dispositivo para el modelo.
- ¿Cabe en GPU de consumo? No disponible como dato explícito; por tamaño (587 M de parámetros) es plausible en GPUs de consumo actuales, pero no se confirma en la información proporcionada.
- Opciones de despliegue: `rknn-toolkit-lite2` con `d1_decider.py` en el dispositivo RK3588; `transformers` con `trust_remote_code=True` en PyTorch; grafos RKNN fp16 precompilados (`vision_fp16.rknn`, `decide_ad_fp16.rknn`, `decide_screen_fp16.rknn`).
- Latencia y throughput: ~0,8 s por decisión en el dispositivo (320 ms de visión + 448 ms de decisión), con OCR y ASR activos en otros núcleos de la NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión (test 800 imágenes) | Hardware | Licencia |
|---|---|---|---|---|---|
| Minus-v0.3 | 587 M | 320×320 | 98,6% | NPU RK3588 integrada | LFM Open License v1.0 |
| Minus-v0.2 | No disponible (LFM2.5-VL-450M) | 512×512 | 99,1% | Tarjeta NPU Axera AX650 | No disponible |
| LiquidAI/d1-omni-600M (base) | ~600 M | No disponible | No disponible | No disponible | LFM Open License v1.0 |

No se dispone de datos de benchmarks de otros modelos de detección de anuncios comparables en la información proporcionada.

## Limitaciones y advertencias

- El estado de pantalla es la métrica más débil (93,8% frente al 95,9% de v0.2); los fotogramas de PAUSED, DIALOG y SCREENSAVER son escasos en los datos de entrenamiento.
- Las insignias pequeñas de "Advertisement" son difíciles de leer a 320×320; el sistema compensa con OCR en paralelo, pero el modelo por sí solo puede fallarlas.
- Algunos fotogramas de vídeos musicales (tarjetas de título brillantes) se clasifican erróneamente como anuncios; el dispositivo mitiga estos falsos positivos con comprobaciones de audio y de pantalla estática.
- La pregunta de estado de pantalla debe formularse exactamente como se entrenó (véase `SCREEN_Q` en `conversion/train_d1_ads.py`); variaciones en el texto pueden degradar la respuesta.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el archivo `LICENSE` antes de un despliegue comercial.
- El modelo está diseñado para fotogramas de televisión y no se ha validado en otros dominios visuales.
- No se documentan sesgos demográficos ni lingüísticos; al ser un clasificador visual de contenido televisivo, el riesgo de alucinación se traduce en falsos positivos o negativos en la clasificación.
- El despliegue en RKNN requiere fp16; la cuantización int8 colapsa el grafo de decisión según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheGarageDev/Minus-v0.3
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Versión anterior: https://huggingface.co/TheGarageDev/Minus-v0.2
- Repositorio del proyecto Minus: https://github.com/garagehq/Minus-streaming-stick
