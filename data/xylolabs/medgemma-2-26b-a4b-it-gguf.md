# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B A4B IT es un modelo multimodal de comprensión de texto e imagen orientado a aplicaciones sanitarias, desarrollado por Google sobre la arquitectura Gemma 4. Se trata de un modelo Mixture-of-Experts con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que permite desplegarlo en servidores on-premise hospitalarios y nubes privadas con un coste de inferencia contenido. Soporta una ventana de contexto de hasta 256K tokens y está afinado por instrucciones para tareas clínicas.

Esta ficha describe la versión cuantizada en GGUF publicada por Xylolabs, que convierte los pesos originales de `google/medgemma-2-26B-A4B-it` a formatos compatibles con llama.cpp mediante cuantización OBS/GPTQ. El repositorio incluye además los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`, necesarios para el procesamiento de imagen.

La relevancia actual del modelo radica en su orientación explícita a flujos de trabajo clínicos reales: pasa de la respuesta pasiva a preguntas multimodales a un razonamiento capaz de sostener tareas de varios pasos, con despliegue tanto en servidor como en entornos con recursos limitados (la variante hermana E4B). La licencia HAI-DEF de Google restringe el uso a desarrolladores que acepten sus términos específicos para salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL (OBS/GPTQ, con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (incluye mmproj BF16 y Q8_0 para visión) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones estructurales en la base: un transformer decoder-only con diseño Mixture-of-Experts en la variante de 26B, que activa aproximadamente 4B parámetros por token. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño total, manteniendo la capacidad de representación de los 26B parámetros. El checkpoint está afinado por instrucciones (IT) para tareas médicas de texto e imagen.

La model card original de Google no detalla en el fragmento disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo se construye sobre Gemma 4 y que su entrenamiento está orientado a comprensión médica de texto e imagen y a razonamiento clínico. La versión GGUF de Xylolabs aplica cuantización con observación de pesos (OBS/GPTQ) e imatrix, preservando la fidelidad respecto a BF16 según las métricas de divergencia KL publicadas.

## Capacidades

- Comprensión de texto e imagen (pipeline image-text-to-text): interpretación de documentos clínicos, radiografías y otra imaginería médica junto con texto asociado.
- Razonamiento clínico multi-paso: la model card describe el paso de respuesta pasiva a modelos capaces de razonar en flujos de trabajo reales.
- Generación de texto conversacional multi-turno con contexto largo (hasta 256K tokens).
- Procesamiento multimodal mediante los proyectores `mmproj` incluidos en el repositorio.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia clínica documental: el modelo puede procesar historiales extensos e informes junto con imágenes asociadas gracias a su ventana de 256K tokens, resumiendo y relacionando información de múltiples fuentes en un único contexto.
- Interpretación de imágenes médicas asistida: con los proyectores mmproj, puede analizar radiografías o ecografías acompañadas de texto clínico para generar descripciones estructuradas y apoyar la revisión por parte de profesionales.
- Despliegue on-premise hospitalario: al ser un MoE con ~4B parámetros activos, puede ejecutarse en servidores privados de hospital sin exponer datos de pacientes a servicios externos, cumpliendo requisitos de privacidad.
- Triage y priorización de casos: el razonamiento multi-paso permite clasificar la urgencia de casos a partir de notas clínicas y estudios de imagen, derivando a revisión humana los casos críticos.
- Generación de resúmenes de alta clínica: a partir de la conversación multi-turno y los documentos del episodio, el modelo puede producir borradores de resumen para validación médica.
- Investigación clínica y extracción de datos: procesamiento de grandes volúmenes de informes y figuras para extraer variables estructuradas en estudios retrospectivos.
- Formación y simulación: generación de casos clínicos y preguntas de razonamiento a partir de material multimodal para entornos docentes.

## Benchmarks y rendimiento

La model card de la versión GGUF publica métricas de fidelidad de cuantización medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16, sobre WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% | 7/7 |
| IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% | 7/7 |
| Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% | 7/7 |
| IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% | 7/7 |
| IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% | 7/7 |
| Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% | 7/7 |
| Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% | 7/7 |
| Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% | 7/7 |
| Q5_K_XL | 21,22 GB | 0,268752 | 84,53% | 0,056443 | 0,119820 | 91,43% | 7/7 |
| Q6_K_XL | 23,30 GB | 0,246846 | 84,90% | 0,047523 | 0,108044 | 92,41% | 7/7 |
| Q8_K_XL | 27,47 GB | 0,169647 | 88,87% | 0,028431 | 0,062713 | 94,01% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~10 GB con IQ2_XXS hasta ~27,5 GB con Q8_K_XL, más el espacio del proyector multimodal (mmproj BF16 o Q8_0) y el contexto KV cache.
- GPU recomendadas: H200 (usada para las mediciones de fidelidad) para despliegues de producción; A100 y H100 como alternativas de centro de datos.
- Cabe en GPU de consumo: las cuantizaciones IQ2 y Q2 (≈10-10,5 GB) caben en tarjetas de 12 GB; Q4_K_XL (17 GB) requiere 24 GB (RTX 4090, RTX 3090); Q5 a Q8 requieren 24-32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/medgemma-2-26B-A4B-it-GGUF:Q4_K_XL --mmproj mmproj-BF16.gguf --jinja`), endpoints compatibles; vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta la configuración de medición (`-ngl 99` en H200).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 26B A4B IT (este, GGUF) | ~26B (MoE) | ~4B | 256K | HAI-DEF | GGUF |
| MedGemma 2 4B (E4B) | ~4B efectivos | denso | 128K | HAI-DEF | no disponible en esta ficha |
| MedGemma 1.5 | no disponible | no disponible | no disponible | HAI-DEF | no disponible |
| MedGemma 1 | no disponible | no disponible | no disponible | HAI-DEF | no disponible |

La comparativa se limita a la familia MedGemma porque la información proporcionada no incluye datos de modelos de otras familias con los que contrastar parámetros, contexto o rendimiento. Los datos de MedGemma 1 y 1.5 no están detallados en el fragmento disponible.

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso comercial está sujeto a los términos de Google para desarrolladores de salud; es necesario revisarlos antes de cualquier despliegue en producción.
- Modelo orientado a salud: no es un dispositivo médico y no debe usarse para diagnóstico o decisión clínica autónoma sin supervisión profesional.
- Riesgo de alucinación: como todo modelo generativo, puede producir información clínica incorrecta con apariencia plausible.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos por Gemma 4.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Las cuantizaciones agresivas (IQ2, Q2) degradan notablemente la fidelidad (KL de 0,87-1,01 en WikiText-2 frente a 0,17 en Q8_K_XL); para uso clínico se recomienda Q4_K_XL o superior.
- El contexto de 256K exige memoria KV cache considerable; en GPU de consumo habrá que reducirlo.
- La ficha de Xylolabs no documenta el proceso de conversión más allá de OBS/GPTQ e imatrix; conviene validar los pesos en el dominio clínico propio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
