# OmniDimen/OmniDimen-e-4bit-MLX

## Resumen

OmniDimen-e-4bit-MLX es una conversión cuantizada a 4 bits del modelo OmniDimen-e, un modelo multimodal de tipo image-text-to-text afinado por el equipo OmniDimen a partir de Qwen3.8-27B con un enfoque declarado en emoción. Esta variante concreta la produce Omnitopia mediante las herramientas de MLX-VLM, sin reentrenamiento adicional, y está pensada para ejecutarse en hardware de Apple silicon a través del framework MLX. Con 27.356.728.560 parámetros en pesos safetensors, se sitúa en la gama de los 27B y conserva la torre de visión del modelo original.

El interés de esta ficha radica en que es un ejemplo de cuantización agresiva (4 bits, grupos de 64, affine RTN) aplicada a un modelo multimodal con torre visual intacta en BF16, lo que permite desplegar un modelo de 27B en un único equipo Apple con memoria unificada. El repositorio ocupa 16,1 GB y se distribuye en tres shards de safetensors. La licencia declarada es MIT, con la licencia Apache 2.0 del modelo base Qwen incluida como archivo adicional.

La información pública disponible es escasa: no hay benchmarks publicados, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la model card se limita a describir el proceso de conversión y unas comprobaciones locales cualitativas. Por tanto, esta ficha debe leerse como una evaluación de las capacidades declaradas y de las comprobaciones realizadas por el autor, no como una validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B, con torre de visión; identificador de arquitectura qwen3_5 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card remite a la del modelo upstream) |
| Tipos de cuantizacion | 4-bit affine round-to-nearest (RTN), grupos de 64 pesos; torre de visión y proyección en BF16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT (se incluye Apache 2.0 del modelo base Qwen como LICENSE-Qwen) |
| Formato de pesos | safetensors (3 shards), empaquetado para MLX |

## Arquitectura y entrenamiento

El modelo base OmniDimen-e es un ajuste fino realizado por el equipo OmniDimen sobre Qwen3.8-27B, orientado a tareas relacionadas con emoción. La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con torre de visión y proyección, que procesa entradas de imagen y texto y genera texto. El identificador de arquitectura que aparece en los tags es qwen3_5, lo que sugiere una variante de la familia Qwen3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino.

Esta variante concreta no introduce entrenamiento adicional: es una conversión de pesos a MLX con cuantización RTN de 4 bits y grupos de 64, aplicada únicamente al modelo de lenguaje, mientras que la torre de visión y sus pesos de proyección se mantienen en BF16. El preprocesado visual (archivos sidecar de imagen y vídeo) proviene de Qwen/Qwen3.8-27B en un commit concreto. El checkpoint no contiene pesos de borrador MTP (multi-token prediction), por lo que no se puede usar decodificación especulativa con ese mecanismo. La inferencia de vídeo no formó parte de las comprobaciones locales del autor.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Comprensión de imágenes y texto (image-text-to-text), incluyendo OCR de una sola imagen según las comprobaciones locales.
- Tareas de lectura y comprensión en chino: extracción, ordenación, detección de contradicciones y retención de instrucciones (cuatro tareas completadas en las pruebas locales).
- Tool calling / function calling: dos de tres pruebas simuladas completaron el ciclo; la tercera devolvió una hora de recogida sin invocar la herramienta.
- Enfoque declarado en emoción, según la descripción del modelo base.
- No se declaran capacidades de audio ni de agente multi-paso autónomo más allá del tool calling probado.

## Casos de uso

- OCR y extracción de texto en imágenes: el modelo completó OCR de una sola imagen en las pruebas locales, por lo que puede usarse para digitalizar documentos o capturas en un flujo local sobre Apple silicon.
- Asistente conversacional multilingüe chino-inglés: al soportar ambos idiomas y mantener una ventana de contexto heredada del modelo base, encaja en chatbots de atención al cliente para esos mercados.
- Análisis de sentimiento y matices emocionales: dado el enfoque declarado en emoción del ajuste fino, puede emplearse para clasificar o resumir el tono de reseñas y conversaciones, siempre con validación humana por la falta de benchmarks.
- Verificación de consistencia documental: las pruebas locales de detección de contradicciones y ordenación sugieren uso en revisión de contratos o informes, comparando afirmaciones entre secciones.
- Prototipado en local para desarrolladores con Mac: al ejecutarse con MLX-VLM en un M1 Max, sirve para iterar sobre prompts y flujos multimodales sin depender de la nube.
- Integración en pipelines de agentes con tool calling: útil para asistentes que consultan APIs, aunque el fallo observado en una de tres pruebas obliga a implementar validación y reintentos.
- Evaluación comparativa de cuantización: como caso de estudio de cómo afecta la cuantización RTN de 4 bits a un modelo de 27B en tareas de lectura y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo recoge comprobaciones locales cualitativas en un Apple M1 Max con MLX 0.32.5 y MLX-VLM 0.8.2: generación de texto en chino, OCR de una imagen, cuatro tareas de lectura en chino y dos de tres pruebas de tool calling completadas. El propio autor indica que estas pruebas no establecen paridad con el modelo de precisión completa.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 16,1 GB en disco; en memoria unificada de Apple se necesita al menos esa cifra más el overhead de contexto e imágenes, que crece con la longitud de contexto y las entradas visuales.
- GPU recomendadas: hardware Apple silicon con memoria unificada suficiente; las pruebas se hicieron en un Apple M1 Max. No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: no aplica en el sentido habitual, ya que el formato es MLX y está pensado para Apple silicon; no se declara compatibilidad con CUDA.
- Opciones de despliegue: MLX y MLX-VLM (cliente de referencia), y se menciona su uso en oMLX chat. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OmniDimen-e-4bit-MLX | 27,36B | no disponible | safetensors MLX 4-bit | MIT | Variante cuantizada, sin benchmarks |
| OmniDimen-e (base) | no disponible | no disponible | safetensors | MIT | Modelo de precisión completa del que deriva |
| Qwen3.8-27B | 27B (aproximado por nombre) | no disponible | safetensors | Apache 2.0 | Modelo base de la familia Qwen |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay benchmarks publicados; el rendimiento real frente al modelo de precisión completa es desconocido y el autor no reclama paridad.
- La cuantización de 4 bits puede degradar tareas sensibles, y una de tres pruebas de tool calling falló al no invocar la herramienta.
- El soporte de idiomas declarado se limita a chino e inglés; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluación independiente.
- La inferencia de vídeo no fue probada, pese a que se incluyen archivos sidecar de vídeo.
- El checkpoint no incluye pesos MTP, por lo que no admite decodificación especulativa con ese mecanismo.
- El modelo está empaquetado para MLX; no se declara compatibilidad con ecosistemas CUDA ni con servidores de inferencia convencionales.
- La licencia MIT se declara en la model card, pero conviene revisar el archivo LICENSE-Qwen (Apache 2.0) por las obligaciones que arrastra el modelo base.
- El repositorio no tiene descargas ni validación de la comunidad, lo que aumenta el riesgo de uso en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e-4bit-MLX
- Modelo base OmniDimen-e: https://huggingface.co/OmniDimen/OmniDimen-e
- Commit del modelo base usado en la conversión: https://huggingface.co/OmniDimen/OmniDimen-e/tree/3f0a4d7ac7279723e89ecfab20bf2225f1f11579
- Modelo Qwen de referencia para el preprocesado visual: https://huggingface.co/Qwen/Qwen3.8-27B
- Commit de Qwen usado para los sidecar: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
