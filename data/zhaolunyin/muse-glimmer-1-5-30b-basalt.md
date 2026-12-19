# ZhaolunYin/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Está diseñado específicamente para flujos de trabajo agénticos y de programación, con un énfasis explícito en el despliegue local eficiente.

El modelo parte de la arquitectura de Muse Glimmer 1.0 y mantiene el mismo tamaño, pero mejora las capacidades agénticas y de código, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplía el manejo de contexto hasta más de 1 millón de tokens y acelera la inferencia local mediante destilación con conciencia de cuantización y decodificación especulativa. Admite de forma nativa entradas de texto, imagen y vídeo, con salida únicamente de texto.

La ficha que nos ocupa, `ZhaolunYin/Muse-Glimmer-1.5-30B-Basalt`, no es el modelo original de Meta, sino un empaquetado en formato Basalt de una única cuantización `UD-IQ2_XXS` convertida a partir de la versión de Unsloth. Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en hardware de consumo con una huella de memoria muy reducida, a costa de la pérdida de precisión propia de una cuantización de 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | UD-IQ2_XXS (formato Basalt); el modelo base admite cuantizacion con conciencia de cuantizacion |
| Idiomas soportados | No disponible (la model card no lista idiomas; incluye evaluaciones multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo unico `Muse-Glimmer-1.5-30B-UD-IQ2_XXS.basalt`); el modelo base se distribuye en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 52 capas con dimensión oculta de 6656, patrón de atención `[Local, Local, Local, Global]` repetido, ventana deslizante de 2048 tokens, atención con compuertas (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimensión de cabeza 128 y FFN SwiGLU con dimensión intermedia de 19.968. La codificación posicional es RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y el codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14, con un máximo de 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, de terceros y de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. Como innovaciones destacables, el modelo incorpora destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local, además de entrenamiento extendido en contexto para soportar más de 1M de tokens.

## Capacidades

- Generación de texto con razonamiento ajustable mediante un parámetro de esfuerzo de razonamiento (*reasoning effort*).
- Programación y tareas de ingeniería de software en varios pasos (agénticas).
- Uso de herramientas y llamadas a función, con secuencias de tool-call más concisas que la versión 1.0.
- Ejecución de agentes autónomos y razonamiento multi-paso en entornos de terminal y escritorio.
- Comprensión multimodal nativa: imagen y vídeo como entrada, texto como salida.
- Comprensión de documentos, gráficos y capturas de pantalla (evaluado en Screenspot pro y Chartography).
- Capacidades multilingües (evaluado en Omnilingual GAIA y Multiloko).
- Soporte de contexto largo de más de 1M de tokens para flujos prolongados.
- Modo de razonamiento configurable; la model card menciona etiquetas think para controlar el esfuerzo de razonamiento.

## Casos de uso

- Agentes de programación autónomos: el modelo puede resolver tareas de ingeniería de software de varios pasos (DeepSWE v1.1: 74,1; Terminal-Bench 4.1: 34,9) integrándose en pipelines de CI/CD para generar, revisar y corregir código con uso de herramientas.
- Automatización de escritorio y navegación: con OSWorld v2.1 de 32,1 y Screenspot pro, puede operar interfaces gráficas, localizar elementos y ejecutar flujos de trabajo en entornos de escritorio.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con contexto de más de 1M de tokens y puede procesar imágenes o vídeo enviados por el usuario para resolver incidencias.
- Análisis de documentos y gráficos: Chartography (con Python) de 78,0 y GDP.pdf de 26,8 lo hacen adecuado para extraer y razonar sobre datos de informes, tablas y gráficos.
- Búsqueda profunda y síntesis de información: DeepSearchQA de 90,7 permite construir asistentes de investigación que combinan búsqueda web y razonamiento multi-paso.
- Comprensión de vídeo: VideoMME v2 de 66,0 y MMMU Pro de 80 lo habilitan para resumir, indexar y responder preguntas sobre contenido audiovisual.
- Despliegue local en hardware de consumo: la cuantización UD-IQ2_XXS en formato Basalt reduce la huella de memoria para ejecutar el modelo en equipos con VRAM limitada, orientado a prototipado y uso personal.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (Muse Glimmer 1.5 en modo xhigh) frente a Muse Glimmer 1.0, Inkling 2 Mini, Qwen 3.8-27B y Qwen4-35B-A3B:

| Benchmark | Muse Glimmer 1.5 | Muse Glimmer 1.0 | Inkling 2 Mini | Qwen 3.8-27B | Qwen4-35B-A3B |
|---|---|---|---|---|---|
| Artificial Analysis Intelligence Index (v5.0.2) | 34 | 6 | 20 | 20 | 25 |
| Output Token per Task (AA) | 66,2K | 26,1K | 151,8K | 110,0K | 205,1K |
| AA-Briefcase v1.1 (Elo) | 1547 | 480 | 1263 | 1391 | 1485 |
| GDP.pdf (AA) | 26,8 | 10,0 | 16,8 | 16,4 | 15,6 |
| AutomationBench (AA) | 65,0 | 6,8 | 41,8 | 48,2 | 57,9 |
| Terminal-Bench-Science 0.1 (AA) | 18,1 | 0,0 | 1,4 | 0,5 | 5,2 |
| Agent's Last Exam (ALE v1.1) pass rate | 39,7 | 13,2 | 20,7 | 24,8 | 28,9 |
| DeepSearchQA | 90,7 | 85,3 | 87,2 | 85,2 | 88,6 |
| DeepSWE v1.1 | 74,1 | 4,4 | 48,2 | 49,1 | 63,0 |
| FrontierCode-AA 2.0 (AA) | 26,2 | 1,3 | 15,1 | 14,9 | 16,1 |
| Terminal-Bench 4.1 (AA) | 34,9 | 0,5 | 5,6 | 5,6 | 21,2 |
| OSWorld v2.1 | 32,1 | 1,9 | 10,0 | 22,4 | 17,2 |
| Screenspot pro (Original) | 72,6 | 60,4 | 76,5 | 60,2 | 70,0 |
| Screenspot pro (With Python) | 83,9 | 53,7 | 87,7 | 43,3 | 71,4 |
| Chartography (Original) | 29,8 | 13,0 | 22,1 | 14,5 | 20,5 |
| Chartography (with Python) | 78,0 | 13,5 | 72,5 | 51,2 | 67,7 |
| VideoMME v2 | 66,0 | 52,3 | 56,6 | 61,1 | 62,8 |
| MMMU Pro | 80 | 74 | 75 | 76 | 76 |
| Omnilingual GAIA: en | 84,0 | 73,2 | 72,2 | 72,2 | 78,3 |
| Omnilingual GAIA: non-en | 73,0 | 62,4 | 59,0 | 61,3 | 63,9 |
| Multiloko (with search): avg EM | 74,9 | 58,9 | 73,1 | 60,7 | 46,3 |
| Multiloko (with search): gap EM (↓) | 46,4 | 72,4 | 49,2 | 68,8 | 66,0 |
| HLE Diamond (AA) | 24,7 | 9,1 | 15,2 | 15,3 | 11,1 |
| AA-Omniscience v1.1 (AA) | -5,9 | -32,0 | -9,0 | -6,0 | 2,0 |
| MLCR (AA) | 23,3 | - | - | 22,8 | 5,6 |
| Siren AgentDojo: attack pass@5 (↓) | 1,3 | 32,2 | 5,0 | 4,6 | 6,5 |
| Siren AgentDojo: benign pass@5 | 95,9 | 96,9 | 92,4 | 96,8 | 95,6 |

Los resultados corresponden al modelo base de Meta; esta ficha en concreto es una cuantización UD-IQ2_XXS, por lo que el rendimiento real puede diferir del publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización UD-IQ2_XXS (2 bits) un modelo de ~29,6B ocupa del orden de 8-10 GB para los pesos, más overhead de contexto y del codificador de visión.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12-16 GB de VRAM gracias a la cuantización de 2 bits, aunque la model card no lo confirma.
- Opciones de despliegue: formato Basalt (repositorio propio); el modelo base se integra con la librería `transformers` y es compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa y destilación con conciencia de cuantización como mecanismos de aceleración en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B denso | 1M+ | Apache 2.0 | Este empaquetado Basalt + modelo base | Multimodal, orientado a agentes y código |
| Muse Glimmer 1.0 | ~30B | No disponible | Apache 2.0 | Modelo base | Versión anterior; puntuaciones notablemente inferiores en agentes y código |
| Qwen 3.8-27B | 27B | No disponible | No disponible | No disponible | Alternativa de tamaño similar; inferior en agentes y código según la tabla |
| Qwen4-35B-A3B | 35B totales (MoE, 3B activos) | No disponible | No disponible | No disponible | MoE; compite en agentes, con mayor consumo de tokens por tarea |

## Limitaciones y advertencias

- La cuantización UD-IQ2_XXS es de 2 bits, lo que introduce degradación de precisión significativa frente al modelo original; los benchmarks publicados no reflejan el comportamiento de esta versión cuantizada.
- Riesgo de alucinación inherente a modelos de lenguaje; el modelo obtiene -5,9 en AA-Omniscience v1.1, lo que indica calibración imperfecta del conocimiento.
- La model card no detalla sesgos conocidos ni la composición lingüística del entrenamiento; los idiomas soportados no están listados.
- El contexto de más de 1M de tokens puede degradar la calidad en tareas de recuperación en posiciones intermedias; no hay datos publicados sobre ello.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del empaquetado Basalt y de la conversión de Unsloth antes de uso comercial.
- El modelo base procede de Meta y sus datos de entrenamiento incluyen información de productos y servicios de Meta; pueden persistir sesgos de esos datos.
- La fecha de creación del repositorio (diciembre de 2026) y el corte de conocimiento (febrero de 2026) implican que el modelo no conoce eventos posteriores.
- Este empaquetado tiene 0 descargas y 0 likes, sin validación comunitaria; es un artefacto de terceros no oficial.

## Enlaces

- Hugging Face: https://huggingface.co/ZhaolunYin/Muse-Glimmer-1.5-30B-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Informe de metodología de evaluación de Meta: https://research.meta.ai/static/muse-glimmer-1-5-evaluation-methodology
- Paper del codificador de percepción (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
