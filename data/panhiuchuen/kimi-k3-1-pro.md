# panhiuchuen/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo abierto, nativamente multimodal y orientado a agentes, desarrollado por Moonshot AI. Se presenta como el primer modelo de la serie K3.1 y como el modelo de clase 3T más capaz del laboratorio hasta la fecha. Parte de Kimi K3 y se somete a un post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios, con mejoras declaradas en programación, creación 3D, investigación financiera y precisión factual.

La arquitectura es de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activos por token, distribuidos en 93 capas. La composición de atención combina 69 capas KDA (atención por decaimiento) y 24 capas Gated DSA, con una ventana de contexto de 1.000.000 de tokens. Incluye 896 expertos con 16 seleccionados por token y 2 expertos compartidos, además de una dimensión latente de MoE de 3584.

Es relevante ahora porque combina una ventana de contexto de un millón de tokens con capacidades multimodales (entrada de imagen y texto), soporte para uso conversacional y un pipeline orientado a agentes, todo con pesos abiertos. La contrapartida práctica es el tamaño: el repositorio ocupa 1561,4 GB, lo que sitúa la inferencia local fuera del alcance de hardware de consumo y obliga a despliegues multi-GPU o a cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA y 24 capas Gated DSA; 93 capas en total, 1 capa densa |
| Parametros totales | 2,8T |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 8-bit (etiqueta compressed-tensors); no se detallan otros formatos en la model card |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | "kimi-k3.1-pro" bajo licencia `other` |
| Formato de pesos | safetensors (con compressed-tensors) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza del indice DSA | 128 |
| Cabezas del indice DSA | 32 |
| Top-K del indice DSA | 2048 |
| Dimension latente de MoE | 3584 |
| Dimension oculta por experto (MoE) | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160.000 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con atención híbrida. De las 93 capas, 69 usan KDA y 24 usan Gated DSA; esta última incorpora un mecanismo de indexado con 32 cabezas de dimensión 128 y un top-K de 2048, lo que permite seleccionar un subconjunto de claves relevante en secuencias largas. La dimensión oculta de atención es 7168 con 96 cabezas. El bloque MoE opera con 896 expertos de dimensión oculta 3072, de los que se activan 16 por token más 2 expertos compartidos, sobre una dimensión latente de 3584.

El post-entrenamiento se realiza desde Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si hubo fases específicas de RLHF o DPO más allá de la mención al refuerzo conjunto. El modelo se distribuye con pesos en 8 bits bajo compressed-tensors, y la composición multimodal se refleja en el pipeline `image-text-to-text`, aunque la model card no describe en detalle el codificador de visión ni la estrategia de integración de imágenes.

## Capacidades

- Generación de texto y razonamiento multi-paso, con ventana de contexto de hasta 1.000.000 de tokens.
- Programación: la model card destaca mejoras sustanciales en código tras el post-entrenamiento con RL.
- Creación 3D: capacidad destacada explícitamente entre las mejoras de la versión.
- Investigación financiera y análisis factual, con mejoras declaradas en precisión factual.
- Capacidades de agente: el modelo se define como "agentic", lo que implica planificación y ejecución de tareas encadenadas.
- Multimodalidad nativa: entrada de imagen y texto, con salida de texto (pipeline image-text-to-text).
- Uso conversacional, según las etiquetas de la model card.
- Compatibilidad con endpoints y con la librería `transformers`, con código personalizado (`custom_code`).
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.
- Idiomas concretos: no disponibles en la model card.

## Casos de uso

- Análisis de repositorios completos: con 1.000.000 de tokens de contexto, el modelo puede ingerir un repositorio de tamaño medio, una base de código heredada o una colección extensa de documentación y responder preguntas de arquitectura o localizar defectos sin trocear el material en fragmentos.
- Investigación financiera asistida: la model card cita mejoras en investigación financiera y precisión factual; encaja en pipelines que ingestan informes anuales, transcripciones de resultados y notas de prensa para producir resúmenes comparativos con trazabilidad a las fuentes dentro del contexto.
- Agentes de automatización de tareas encadenadas: el entrenamiento con RL sobre dominios downstream y su naturaleza de agente lo hacen adecuado para flujos de planificación, llamadas a herramientas y verificación de resultados intermedios, con contexto largo para mantener el estado de la tarea.
- Generación y revisión de código en integración continua: puede revisar diffs, detectar regresiones y proponer parches en un pipeline de CI/CD, aprovechando el contexto largo para incluir el histórico de cambios y los archivos relacionados.
- Creación 3D asistida: la model card destaca mejoras en creación 3D, lo que permite usarlo en herramientas de prototipado que generan descripciones técnicas de escenas, volúmenes o activos 3D a partir de referencias textuales e imágenes.
- Atención multimodal sobre documentación técnica: al aceptar imágenes y texto, sirve para interpretar capturas de pantalla, diagramas de arquitectura o tablas escaneadas junto con documentación escrita, útil en soporte técnico de nivel avanzado.
- Procesamiento de documentos extensos con requisitos de precisión: contratos, expedientes regulatorios o literatura científica de cientos de páginas, donde la ventana de un millón de tokens evita pérdidas de información por chunking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe mejoras cualitativas en programación, creación 3D, investigación financiera y precisión factual, pero no incluye tablas con cifras de MMLU, HumanEval, GSM8K u otros conjuntos de evaluación.

## Requisitos de hardware

- Tamaño del repositorio: 1561,4 GB, lo que indica el volumen de pesos distribuido; la estimación derivada de parámetros (2,8T) es coherente con ese orden de magnitud.
- VRAM para inferencia: no disponible de forma explícita. Para referencia de orden de magnitud, 2,8T de parámetros en bf16 exigirían del orden de terabytes de memoria, y la versión en 8 bits del repositorio sigue requiriendo un entorno multi-GPU de gran escala.
- GPU recomendadas: no disponibles en la información proporcionada; por el volumen de pesos, el despliegue está orientado a nodos con múltiples aceleradores (clase H100/B200 o equivalente), no a GPU individuales.
- GPU de consumo: no cabe en tarjetas de consumo (RTX 4090 y similares) ni en configuraciones de escritorio con VRAM convencional.
- Opciones de despliegue: compatible con `transformers`; el uso de código personalizado implica cargar la definición de arquitectura propia (`kimi_k31`) y el formato compressed-tensors. No se confirma en la información disponible el soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T / 104B (MoE) | 1.000.000 | imagen + texto | kimi-k3.1-pro (other) | Pesos abiertos en Hugging Face (repo 1561,4 GB) |
| Kimi K3 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Origen del post-entrenamiento; disponible según Moonshot AI |
| Alternativas comparables de clase 3T | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite ubicar Kimi K3 como predecesor directo del que deriva este modelo. No hay datos de parámetros, contexto ni rendimiento de modelos competidores en el material disponible, por lo que no se puede elaborar una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la model card; el entrenamiento con RL en cientos de dominios puede heredar los sesgos de los datos y de las recompensas, pero no hay datos concretos.
- Alucinación: la model card reivindica mejoras en precisión factual, pero no aporta tasas de error medidas; en tareas de investigación financiera o de código en producción conviene validar las salidas contra fuentes.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en castellano sin evaluaciones propias.
- Licencia: la licencia es "kimi-k3.1-pro" bajo la categoría `other`; no se detallan en la información disponible las condiciones de uso comercial, por lo que es imprescindible revisar el archivo LICENSE antes de desplegar en producción.
- Tamaño: el repositorio ocupa 1561,4 GB y el modelo tiene 2,8T de parámetros, lo que restringe su uso a infraestructura multi-GPU y no a entornos locales.
- Código personalizado: las etiquetas indican `custom_code`, lo que implica que cargar el modelo requiere confiar en la implementación remota del autor y usar la versión de `transformers` compatible.
- Recuento de parámetros: la plataforma indica que el recuento de parámetros no está verificado; los datos de tamaño proceden de la model card.
- Dependencia del proveedor: la model card apunta a la API y la documentación de Moonshot AI, por lo que parte del valor añadido puede requerir servicios propietarios adicionales.
- Repositorio con 0 descargas y 0 likes: no hay validación de la comunidad en la fecha de la ficha; se desconoce si la subida por parte de la cuenta `panhiuchuen` corresponde a una réplica fiel del modelo oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/panhiuchuen/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Licencia en el repositorio oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Sitio de Kimi: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter) de Kimi: https://twitter.com/kimi_moonshot
- Discord de Kimi: https://discord.gg/TYU2fdJykW
- Organización en ModelScope: https://modelscope.cn/organization/moonshotai
