# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen
MedGemma 2 26B-A4B-it es un modelo multimodal de tipo imagen-texto desarrollado por Google dentro de la familia MedGemma, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales y afinado para comprensión de texto e imagen de carácter médico. Esta ficha describe la cuantización GGUF publicada por Xylolabs, que convierte los pesos originales a formatos de baja precisión para permitir su ejecución en hardware más modesto manteniendo la fidelidad respecto a la referencia BF16.

El modelo original es un Mixture-of-Experts (MoE) de 25.233.142.046 parámetros totales, con variante de instrucción (it) y capacidades multimodales que incluyen proyección visual (mmproj). La versión de Xylolabs incluye un escalón completo de cuantizaciones (desde IQ2_XXS de 9,92 GB hasta Q8_K_XL de 27,47 GB) con métricas de divergencia KL frente a la referencia BF16, lo que facilita elegir el equilibrio entre tamaño y precisión.

Su relevancia actual radica en que permite desplegar un modelo médico multimodal de gran tamaño en entornos con GPU de consumo o servidores modestos mediante llama.cpp u otros runtimes GGUF, algo crítico para investigación clínica y prototipado sanitario donde el acceso a hardware de alto rendimiento es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4, sin modificaciones estructurales) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (variante A4B, valor exacto no publicado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts construido sobre la arquitectura Gemma 4, sin modificaciones en la arquitectura base según la model card de Google. La variante A4B indica un diseño MoE con un número reducido de parámetros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total. Incluye componentes multimodales: un proyector visual (mmproj) que permite procesar imágenes junto con texto.

La cuantización de Xylolabs emplea una técnica propia denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, aplicada sobre los pesos BF16 originales. Según la model card, cada escalón de cuantización iguala o reduce el tamaño de los archivos de Unsloth mientras disminuye la divergencia KL en WikiText-2, chat y texto reservado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades
- Generación de texto y razonamiento sobre contenido médico y clínico.
- Comprensión de imágenes médicas junto con texto (pipeline image-text-to-text).
- Respuesta a preguntas multimodales (VQA) en dominio sanitario.
- Modo conversacional de instrucción (variante -it).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: la model card menciona un giro hacia modelos "reasoning-capable", aunque sin detallar mecanismos concretos.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso
- Asistencia en lectura de informes radiológicos: el modelo puede recibir una imagen y texto asociado para generar descripciones o resúmenes preliminares, aprovechando su naturaleza multimodal y su ajuste en dominio médico.
- Triaje documental clínico: clasificación y resumen de notas clínicas e imágenes en entornos de investigación, ejecutable en GPU de consumo gracias a las cuantizaciones de 10-17 GB.
- Prototipado de asistentes médicos conversacionales: la variante de instrucción permite mantener diálogos multi-turno sobre contenido sanitario, útil para validar flujos antes de invertir en infraestructura de gran escala.
- Investigación en visión médica: evaluación de la capacidad del modelo sobre conjuntos de imágenes médicas con la cuantización Q8_K_XL (27,47 GB) para minimizar la pérdida de fidelidad respecto a BF16.
- Educación médica: generación de explicaciones y preguntas de estudio a partir de material visual y textual, desplegable en estaciones de trabajo con una sola GPU.
- Despliegue en entornos con recursos limitados: uso de IQ2_XXS (9,92 GB) o Q2_K_XL (10,55 GB) para pruebas rápidas en portátiles con GPU de 12 GB, aceptando mayor divergencia KL.
- Integración en pipelines de evaluación: comparación de cuantizaciones mediante las métricas KL publicadas para seleccionar el escalón adecuado según el presupuesto de memoria.

## Benchmarks y rendimiento
La model card de Xylolabs publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en GPU completa, no benchmarks de tareas médicas estándar.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: desde ~10 GB (IQ2_XXS) hasta ~28 GB (Q8_K_XL), más el proyector visual (mmproj BF16 o Q8_0).
- GPU recomendadas: RTX 4090 (24 GB) permite Q5_K_XL y Q6_K_XL; A100 40/80 GB y H100 admiten Q8_K_XL con holgura.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q6_K_XL; en GPUs de 12 GB con IQ2_XXS, IQ2_M o Q2_K_XL.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF que soporten el modelo base google/medgemma-2-26B-A4B-it. La model card indica "endpoints_compatible".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (médicos multimodales MoE) con parámetros, contexto y rendimiento verificables. Se indica "no disponible" para evitar datos no contrastados. Como referencia cualitativa, el propio modelo base google/medgemma-2-26B-A4B-it en BF16 sería la alternativa de mayor fidelidad, pero requiere hardware muy superior al de estas cuantizaciones.

## Limitaciones y advertencias
- Licencia HAI-DEF: restringe el uso a los términos de Google Health AI Developer Foundations; revisar condiciones antes de uso comercial o clínico.
- Riesgo de alucinación: como todo modelo generativo en dominio médico, puede producir afirmaciones incorrectas; no debe usarse como dispositivo médico sin validación.
- Las cuantizaciones de menor tamaño (IQ2_XXS, Q2_K_XL) presentan divergencia KL elevada (≈0,88-1,01 en WikiText-2) y acuerdo top-1 de solo 65-68%, lo que puede degradar respuestas.
- Idiomas soportados no documentados; el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible; planificar el diseño de aplicaciones sin asumir ventanas largas.
- Sesgos conocidos: no documentados en la información disponible.
- Los benchmarks publicados son métricas de fidelidad de cuantización, no de precisión clínica; no sustituyen una evaluación en tareas médicas reales.

## Enlaces
- Hugging Face (cuantización): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
