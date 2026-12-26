# Paysnatal/Hy-MT3-1.8B-4bit

## Resumen

Hy-MT3-1.8B-4bit es una copia espejo, sin modificaciones en los ficheros de pesos, de la conversión a MLX en cuantización de 4 bits del modelo de traducción tencent/Hy-MT3-1.8B desarrollado por Tencent. El repositorio lo publica el usuario Paysnatal con el único propósito de servir como fuente de descarga alternativa de los archivos que la aplicación SaidIn para Mac descarga para realizar traducción en el dispositivo.

El modelo subyacente es un transformer denso de 1.800 millones de parámetros (según el nombre del modelo base) de la familia hunyuan_v1_dense, distribuido en formato safetensors y preparado para ejecutarse con la librería MLX de Apple en hardware con Apple Silicon. La conversión y la cuantización a 4 bits las realizó NetProjects (Internet Projects Ltd) en el repositorio netprojects/Hy-MT3-1.8B-MLX-4bit, y esta copia mantiene exactamente los mismos bytes de ese revisión.

Su relevancia práctica es acotada: se trata de un artefacto de respaldo para una aplicación concreta de traducción local en macOS, no de una publicación oficial del modelo. La licencia Apache 2.0 permite su uso y redistribución, pero el propio autor advierte de que esta copia no está afiliada ni respaldada por Tencent ni por el conversor, y recomienda acudir a los repositorios originales para cualquier uso distinto de SaidIn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso; detalles internos no disponibles) |
| Parametros totales | 1.800 millones (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantización MLX); no se detallan otros formatos |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx; tamaño del repo 1,0 GB) |

## Arquitectura y entrenamiento

El repositorio corresponde a una conversión con MLX y cuantización a 4 bits de tencent/Hy-MT3-1.8B. La arquitectura declarada en los tags es hunyuan_v1_dense, lo que indica un modelo denso de la familia Hunyuan de Tencent con 1.800 millones de parámetros según la nomenclatura del modelo base. No se dispone de información sobre el número de capas, dimensiones de atención, tipo de normalización ni mecanismos de atención empleados en esta copia.

Tampoco se han publicado en la información disponible detalles sobre los datos de entrenamiento: número de tokens, composición del corpus, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas. El README únicamente documenta el proceso de conversión y cuantización: la versión MLX 4-bit proviene de netprojects/Hy-MT3-1.8B-MLX-4bit (revisión a572655f) y esta copia replica esos bytes sin cambios, sustituyendo solo el README.

## Capacidades

- Traducción automática en el dispositivo: es el uso previsto principal, tal y como indica el README al referirse a la aplicación SaidIn para Mac.
- Ejecución local con MLX en Apple Silicon, lo que permite inferencia sin conexión y sin enviar texto a servidores externos.
- Generación de texto en el marco de un modelo de lenguaje transformer denso (capacidades concretas de otros dominios no documentadas).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no se declara la lista de idiomas soportados, aunque el propósito declarado es la traducción.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Traducción local en macOS mediante la aplicación SaidIn: el paquete está pensado exactamente para que dicha aplicación descargue los pesos cuantizados a 4 bits y ejecute la traducción en el dispositivo con MLX, sin depender de servicios en la nube.
- Copia de seguridad de la descarga de SaidIn: al ser un espejo byte a byte del artefacto original, sirve como fuente alternativa si el repositorio de NetProjects no está accesible, manteniendo la misma integridad de ficheros.
- Traducción de documentos personales con privacidad por diseño: al ejecutarse localmente en Apple Silicon, permite traducir textos sensibles (correos, contratos, notas) sin salida de datos a terceros.
- Traducción integrada en flujos de trabajo de escritorio: mediante la librería MLX se puede invocar el modelo desde scripts de automatización en macOS para traducir ficheros de texto o subtítulos por lotes.
- Prototipado de aplicaciones de traducción en Apple Silicon: el formato MLX 4-bit y el tamaño de repositorio de 1,0 GB facilitan probar modelos de traducción en equipos con memoria unificada moderada.
- Evaluación comparativa de cuantizaciones: al ser una cuantización 4-bit de un modelo de 1.800 millones de parámetros, puede usarse para medir la degradación de calidad frente a la versión original de Tencent en cargas de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,0 GB en disco para los pesos cuantizados a 4 bits; la memoria en ejecución será algo superior por el contexto y los búferes de cálculo, pero no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Compatibilidad con GPU de consumo: el artefacto está preparado para MLX, por lo que no es directamente utilizable en GPU NVIDIA o AMD sin reconversión a otro formato.
- Opciones de despliegue: MLX (librería declarada en el repositorio). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paysnatal/Hy-MT3-1.8B-4bit | 1.800 millones (según nombre, no verificado) | no disponible | safetensors + MLX 4-bit | Apache 2.0 | Espejo no oficial en Hugging Face |
| tencent/Hy-MT3-1.8B | 1.800 millones (según nombre) | no disponible | no disponible en la información | Apache 2.0 (según licencia del espejo) | Repositorio oficial de Tencent |
| netprojects/Hy-MT3-1.8B-MLX-4bit | 1.800 millones (según nombre) | no disponible | safetensors + MLX 4-bit | Apache 2.0 (según licencia del espejo) | Repositorio del conversor |

La comparativa se limita a las tres variantes del mismo modelo base; no se dispone de datos de rendimiento ni de otros modelos de traducción comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: el propio autor indica que no está afiliado ni respaldado por Tencent ni por el conversor, y recomienda usar los repositorios originales para cualquier fin distinto de SaidIn.
- Los ficheros de pesos son idénticos a los de netprojects/Hy-MT3-1.8B-MLX-4bit en la revisión a572655f; solo se ha sustituido el README.
- La cuantización a 4 bits puede introducir pérdida de calidad en la traducción frente a la versión original sin cuantizar; no se han publicado métricas que cuantifiquen esa degradación.
- No se declara la lista de idiomas soportados ni la longitud de contexto, por lo que no es posible garantizar el comportamiento en pares de idiomas concretos o con entradas largas.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación disponible.
- El formato MLX restringe el despliegue a hardware Apple; para otros entornos habría que partir del modelo base y reconvertir.
- El recuento de parámetros no está verificado y procede únicamente del nombre del modelo base; no debe inferirse el consumo de memoria a partir de él.
- La licencia Apache 2.0 permite uso comercial y redistribución, pero conviene conservar los ficheros LICENSE.txt y NOTICE incluidos en el repositorio.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Paysnatal/Hy-MT3-1.8B-4bit
- Modelo base oficial: https://huggingface.co/tencent/Hy-MT3-1.8B (revisión 57bf8ed7fc31768b33da091fdfe0bd018d94567e: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/57bf8ed7fc31768b33da091fdfe0bd018d94567e)
- Conversión MLX 4-bit original: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit (revisión a572655f84438b228263a278e4da57e79c3a3806: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit/tree/a572655f84438b228263a278e4da57e79c3a3806)
