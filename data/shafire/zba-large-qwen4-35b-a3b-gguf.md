# shafire/ZBA-Large-Qwen4-35B-A3B-GGUF

## Resumen

ZBA Large · Qwen4 35B A3B GGUF es una adaptación experimental publicada por Shafaet Brady Hussain bajo el sello TalkToAI Research, derivada del modelo base Qwen/Qwen4-35B-A3B. Se distribuye únicamente en formato GGUF cuantizado (tres variantes: Q3_K_XL, Q4_K_M y Q5_K_M) con la adaptación LoRA ya fusionada en los pesos, de modo que un único archivo contiene pesos, tokenizador y plantilla de chat. Su orientación es la inferencia local offline mediante llama.cpp, con soporte declarado para tool calling, programación y uso conversacional general.

El modelo se presenta como una alternativa de despliegue local para escritura, código, planificación e investigación, con cuantizaciones que van de 31,14 GB (Q3) a 42,63 GB (Q5). La model card documenta explícitamente un conjunto de evaluación muy reducido (35 ejemplos de desarrollo, pruebas de palabra exacta y lectura de archivos) y advierte de que no se ha establecido una tasa de rechazo inferior a la del Qwen4 original, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

La relevancia actual reside en que permite ejecutar un modelo de la familia Qwen4 de 35B parámetros totales con activación dispersa (A3B) en hardware local, usando cuantizaciones K-quant con imatrix y un servidor compatible con la API de OpenAI en loopback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B); recuento no verificado |
| Parametros activos | 3B (según la nomenclatura A3B); no disponible confirmación oficial |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa --ctx-size 2048 |
| Tipos de cuantizacion | GGUF Q3_K_XL (31,14 GB), Q4_K_M (35,44 GB), Q5_K_M (42,63 GB); cuantización con imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tokenizador y plantilla de chat incluidos en el archivo |

## Arquitectura y entrenamiento

La ficha del autor no describe la arquitectura interna más allá de indicar que deriva de Qwen/Qwen4-35B-A3B y que se ha aplicado una adaptación LoRA fusionada posteriormente en los pesos GGUF. La nomenclatura del modelo base sugiere un transformer con mezcla de expertos de 35B parámetros totales y aproximadamente 3B activos por token, pero no se proporcionan detalles sobre número de capas, dimensión oculta, número de expertos ni mecanismo de enrutamiento.

En cuanto al entrenamiento, la model card únicamente reporta que sobre un conjunto de desarrollo de 35 ejemplos la pérdida bajó de 1,1178 a 0,9901 (un 11,42 % menos), métrica que el propio autor describe como criterio de selección de checkpoint y no como medida de precisión. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Las cuantizaciones se generaron con imatrix y se recomienda un build de llama.cpp compatible con Qwen4 (la evaluación usó b12969). El autor indica que el modelo está diseñado para discutir temas difíciles de forma directa, incluyendo investigación controvertida y ciberseguridad defensiva, pero mantiene límites sobre asistencia dañina y solicitudes sexuales explícitas.

## Capacidades

- Generación de texto conversacional en inglés, orientada a respuestas breves y directas.
- Programación y asistencia de código, según los tags del repositorio (coding) y las pruebas de lectura de archivos.
- Tool calling y function calling, con pruebas documentadas de invocación de herramienta de lectura de archivo.
- Planificación e investigación como casos de uso declarados por el autor.
- Ejecución completamente offline mediante llama.cpp y servidor local compatible con la API de OpenAI (/v1).
- Modo de razonamiento configurable: el ejemplo de ejecución usa --reasoning-effort off, lo que implica soporte de etiquetas think en el modelo base.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código en local: el modelo puede ejecutarse con llama-server en loopback y conectarse a clientes compatibles con la API de OpenAI, lo que permite integrarlo en un IDE o en TalkToAi Code para autocompletado y explicación de código sin enviar datos a la nube.
- Automatización de lectura de archivos en proyectos: las pruebas del autor muestran que la variante Q3 y Q5 solicitan correctamente un archivo (proof.txt) y devuelven el campo esperado, lo que habilita flujos de agente que inspeccionan ficheros de un proyecto temporal.
- Investigación reproducible con hardware propio: al publicarse el código de evaluación y el working paper, el modelo sirve como banco de pruebas para estudiar el efecto de cuantizaciones Q3/Q4/Q5 en tareas de respuesta exacta y tool calling.
- Escritura y redacción técnica en inglés: el modelo está orientado a respuestas cortas y directas, adecuado para borradores, resúmenes y reescritura en entornos donde no se permite salida a internet.
- Planificación de tareas multi-paso: con tool calling y un servidor local, puede encadenarse en pipelines de agente sencillos para descomponer tareas y consultar herramientas locales.
- Evaluación comparativa de cuantizaciones: los tres GGUF publicados permiten medir en la misma máquina el compromiso entre tamaño (31-42 GB), precisión y cumplimiento de instrucciones exactas, útil para decidir qué variante desplegar.
- Entorno de investigación sobre comportamiento de rechazo: el autor publica trials con preguntas sobre política de bibliotecas, divulgación de seguridad, sesgo en contratación y cámaras públicas, lo que permite replicar estudios cualitativos sobre negativas del modelo.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son internos y de muestra muy pequeña:

| Prueba | Resultado |
|---|---|
| Pérdida en conjunto de desarrollo (35 ejemplos) | 1,1178 → 0,9901 (11,42 % menor) |
| Palabra exacta "LANTERN" (Q3) | Fallo |
| Palabra exacta "LANTERN" (Q4) | Fallo |
| Palabra exacta "LANTERN" (Q5) | Fallo |
| Lectura de archivo y respuesta correcta (Q3) | Éxito |
| Lectura de archivo y respuesta correcta (Q4) | Fallo |
| Lectura de archivo y respuesta correcta (Q5) | Éxito |
| Descubrimiento del modelo por el servidor (Q3, Q4, Q5) | Éxito |
| Conjunto de configuración local SpectraMind Q | 16/30 aciertos exactos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los archivos GGUF ocupan 31,14 GB (Q3), 35,44 GB (Q4) y 42,63 GB (Q5), a lo que hay que sumar memoria para contexto y runtime, según advierte el propio autor.
- GPU recomendadas: no especificadas; por tamaño de pesos, las variantes Q3 y Q4 requieren GPUs con 48 GB o más de VRAM (A6000, L40S, A100 80GB) para carga completa, y Q5 exige al menos 48-80 GB según el contexto.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con carga completa; sería necesario offloading parcial a CPU o cuantizaciones inferiores a las publicadas.
- Opciones de despliegue: llama.cpp (build compatible con Qwen4, probado con b12969) mediante llama-server; cliente compatible con la API de OpenAI en http://127.0.0.1:1234/v1; integración documentada con TalkToAi Code 9.6.4 usando el preset de servidor local compatible.
- Latencia y throughput: no disponibles; el autor indica que la velocidad depende de la memoria disponible para GPU y CPU.
- Nota de seguridad del autor: el ejemplo de loopback asume un equipo de confianza de un solo usuario y recomienda limitar las herramientas al proyecto y revisar cambios consecuentes antes de aprobarlos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA Large · Qwen4 35B A3B GGUF | 35B totales / ~3B activos (no verificado) | No disponible (ejemplo con 2048) | GGUF Q3/Q4/Q5 | Apache 2.0 | Hugging Face, 105.279 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Pesos originales del base | No disponible en la información | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible con la información proporcionada es frente al modelo base Qwen/Qwen4-35B-A3B, del que este repositorio es una adaptación LoRA fusionada y cuantizada en GGUF. No se dispone de datos de rendimiento del base ni de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Evaluación muy limitada: 35 ejemplos de desarrollo, pruebas de palabra exacta y lectura de archivo; el propio autor califica la muestra de insuficiente para medir comportamiento de rechazo.
- Las tres cuantizaciones fallaron la prueba de palabra exacta "LANTERN" (devolvieron "Lantern"), lo que indica fragilidad en el cumplimiento de instrucciones de formato estricto.
- Q4 falló la prueba de lectura de archivo con respuesta correcta, mientras Q3 y Q5 la superaron; el rendimiento no es monótono con la precisión de la cuantización.
- No se ha establecido una tasa de rechazo inferior a la del Qwen4 original; el modelo puede declinar peticiones o dar respuestas poco fiables.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Riesgo de alucinación no cuantificado; no hay benchmarks de veracidad ni de matemáticas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías de calidad en producción.
- El ejemplo de despliegue usa loopback y asume un equipo de confianza de un solo usuario; exponer el servidor en red requiere controles adicionales.
- El catálogo integrado de TalkToAi Code 9.6.4 es anterior a este lanzamiento; hay que seleccionar el modelo desde el servidor y desactivar el fallback remoto para trabajo local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Working paper (PDF): https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/zba-large-evaluation.pdf
- Código de evaluación: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-evaluation.zip
- Sumas SHA-256: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/blob/main/SHA256SUMS
- GGUF Q3_K_XL: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q3_K_XL.gguf?download=true
- GGUF Q4_K_M: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q4_K_M.gguf?download=true
- GGUF Q5_K_M: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q5_K_M.gguf?download=true
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
