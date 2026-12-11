# vogel61/medgemma-2-26B-A4B-it-oQ8e-mtp

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de tipo image-text-to-text desarrollado por Google dentro de la colección MedGemma, orientada a aplicaciones de IA sanitaria. Se construye sobre la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con mezcla de expertos (MoE) de 25,2B parámetros totales y aproximadamente 3,8B parámetros activos por token, lo que permite un despliegue relativamente contenido en servidores on-premise hospitalarios o nubes privadas.

La versión publicada bajo el identificador `vogel61/medgemma-2-26B-A4B-it-oQ8e-mtp` es una cuantización de 8 bits (etiqueta `8-bit`, sufijo oQ8e) del checkpoint instruction-tuned oficial, con pesos en safetensors y un total real de 26.225.647.442 parámetros según los tensores del repositorio. El modelo acepta texto e imágenes (incluidas volúmenes y vídeo) y produce únicamente texto.

Su relevancia actual radica en que traslada MedGemma de la respuesta pasiva a la capacidad de razonamiento clínico y uso de herramientas, con una ventana de contexto validada de 128K tokens (la model card oficial del 26B menciona soporte de hasta 256K en la descripción general, aunque la tabla de especificaciones valida 128K para ambos tamaños). Está pensado para flujos de trabajo clínicos reales: historiales FHIR, radiología 2D/3D, histopatología, oftalmología y dermatología.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts |
| Parámetros totales | 25,2B según model card; 26.225.647.442 según safetensors del repo |
| Parámetros activos | ~3,8B por token (8 activos / 128 totales + 1 compartido) |
| Longitud de contexto | 128K validados (hasta 256K según descripción general de la model card) |
| Tipos de cuantización | 8-bit (esta variante oQ8e); el checkpoint base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gemma 4 sin cambios: transformer decoder-only con atención local/global en proporción 5 a 1, ventana deslizante de 1.024 tokens, codificación posicional p-RoPE con p = 0,25 en capas de atención global y RoPE estándar en las locales (frecuencias de 1M y 10k respectivamente). Cuenta con 30 capas, vocabulario de 262K tokens y un encoder visual nativo de Gemma 4 de aproximadamente 550M parámetros; a diferencia de MedGemma 1 y 1.5, no se usa un encoder MedSigLIP ni preentrenamiento médico adicional del encoder visual.

El post-entrenamiento parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron RLHF o DPO de forma explícita. La variante publicada aquí es una cuantización de 8 bits del checkpoint instruction-tuned, sin información adicional sobre el proceso de cuantización en la información disponible.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico multimodal.
- Comprensión de imágenes médicas 2D, volúmenes 3D y vídeo (radiología, histopatología, oftalmología, dermatología).
- Procesamiento de documentos médicos e historiales EHR en formato FHIR.
- Razonamiento multi-paso y uso de herramientas (agentic tool use) según la evaluación reportada por el autor.
- Capacidades de grounding sobre imágenes y texto.
- Manejo de contexto largo para historiales clínicos extensos (128K tokens validados).
- Salida exclusivamente textual.
- No dispone de entrada de audio (solo la variante 4B E4B la soporta).

## Casos de uso

- Asistencia radiológica: el modelo puede analizar imágenes 2D y volúmenes 3D para generar informes estructurados o resúmenes de hallazgos, aprovechando el encoder visual nativo de Gemma 4 y su contexto de 128K para incorporar historial previo del paciente.
- Revisión de historiales clínicos largos: con 128K tokens de contexto validado, puede procesar múltiples encuentros EHR en formato FHIR y responder preguntas de seguimiento sobre evolución, medicación o alergias.
- Soporte a la decisión clínica con razonamiento multi-paso: adecuado para pipelines agénticos donde el modelo consulta herramientas externas (calculadoras clínicas, bases de datos de fármacos) antes de emitir una recomendación.
- Análisis de histopatología y dermatología: clasificación y descripción de imágenes de tejidos o lesiones cutáneas como paso previo a la revisión por especialista.
- Documentación médica automatizada: generación de resúmenes de alta, notas clínicas o informes a partir de texto e imágenes asociadas, con contexto suficiente para mantener coherencia entre secciones.
- Despliegue on-premise hospitalario: al tener solo ~3,8B parámetros activos, puede servirse en servidores privados con requisitos de VRAM moderados, cumpliendo requisitos de residencia de datos sanitarios.
- Investigación clínica: extracción estructurada de variables desde informes y estudios de imagen para cohortes retrospectivas.

## Benchmarks y rendimiento

La model card indica que MedGemma 2 fue evaluado en tareas de clasificación multimodal, uso agéntico de herramientas, grounding, contexto largo sobre EHR y tareas textuales, pero no se han publicado los resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 8 bits: aproximadamente 26-28 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda planificar al menos 32-40 GB para contexto moderado y bastante más para contextos cercanos a 128K.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para despliegue en producción con contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) no es suficiente para cargar los pesos en 8 bits sin offloading; sería necesario cuantizar a 4 bits (no incluido en este repo) o usar offloading a CPU/RAM, con la consiguiente penalización de latencia.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para serving con MoE, llama.cpp/Ollama si se generan cuantizaciones GGUF a partir del checkpoint base.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con ~3,8B activos, el throughput esperado es superior al de un denso de 25B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) | 25,2B | ~3,8B | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~8B | 4,5B efectivos | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 1.5 | No disponible en esta información | No disponible | No disponible | HAI-DEF | Hugging Face |
| Gemma 4 26B MoE (base) | 25,2B | ~3,8B | No disponible | Términos Gemma | gemma.ai |

La comparación con modelos médicos multimodales de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de uso sanitario: no está destinado a diagnóstico o decisión clínica autónoma; requiere validación y supervisión por profesionales.
- Riesgo de alucinación en contenido médico, especialmente en informes generados o respuestas sin grounding explícito.
- Sesgos potenciales derivados de los datos de entrenamiento (poblaciones, equipos de imagen, idiomas), no cuantificados en la información disponible.
- Idiomas soportados no especificados; el rendimiento fuera del inglés podría degradarse.
- Licencia HAI-DEF con términos específicos para uso comercial y sanitario; es imprescindible revisar las condiciones antes de desplegar en producción.
- Esta variante es una cuantización de 8 bits no oficial (autor `vogel61`), no el checkpoint original de Google; puede presentar degradación respecto al modelo en precisión completa.
- El modelo solo emite texto; no genera imágenes ni audio.
- La ventana de contexto validada es 128K, aunque la descripción general mencione 256K; conviene planificar con el valor validado.
- No se han publicado métricas de benchmarks en esta ficha, por lo que la evaluación comparativa debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/vogel61/medgemma-2-26B-A4B-it-oQ8e-mtp
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Publicación clave: Sellergren, Andrew, et al. "An open vision-language model for diverse medical applications." Nature Medicine (2026).
