# Sharjeelbaig/moonshine-streaming-tiny-ar-tadabbur-onnx

## Resumen

Moonshine Streaming Tiny Arabic — Tadabbur ONNX es una conversión a ONNX Runtime cuantizada del modelo de reconocimiento automático del habla (ASR) moonshine-ai/moonshine-streaming-tiny-ar, desarrollado originalmente por Moonshine AI (Useful Sensors, Inc.). No se trata de un modelo nuevo ni de un ajuste fino sobre el Corán: es un artefacto de despliegue que exporta los pesos originales a formato ONNX con cuantización de matrices y embeddings, manteniendo las convoluciones en coma flotante. El autor de la conversión es Sharjeelbaig, que la publica como parte de la integración "Tadabbur" para la recitación coránica en navegador.

El modelo resuelve la transcripción de frases cortas de recitación en árabe con un tamaño reducido, pensado para ejecutarse en el cliente sin infraestructura de servidor. La arquitectura subyacente es la de Moonshine Streaming Tiny, un modelo encoder-decoder especializado en audio con atención de ventana deslizante en el encoder, lo que permite procesar fragmentos de audio de duración variable. La conversión preserva esa atención de ventana y expone un contrato de ejecución concreto: audio mono a 16 kHz, tamaño de lote uno y generación autorregresiva limitada por la duración del audio.

Su relevancia es acotada pero clara: demuestra un flujo de exportación ONNX reproducible para ASR en navegador con un modelo de licencia MIT, con validación numérica frente a PyTorch (diferencia máxima de logits de 0,00001574) y una prueba de humo en navegador de 365 ms. La model card advierte explícitamente de que no se ha establecido ninguna mejora frente a Whisper ajustado para el Corán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (Moonshine Streaming Tiny), con atención de ventana deslizante en el encoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; limitada en la práctica por la duración del audio y el límite de generación de `floor(duracion_s * 6,5) + 2` tokens |
| Tipos de cuantizacion | Cuantización de pesos MatMul/Gemm y de los Gather de embeddings (sufijo `q8`); convoluciones en coma flotante; exportación FP32 de referencia |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_q8.onnx`, `decoder_q8.onnx`); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es Moonshine Streaming Tiny, un sistema ASR encoder-decoder de tipo transformer. El encoder procesa la señal de audio en bruto y produce estados ocultos de dimensión 320 por frame; el decoder es autorregresivo y genera tokens a partir de los estados del encoder y de los tokens previos. La atención del encoder emplea ventana deslizante, una decisión de diseño orientada a streaming que la conversión preserva. El decoder emite logits de vocabulario de tamaño 12288 en la última posición.

Esta ficha corresponde a un artefacto derivado: no hay entrenamiento nuevo ni ajuste fino. La conversión fija la revisión `2d3a986306561346ef0bf0018d23238944faf087` del modelo original y aplica cuantización post-entrenamiento sobre las operaciones MatMul/Gemm y los embeddings, dejando las convoluciones en coma flotante. La validación compara el ONNX FP32 con PyTorch y reporta una diferencia máxima de logits de 0,00001574 en las comprobaciones de forma. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus ni si hubo RLHF/DPO).

## Capacidades

- Reconocimiento automático del habla en árabe sobre audio mono a 16 kHz.
- Transcripción de frases cortas de recitación; la integración Tadabbur limita las frases a siete segundos y re-decodifica frases que crecen.
- Inferencia en navegador mediante ONNX Runtime, sin dependencia de un pipeline de Transformers.js.
- Generación autorregresiva con arranque en el token 1 y parada en el token 2, con límite de tokens proporcional a la duración del audio.
- Decodificación con `tokenizer.json` omitiendo tokens especiales.
- No expone streaming con estado ni cachés KV del decoder en esta exportación.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto del ASR ni modo de razonamiento extendido.

## Casos de uso

- Recitación coránica asistida en navegador: la integración Tadabbur usa el modelo para transcribir frases de hasta siete segundos y re-decodificar fragmentos crecientes, aprovechando que el artefacto está exportado para ONNX Runtime en el cliente.
- Aplicaciones web de aprendizaje de recitación: el modelo puede comparar la transcripción obtenida con el texto esperado para dar retroalimentación al usuario, sin enviar audio a un servidor.
- Procesamiento de audio sin conexión o con privacidad estricta: al ejecutarse en el navegador con ONNX Runtime, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado de ASR árabe de bajo coste: sirve como referencia para validar un pipeline de exportación ONNX y cuantización antes de invertir en modelos mayores.
- Pruebas de integración en CI: los scripts de reproducción y el `manifest.json` permiten verificar que la exportación y la cuantización producen salidas coherentes frente a PyTorch.
- Demostraciones educativas de ASR en el cliente: el tamaño reducido del modelo y la licencia MIT facilitan su inclusión en materiales docentes y ejemplos de código abierto.
- Filtrado o indexación de fragmentos cortos de audio árabe en aplicaciones de catálogo, siempre que las frases no superen el límite de duración previsto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación puntual: un clip de seis segundos de Alafasy produjo la transcripción `بسم الله الرحمن الرحيم` tanto en FP32 como en q8, y una prueba de humo en navegador tardó 365 ms en la máquina de desarrollo. El propio autor indica que esto no constituye un benchmark representativo de precisión ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en navegador y el tamaño del repositorio figura como 0.0 GB, sin detalle de pesos por componente.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU para esta exportación.
- Viabilidad en GPU de consumo: no disponible; la orientación declarada es la inferencia en el cliente mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime directamente, con los ficheros `encoder_q8.onnx` y `decoder_q8.onnx`; no es un pipeline de Transformers.js. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: solo se conoce la prueba de humo de 365 ms en navegador en la máquina de desarrollo, sin condiciones reproducibles ni comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Streaming Tiny Arabic — Tadabbur ONNX | no disponible | no disponible (limitado por duración de audio) | sin benchmarks; validación cualitativa de un clip | MIT | Hugging Face, ONNX |
| moonshine-ai/moonshine-streaming-tiny-ar (base) | no disponible | no disponible | sin datos en la información disponible | MIT | Hugging Face |
| Whisper ajustado para el Corán | no disponible | no disponible | el autor no establece mejora frente a él | no disponible | no disponible |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un ajuste fino sobre el Corán; la model card lo indica de forma explícita y no se ha establecido ninguna mejora frente a Whisper ajustado para recitación.
- Solo soporta árabe; no hay evidencia de comportamiento en otros idiomas.
- Diseñado para frases cortas de recitación; la integración limita las frases a siete segundos y no se documenta su comportamiento con audio largo o conversacional.
- No expone streaming con estado ni cachés KV del decoder, por lo que la re-decOdificación de frases crecientes implica recomputación.
- Tamaño de lote uno y todas las tramas suministradas tratadas como válidas; no hay gestión de padding enmascarado más allá de alinear a múltiplos de 80 muestras.
- Riesgo de alucinación y de transcripciones erróneas no cuantificado: la validación se limita a un único clip.
- La latencia de 365 ms corresponde a una máquina de desarrollo concreta y no debe tomarse como referencia de producción.
- Licencia MIT para el artefacto y los pesos originales, con atribución a Moonshine AI (Useful Sensors, Inc.); conviene conservar el aviso de copyright incluido en el repositorio.
- Repositorio con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sharjeelbaig/moonshine-streaming-tiny-ar-tadabbur-onnx
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny-ar
- Revisión del modelo base: `2d3a986306561346ef0bf0018d23238944faf087`
- Scripts de reproducción y limitaciones detalladas: carpeta `conversion/` del repositorio
- Metadatos de exportación: `manifest.json` del repositorio
- Licencia: fichero `LICENSE` del repositorio
