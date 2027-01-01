# titenkov/chessn-vision-1.1

## Resumen

ChessN Vision 1.1 es un modelo de visión por computador especializado en reconocimiento de tableros de ajedrez: recibe una fotografía de un tablero y devuelve la posición completa en formato FEN, una puntuación de confianza por cada una de las 64 casillas y las cuatro esquinas del tablero en píxeles. Lo desarrolla Pavel Titenkov (usuario `titenkov` en Hugging Face) y está pensado para integrarse en Boardsight (chessn.org), aunque su tamaño lo hace apto para inferencia en dispositivos móviles.

El modelo parte de un codificador DINOv2 ViT-S/14 preentrenado y añade un decodificador transformer con 68 consultas (queries), con un total de 32,4 millones de parámetros y 129 MB de pesos. Se entrenó íntegramente con 56.910 imágenes sintéticas del dataset ChessN Vision Train, sin fotografías reales, y se evaluó sobre fotografías reales, tableros renderizados y tableros dibujados.

Su relevancia radica en que cubre una tarea concreta (imagen a FEN) con un modelo pequeño, sin necesidad de GPU de datacenter, y con salida estructurada (FEN, confianza por casilla y esquinas) que facilita la integración en aplicaciones de digitalización de partidas, análisis de libros de ajedrez o asistencia en torneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador DINOv2 ViT-S/14 (timm/vit_small_patch14_dinov2.lvd142m) más decodificador transformer con 68 queries |
| Parametros totales | 32.358.927 (32,4 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 518 × 518 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la salida es FEN, independiente del idioma) |
| Licencia | CC BY-SA 4.0 para los pesos; AGPL-3.0 para el código |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de visión. El codificador es un ViT-S/14 de DINOv2 (`timm/vit_small_patch14_dinov2.lvd142m`), que procesa la imagen a 518 × 518 píxeles RGB: una vista completa de la fotografía y tres primeros planos. El decodificador es un transformer con 68 consultas que produce la salida estructurada: las 64 casillas del tablero, las cuatro esquinas y la información necesaria para construir el FEN. La salida incluye un vector de 64 confianzas en el orden del FEN (a8, b8, …, h1) y las coordenadas de las esquinas (cerca-izquierda, cerca-derecha, lejos-derecha, lejos-izquierda).

El entrenamiento se realizó con el dataset ChessN Vision Train, compuesto por 56.910 imágenes sintéticas y sin fotografías reales de tableros. No se ha publicado información sobre número de tokens, composición detallada del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales como decodificación especulativa. El autor indica que los errores del modelo sobre fotos reales se usaron para decidir qué renderizar en el dataset sintético.

## Capacidades

- Reconocimiento de tableros de ajedrez en imágenes: devuelve la posición completa en formato FEN.
- Detección de las cuatro esquinas del tablero en píxeles.
- Puntuación de confianza por cada una de las 64 casillas (valores de 0 a 1).
- Funciona con tableros reales fotografiados, tableros renderizados en pantalla y tableros dibujados en libros.
- Parámetro `white` para indicar dónde está el bando blanco visto desde la cámara: `near`, `far`, `left` o `right`.
- Diseñado para inferencia en dispositivo (on-device), con 129 MB de pesos.
- No incluye soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo de imagen a texto especializado.

## Casos de uso

- Digitalización de partidas desde fotografías: un usuario fotografía un tablero físico al final de una partida y la aplicación obtiene el FEN para importarlo en un visor o motor de análisis. La salida estructurada con confianza por casilla permite marcar casillas dudosas para revisión manual.
- Reconocimiento de diagramas en libros y pantallas: el modelo reconoce tableros dibujados (98,7 % de tableros dibujados correctos en la evaluación del autor) y renderizados (92,3 %), lo que permite convertir diagramas de libros de ajedrez o capturas de pantalla en posiciones jugables.
- Aplicaciones móviles de ajedrez: con 129 MB de pesos y 32,4 millones de parámetros, el modelo cabe en un teléfono y puede ejecutarse localmente sin conexión, útil para apps de entrenamiento o árbitros de torneo.
- Asistencia en torneos y arbitraje: registrar posiciones de partidas en curso mediante una foto para verificar reclamaciones o reconstruir posiciones dudosas.
- Generación de datasets de ajedrez: usar el FEN y las esquinas detectadas para anotar automáticamente imágenes de tableros y construir corpus etiquetados para otros modelos.
- Integración en pipelines de análisis: el FEN de salida se puede pasar directamente a motores como Stockfish o a librerías como python-chess para evaluación, detección de errores o generación de comentarios.

## Benchmarks y rendimiento

| Metrica | Fotos reales (477) | Tableros renderizados (300) | Tableros dibujados (300) |
|---|---|---|---|
| Tablero completo correcto | 76,1 % | 92,3 % | 98,7 % |
| Casillas individuales correctas | 99,3 % | 99,8 % | 99,98 % |

Los tableros renderizados provienen de ChessN Vision Test; los dibujados proceden del mismo generador que las imágenes de entrenamiento. El modelo no se entrenó con ninguna de estas imágenes. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 32,4 millones de parámetros y pesos en FP32 (129 MB), la huella es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también está diseñado para ejecutarse en dispositivos móviles.
- Opciones de despliegue: PyTorch con `timm`, `safetensors`, `pillow`, `numpy` y `huggingface_hub`, según el script `predict.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de reconocimiento de tableros de ajedrez a FEN. La comparativa no está disponible.

## Limitaciones y advertencias

- Una sola pieza de tablero por imagen, completamente visible; no maneja varios tableros ni tableros parcialmente cortados.
- Los reyes y las reinas del mismo color son la confusión más frecuente.
- No devuelve de quién es el turno ni los derechos de enroque; solo la colocación de piezas.
- El entrenamiento es exclusivamente sintético (56.910 imágenes), sin fotos reales; el rendimiento en fotos reales (76,1 % de tableros completos correctos) es notablemente inferior al de tableros dibujados (98,7 %).
- Las fotos reales de evaluación muestran un único conjunto de piezas, principalmente desde arriba; otros conjuntos y ángulos pueden dar resultados distintos.
- Los tableros dibujados de la evaluación provienen del mismo generador que el entrenamiento, por lo que capturas de pantalla y libros reales pueden ser más difíciles.
- Licencia de pesos CC BY-SA 4.0: uso comercial permitido con atribución al autor y compartiendo cambios bajo la misma licencia. El código está bajo AGPL-3.0, lo que impone obligaciones de copyleft en aplicaciones que lo integren.
- Riesgo de alucinación en la colocación de piezas: el modelo puede asignar piezas incorrectas con alta confianza; se recomienda usar el vector de confianza por casilla para validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/titenkov/chessn-vision-1.1
- Dataset de entrenamiento: https://huggingface.co/datasets/titenkov/chessn-vision-train
- Dataset de evaluación (tableros renderizados): https://huggingface.co/datasets/titenkov/chessn-vision-test
- Proyecto Boardsight: https://chessn.org
- Fuente de las fotos reales de evaluación: https://github.com/samryan18/chess-dataset
- Modelo base: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
