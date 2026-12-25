# OSMIA1/OPO-IA-Qwen4-35B-A3B-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-GGUF es una redistribución de los cuantizados GGUF de Unsloth para el modelo Qwen4-35B-A3B, desarrollado por Alibaba Qwen. La ficha corresponde a la subida de OSMIA1 en Hugging Face, que no modifica pesos ni entrenamiento: replica el trabajo de cuantización dinámica GGUF (versión v3.1) publicado por Unsloth y lo redistribuye bajo licencia Apache 2.0.

El modelo base es un transformer híbrido multimodal (lenguaje causal con codificador de visión) de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se añaden 20.000 millones de parámetros de embeddings de n-gramas y 2.000 millones de MTP (multi-token prediction) para decodificación especulativa opcional. Emplea un diseño de atención lineal (Gated DeltaNet) combinada con atención dispersa por bloques, lo que permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de caché reducida.

Su relevancia práctica radica en que ofrece un modelo de gama alta con capacidades agénticas de largo horizonte y visión, en formatos GGUF que se pueden ejecutar localmente en hardware de consumo o servidores modestos. El offload de los embeddings de n-gramas a SSD («Engram») permite, según la documentación de Unsloth, ejecutar una cuantización de 3 bits con solo 18 GB de RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con mezcla de expertos; 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)); añade embeddings de n-gramas y MTP |
| Parámetros totales | 35B activadores + 20B de embeddings de n-gramas + 2B de MTP (metadatos del Hub: 56.376.690.560 parámetros en los pesos) |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantización | GGUF dinámico Unsloth Dynamic v3.1 (varias precisiones; la documentación cita ejecución viable con 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 744,4 GB con múltiples variantes de cuantización) |

## Arquitectura y entrenamiento

El bloque principal combina atención lineal recurrente (Gated DeltaNet: 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con atención dispersa Qwen Sparse Attention (16 cabezas de consulta, 2 de clave/valor, dimensión de cabeza 256, presupuesto de 512 bloques o 2048 tokens) mediante un indexador MQA de 4 cabezas de consulta y 1 compartida. La dimensión oculta es 2048 y el modelo tiene 40 capas organizadas en un patrón repetido de tres bloques DeltaNet + MoE seguidos de un bloque de atención dispersa + MoE.

Cada capa MoE tiene 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados y 1 compartido. Incluye además residuos con compuerta (4 ramas, rango de cuello de botella 256) y una tabla de 10.000.000 de embeddings de bigramas/trigramas insertados en la capa 2, lo que mejora calidad sin aumentar el cómputo por token. Según la documentación de Qwen, el entrenamiento incluye preentrenamiento y postentrenamiento; no se detallan el número de tokens de entrenamiento, la composición del dataset ni los métodos concretos de alineación en la información disponible.

## Capacidades

- Generación de texto conversacional multirrondo.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con codificador de visión.
- Capacidades agénticas de largo horizonte: planificación y ejecución de tareas prolongadas con múltiples pasos.
- Razonamiento y modo de pensamiento configurable (etiquetas think con niveles de esfuerzo diferenciados, según la descripción del modelo base).
- Generación de código, incluida vertiente visual y creativa: desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Comprensión de secuencias muy largas gracias a la ventana nativa de 1.000.000 de tokens.
- Decodificación especulativa mediante módulos MTP opcionales integrados en cada cuantización.
- Uso de habilidades de agente con herramientas y software externo (capacidad descrita en la documentación de Qwen4; no se detallan formatos concretos de tool calling).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento profesional con sesiones largas: el contexto de 1.000.000 de tokens permite cargar documentos extensos, historiales de proyecto o corpus técnicos completos sin troceado agresivo, lo que reduce la fragmentación de la información y las respuestas contradictorias.
- Automatización de flujos agenticos de largo horizonte: tareas que requieren decenas de pasos y estados intermedios se benefician de la eficiencia de la atención lineal y del bajo coste de caché, que hace viable mantener conversaciones y trazas largas en memoria.
- Desarrollo frontend y prototipado visual: al aceptar entrada de imagen y texto, el modelo puede generar y revisar interfaces a partir de capturas o maquetas y mantener el contexto de un proyecto de varias pantallas.
- Atención al cliente multilingüe y de varios turnos: la ventana amplia permite conservar el historial íntegro de un cliente y el catálogo de productos en una sola sesión; habrá que validar el comportamiento por idioma, ya que no consta la lista de idiomas soportados.
- Ejecución local en estaciones de trabajo: las cuantizaciones GGUF dinámicas y el offload de n-gramas a SSD permiten desplegar un modelo multimodal de 35B en equipos con 18-24 GB de RAM/VRAM, útil en entornos sin conexión y con datos sensibles que no pueden salir de la organización.
- Generación de código documentada y revisión de repositorios: el contexto extenso permite cargar varios ficheros y el historial de cambios; el modelo puede analizar el impacto de un parche antes de aplicarlo.
- Investigación y experimentación con arquitecturas híbridas: los formatos GGUF y la compatibilidad con llama.cpp y Unsloth Desktop facilitan la reproducibilidad de experimentos de cuantización y de decodificación especulativa con MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este repositorio de cuantizaciones en la información disponible. La model card remite al blog de Qwen4-35B-A3B y a la documentación de Unsloth, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: depende de la variante GGUF; la documentación de Unsloth indica que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM mediante el offload a SSD de los embeddings de n-gramas («Engram»).
- Repositorio completo: 744,4 GB en disco para todas las variantes; cada versión individual ocupa una fracción de ese total.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de los pesos activos (3B) y el total (35B más 20B de n-gramas), se espera que variantes bajas quepan en GPUs de consumo con 16-24 GB, pero es una deducción de diseño, no un dato publicado.
- Cabe en GPU de consumo: plausible en variantes de baja precisión; no confirmado por cifras oficiales en esta ficha.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (citados en la model card); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponible. El modelo incorpora MTP opcional para acelerar la inferencia y la atención lineal reduce la caché en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-GGUF | 35B totales, 3B activos (+20B n-gramas, +2B MTP) | 1.000.000 tokens | Apache 2.0 | Hugging Face (GGUF, redistribución) |
| unsloth/Qwen4-35B-A3B-GGUF | Mismo modelo base, 35B/3B | 1.000.000 tokens | Apache 2.0 | Hugging Face (fuente original) |
| Qwen/Qwen4-35B-A3B | Mismo modelo base, 35B/3B | 1.000.000 tokens | no disponible en esta ficha | Hugging Face (pesos base) |
| Qwen4-Max | no disponible | no disponible | no disponible | Referenciado en el blog de Qwen |

El repositorio OSMIA1 es una réplica de unsloth/Qwen4-35B-A3B-GGUF; no aporta alteraciones de arquitectura ni de entrenamiento. No hay datos de rendimiento comparativo entre variantes de cuantización en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como cualquier modelo generativo, puede inventar hechos, citas o código; su contexto de 1.000.000 de tokens no elimina la fabricación de información y aumenta el coste de verificación.
- Idiomas soportados no documentados: no se puede asumir un rendimiento homogéneo en castellano u otros idiomas sin evaluación previa.
- Repositorio de terceros: OPO-IA no es el autor original del modelo; conviene verificar la integridad de los ficheros GGUF frente al repositorio de Unsloth y preferir la fuente oficial en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base y las obligaciones de atribución.
- Tamaño del repositorio: 744,4 GB totales; el almacenamiento y la descarga de todas las variantes es inviable en equipos domésticos.
- Dependencia de MTP y de los embeddings de n-gramas: el rendimiento y el consumo real dependen de que el motor de inferencia soporte ambas características; en caso contrario se pierden las ventajas de velocidad y de calidad previstas.
- Capacidades de agente: la documentación describe un comportamiento agéntico reforzado, pero no se detallan los formatos de tool calling ni la fiabilidad en tareas sin supervisión; requiere pruebas en el dominio concreto.
- Modo de pensamiento: el coste de tokens de razonamiento varía según el nivel de esfuerzo configurado; en producción conviene fijar niveles bajos para tareas simples.
- Sin benchmarks propios del repositorio: no se puede contrastar el impacto de estas cuantizaciones dinámicas frente a los pesos originales sin medir.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-GGUF
- Repositorio de cuantizaciones original: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de la memoria Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord del autor de la subida: https://discord.gg/hKrYsatX9X
