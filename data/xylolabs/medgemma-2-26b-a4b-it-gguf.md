# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es la variante Mixture-of-Experts instruction-tuned de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en el backbone base. El modelo está entrenado específicamente para comprensión de texto e imagen de dominio médico y está orientado a desarrolladores que construyen aplicaciones de IA en el ámbito sanitario, pasando de la respuesta pasiva a multimodal a modelos con capacidad de razonamiento para flujos clínicos reales.

Esta ficha documenta la cuantización GGUF distribuida por Xylolabs, que convierte los pesos oficiales `google/medgemma-2-26B-A4B-it` (commit `7b3cfd24a901`) a formatos cuantizados con una mezcla de OBS/GPTQ e imatrix, y añade los adaptadores visuales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`. Con 25.233.142.046 parámetros totales en los metadatos del Hub y un tamaño de repositorio de 169,8 GB repartidos en once niveles de cuantización, el paquete permite ejecutar el modelo en llama.cpp desde una GPU de 10 GB (IQ2) hasta un servidor con 28 GB de VRAM (Q8_K_XL).

Su relevancia radica en que lleva un modelo médico multimodal de escala servidor a hardware de consumo mediante cuantización agresiva pero medida: el autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado, lo que permite elegir el nivel de cuantización en función del presupuesto de memoria y de la pérdida de precisión aceptable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4) multimodal, con torre de visión y proyector (`mmproj`) |
| Parámetros totales | 25.233.142.046 (metadatos del Hub); 26B nominales |
| Parámetros activos | 4B (sufijo A4B, según la nomenclatura oficial del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF: IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyector visual en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use, `license: other` |
| Formato de pesos | GGUF (safetensors versionados en el modelo base oficial) |
| Biblioteca | gguf / llama.cpp |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer con capas de mezcla de expertos (MoE) que eleva el total a 26B de parámetros mientras mantiene aproximadamente 4B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamaño. MedGemma 2 añade la componente multimodal de visión con su proyector correspondiente, y se distribuye como checkpoint instruction-tuned. Según la documentación oficial, el entrenamiento se centra en comprensión de texto e imagen médica, con los comentarios de desarrolladores e investigadores clínicos como fuente de mejora de la versión 2.

La contribución técnica de esta ficha concreta no es el entrenamiento, sino el proceso de cuantización: Xylolabs aplica una combinación de OBS (Optimal Brain Surgeon) y GPTQ sobre los pesos del modelo base, con matrices de importancia derivadas de imatrix, y genera los dos proyectores visuales (`mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`) necesarios para llama.cpp. El repositorio se ha actualizado el 2026-12-08 para reconstruir Q8_K_XL con atención densa en BF16 y tensores FFN compartidos. No se detallan en la información disponible cifras de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de dominio médico, con modo instruction-tuned para aplicaciones sanitarias.
- Comprensión de imágenes: la combinación del modelo MoE con los archivos `mmproj` permite tareas de image-text-to-text (por ejemplo, descripción de imagen clínica y respuesta a preguntas sobre ella).
- Capacidad de razonamiento multipaso que, según la documentación oficial, orienta MedGemma 2 a flujos de trabajo clínicos reales frente al modo pasivo de MedGemma 1.
- Ejecución local con llama.cpp mediante `llama-server -hf Xylolabs/medgemma-2-26B-A4B-it-GGUF:Q4_K_XL --jinja`, con soporte de plantilla de chat Jinja.
- Compatibilidad con endpoints y agentes de código: la model card incluye una instrucción para que un agente de programación ejecute el modelo siguiendo la guía «Slowstart for humans».
- Distribución en once niveles de cuantización, desde 9,92 GB (IQ2_XXS) hasta 27,47 GB (Q8_K_XL), que permiten ajustar la precisión al hardware disponible.
- Capacidad multilingüe y de tool calling: no disponibles en la información proporcionada para esta ficha.

## Casos de uso

- Evaluación y prototipado clínico en local: un equipo de investigación puede descargar `Q4_K_XL` (17,01 GB) y ejecutarlo con llama.cpp en una RTX 4090 para validar casos de imagen-texto médicos sin depender de API externas, gracias a la cuantización con pérdida medida (KL de 0,333959 en WikiText-2 y 89,96% de acuerdo top-1 con BF16).
- Llama-server en infraestructura de desarrollo: el arranque con `llama-server -hf ... --jinja` permite exponer el modelo como servicio conversacional compatible con plantillas de chat, útil para integrarlo en prototipos de asistencia sobre documentos clínicos.
- Despliegue en hardware de consumo: con IQ2_XXS (9,92 GB) el modelo cabe en GPUs de 10-12 GB y mantiene 65,46% de acuerdo top-1 con BF16, lo que lo hace adecuado para estaciones de trabajo de investigación con presupuesto limitado.
- Investigación sobre razonamiento clínico: al ser instruction-tuned y orientado a flujos clínicos, sirve para comparar la calidad de la cadena de razonamiento médica entre cuantizaciones (Q3_K_XL frente a Q6_K_XL) usando los benchmarks de KL y top-1 publicados.
- Auditoría y evaluación de cuantizaciones en servidor: el repositorio incluye imágenes de precisión (`accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`) que permiten al equipo de ML elegir el compromiso tamaño/pérdida antes de desplegar en producción.
- Integración en pipelines de salud digital con modelos abiertos: la licencia HAI-DEF permite construir aplicaciones sanitarias sobre los pesos siempre que se respeten las restricciones de la Sección 3.2 y la Prohibited Use Policy, lo que enmarca el uso en entornos de investigación y producto sanitario regulado.
- Evaluación comparativa de cuantizaciones GGUF para modelos MoE médicos: el desglose por WikiText-2, chat y texto reservado proporciona una referencia para otros autores que cuantifiquen el mismo checkpoint.

## Benchmarks y rendimiento

Resultados de precisión de la cuantización frente a BF16, medidos en NVIDIA H200 con `llama.cpp` (`-ngl 99`) sobre WikiText-2, chat y texto reservado (Ans7 = 7/7 en todas las variantes):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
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

No se han publicado en la información disponible resultados de benchmarks estándar de dominio médico (MMLU, HumanEval, GSM8K, MedQA, etc.) para este modelo o su base. Las cifras anteriores miden fidelidad de cuantización, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos GGUF): 9,92 GB (IQ2_XXS) a 27,47 GB (Q8_K_XL), más el proyector visual (BF16 o Q8_0) y la caché KV.
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas (`-ngl 99`); A100 40/80 GB u H100 para Q6/Q8 con contexto amplio; RTX 4090 (24 GB) para Q4_K_XL, Q5_K_XL y, con margen ajustado, Q6_K_XL.
- Cabe en GPU de consumo: sí, desde IQ2_XXS (9,92 GB) en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) hasta Q5_K_XL (21,22 GB) en RTX 4090; Q6_K_XL y Q8_K_XL requieren 24 GB o más y descarga parcial de capas en CPU si no sobra VRAM para la caché KV.
- Opciones de despliegue: llama.cpp (biblioteca `gguf`), `llama-server` con `--jinja` y descarga directa con `-hf`; los adaptadores `mmproj-*.gguf` son necesarios para la entrada de imagen. Compatible con endpoints según los tags del Hub. Otros motores GGUF (Ollama, TGI, vLLM) no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. Las pruebas de precisión se midieron en H200 con `-ngl 99`, pero no se publican cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it GGUF (esta ficha) | 25,23B totales / 4B activos (MoE) | No disponible | KL y top-1 frente a BF16 por cuantización; sin benchmarks de tarea | HAI-DEF Terms of Use | Hugging Face (Xylolabs), GGUF |
| google/medgemma-2-26B-A4B-it (BF16 oficial) | 26B / 4B activos | No disponible | Referencia BF16 de las métricas de cuantización | HAI-DEF Terms of Use | Hugging Face y Google Model Garden |
| MedGemma 2 4B (E4B) | 4B efectivos | No disponible | No disponible en esta ficha | HAI-DEF Terms of Use | Hugging Face, orientado a edge y móvil |
| MedGemma 1.5 / MedGemma 1 | No disponible | No disponible | No disponible en esta ficha | HAI-DEF Terms of Use | Hugging Face, documentación oficial |

No se dispone de datos de modelos comparables de terceros con la misma tarea (multimodal médico MoE) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos están bajo Health AI Developer Foundations Terms of Use; las restricciones de la Sección 3.2 y la Prohibited Use Policy se aplican a cualquiera que los use o redistribuya. No es una licencia permisiva tipo Apache 2.0 y requiere revisión legal antes de uso comercial.
- Las cuantizaciones IQ2/IQ3 (9,92-11,42 GB) degradan claramente la fidelidad: KL de WikiText-2 entre 0,72 y 1,01 y acuerdo top-1 de 65-72% frente a BF16; no son recomendables para tareas médicas sensibles a la precisión.
- Los benchmarks publicados miden divergencia respecto a BF16, no calidad clínica. No hay resultados de MMLU, MedQA ni otras evaluaciones de tarea en la información disponible.
- Modelo de dominio médico: no se documentan idiomas soportados ni cobertura multilingüe; no asuma buen rendimiento fuera del inglés o del dominio sanitario.
- Riesgo de alucinación inherente a modelos generativos: no hay datos publicados de tasas de alucinación ni de calibración en este repositorio.
- Longitud de contexto no especificada: no es posible planificar ventanas de conversación o documentos largos sin consultar la documentación oficial de MedGemma 2.
- Dependencia de `mmproj`: sin los archivos de proyector visual la entrada de imagen no funciona; hay que emparejar la cuantización del proyector (BF16 o Q8_0) con la del modelo.
- El repositorio se actualizó el 2026-12-08 (Q8_K_XL reconstruido con atención densa en BF16 y FFN compartidos): versiones anteriores de ese archivo pueden diferir en precisión.
- No hay datos de latencia o throughput publicados, por lo que el dimensionamiento de producción debe medirse en el hardware objetivo.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base oficial: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF/blob/main/BENCHMARKS.md
