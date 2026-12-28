# TobeGYTTT/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje de pesos abiertos, multimodal de forma nativa y orientado a flujos agénticos, desarrollado por Moonshot AI. El repositorio analizado, `TobeGYTTT/Kimi-K3.1-Pro`, es una réplica subida por un tercero (autor: TobeGYTTT) de los pesos publicados por Moonshot AI, con licencia propia `kimi-k3.1-pro` y pipeline `image-text-to-text`.

El modelo se presenta como el primero de la serie K3.1 y el más capaz de la familia de clase 3T hasta la fecha. Deriva de Kimi K3 mediante post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios, y declara una ventana de contexto de un millón de tokens. Su arquitectura es Mixture-of-Experts con 2,8 billones de parámetros totales y 104.000 millones activos por token, lo que lo sitúa en la categoría de modelos de frontera de pesos abiertos.

Su relevancia actual radica en combinar contexto de 1M tokens, multimodalidad nativa y entrenamiento agéntico en un modelo descargable, con mejoras declaradas en código, creación 3D, investigación financiera y exactitud factual. El tamaño del repositorio (aproximadamente 1,56 TB) y el uso de `compressed-tensors` en 8 bits indican que el despliegue en local exige infraestructura de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA y 24 capas Gated DSA |
| Parámetros totales | 2,8 T (2,8 billones) |
| Parámetros activos | 104 B por token |
| Longitud de contexto | 1.000.000 tokens (según la model card) |
| Tipos de cuantización | Pesos en 8 bits con `compressed-tensors`; no se detallan otras variantes (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (license: other, licencia propia de Kimi K3.1 Pro) |
| Formato de pesos | safetensors (con `compressed-tensors`), `custom_code` en transformers |

Datos adicionales de arquitectura declarados en la model card:

| Parámetro | Valor |
|---|---|
| Número de capas | 93 |
| Capas densas | 1 |
| Dimensión oculta de atención | 7168 |
| Cabezas de atención | 96 |
| Dimensión de cabeza del índice DSA | 128 |
| Cabezas del índice DSA | 32 |
| Top-K del índice DSA | 2048 |
| Dimensión latente MoE | 3584 |
| Dimensión oculta MoE por experto | 3072 |
| Número de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamaño de vocabulario | 160K |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea un transformer de tipo Mixture-of-Experts con 93 capas, de las cuales solo una es densa. La composición de capas de atención combina 69 capas KDA (Kimi Delta Attention) y 24 capas Gated DSA (atención dispersa con índice), una atención híbrida pensada para sostener contextos de un millón de tokens con coste sublineal en las capas DSA: el índice selecciona un top-K de 2048 entradas por token con 32 cabezas de índice de dimensión 128.

El bloque MoE opera en una dimensión latente de 3584 y contiene 896 expertos con dimensión oculta de 3072 por experto; se activan 16 expertos enrutados más 2 compartidos por token, lo que explica la relación entre los 2,8 T de parámetros totales y los 104 B activos. El vocabulario es de 160.000 tokens.

En cuanto al entrenamiento, la model card indica que el modelo parte de Kimi K3 y se somete a post-entrenamiento mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios. No se especifican el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. El pipeline declarado (`image-text-to-text`) y la descripción como modelo multimodal nativo confirman la integración de visión en la arquitectura.

## Capacidades

- Generación de texto y razonamiento de nivel agéntico en conversaciones multi-turno.
- Modalidad de imagen a texto: entrada de imágenes junto con texto (pipeline `image-text-to-text`).
- Programación y tareas de código, con mejoras declaradas en el desarrollo de software.
- Creación 3D, según las áreas de mejora citadas por el autor.
- Investigación financiera y análisis sobre documentos extensos.
- Contexto de un millón de tokens, adecuado para recuperación sobre corpus largos.
- Uso en modo chat conversacional (etiqueta `conversational`).
- Compatible con endpoints estilo OpenAI (etiqueta `endpoints_compatible`).
- Exactitud factual reforzada mediante post-entrenamiento por refuerzo.

## Casos de uso

- Análisis de repositorios completos: con una ventana de 1M tokens, el modelo puede ingerir decenas de miles de líneas de código y documentación para responder preguntas de arquitectura, localizar regresiones o proponer refactorizaciones sin trocear el contexto.
- Investigación financiera asistida: permite analizar informes anuales, transcripciones de resultados y memorandos de varias compañías a la vez, una de las áreas donde el autor declara mejoras específicas.
- Asistentes de chat con memoria larga: el modo `conversational` y la ventana de 1M tokens permiten mantener hilos con historial extenso o adjuntar bases de conocimiento pequeñas directamente en el prompt.
- Agentes multi-paso: el entrenamiento agéntico y la compatibilidad con endpoints estilo OpenAI facilitan orquestar agentes que llaman a herramientas y planifican tareas de varios pasos.
- Creación 3D y ayuda a assets: la mejora declarada en 3D resultaría útil para generar descripciones de modelos, scripts de escenas o documentación para pipelines de creación.
- Comprensión de documentos con imágenes: la modalidad `image-text-to-text` permite procesar capturas de pantalla, diagramas o formularios junto a texto, útil en revisión de documentos escaneados o QA visual.
- Generación de código en pipeline de CI/CD: con salida en `safetensors` y soporte de `transformers`, puede integrarse en revisiones automáticas donde el contexto del proyecto sea muy grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card mencionada no incluye tablas numéricas de MMLU, HumanEval, GSM8K u otras, y el repositorio no aporta cifras verificables; por tanto, no se presentan comparativas cuantitativas.

## Requisitos de hardware

- Tamaño del repositorio: aproximadamente 1.561,4 GB. No se ha verificado el recuento de parámetros y no se debe inferir VRAM exacta a partir de este dato.
- Pesos declarados en 8 bits con `compressed-tensors`, lo que reduce el espacio respecto a pesos en BF16, pero el volumen sigue siendo de clase centro de datos.
- Requiere clúster multi-GPU: la model card no detalla configuraciones de referencia, y por el tamaño de los pesos no es viable en una única GPU consumer.
- No cabe en GPU de consumo (RTX 4090, RTX 5090, etc.), que suelen quedarse por debajo de 24-32 GB por tarjeta.
- Opciones de despliegue: `transformers` con `custom_code`; despliegue distribuido con librerías de inferencia que soporten sharding entre GPUs (vLLM o TGI, sujeto a que implementen los operadores KDA/DSA y `compressed-tensors`). No hay verificación de llama.cpp o Ollama.
- Latencia y throughput: no disponibles. La model card no aporta cifras de tokens por segundo.
- Se recomienda verificar la integración real con el ecosistema de inferencia antes de comprometerlo en producción, dado que el modelo destaca por operadores de atención novedosos (KDA/DSA).

## Comparativa con modelos similares

No hay datos verificados de rendimiento ni listados comparativos en la información disponible. Se incluyen los datos declarados por cada familia para los parámetros y el contexto:

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disposición |
|---|---|---|---|---|---|
| Kimi K3.1 Pro (Moonshot AI) | 2,8 T | 104 B | 1.000.000 tokens | `kimi-k3.1-pro` (other) | Pesos abiertos en Hugging Face |
| Kimi K3 (referencia en model card) | no disponible | no disponible | no disponible | no disponible | Modelo base del post-entrenamiento |
| DeepSeek-V3 | 671 B | 37 B | 128 K | MIT (verificar versión) | Pesos abiertos |
| Llama 3.1 405B | 405 B | denso | 128 K | Llama Community | Pesos abiertos |

Las dos cardas inferiores (DeepSeek-V3 y Llama 3.1 405B) se basan en años y arquitecturas conocidas; los datos pueden variar según la revisión exacta y no están verificados en esta ficha. No hay cifras de benchmarks que permitan comparar predicciones reales con estos modelos.

## Limitaciones y advertencias

- Este repositorio no es oficial: lo sube el usuario `TobeGYTTT` (0 descargas, 1 «like» en el momento de la consulta) y no la organización `moonshotai`. Los pesos pueden no coincidir con los oficiales, y no se garantiza la integridad.
- La licencia `kimi-k3.1-pro` (license: other) impone restricciones que hay que leer en el archivo LICENSE indicado en la model card; no se puede asumir uso comercial libre.
- El tamaño del repositorio (~1,56 TB) y la necesidad de pesos en 8 bits encarecen cualquier despliegue en local.
- No se especifican los idiomas soportados, por lo que la cobertura multilingüe no está documentada.
- La model card no enumera benchmarks ni datos de entrenamiento detallados, lo que dificulta la evaluación técnica independiente.
- Los operadores KDA y DSA y la dependencia de `custom_code` reducen la portabilidad frente a transformers estándar y pueden no estar soportados por todos los motores de inferencia.
- La etiqueta `image-text-to-text` indica capacidad multimodal, pero no hay datos sobre resolución, número de imágenes ni métricas de visión.
- Dada la categoría del modelo y la ventana de 1M tokens, el coste de atención y memoria es significativo; hay que planificar el presupuesto de contexto.
- Riesgo de alucinación: no hay cifras publicadas de factualidad; la "mejora en exactitud factual" es una afirmación del autor, no un dato verificado.
- Antes de usarlo en producción conviene auditar los pesos, validar las métricas con casos propios y revisar los términos de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TobeGYTTT/Kimi-K3.1-Pro
- Repositorio oficial (Moonshot AI): https://huggingface.co/moonshotai
- Modelo oficial Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Documentación de API (quickstart): https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Sitio web oficial: https://www.kimi.ai
- Homepage de Moonshot AI: https://www.moonshot.ai
- Cuenta de X (Kimi.ai): https://twitter.com/kimi_moonshot
- Comunidad en Discord: https://discord.gg/TYU2fdJykW
- ModelScope (Moonshot AI): https://modelscope.cn/organization/moonshotai
