# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit

## Resumen

Muse Glimmer 1.5 30B LayerFit TCQ MLX 3.5bit es una cuantización de 3,5 bits del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects en formato MLX y orientada exclusivamente a Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros diseñado para programación y flujos agénticos, con una ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build añade dos técnicas de compresión propietarias: LayerFit (asignación no uniforme de bits por capa) y TCQ, o cuantización con código de trellis, inspirada en el artículo QTIP (arXiv:2406.11235).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B de contexto muy largo en equipos de consumo con 24 GB de memoria unificada, reduciendo el peso descargado a 14,3 GB. Según las mediciones del autor frente a la versión BF16 original, retiene el 94,2 % de coincidencia en el siguiente token sobre respuestas propias del modelo y el 88,2 % sobre documentos, con una divergencia KL de 0,036 y 0,088 respectivamente, y obtiene 192/200 en GSM8K con decodificación greedy.

La contrapartida es que la build incluye código personalizado (decoder propio), requiere `--trust-remote-code` en MLX-VLM u oMLX y no es compatible con llama.cpp, Ollama, LM Studio ni GPU NVIDIA o AMD, para lo cual el autor ofrece builds GGUF alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); decoder MLX con código personalizado |
| Parámetros totales | 30B (según el nombre y la model card del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 millón de tokens (modelo base) |
| Tipos de cuantización | 3,5 bits con LayerFit y TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible (la model card no detalla el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 30B parámetros con 1M de tokens de contexto y esfuerzo de razonamiento configurable, según la descripción del autor. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación de esta build es la combinación de LayerFit y TCQ. TCQ (trellis-coded quantization) codifica pesos de forma conjunta como una ruta a través de una tabla de trellis, en lugar de redondear cada peso de manera independiente, de modo que el mismo número de bits describe los pesos con más precisión; la idea procede del artículo QTIP y el formato y la herramienta de redondeo de Sushi (que sigue el procedimiento de ExLlamaV3). LayerFit asigna presupuestos de bits no uniformes por capa. El decodificador está incluido en el repositorio y se ejecuta en MLX-VLM (con `--trust-remote-code`) y en oMLX (activando Trust Remote Code).

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (según la model card del modelo base).
- Entrada de imagen: pipeline image-text-to-text, con soporte en MLX-VLM; existe un add-on de visión de 1,7 GB para builds solo-texto.
- Programación y tareas de agente, orientación declarada del modelo base.
- Tool calling / function calling (etiqueta `tool-calling` en el repositorio).
- Conversación multi-turno (etiqueta `conversational`).
- Contexto de hasta 1M de tokens en el modelo base.
- Capacidades especiales: cuantización trellis-coded (TCQ) y asignación por capa (LayerFit); el autor indica que se comprobaron prompts de texto, código, imagen y tool-call.

## Casos de uso

- Asistente de programación local en Mac: el modelo soporta tool calling y un contexto de 1M tokens, por lo que puede integrarse en editores o pipelines de CI/CD para revisar repositorios completos o generar parches en un portátil Apple Silicon de 24-32 GB.
- Agentes multi-paso con herramientas: con tool calling nativo y razonamiento ajustable, es adecuado para orquestar llamadas a APIs y ejecutar flujos agénticos en local sin enviar datos a la nube.
- Análisis de documentos extensos: los 1M tokens de contexto permiten procesar manuales, expedientes o bases de código completas; el autor recomienda 32 GB de RAM para prompts largos.
- Atención al cliente automatizada: conversaciones multi-turno con contexto amplio y tool calling para consultar sistemas internos, ejecutándose íntegramente en el dispositivo.
- Procesamiento de imagen y texto (descripción de capturas, extracción de información de documentos escaneados) mediante MLX-VLM, ya que el pipeline es image-text-to-text.
- Prototipado e investigación en local: permite evaluar un modelo de 30B en Mac sin GPU, con varias builds (2 a 8 bits) para estudiar el compromiso entre tamaño, memoria y fidelidad (KL y coincidencia de siguiente token).
- Educación y demostraciones offline: despliegue en aulas o entornos sin conexión con 24 GB de memoria unificada.

## Benchmarks y rendimiento

Datos publicados por el autor para esta build (3,5-bit LayerFit TCQ) frente a la versión BF16 de Meta ejecutada en MLX, medidos en un MacBook Pro M5 Max (128 GB) en diciembre de 2026:

| Métrica | 3,5-bit LayerFit TCQ | 4-bit LayerFit | 4-bit LayerFit TCQ | 3-bit LayerFit | 8-bit (referencia) |
|---|---|---|---|---|---|
| Tamaño de descarga | 14,3 GB | 17,4 GB | 16,2 GB | 13,9 GB | 33,4 GB |
| Coincidencia de siguiente token (respuestas propias) | 94,2 % | 94,0 % | 96,0 % | 88,2 % | 99,1 % |
| Coincidencia de siguiente token (documentos) | 88,2 % | 88,4 % | 91,3 % | 80,7 % | 97,1 % |
| KL (respuestas propias) | 0,036 | 0,037 | 0,019 | 0,137 | 0,001 |
| KL (documentos) | 0,088 | 0,086 | 0,061 | 0,220 | 0,011 |
| GSM8K (200 preguntas, greedy) | 192/200 | 193/200 | 194/200 | 195/200 | 193/200 |
| Memoria pico en las pruebas | 16,3 GB | 18,8 GB | 18,2 GB | 15,3 GB | 34,6 GB |

No se publican resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. El autor también menciona QuantMark, un benchmark público de builds de Muse Glimmer, donde afirma que ninguna build de este tamaño o menor está más cerca del original (KL 0,024 con 11,7 GiB de pesos del modelo de lenguaje), aunque el resultado aún no está publicado en el tablero.

## Requisitos de hardware

- Memoria: el autor recomienda un Mac con 24 GB o más; 32 GB si se usan prompts largos. La memoria pico medida en las pruebas fue de 16,3 GB.
- Compatibilidad: solo Apple Silicon con MLX; no funciona en GPU NVIDIA o AMD, ni en LM Studio, Ollama o llama.cpp.
- Opciones de despliegue: MLX-VLM con `--trust-remote-code` y oMLX con Trust Remote Code activado. Para otras plataformas, el autor ofrece builds GGUF.
- Visión: las builds solo-texto requieren el add-on de visión de 1,7 GB, que se descarga y carga al enviar la primera imagen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación entre builds del mismo modelo cuantizado (datos del autor):

| Build | Tamaño | Coincidencia siguiente token (propio / documentos) | KL (propio / documentos) | GSM8K |
|---|---|---|---|---|
| 3,5-bit LayerFit TCQ (esta) | 14,3 GB | 94,2 % / 88,2 % | 0,036 / 0,088 | 192/200 |
| 4-bit LayerFit | 17,4 GB | 94,0 % / 88,4 % | 0,037 / 0,086 | 193/200 |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % / 91,3 % | 0,019 / 0,061 | 194/200 |
| 3-bit LayerFit (estándar) | 13,9 GB | 88,2 % / 80,7 % | 0,137 / 0,220 | 195/200 |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % / 84,4 % | 0,053 / 0,133 | 194/200 |

La build 3,5-bit TCQ iguala aproximadamente la fidelidad de la 4-bit LayerFit con 3,1 GB menos, pero necesita código personalizado; la 4-bit LayerFit no requiere código extra y funciona en más aplicaciones. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere código personalizado y `--trust-remote-code`: implica riesgo de seguridad y reduce la compatibilidad de aplicaciones.
- Exclusiva de Apple Silicon y MLX; no es ejecutable en GPU NVIDIA o AMD ni en LM Studio, Ollama o llama.cpp (para ello hay builds GGUF).
- Cuantización de 3,5 bits: pérdida medible de fidelidad respecto al BF16 (KL 0,036 en respuestas propias y 0,088 en documentos), con riesgo de degradación en tareas sensibles a precisión.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos publicados sobre tasas de alucinación en esta build.
- Idiomas soportados no especificados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del código personalizado incluido.
- Los benchmarks propios del autor (KL, coincidencia de siguiente token) son metodología casera; el resultado en QuantMark no está publicado todavía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artículo QTIP: https://arxiv.org/abs/2406.11235
- Herramienta Sushi: https://github.com/beamivalice/sushi
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Builds GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Otras builds del mismo autor: 8-bit, 6-bit LayerFit, 5-bit LayerFit, 4-bit LayerFit, 4-bit LayerFit TCQ, 3-bit LayerFit, 3-bit LayerFit TCQ, 2,5-bit LayerFit TCQ, 2-bit LayerFit TCQ (y versiones texto-solo) en el mismo perfil de Hugging Face.
