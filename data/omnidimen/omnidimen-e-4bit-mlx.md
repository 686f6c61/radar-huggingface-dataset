# OmniDimen/OmniDimen-e-4bit-MLX

## Resumen

OmniDimen-e-4bit-MLX es una conversión cuantizada a 4 bits en formato MLX del modelo OmniDimen-e, un modelo multimodal (imagen-texto-a-texto) especializado en emociones, desarrollado por el equipo OmniDimen mediante ajuste fino sobre Qwen3.8-27B. La cuantización la ha realizado Omnitopia sin fine-tuning adicional, y está pensada para ejecución en Apple Silicon mediante la librería MLX y MLX-VLM.

El modelo conserva la torre de visión en BF16 mientras cuantiza el modelo de lenguaje a 4 bits con cuantización afín RTN (round-to-nearest) y grupos de 64 pesos, lo que reduce el peso en disco a 16,05 GB (frente a 22,80 GB de la variante de 6 bits). Con 27.356.728.560 parámetros totales, se posiciona en la gama de modelos de ~27B con capacidades de visión, orientado a tareas conversacionales con componente emocional y lectura de imágenes.

Es relevante para desarrolladores que trabajan en el ecosistema Apple y necesitan desplegar un modelo multimodal de 27B en un único equipo con memoria unificada, ya que la variante de 4 bits alcanza un pico medido de 17,07 GB de memoria MLX, cabiendo en configuraciones de 32 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), vision tower + LLM, según tag `qwen3_5` |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit afín RTN, grupos de 64; torre de visión y proyección en BF16 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT (con licencia Apache 2.0 de Qwen incluida como LICENSE-Qwen) |
| Formato de pesos | safetensors (MLX), 3 shards, 16,05 GB en disco |

## Arquitectura y entrenamiento

El modelo base OmniDimen-e es un ajuste fino realizado por el equipo OmniDimen sobre Qwen3.8-27B, con enfoque en emociones. La arquitectura subyacente es la de Qwen3.8-27B (tag `qwen3_5`), un transformer multimodal con torre de visión y proyección, tal como confirma la provenance de los archivos de preprocesamiento visual (imagen y vídeo) tomados de Qwen/Qwen3.8-27B. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino.

Esta variante concreta es una conversión MLX cuantizada con la receta RTN de MLX-VLM (`--quantize --quant-method rtn --q-bits 4 --q-group-size 64 --q-mode affine`), sin fine-tuning posterior. La torre de visión y sus pesos de proyección se mantienen en BF16. El checkpoint no incluye pesos draft MTP (multi-token prediction), por lo que no se puede usar decodificación especulativa con draft integrado.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Comprensión de imágenes (image-text-to-text): lectura de texto en imágenes (OCR), descripción y respuesta a preguntas sobre imágenes.
- Procesamiento de vídeo: los archivos sidecar de preprocesamiento visual provienen de Qwen3.8-27B e incluyen soporte de vídeo, aunque la inferencia de vídeo no se probó en las verificaciones locales.
- Tool calling / function calling: se probaron tres llamadas simuladas a herramientas, de las cuales dos completaron el ciclo completo y una devolvió una hora de recogida sin invocar la herramienta.
- Tareas de lectura en chino: extracción, ordenación, detección de contradicciones y retención de instrucciones (cuatro tareas completadas en las pruebas locales).
- Enfoque emocional: el ajuste fino del modelo base está orientado a emociones, según la model card.
- Capacidad multimodal de imagen única verificada en OCR; no se documentan capacidades de audio.

## Casos de uso

- OCR y extracción de texto en imágenes: el modelo puede leer texto de una imagen y devolverlo como texto, útil para digitalización de documentos o captura de pantalla, gracias a la torre de visión conservada en BF16.
- Análisis de documentos con componente emocional: para aplicaciones de atención al cliente o análisis de reseñas donde se combina lectura de imágenes (capturas, formularios) con interpretación del tono emocional del texto.
- Asistente conversacional local en Apple Silicon: al caber en 17,07 GB de memoria MLX, puede desplegarse en un Mac con memoria unificada de 32 GB o más para conversaciones multi-turno en chino e inglés sin conexión.
- Automatización de tareas de lectura estructurada: extracción de datos, ordenación de fragmentos y detección de contradicciones en textos en chino, verificado en las pruebas locales.
- Integración en flujos con tool calling: para pipelines que requieren invocar funciones externas, aunque la fiabilidad observada es parcial (2 de 3 pruebas completadas), por lo que conviene añadir validación.
- Prototipado de aplicaciones multimodales en MLX: desarrolladores que quieran experimentar con un modelo de 27B multimodal en el ecosistema MLX sin salir de Apple Silicon, usando MLX-VLM.
- Evaluación de modelos con sesgo emocional: investigación sobre cómo un ajuste fino orientado a emociones afecta a la generación y comprensión multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta verificaciones locales cualitativas: generación de texto corto en chino y OCR de imagen única con MLX-VLM en un Apple M1 Max de 64 GB de memoria unificada, además de cuatro tareas de lectura en chino y tres pruebas de tool calling (dos completadas). No se establece paridad con el modelo en precisión completa.

## Requisitos de hardware

- Memoria MLX medida: 17,07 GB de pico para la variante de 4 bits (frente a 23,73 GB de la de 6 bits).
- Peso en disco: 16,05 GB (repo de 16,1 GB), en 3 shards safetensors.
- Cabe en Apple Silicon con memoria unificada de 32 GB o superior; probado en un Apple M1 Max de 64 GB.
- No está pensado para GPU NVIDIA: el formato es MLX, específico de Apple Silicon (no es GGUF ni safetensors estándar de PyTorch).
- Despliegue: MLX y MLX-VLM (probado con MLX 0.32.5 y MLX-VLM 0.8.2); también se probó en oMLX chat. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El uso de memoria crece con la longitud de contexto y las entradas de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e-4bit-MLX | 27,36B | no disponible | 4-bit MLX (RTN, grupo 64) | MIT | Hugging Face (MLX) |
| OmniDimen-e-6bit-MLX | no disponible | no disponible | 6-bit MLX | MIT | Hugging Face (MLX) |
| OmniDimen-e (base) | no disponible | no disponible | precisión completa | MIT | Hugging Face |
| Qwen/Qwen3.8-27B | ~27B (según nombre) | no disponible | no disponible | Apache 2.0 (según LICENSE-Qwen) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las verificaciones locales cualitativas y las cifras de memoria.

## Limitaciones y advertencias

- Solo soporta chino e inglés de forma declarada; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación no cuantificado; no hay benchmarks que lo midan.
- El tool calling no es fiable: una de tres pruebas simuladas no invocó la herramienta y devolvió una respuesta inventada (hora de recogida).
- La cuantización a 4 bits puede degradar la precisión respecto al modelo completo; la model card indica explícitamente que las pruebas locales no establecen paridad con el modelo en precisión completa.
- El contexto máximo no está documentado en la información disponible; el consumo de memoria crece con el contexto y las imágenes.
- La inferencia de vídeo no fue verificada localmente, aunque los archivos de preprocesamiento lo soporten.
- El checkpoint no incluye pesos draft MTP, por lo que no admite decodificación especulativa con draft integrado.
- Licencia MIT declarada por el autor, con Apache 2.0 de Qwen incluida; conviene revisar ambas para uso comercial.
- Formato exclusivo MLX: no es desplegable en GPUs NVIDIA ni en stacks estándar de PyTorch sin conversión.
- Modelo con muy pocas descargas (31) y sin likes, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e-4bit-MLX
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e
- Variante de 6 bits: https://huggingface.co/OmniDimen/OmniDimen-e-6bit-MLX
- Revisión del modelo base usada en la conversión: https://huggingface.co/OmniDimen/OmniDimen-e/tree/3f0a4d7ac7279723e89ecfab20bf2225f1f11579
- Qwen3.8-27B (origen de archivos de preprocesamiento visual): https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión de Qwen3.8-27B usada: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
