# netprojects/Inkling-2-Mini-hermes-adapted-GGUF

## Resumen

Inkling-2-Mini-hermes-adapted-GGUF es una cuantización en formato GGUF del modelo multimodal Inkling 2 Mini en su variante adaptada con Hermes, publicada por el usuario netprojects. El modelo base es harness-hub/Inkling-2-Mini-hermes-adapted, un merge de un LoRA Hermes sobre Inkling 2 Mini, y esta versión concreta ofrece tres cuantizaciones (Q3_K_M, Q4_K_M y Q5_K_M) listas para su uso con llama.cpp mediante el binario llama-mtmd-cli. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa tanto texto como imágenes.

El modelo cuenta con 26.070.385.152 parámetros (aproximadamente 26.000 millones) según los datos de safetensors del repositorio, y el repositorio GGUF ocupa 51,7 GB en total, incluyendo las tres variantes cuantizadas y el proyector visual BF16. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales más allá de la atribución indicada en los ficheros LICENSE y NOTICE.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 26B en hardware de consumo mediante cuantización Q4_K_M, con soporte para inferencia multimodal a través de llama.cpp. No obstante, el autor advierte explícitamente que las capacidades de tool calling en GGUF, el rendimiento en contexto largo y los benchmarks de agente del modelo original no han sido validados en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; transformer presumiblemente, no confirmado) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M (GGUF); proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual mmproj en BF16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que implica una arquitectura multimodal con un codificador visual y un proyector que alimenta el modelo de lenguaje. El proyector visual se distribuye como fichero separado en BF16 (mmproj-Inkling-2-Mini-BF16.gguf) y se mantiene sin cambios respecto al repositorio original ggml-org/Inkling-2-Mini-GGUF.

El proceso de creación de esta versión concreta es el siguiente: se parte de un merge de un LoRA Hermes sobre Inkling 2 Mini (realizado por harness-hub), se cuantiza a Q8_0, y netprojects realiza una recuantización desde ese Q8_0 a Q3_K_M, Q4_K_M y Q5_K_M. Es importante señalar que no se trata de una cuantización directa desde BF16, sino de una recuantización desde Q8_0, lo que puede introducir una pérdida adicional de precisión respecto a una cuantización directa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional: el modelo está adaptado con Hermes, lo que sugiere un ajuste orientado a instrucciones y diálogo.
- Procesamiento de imágenes: pipeline image-text-to-text confirmado; el autor verificó localmente la descripción de una imagen de prueba con colores y formas correctos.
- Inferencia multimodal mediante llama.cpp: requiere el binario llama-mtmd-cli y el fichero mmproj BF16.
- Tool calling: no validado en formato GGUF según el autor; el modelo base podría soportarlo, pero no hay confirmación.
- Razonamiento multi-step y agentes: no validado; el autor indica que los benchmarks de agente del modelo original no se han comprobado en esta cuantización.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Contexto largo: no validado en esta cuantización.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede procesar imágenes junto con prompts de texto para generar descripciones, identificar objetos, colores y formas. Es adecuado para entornos sin conexión o con requisitos de privacidad, ejecutándose con llama-mtmd-cli y el proyector visual BF16.
- Asistente conversacional multimodal en estación de trabajo: con 26B parámetros en Q4_K_M, cabe en GPUs de consumo de gama alta (24 GB VRAM o más) y permite mantener conversaciones multi-turno con entrada de imágenes, útil para prototipado de aplicaciones de visión-lenguaje.
- Procesamiento de documentos con imágenes: extracción de información de capturas, diagramas o formularios escaneados combinando el entendimiento visual con la generación de texto del modelo.
- Evaluación y experimentación con modelos multimodales: investigadores que necesiten probar un modelo de 26B con capacidades de visión en hardware asequible pueden usar las variantes Q3_K_M (más compacta) o Q4_K_M (equilibrada) para comparar calidad frente a precisión.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft o de uso limitado, siempre que se respete la atribución indicada en LICENSE y NOTICE.
- Generación de código asistida por imágenes: el modelo puede recibir capturas de pantalla de código o diagramas de arquitectura y generar explicaciones o fragmentos de código, aunque el soporte de tool calling no está validado en esta cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el rendimiento en contexto largo, el tool calling en GGUF y los benchmarks de agente del modelo original no han sido validados. La única verificación reportada es una prueba local de inferencia multimodal con una imagen de prueba, en la que el modelo devolvió correctamente los colores y formas, tanto en Q4_K_M como en Q5_K_M y Q3_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: para Q4_K_M, aproximadamente 15-17 GB (26B parámetros a ~4,5 bits por peso más overhead); para Q5_K_M, aproximadamente 18-20 GB; para Q3_K_M, aproximadamente 11-13 GB. Estas estimaciones son orientativas y no están confirmadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; GPUs con 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q3_K_M. Para Q5_K_M con contexto largo, se recomienda 24 GB o más.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB para Q4_K_M y en GPUs de 16 GB para Q3_K_M, según estimaciones.
- Opciones de despliegue: llama.cpp con el binario llama-mtmd-cli (build 12774 verificado por el autor) y flag --jinja para aplicar la plantilla de chat. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted-GGUF (este) | ~26B | no disponible | Apache-2.0 | GGUF (Q3/Q4/Q5) | Multimodal, recuantizado desde Q8_0 |
| harness-hub/Inkling-2-Mini-hermes-adapted-GGUF | ~26B | no disponible | Apache-2.0 | GGUF Q8_0 | Versión de mayor precisión, upstream |
| ggml-org/Inkling-2-Mini-GGUF | ~26B | no disponible | no disponible | GGUF | Modelo original sin adaptación Hermes |

No se dispone de información sobre otros modelos multimodales de tamaño similar (como Qwen2-VL-27B o similares) en la documentación proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización es una recuantización desde Q8_0, no desde BF16, lo que puede acumular pérdida de precisión adicional respecto a una cuantización directa.
- El tool calling en formato GGUF no ha sido validado; no se recomienda su uso en producción para function calling sin pruebas previas.
- El rendimiento en contexto largo no ha sido validado; no se conoce la longitud de contexto efectiva del modelo.
- Los benchmarks de agente del modelo original no se han comprobado en esta cuantización.
- No se especifican los idiomas soportados; el rendimiento en castellano u otros idiomas distintos del inglés es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para esta cuantización.
- Sesgos conocidos: no disponibles; no se ha publicado información sobre sesgos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar LICENSE y NOTICE para la atribución y modificaciones requeridas.
- Requiere una build reciente de llama.cpp compatible con Inkling (verificada con build 12774) y el flag --jinja para la plantilla de chat; versiones antiguas pueden no funcionar.
- El proyector visual debe ser el fichero mmproj-Inkling-2-Mini-BF16.gguf del repositorio ggml-org; no se incluye en el repositorio de netprojects como fichero separado descargable de forma independiente según la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-GGUF
- Modelo base (merge Q8_0): https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted-GGUF
- Modelo original (proyector visual BF16): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio llama.cpp: no disponible en la información proporcionada
