# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4, entrenado específicamente para comprensión de texto e imágenes médicas. Esta ficha corresponde a la versión cuantizada a GGUF publicada por Xylolabs, optimizada para su uso con llama.cpp en entornos de recursos limitados. El modelo base tiene aproximadamente 7.518 millones de parámetros totales según los metadatos del Hub, aunque Google lo describe como un modelo compacto de "4B efectivos" orientado a despliegues en edge, móvil y desarrollo local.

La relevancia de esta ficha radica en que ofrece cuantizaciones de precisión mixta (desde IQ2_M hasta Q8_K_XL) con métricas de degradación medidas frente al modelo BF16 original, lo que permite a desarrolladores e investigadores elegir el equilibrio entre tamaño en disco y fidelidad de salida para aplicaciones clínicas. El modelo soporta una ventana de contexto de hasta 128K tokens y está disponible bajo la licencia Health AI Developer Foundations (HAI-DEF) de Google, con restricciones específicas para uso comercial en el ámbito sanitario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso, sin modificaciones arquitectónicas) |
| Parámetros totales | 7.518.069.290 (metadatos Hub); descrito por Google como 4B efectivos |
| Parámetros activos | No aplica (variante densa; existe una variante MoE 26B/A4B separada) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantización | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyectores de visión mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj para el codificador visual |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en su variante E4B densa, un transformer decoder-only sin modificaciones estructurales respecto al modelo base de Gemma 4. Se trata de un modelo multimodal de tipo image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje. La variante E4B está diseñada para despliegues en dispositivos de borde, móviles y entornos de desarrollo local, con una ventana de contexto de hasta 128K tokens.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset médico y el uso de técnicas de alineación como RLHF o DPO no están disponibles en la información proporcionada. La cuantización GGUF de Xylolabs emplea OBS/GPTQ con una matriz de importancia (imatrix), manteniendo las puertas de entrada por capa y las proyecciones en BF16 para preservar la precisión en las capas más sensibles. Google describe MedGemma 2 como un paso de "pregunta-respuesta multimodal pasiva" a "modelos capaces de razonamiento" orientados a flujos de trabajo clínicos reales.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imágenes médicas (image-text-to-text) mediante el codificador visual incluido en los archivos mmproj.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la descripción de Google.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de ventana de contexto larga (hasta 128K tokens) para historiales clínicos extensos.
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agentes en la documentación proporcionada.
- No se dispone de información sobre capacidades multilingües específicas.

## Casos de uso

- Asistente de triaje clínico en entornos con recursos limitados: el modelo puede procesar descripciones textuales de síntomas e imágenes médicas en un dispositivo de borde gracias a su tamaño compacto (4B efectivos) y su ventana de 128K tokens para incluir historiales completos.
- Análisis de imágenes médicas en consultas locales: con los proyectores mmproj incluidos, el modelo puede interpretar radiografías, ecografías u otras imágenes junto con preguntas en texto, sin necesidad de enviar datos a la nube.
- Documentación clínica asistida: generación y resumen de notas médicas a partir de conversaciones o informes extensos, aprovechando el contexto de 128K tokens para mantener coherencia en documentos largos.
- Educación médica y formación: el modelo puede responder preguntas sobre casos clínicos con soporte de imágenes, útil en plataformas de aprendizaje donde se requiere inferencia local y privada.
- Investigación en salud digital: evaluación de modelos médicos en entornos controlados con cuantizaciones que permiten ejecutar el modelo en GPUs de consumo (desde IQ2_M de 3.5 GB hasta Q8_K_XL de 8.6 GB).
- Integración en pipelines de llama.cpp: despliegue en servidores on-premise de hospitales o clínicas mediante llama.cpp, con la posibilidad de elegir la cuantización según el presupuesto de VRAM y los requisitos de fidelidad.
- Prototipado de aplicaciones sanitarias en móvil: la variante E4B está explícitamente diseñada para despliegues en móvil y edge, lo que permite prototipar asistentes médicos sin infraestructura cloud.

## Benchmarks y rendimiento

Los benchmarks publicados por Xylolabs miden la fidelidad de cada cuantización frente al modelo BF16 original en NVIDIA H200 con llama.cpp (`-ngl 99`), usando WikiText-2, chat y texto reservado (held-out). Se reportan divergencia KL y acuerdo Top-1.

| Cuantización | Tamaño (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3.528 | 0.048707 | 91.34% | 0.032417 | 93.60% | 0.041451 | 92.78% | 5/7 |
| Q2_K_XL | 3.700 | 0.041587 | 92.01% | 0.027424 | 93.91% | 0.037661 | 93.05% | 5/7 |
| IQ3_XXS | 3.740 | 0.040546 | 92.18% | 0.027067 | 93.95% | 0.036624 | 93.01% | 5/7 |
| Q3_K_XL | 4.571 | 0.014728 | 95.13% | 0.010189 | 96.72% | 0.014604 | 95.71% | 5/7 |
| Q4_K_XL | 5.109 | 0.007215 | 96.58% | 0.004763 | 97.41% | 0.006536 | 96.98% | 5/7 |
| Q5_K_XL | 6.639 | 0.002097 | 98.24% | 0.001183 | 98.73% | 0.001839 | 98.39% | 5/7 |
| Q6_K_XL | 7.360 | 0.001316 | 98.46% | 0.000845 | 98.99% | 0.001069 | 98.66% | 5/7 |
| Q8_K_XL | 8.601 | 0.001123 | 98.74% | 0.000634 | 99.13% | 0.000857 | 99.03% | 5/7 |

No se han publicado resultados de benchmarks clínicos estándar (MMLU, MedQA, HumanEval, etc.) en la información disponible. Las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al BF16, no el rendimiento clínico absoluto del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 3.5 GB (IQ2_M) y 8.6 GB (Q8_K_XL) solo para los pesos; hay que añadir el proyector visual (mmproj-BF16 o mmproj-Q8_0), la caché KV para el contexto (hasta 128K tokens) y overhead de llama.cpp.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), A100, H100 para servidores; RTX 4090, RTX 3090 para estaciones de trabajo.
- Cabe en GPU de consumo: sí, las cuantizaciones IQ2_M a Q4_K_XL caben en GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070); Q5_K_XL y superiores requieren 12-16 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el Hub indica `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Las mediciones del autor se realizaron en H200 con `-ngl 99`, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (esta ficha, GGUF) | 7.518M totales (4B efectivos) | 128K | Texto + imagen | HAI-DEF | Hugging Face (Xylolabs) |
| MedGemma 2 26B MoE (A4B) | 26B totales (~4B activos) | 256K | Texto + imagen | HAI-DEF | Hugging Face (Google) |
| MedGemma 1.5 | No disponible | No disponible | Texto + imagen | HAI-DEF | Hugging Face (Google) |
| MedGemma 1 | No disponible | No disponible | Texto + imagen | HAI-DEF | Hugging Face (Google) |

La comparativa se limita a la familia MedGemma porque no se dispone de datos de modelos externos comparables en la información proporcionada. La variante 26B MoE ofrece mayor contexto (256K) y está orientada a servidores on-premise, mientras que la E4B aquí presentada prioriza despliegue en edge y móvil.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo médico entrenado por Google, cabe esperar sesgos derivados de los datos clínicos de entrenamiento, pero no se detallan.
- Riesgo de alucinación: no se cuantifica en la documentación disponible; en aplicaciones clínicas debe asumirse riesgo de generación de contenido incorrecto y requerir validación humana.
- Limitaciones de contexto o idioma: la ventana de 128K tokens es amplia, pero los idiomas soportados no están especificados; no se garantiza cobertura multilingüe.
- Restricciones de licencia: la licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone condiciones específicas para uso comercial en salud; es obligatorio revisar los términos antes de desplegar en producción.
- Caveats para producción: las métricas publicadas miden fidelidad de cuantización frente a BF16, no calidad clínica; las cuantizaciones de 2-3 bits (IQ2_M, Q2_K_XL, IQ3_XXS) muestran un acuerdo Top-1 de ~91-94%, lo que puede ser insuficiente en tareas clínicas sensibles. Se recomienda Q4_K_XL o superior para aplicaciones médicas reales.
- El modelo no sustituye el juicio clínico profesional; cualquier uso en diagnóstico o tratamiento requiere supervisión médica y cumplimiento normativo local.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
