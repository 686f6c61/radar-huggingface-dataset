# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-4.03bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con encoder de visión desarrollado por el equipo Qwen (Alibaba), orientado a inferencia eficiente y a aplicaciones agénticas de largo horizonte. Esta ficha corresponde a la variante publicada por el usuario TeamUNLa, denominada `Qwen4-35B-A3B-AntiOverthink-Preview-exl3-4.03bpw-hb5-ng8`, que consiste en un reempaquetado del modelo base cuantizado a 4,03 bits por peso en formato EXL3 y con la capa de multi-token prediction (MTP) integrada.

La arquitectura es un híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinado con una capa de expertos (MoE) de 256 expertos de los que se activan 8 enrutados más 1 compartido. El modelo declara 35B de parámetros totales con 3B activos, a los que se suman 20B de parámetros de embedding de n-gramas y 2B de MTP. El contexto nativo es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto extremo.

Su relevancia radica en que combina tres rasgos poco habituales en un modelo abierto de este tamaño: una ventana de contexto de un millón de tokens, una arquitectura de atención que reduce drásticamente el consumo de caché KV, y un perfil de parámetros activos bajo (3B) que abarata la inferencia. La versión aquí documentada añade además una cuantización EXL3 de 4,03 bpw, orientada a reducir el peso en disco y la VRAM necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal), Qwen Sparse Attention, MoE con Gated Residual, embeddings de n-gramas y capa MTP |
| Parametros totales | 35B (más 20B de embeddings de n-gramas y 2B de MTP); 10.052.034.176 parámetros declarados en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | EXL3 a 4,03 bpw (esta versión); el modelo base se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantización EXL3 (tags: exl3, hb5, ng8) |

## Arquitectura y entrenamiento

El modelo es un LM causal con encoder de visión, sometido a preentrenamiento y postentrenamiento. La dimensión oculta es 2048 y la red consta de 40 capas dispuestas en un patrón repetido de 10 bloques, cada uno formado por tres subbloques `(Gated DeltaNet → MoE)` seguidos de un subbloque `(Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

El componente MoE consta de 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. La Gated Residual tiene 4 ramas con rango de cuello de botella de 256. Los embeddings de n-gramas (bigramas y trigramas en la capa 2) suman 10.000.000 de entradas y el vocabulario de entrada y salida es de 248.320 tokens (con padding). La capa MTP tiene 1 nivel y se entrenó con múltiples pasos; según la model card, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambios en los pesos principales. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y no conversacional.
- Razonamiento de largo horizonte orientado a tareas agénticas sostenidas.
- Comprensión y generación multimodal de imagen y texto (pipeline `image-text-to-text`, encoder de visión).
- Programación, incluidos desarrollos visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesional.
- Uso de herramientas y agentes: la model card menciona herramientas oficiales integradas en la API de Qwen Cloud y evaluaciones en Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA.
- Contexto extremo de 1.048.576 tokens con caché KV reducida.
- Eficiencia de tokens mejorada mediante niveles de esfuerzo de razonamiento claramente separados y respuestas de razonamiento más concisas.
- Capacidad de decodificación especulativa mediante la capa MTP.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo mantiene conversaciones multi-turno e historiales largos sin recortar, y la atención lineal reduce el coste de caché KV en sesiones extensas.
- Análisis de repositorios completos y generación de código en producción: el contexto de un millón de tokens permite cargar archivos dispersos de un monorepo y el soporte de tool calling lo hace integrable en pipelines de CI/CD.
- Agentes autónomos de terminal y automatización: las evaluaciones declaradas en Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA apuntan a tareas de varios pasos con uso de herramientas; el perfil de 3B activos abarata múltiples iteraciones.
- Desarrollo frontend y de videojuegos asistido: el modelo está entrenado para entregables visuales y creativos con herramientas profesionales, y su entrada de imagen permite iterar sobre capturas y mockups.
- Procesamiento de documentos extensos con imágenes: el pipeline image-text-to-text y el contexto de 1M tokens permiten resumir o extraer información de contratos, informes técnicos o expedientes con figuras y tablas.
- Despliegue local en hardware limitado: la cuantización EXL3 a 4,03 bpw rebaja el peso en disco a unos 17-18 GB, lo que permite ejecutar un modelo de 35B en GPU de consumo de 24 GB.
- Evaluación e investigación de decodificación especulativa: la capa MTP incluida y el formato EXL3 permiten estudiar ganancias de velocidad en frameworks que lo soportan.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmark, pero no datos numéricos en texto. Los benchmarks mencionados en la nota al pie de esa imagen son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (cifras citadas de Artificial Analysis), APEX-Agents v1.1 (cifras de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels 4096×32×32). No se proporcionan los valores numéricos en la información disponible, por lo que no se reproducen cifras concretas.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | no disponible en texto (imagen en la model card) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible en texto | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible en texto | Artificial Analysis |
| AutomationBench-AA | no disponible en texto | Artificial Analysis |
| APEX-Agents v1.1 | no disponible en texto | Mercor |
| Work360 | no disponible en texto | Benchmark interno |
| ChartoGraphy | no disponible en texto | Model card |

## Requisitos de hardware

- VRAM para inferencia: con cuantización EXL3 de 4,03 bpw, los pesos ocupan aproximadamente 17-18 GB; en coma flotante de 16 bits, un modelo de 35B ronda los 70 GB de pesos. La memoria de caché KV depende del contexto: por el diseño híbrido (atención lineal más atención dispersa con presupuesto de 2048 tokens), crece mucho más despacio que en un transformer estándar, pero para 1M de tokens conviene planificar tráfico en GPUs de 80 GB o superiores.
- GPUs recomendadas: H100 o A100 (80 GB) para contexto largo y producción; en servidor, múltiples aceleradores con SGLang, vLLM o TokenSpeed.
- ¿Cabe en GPU de consumo? Sí, la versión EXL3 de 4,03 bpw es compatible con GPUs de 24 GB como la RTX 4090, siempre que el contexto se mantenga en un rango moderado. La cuantización EXL3 requiere software de inferencia con soporte específico, por lo que no es directamente ejecutable en llama.cpp estándar.
- Opciones de despliegue: Hugging Face Transformers (library_name declarado), vLLM, SGLang, TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para producción y alta concurrencia.
- Latencia y throughput: no disponible. La model card advierte que la eficiencia varía notablemente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No hay datos numéricos suficientes en la información disponible para comparar rendimiento. La siguiente comparativa se limita a características verificables en la información proporcionada.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta versión EXL3) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache-2.0 | Hugging Face (reempaquetado por TeamUNLa) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie Qwen4 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Citado en la model card |

No se identifican en la información proporcionada otros modelos de la misma categoría con los que comparar parámetros, contexto o benchmark.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información proporcionada; son previsiblemente heredados de los datos de preentrenamiento del modelo base, no evaluados aquí.
- Alucinación: no hay mediciones de tasa de alucinación en la información disponible; en tareas agénticas de largo horizonte conviene validar salidas contra herramientas o fuentes.
- Contexto e idioma: el soporte multilingüe no está declarado en los metadatos; la lista de idiomas figura como "no disponible". No se debe asumir cobertura de idiomas concreta sin verificación.
- Licencia: Apache-2.0 permite uso comercial, pero esta es la licencia declarada por el reempaquetador TeamUNLa en el Hub; conviene contrastar con la licencia del modelo base Qwen4-35B-A3B.
- Cuantización EXL3 a 4,03 bpw: introduce pérdida de precisión respecto al modelo original y depende de software de inferencia compatible con EXL3; no todas las herramientas de despliegue lo soportan.
- Repositorio reempaquetado por un tercero: 0 descargas y 0 likes en el momento de la consulta; se recomienda verificar la integridad de los pesos frente al modelo original.
- El cálculo de trucos como rachas de vista previa con "preview" en el nombre indica una naturaleza provisoria de la cuantización, no un checkpoint oficial.
- Para producción con alta concurrencia, la model card recomienda frameworks específicos (SGLang, vLLM, TokenSpeed); otros motores pueden degradar el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-4.03bpw-hb5-ng8
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Qwen Cloud, ficha de Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- SGLang Cookbook para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
