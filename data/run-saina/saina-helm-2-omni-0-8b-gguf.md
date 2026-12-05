# run-saina/saina-helm-2-omni-0.8b-GGUF

## Resumen

Saina Helm 2 Omni 0.8B es un modelo de decisión multimodal desarrollado por run-saina que lee texto, imágenes y audio, y responde preguntas tipadas devolviendo probabilidades sobre un conjunto cerrado de opciones. No genera texto libre: en cada pasada produce una distribución de probabilidad sobre los códigos de respuesta ofrecidos, lo que lo sitúa en la categoría de modelos de clasificación y decisión más que en la de modelos generativos conversacionales.

La arquitectura combina un backbone transformer de tipo Qwen3.5 con una torre de visión y una cabeza de decisión propia de Helm, compuesta por una capa lineal sobre los códigos de respuesta más 16 expertos residuales pequeños de los que se enrutan los dos principales (esquema mixture-of-experts). El modelo completo tiene 752.393.024 parámetros reales según safetensors, y esta ficha cubre la cuantización GGUF publicada para llama.cpp, con backbone en F16, torre de visión en F16 como proyector multimodal y cabeza en FP32.

Su relevancia actual reside en el enfoque: en lugar de un chatbot, ofrece un clasificador multimodal de propósito general con paridad numérica verificada frente al runtime oficial en PyTorch (desviación máxima de 0,00048 en probabilidades), soporte de hasta 8 imágenes y 4 clips de audio de hasta 10 segundos por consulta, y una ventana de contexto por defecto de 32.768 tokens. Es una pieza útil para pipelines de decisión automatizada donde se necesita una probabilidad calibrada, no una frase.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con torre de visión y cabeza de decisión con 16 expertos residuales enrutados (top-2) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No disponible (el enrutado top-2 aplica solo a los 16 expertos de la cabeza, no al backbone) |
| Longitud de contexto | 32.768 tokens por defecto (incluye imágenes y espectrogramas) |
| Tipos de cuantización | F16 (backbone y torre de visión), FP32 (cabeza y expertos); no se recomienda cuantizar sin revalidar paridad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y proyector), safetensors (cabeza y expertos), config.json, tokenizer, chat_template.jinja, preprocessor_config.json |
| Pipeline | any-to-any |
| Entradas | Texto, imágenes (PNG, JPEG, WebP; hasta 8), audio (WAV, FLAC, MP3, Ogg, WebM; hasta 4 clips de 10 s) |
| Salidas | Probabilidades sobre códigos de respuesta (softmax para elección única, sigmoide por código para multietiqueta) |
| Tamaño del repo | 3,5 GB |
| Revisión de origen | aea9ac53af6fdfac7e5da48d0cbf3213e18a7b40 (2026-10-20) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone de lenguaje Qwen3.5 de aproximadamente 0,75 mil millones de parámetros, al que se añade una torre de visión exportada como proyector multimodal de llama.cpp (`mtmd`) y una cabeza de decisión específica de Helm. La particularidad del diseño es que todo se resuelve en una sola pasada sobre un prompt compartido: primero las imágenes (cada clip de audio se convierte en un espectrograma log-mel y se procesa como imagen), después el contexto y todas las preguntas, y finalmente una ranura de lectura por pregunta. En cada ranura, el estado oculto pasa por la cabeza de Helm, que combina una capa lineal sobre los códigos de respuesta con 16 expertos residuales pequeños, de los cuales se enrutan los dos principales. La softmax sobre los códigos ofrecidos da probabilidades de elección única y una sigmoide por código da probabilidades multietiqueta.

El preprocesado (construcción del prompt, rejilla de parches de imagen y recuento de tokens de medios) se delega al paquete `saina[tokenize,media]`, sin PyTorch, para garantizar que las entradas coinciden exactamente con las del entrenamiento. La cabeza no es lineal y lee varias posiciones, por lo que se distribuye como `experts.safetensors` y se ejecuta en NumPy. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite a la ficha del modelo base para uso previsto, límites y evaluación.

## Capacidades

- Clasificación y decisión multimodal sobre opciones cerradas, con salida de probabilidades calibradas en lugar de texto generado.
- Comprensión de imágenes: capturas de pantalla, tableros de ajedrez, gráficos y documentos visuales, hasta 8 imágenes por consulta.
- Comprensión de audio: clasificación de habla y sonidos a partir de espectrogramas log-mel, hasta 4 clips de 10 segundos por consulta.
- Preguntas de elección única (softmax sobre los códigos ofrecidos) y multietiqueta (sigmoide por código).
- Razonamiento multi-pregunta en una sola pasada: varias preguntas comparten el mismo contexto visual y textual, con una ranura de lectura por pregunta.
- Detección de spoofing de voz (habla sintetizada o convertida por computador) como caso de uso documentado en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No soporta tool calling, function calling ni generación de texto libre; no es un modelo de agentes conversacionales.

## Casos de uso

- Verificación antifraude en atención telefónica: el modelo recibe un clip corto de la llamada y una pregunta sobre si la voz es sintética o convertida, devolviendo una probabilidad que se puede umbralizar en el sistema antifraude del banco. La model card lo documenta explícitamente con el ejemplo de subida de límite de transferencia.
- Moderación de contenido visual: clasificar capturas de pantalla o imágenes enviadas por usuarios contra un conjunto de categorías predefinidas, aprovechando la salida multietiqueta para marcar varias infracciones a la vez.
- Evaluación de jugadas en ajedrez o puzles de tablero: dado un tablero renderizado y una lista de movimientos candidatos, obtener la probabilidad de cada jugada como mejor opción, útil en herramientas de entrenamiento o tutorización.
- Lectura de gráficos y paneles: preguntar por tendencias, valores o anomalías en un gráfico con opciones cerradas, adecuado para informes automatizados donde se necesita una etiqueta probabilística y no una narración.
- Enrutamiento de tickets de soporte: clasificar texto e imagen adjunta (por ejemplo, una captura de error) en categorías de cola, con la ventaja de que la misma pasada resuelve varias preguntas sobre el mismo ticket.
- Clasificación de eventos sonoros o calidad de audio: etiquetar clips cortos en categorías acústicas definidas, con la ventana de 10 segundos por clip y hasta 4 clips por consulta como límites operativos.
- Control de calidad en pipelines de datos multimodales: puntuar pares imagen-texto o audio-texto contra criterios cerrados (coherencia, presencia de objetos, idioma del habla) para filtrar datasets antes del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la paridad frente al runtime oficial en PyTorch FP32: las probabilidades se mantienen dentro de 0,00048 en todas las peticiones de prueba (solo texto, una captura de pantalla, un tablero de ajedrez, un gráfico, un clip de audio y una imagen con audio, incluida una pregunta multietiqueta), según `parity.json`. La paridad se midió en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone F16 ocupa aproximadamente 1,5 GB en GGUF y el proyector de visión F16 unos 205 MB; la cabeza y los expertos en FP32 añaden un consumo adicional no cuantificado en la información disponible. En total, el repo pesa 3,5 GB.
- GPU recomendadas: no se especifican en la información disponible. El runner se compila con `-DGGML_CUDA=ON` o `-DGGML_METAL=ON` para offload en GPU, y el parámetro `gpu_layers` controla las capas desplazadas.
- Cabe en GPU de consumo: por el tamaño del backbone y del proyector, es plausible en GPUs consumer con suficiente VRAM para F16, pero no se han publicado requisitos mínimos verificados.
- Opciones de despliegue: llama.cpp compilado en el commit `abeada335e2e78bd3fe63febafab7e900ce75810`, con el runner `omni-hidden` y el script `score.py` del propio repo. `llama-server`, `llama-mtmd-cli` y Ollama pueden cargar los ficheros pero no producen las respuestas de Helm, según advierte la model card.
- Latencia y throughput: no disponibles. La paridad se midió en CPU y el modelo resuelve todas las preguntas de una consulta en una sola pasada, lo que reduce el coste frente a plantear cada pregunta por separado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores multimodales de decisión con salida probabilística) ni datos de rendimiento frente a alternativas. El modelo base `run-saina/saina-helm-2-omni-0.8b` es la referencia directa, del que esta ficha es la cuantización GGUF.

## Limitaciones y advertencias

- No genera texto: cualquier integración que espere una respuesta en lenguaje natural requiere adaptar el sistema para consumir probabilidades sobre códigos predefinidos.
- `llama-server`, `llama-mtmd-cli` y Ollama cargan los ficheros pero no pueden producir las respuestas de Helm; es obligatorio usar el runner `omni-hidden` y `score.py`.
- No se debe cuantizar sin volver a comprobar la paridad: la cabeza lee directamente los estados ocultos y es sensible a la precisión.
- La API C de llama.cpp cambia entre versiones; el runner debe compilarse contra el commit exacto indicado (`abeada335e2e78bd3fe63febafab7e900ce75810`).
- Límites de entrada: hasta 8 imágenes y hasta 4 clips de audio de 10 segundos por consulta; el contexto por defecto es de 32.768 tokens, imágenes y espectrogramas incluidos.
- Las preguntas de audio funcionan mejor cuando el contexto describe el clip (por ejemplo, "grabación corta de habla en inglés") y las opciones nombran los sonidos de forma explícita.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al tratarse de un clasificador con opciones cerradas, el riesgo de alucinación se traslada a una mala calibración de probabilidades, no a texto inventado.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar la ficha del modelo base para condiciones adicionales de uso previsto y evaluación.
- La model card remite al modelo base para los detalles de uso previsto, límites y evaluación, que no se recogen en esta ficha.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/run-saina/saina-helm-2-omni-0.8b-GGUF
- Modelo base: https://huggingface.co/run-saina/saina-helm-2-omni-0.8b
- Paquete `saina` en PyPI: https://pypi.org/project/saina/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
