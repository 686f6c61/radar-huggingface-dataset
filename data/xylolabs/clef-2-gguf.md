# Xylolabs/clef-2-GGUF

## Resumen

Clef-2 es un modelo multimodal de decisión desarrollado por Cloudflare. No es un modelo generativo al uso: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas para cada pregunta. No genera texto libre ni requiere parseo de salida, lo que elimina una fuente habitual de errores en pipelines de decisión estructurada.

El backbone es Qwen/Qwen4-35B-A3B en BF16, con su codificador visual, y se le añade una cabeza de esquema conjunta (transformer head) que lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas. El repositorio Xylolabs/clef-2-GGUF es una cuantización GGUF del modelo original de Cloudflare, con pesos de aproximadamente 55.518 millones de parámetros totales y un tamaño de repo de 35 GB, pensada para ejecutarse en llama.cpp.

La versión GGUF incluye una cuantización X4_K_M (Q4_K_M) con métricas KL frente al modelo original y una suite de decisión de 75 registros en inglés, chino y coreano. Es relevante para quienes necesitan clasificación y decisión estructurada de bajo coste computacional, con soporte multimodal, sin depender de generación autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer multimodal (Qwen/Qwen4-35B-A3B) con cabeza de esquema conjunta basada en transformer |
| Parametros totales | 55.518.065.792 |
| Parametros activos | No disponible en la informacion proporcionada (el backbone Qwen4-35B-A3B es de arquitectura MoE, pero no se detallan los activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (Xylolabs); el modelo original se distribuye en BF16 |
| Idiomas soportados | No disponible oficialmente; la suite de decisión cubre ingles, chino y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors (modelo original Cloudflare/clef-2) |

## Arquitectura y entrenamiento

Clef-2 combina un backbone multimodal Qwen/Qwen4-35B-A3B (incluyendo su codificador de visión) con una cabeza de esquema conjunta implementada como transformer head. Esta cabeza consume los estados ocultos finales de todos los tokens y los embeddings de salida del backbone, y produce un logit por opción permitida para cada pregunta del esquema. Las probabilidades se obtienen aplicando softmax por pregunta. El modelo no genera texto libre: la salida es directamente la distribución sobre opciones, lo que permite decisiones tipadas (`choice`, `score`, `noul`).

El repositorio GGUF mantiene separados los proyectores de visión y la cabeza de decisión original en BF16 respecto de los pesos cuantizados del backbone. La cuantización X4_K_M reporta métricas de divergencia KL frente al modelo original: Wiki KL 0,085686, Chat KL 0,091158, Held KL 0,088593, Mean KL 0,088479 y Decision KL 0,015594, con un 95,06 % de coincidencia en la opción top y 77/81 decisiones correctas en la suite de evaluación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión estructurada sobre esquemas de preguntas tipadas (`choice`, `score`, `noul`), devolviendo probabilidades por opción en un único forward pass.
- Procesamiento de estados multimodales: texto, JSON, imágenes (PIL) y vídeo (arrays de frames).
- Puntuación conjunta de múltiples preguntas relacionadas dentro de un mismo esquema.
- Interfaz Python (`joint_schema_model.py`) con funciones `encode_record`, `collate_records`, `load_release_model` y `systemone`.
- Compatibilidad con la API Jev/SystemOne (`POST /v1/systemone`), que devuelve `model`, `answers` y `usage`.
- Soporte de lotes mixtos: registros solo de texto y registros con contenido visual pueden compartirse en un mismo batch.
- No soporta generación de texto libre ni tool calling ni razonamiento multi-paso autónomo; su función es exclusivamente de decisión/clasificación.
- Cobertura lingüística verificada en la suite de decisión: inglés, chino y coreano.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket como `state` y un esquema con preguntas `choice` (departamento), `score` (urgencia) y `noul` (¿hay caída de servicio?), y devuelve probabilidades por opción en un único paso, sin parseo de texto generado.
- Enrutamiento de facturas y documentos financieros: con el JSON de la factura como estado, se pueden evaluar simultáneamente preguntas como estado de pago, importe superior a un umbral o moneda, aprovechando la puntuación conjunta de la cabeza de esquema.
- Revisión de documentos con imagen: pasar una imagen de recibo o formulario junto con preguntas `noul` (por ejemplo, si el total es legible) permite automatizar controles de calidad documental sin OCR intermedio ni generación de texto.
- Moderación y triaje de contenido: clasificar mensajes en categorías predefinidas con niveles de confianza explícitos, útil cuando se requiere trazabilidad de probabilidades en lugar de una respuesta textual.
- Análisis de vídeo para control de calidad: usar arrays de frames como entrada y esquemas de preguntas tipadas para detectar condiciones concretas en el material audiovisual.
- Integración en pipelines de decisión con API SystemOne: desplegar el modelo detrás de `POST /v1/systemone` para que sistemas externos envíen estado y esquema y reciban respuestas estructuradas con confianza y probabilidades por opción.
- Evaluación de riesgo en flujos de onboarding: combinar estado JSON con preguntas `score` para asignar niveles de riesgo de forma consistente y auditable.

## Benchmarks y rendimiento

La model card del repositorio GGUF reporta métricas de fidelidad de la cuantización frente al modelo original, no benchmarks estándar de tareas:

| Metrica | Valor (Xylolabs Q4_K_M) |
|---|---|
| Tamano | 32,898 GB |
| Wiki KL | 0,085686 |
| Chat KL | 0,091158 |
| Held KL | 0,088593 |
| Mean KL | 0,088479 |
| Decision KL | 0,015594 |
| Same top option | 95,06 % |
| Mean prob gap | 0,008053 |
| Correct decisions | 77/81 |

La suite de decisión cubre 75 registros en inglés, chino y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte que las puntuaciones de replay no constituyen una medición de calidad multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 32,898 GB, por lo que se necesita al menos ~33-36 GB de VRAM para cargar los pesos cuantizados del backbone; a ello hay que sumar los proyectores de visión y la cabeza de decisión en BF16, que se distribuyen como archivos separados.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU en consumer (por ejemplo, dos RTX 4090 de 24 GB) para el backbone cuantizado; el modelo original en BF16 (55.518 millones de parámetros) requiere bastante más memoria.
- No cabe en una única GPU consumer de 24 GB con la cuantización Q4_K_M completa; sí podría caber en GPUs de 48 GB o superiores.
- Opciones de despliegue: llama.cpp para la versión GGUF; el modelo original usa Python con `joint_schema_model.py` y PyTorch (`device="cuda"`), con opción `offload_ngram_to_cpu=True`. El soporte de SGLang está anunciado como "coming soon". No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 (Cloudflare, BF16) | 55.518 millones | No disponible | Decisión multimodal con esquema tipado | Apache-2.0 | Hugging Face (Cloudflare/clef-2) |
| Clef-2 GGUF (Xylolabs, Q4_K_M) | 55.518 millones | No disponible | Decisión multimodal cuantizada para llama.cpp | Apache-2.0 | Hugging Face (Xylolabs/clef-2-GGUF) |
| Clef (Cloudflare) | No disponible | No disponible | Decisión multimodal, versión anterior | No disponible | Hugging Face (Cloudflare/clef) |

No se dispone de datos de benchmarks comparativos con modelos de decisión alternativos en la información proporcionada. La comparativa se limita a las variantes de la propia familia Clef.

## Limitaciones y advertencias

- El modelo no genera texto libre ni realiza tool calling; cualquier caso de uso que requiera generación o razonamiento multi-paso queda fuera de su alcance.
- Las métricas de replay de la cuantización no miden calidad multimodal; la model card lo advierte explícitamente.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en el sentido generativo (el modelo no genera texto), ni sobre el rendimiento fuera de los idiomas cubiertos por la suite (inglés, chino, coreano).
- La longitud de contexto no está documentada, lo que impide planificar despliegues con estados muy largos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; conviene revisar los términos completos del archivo LICENSE.
- El soporte de SGLang está anunciado pero no disponible; el despliegue en producción debe apoyarse en llama.cpp o en el runtime Python incluido.
- La cabeza de decisión y los proyectores de visión se distribuyen como archivos separados en BF16; hay que gestionar su carga junto con los pesos cuantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revisión concreta de pesos referenciada: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Modelo Clef (versión anterior): https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información proporcionada
