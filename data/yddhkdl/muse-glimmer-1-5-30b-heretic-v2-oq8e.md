# yddhkdl/Muse-Glimmer-1.5-30B-heretic-v2-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-oQ8e es una cuantización mixta en formato MLX del modelo Muse-Glimmer 1.5 de 30B de parámetros, publicada por el usuario yddhkdl. El checkpoint combina pesos en 8 bits afín (grupo de 64) para el 93,5 % de los parámetros lógicos con pesos en BF16 para el 6,5 % restante, lo que da una media efectiva de 8,984 bits por peso y un tamaño de repositorio de 33,5 GB.

El modelo incluye dos componentes diferenciados: un modelo de lenguaje de 27,855B de parámetros lógicos y un módulo de visión de 1,922B, lo que indica capacidades multimodales (texto e imagen). La cuantización está pensada para ejecución en hardware Apple Silicon mediante la librería MLX y la herramienta oMLX v0.8.9, con el objetivo de reducir el espacio de almacenamiento y los requisitos de memoria respecto al checkpoint original en precisión completa.

La relevancia de esta ficha es limitada por la ausencia de información pública: el repositorio no incluye model card descriptiva del modelo base, licencia, idiomas soportados ni resultados de evaluación. Se trata de un artefacto de cuantización de terceros, no de un lanzamiento oficial, y su uso en producción requiere verificar la procedencia y los términos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre del tag `muse_glimmer` sugiere una familia propia; no se documenta si es transformer denso, MoE o híbrido) |
| Parametros totales | 29,777B lógicos (27,855B en el modelo de lenguaje + 1,922B en el módulo de visión). El recuento no está verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 8-bit afín con grupo de 64 (93,541 % de los pesos lógicos) y BF16 (6,459 %). Media efectiva de 8,984 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors), cuantización oQ de oMLX v0.8.9 |
| Tamano del repositorio | 33,5 GB (33,441 GB / 31,144 GiB de almacenamiento de tensores) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base: no se documenta si emplea atención estándar, atención lineal, mezcla de expertos o una combinación híbrida. El checkpoint sí revela una estructura multimodal con dos bloques diferenciados por tamaño: un modelo de lenguaje de 27,855B de parámetros lógicos (29,597 GB de almacenamiento) y un codificador o módulo de visión de 1,922B (3,844 GB). El módulo de visión se mantiene íntegramente en BF16, mientras que el modelo de lenguaje usa cuantización afín de 8 bits con grupo de 64 en su práctica totalidad.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, fases de ajuste (SFT, RLHF, DPO) ni innovaciones técnicas. La única información técnica verificable es el esquema de cuantización: oQ de oMLX v0.8.9 aplica precisión mixta asignando 8 bits con grupo de 64 a los tensores menos sensibles y BF16 a los más sensibles, lo que reduce el peso total a 31,144 GiB de tensores frente a los aproximadamente 59,5 GB que ocuparía el mismo modelo en BF16 puro. El autor indica que el checkpoint se re-cuantizó el 2026-12-24 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento: capacidad esperable por el componente de lenguaje de 27,855B, aunque no hay evaluación publicada que lo confirme.
- Procesamiento de imagen: el checkpoint incluye un módulo de visión de 1,922B de parámetros, lo que indica soporte multimodal (entrada de imágenes junto a texto).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Otras capacidades (audio, vídeo, generación de código): no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización de 8 bits permiten cargar un modelo de ~30B de parámetros en equipos con memoria unificada de 36-64 GB, algo inviable con el checkpoint en BF16. Es el caso de uso principal y el único claramente respaldado por el formato del artefacto.
- Prototipado de aplicaciones multimodales en local: el módulo de visión integrado permite experimentar con tareas de imagen y texto (descripción de imágenes, preguntas sobre capturas) sin depender de APIs externas, siempre que se valide la calidad del modelo base.
- Evaluación comparativa de técnicas de cuantización: el checkpoint documenta con precisión la distribución de bits por componente, lo que lo convierte en un caso de estudio útil para medir el impacto de la cuantización mixta (8-bit afín frente a BF16) en perplejidad y calidad de generación.
- Investigación sobre modelos "heretic" (abliterated): el sufijo del nombre sugiere una variante con rechazos reducidos; puede usarse en estudios sobre alineación y seguridad, con las advertencias correspondientes.
- Servicio de generación de texto en estación de trabajo: mediante MLX se puede exponer un endpoint local para tareas de resumen, redacción o extracción de información en entornos con requisitos de privacidad, sin salida de datos a la nube.
- Base para fine-tuning o destilación: los pesos en safetensors permiten inspeccionar y reutilizar componentes (por ejemplo, el módulo de visión en BF16) en pipelines de investigación, aunque la licencia no disponible impide confirmar si el uso comercial está permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores ocupan 31,144 GiB (33,441 GB). Con overhead de carga, KV cache y activaciones, se recomienda un mínimo de 40-48 GB de memoria unificada para contexto moderado; para contextos largos, 64 GB o más.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Max/Ultra, M3 Max/Ultra, M4 Max), dado que el formato es MLX. No es directamente ejecutable en GPU NVIDIA o AMD sin reconvertir los pesos.
- Cabe en GPU de consumo: sí, en Mac con 48-64 GB de memoria unificada. No cabe en GPUs de consumo con 24 GB (RTX 4090) en este formato.
- Opciones de despliegue: MLX y oMLX (herramienta con la que se cuantizó). vLLM, llama.cpp, Ollama y TGI no soportan MLX de forma nativa; requerirían conversión previa a otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparativa rigurosa. A título orientativo por tamaño y formato:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-heretic-v2-oQ8e | 29,777B lógicos | No disponible | MLX 8-bit mixto | No disponible | Hugging Face (0 descargas) |
| Checkpoint original Muse-Glimmer 1.5 30B | ~30B | No disponible | No disponible | No disponible | No localizado en la información proporcionada |
| Alternativas de ~30B en MLX (p. ej. familias Qwen o Llama) | ~30B | Variable | MLX 4/8-bit | Variable | Hugging Face |

La comparativa con modelos concretos no está disponible porque no se ha proporcionado información sobre ellos en esta búsqueda.

## Limitaciones y advertencias

- Procedencia no verificada: el repositorio pertenece a un usuario individual (yddhkdl) con 0 descargas y 0 likes, sin model card descriptiva del modelo base. No hay garantía de que los pesos correspondan al modelo que indica el nombre.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. No debe desplegarse en producción sin aclarar los términos del modelo original.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks publicados no hay forma de acotarlo.
- Sesgos: no documentados; el sufijo "heretic" sugiere una variante con rechazos reducidos, lo que puede aumentar la probabilidad de contenido inapropiado o inseguro.
- Cuantización con pérdida: el 93,5 % de los pesos está en 8 bits, lo que introduce degradación respecto a BF16; el impacto real no está medido.
- Restricción de plataforma: el formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores NVIDIA sin conversión.
- Recuento de parámetros sin verificar: el propio repositorio advierte que el número de parámetros no está confirmado.
- Sin contexto documentado: la longitud de contexto es desconocida, lo que impide planificar aplicaciones con ventanas largas.
- Fecha de creación futura (2026-12-23): el metadato del repositorio indica una fecha posterior a la actual, lo que refuerza la necesidad de precaución sobre el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/yddhkdl/Muse-Glimmer-1.5-30B-heretic-v2-oQ8e
- Herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
