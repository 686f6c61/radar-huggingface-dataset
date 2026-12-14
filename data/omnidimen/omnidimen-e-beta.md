# OmniDimen/OmniDimen-e-beta

## Resumen

OmniDimen-e (variante 31B) es un ajuste fino del modelo multimodal google/gemma-4-31b-it, desarrollado por el colectivo OmniDimen y especializado en reconocimiento de emociones y generación de texto con carga emocional. El sufijo "e" hace referencia a *emotion* y a la constante de Euler, según explica el autor en la model card. El modelo se distribuye bajo licencia MIT en formato safetensors BF16 (unos 58 GB en disco, 13 shards) y conserva la ventana de contexto nativa de 262.144 tokens del modelo base.

El modelo está pensado para tareas creativas y conversacionales donde el matiz afectivo es central: análisis literario, escritura poética, acompañamiento conversacional o generación de contenido con tono emocional. Al derivar de Gemma 4, hereda la arquitectura transformer multimodal (texto e imagen) del modelo base, aunque la model card advierte que el ajuste está centrado en emoción y puede rendir peor que el original en tareas generales.

La relevancia actual es doble: por un lado, es un ejemplo de especialización vertical sobre un modelo abierto de gran tamaño; por otro, mantiene la licencia permisiva MIT del ecosistema Gemma, lo que facilita su uso comercial. No obstante, la información pública es escasa (134 descargas, 1 like en el momento de la consulta), no hay benchmarks publicados y el propio autor reconoce riesgo de alucinación en interacciones emocionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Gemma 4), no se detalla variante exacta |
| Parametros totales | 31B (según nombre del modelo y model card; alcance sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 (safetensors); GGUF F16 y Q4_K_M |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 13 shards, ~58 GB); GGUF (F16, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base google/gemma-4-31b-it, por lo que hereda su arquitectura transformer multimodal con módulo de visión (la model card menciona explícitamente el vision projector y la necesidad de torchvision y pillow). No se especifica en la información disponible si Gemma 4 emplea atención lineal, decodificación especulativa u otras innovaciones concretas; la model card solo indica que OmniDimen-e "opera de forma similar a Gemma-4-31B".

No se han publicado detalles sobre el dataset de ajuste fino: no se indica número de tokens, composición del corpus, ni si se emplearon técnicas de RLHF, DPO o SFT. La única pista sobre el proceso es la recomendación de indicar al modelo la identidad del usuario antes de iniciar interacciones emocionales, lo que sugiere un entrenamiento orientado a diálogo personalizado. Tampoco se detalla el proceso de conversión a GGUF ni las herramientas empleadas.

## Capacidades

- Generación de texto creativo y poético con carga emocional, como demuestra el ejemplo de la model card (respuesta a un fragmento literario en chino).
- Reconocimiento y modulación de emociones en el texto de entrada.
- Comprensión de imagen gracias al módulo de visión heredado de Gemma 4 (requiere torchvision y pillow).
- Conversación multi-turno con contexto muy largo (hasta 262.144 tokens).
- Capacidades multilingües limitadas a chino e inglés según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis literario y comentario emocional: el modelo puede recibir un fragmento poético o narrativo y devolver una interpretación centrada en las emociones evocadas, como muestra el ejemplo oficial con un texto en chino. Es adecuado por su ajuste específico en matiz afectivo.
- Escritura creativa y poesía: generación de textos con tono emocional coherente en chino o inglés, útil para autores que buscan borradores con carga afectiva.
- Acompañamiento conversacional: diálogos multi-turno donde el modelo mantiene un registro emocional consistente, aprovechando la ventana de 262.144 tokens para conservar historial extenso.
- Análisis de sentimiento fine-grained: clasificación y descripción de emociones en reseñas, foros o redes sociales, con explicaciones cualitativas más ricas que un clasificador binario.
- Moderación de contenido sensible: detección de carga emocional negativa en textos de usuarios, aunque requiere validación adicional por el riesgo de alucinación.
- Prototipado de asistentes empáticos: base para experimentar con interfaces conversacionales que adaptan su tono al estado emocional del usuario, indicando previamente la identidad del interlocutor para reducir alucinaciones.
- Generación de subtítulos o descripciones con tono emocional para imágenes, aprovechando el módulo de visión heredado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62 GB solo para pesos (31B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto largo.
- VRAM estimada en GGUF Q4_K_M: en torno a 18-20 GB para pesos, más caché KV; viable en GPUs de 24 GB con contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 con contexto completo; RTX 4090 (24 GB) solo con cuantización Q4_K_M y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización GGUF Q4_K_M y ventanas de contexto recortadas; el contexto nativo de 262.144 tokens excede la memoria de estas tarjetas.
- Opciones de despliegue: Transformers (versión main con soporte Gemma 4), llama.cpp, LM Studio, Ollama y PocketPal para GGUF; no se confirma soporte en vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card advierte que varían significativamente entre frameworks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e 31B | 31B | 262.144 | MIT | Emoción y generación afectiva | Hugging Face (safetensors, GGUF) |
| google/gemma-4-31b-it | 31B | 262.144 | Términos Gemma | Propósito general multimodal | Hugging Face |
| Modelos de análisis emocional especializados | no disponible | no disponible | variable | Clasificación de emociones | variable |

La comparación directa con alternativas especializadas en emoción no está disponible en la información proporcionada. Frente al modelo base, OmniDimen-e sacrifica amplitud general por especialización afectiva, según reconoce el propio autor.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo está centrado en emoción y puede no rendir igual de bien que el base en tareas generales.
- Riesgo de alucinación en interacciones emocionales; se recomienda indicar la identidad del usuario al inicio para mitigarlo.
- Idiomas limitados a chino e inglés según metadatos; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada, pero al derivar de Gemma 4 hereda los sesgos del corpus original.
- Uso responsable con contenido sensible: el modelo puede generar respuestas emocionalmente intensas o inapropiadas en contextos de crisis.
- La licencia MIT permite uso comercial, pero conviene verificar la compatibilidad con los términos del modelo base Gemma 4, que pueden imponer restricciones adicionales.
- El alcance de parámetros (31B) no está verificado; el tamaño del repo (62,6 GB) es coherente con BF16 de 31B, pero no debe inferirse VRAM directamente de ese dato.
- No hay benchmarks publicados, por lo que la calidad real frente al base no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e-beta
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Documentación de Transformers serving: https://huggingface.co/docs/transformers/main/serving
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
