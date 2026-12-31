# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B-it es un modelo multimodal de Google, ajustado específicamente para comprensión de texto e imagen en el ámbito médico, y que forma parte de la familia MedGemma 2 (junto a la variante MoE A4B de 26B). Construido sobre la arquitectura Gemma 4 sin modificaciones estructurales en la base, incorpora capacidades de razonamiento y está pensado para flujos clínicos reales en entornos de servidor y recursos limitados. El E4B es la variante de 4B efectivos orientada a inferencia en hardware modesto.

Esta ficha cubre la distribución cuantizada publicada por Xylolabs, `Xylolabs/medgemma-2-E4B-it-GGUF`, creada en diciembre de 2026 con 25.400 descargas. Los pesos han sido convertidos a GGUF mediante cuantización OBS/GPTQ con imatrix, manteniendo en BF16 las puertas de entrada y proyecciones por capa, e incluyen proyectores de visión `mmproj` en BF16 y Q8_0. El resultado es un paquete listo para `llama.cpp` con ventana de contexto de 64K y consumo ajustable desde ~8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), sin modificación estructural en la base |
| Parametros totales | 7.518.069.290 (metadatos Hub) |
| Parametros activos | No disponible (la variante E4B no es MoE) |
| Longitud de contexto | 64K (configuración documentada en `llama-server -c 32768`; ampliable) |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; mmproj BF16 y Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Health AI Developer Foundations (HAI-DEF Terms of Use, Google) |
| Formato de pesos | GGUF |

Tamaño del repositorio completo: 44,8 GB. Tamaño por cuantización: de 3,53 GB (IQ2_M) a 8,60 GB (Q8_K_XL).

## Arquitectura y entrenamiento

MedGemma 2 se construye sobre Gemma 4 como base sin modificaciones arquitectónicas. Es un transformer multimodal (pipeline `image-text-to-text`) ajustado para razonamiento clínico y comprensión de texto e imagen médica. La variante E4B tiene 4B efectivos y no es Mixture-of-Experts; la A4B de 26B es la que introduce MoE. Según la documentación de Google, el entrenamiento incorpora feedback clínico y de desarrolladores y se orienta a razonamiento activo en lugar de mera respuesta multimodal ("de QA multimodal pasivo a modelos con razonamiento").

La cuantización de Xylolabs aplica OBS/GPTQ ponderado con imatrix para reducir el error de reconstrucción, y conserva en BF16 las puertas de entrada y proyecciones por capa. La evaluación publicada por Xylolabs mide KL divergencia y Top-1 frente a BF16 sobre WikiText-2, chat y texto reservado en un H200 con `llama.cpp -ngl 99`. Los datos concretos de composición del dataset, número de tokens y método de alineación (RLHF/DPO/RL) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento clínico orientado a flujos médicos.
- Comprensión de imagen junto con texto (radioterapia visual-texto, descripción de imagen histológica/radiológica) mediante proyectores `mmproj`.
- Capacidad de razonamiento multi-paso (modo "reasoning-capable" según la documentación de MedGemma 2).
- Conversacional multi-turno con etiquetas think cuando el modelo las emite.
- No se documenta soporte explícito de tool calling ni de función calling en la información disponible.
- Idiomas soportados: no disponibles.
- Compatible con `llama.cpp` y servidor compatible con endpoints (`endpoints_compatible` en metadatos).

## Casos de uso

- Triage de imagen médica en entorno local: cargar `Q4_K_XL` (5,1 GB) en una GPU de 8 GB y ejecutar `llama-server -hf ... -c 32768` para clasificar y describir imágenes de radiología en un servicio interno sin dependencia de la nube.
- Asistente clínico de consulta interactiva: usar el contexto de 64K para mantener historiales largos de paciente y preguntas multimodales sobre informes y estudios.
- Catalogación y etiquetado de patología digital: proyectores `mmproj-Q8_0` sobre recortes de histología para generar descripciones estructuradas que alimenten índices de búsqueda.
- Investigación en NLP médico: trabajo offline con cuantizaciones de 3,5–4,6 GB (IQ2_M a Q3_K_XL) en portátiles o estaciones con RTX 4060/4090 para prototipado de pipelines de razonamiento.
- Generación de resúmenes estructurados de informes: aprovechando las cuantizaciones altas (Q6_K_XL/Q8_K_XL) con KL bajo (≈0,0006–0,0013 en chat) para mantener fidelidad a BF16 en tareas de resumen.
- Despliegue en clústeres con H200/H100: usar `-ngl 99` y Q8_K_XL (8,6 GB) para máxima fidelidad, integrándose en servicios con API compatible con endpoints.
- Evaluación de pipelines de razonamiento clínico en investigación: comparar cuantizaciones con las métricas de KL/Top-1 publicadas para elegir el compromiso calidad/memoria.

## Benchmarks y rendimiento

Tabla publicada por Xylolabs (H200, `llama.cpp -ngl 99`, frente a BF16):

| Cuantizacion | Tamano (GB) | En GPU (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 2,609 | 0,048707 | 91,34% | 0,032417 | 93,60% | 0,041451 | 92,78% |
| Q2_K_XL | 3,700 | 2,781 | 0,041587 | 92,01% | 0,027424 | 93,91% | 0,037661 | 93,05% |
| IQ3_XXS | 3,740 | 2,822 | 0,040546 | 92,18% | 0,027067 | 93,95% | 0,036624 | 93,01% |
| Q3_K_XL | 4,571 | 3,344 | 0,014728 | 95,13% | 0,010189 | 96,72% | 0,014604 | 95,71% |
| Q4_K_XL | 5,109 | 3,596 | 0,007215 | 96,58% | 0,004763 | 97,41% | 0,006536 | 96,98% |
| Q5_K_XL | 6,639 | 4,685 | 0,002097 | 98,24% | 0,001183 | 98,73% | 0,001839 | 98,39% |
| Q6_K_XL | 7,360 | 5,032 | 0,001316 | 98,46% | 0,000845 | 98,99% | 0,001069 | 98,66% |
| Q8_K_XL | 8,601 | 5,591 | 0,001123 | 98,74% | 0,000634 | 99,13% | 0,000857 | 99,03% |

No se han publicado resultados de benchmarks clínicos estándar (MMLU, MedQA, HumanEval, GSM8K) en la información disponible; solo se reportan métricas de fidelidad a BF16 de la cuantización.

## Requisitos de hardware

- VRAM estimada: 8 GB de sistema para `Q4_K_XL` (5,1 GB de archivo) con 64K de contexto; 12 GB o más para `Q8_K_XL` (8,6 GB). El cálculo incluye caché KV, proyector de imagen y 1 GB de buffers.
- GPU recomendadas: NVIDIA H200/H100 para fidelidad máxima; RTX 4090/3090 caben sin problema; RTX 4060 8 GB soporta Q4_K_XL.
- Cabe en GPU de consumo: sí, desde 8 GB (usando Q4_K_XL)
- Despliegue: `llama.cpp` (requiere build b13681 o posterior) mediante `llama-server -hf Xylolabs/medgemma-2-E4B-it-GGUF:Q4_K_XL -c 32768`; también compatible con Ollama y endpoints OpenAI-compatible.
- Memoria en GPU por cuantización "on the card" (sin contexto): 2,6 GB (IQ2_M) a 5,6 GB (Q8_K_XL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (GGUF, este) | 7,5B totales (4B E4B) | 64K | KL/top-1 publicados vs BF16 | HAI-DEF (uso restringido) | HF + llama.cpp |
| MedGemma 2 A4B-it | 26B MoE | No disponible | No disponible | HAI-DEF | HF (Google) |
| MedGemma 1.5 | No disponible | No disponible | Documentación histórica | HAI-DEF | HF (Google) |
| MedGemma 1 | No disponible | No disponible | Documentación histórica | HAI-DEF | HF (Google) |

Comparar con modelos de propósito general de 4B (p. ej. Gemma 4 base) no es directo porque MedGemma 2 está ajustado para texto e imagen médica.

## Limitaciones y advertencias

- Licencia HAI-DEF (Health AI Developer Foundations Terms of Use): no es de código abierto permisivo; la Sección 3.2 y la Prohibited Use Policy aplican a todo uso y redistribución. Verificar el uso comercial permitido antes de producción.
- Modelo clínico: no sustituye juicio profesional; riesgo de alucinación en diagnósticos, dosis o tratamientos. Requiere validación clínica externa.
- Sesgos médicos y demográficos: no documentados en la información disponible; asumir riesgo de sesgo en datasets médicos.
- Idiomas soportados no disponibles; el rendimiento fuera de inglés o idiomas de entrenamiento no está garantizado.
- En cuantizaciones bajas (IQ2_M, Q2_K_XL) la fidelidad a BF16 cae (Wiki Top-1 ~91–92%); usar Q4_K_XL o superior para tareas clínicas sensibles.
- Los archivos GGUF de Xylolabs incluyen modificaciones (NOTICE y autoría J. Youn / Xylolabs) sobre el modelo base; no son pesos oficiales de Google.
- La inferencia con imagen requiere descargar el proyector `mmproj`, que añade VRAM y latencia.
- No se documenta tool calling ni function calling; integrar en agentes requiere verificación manual.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Guía de modelo en Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-gguf/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF/blob/main/BENCHMARKS.md
