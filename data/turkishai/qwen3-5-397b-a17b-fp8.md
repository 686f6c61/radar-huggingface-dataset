# turkishai/Qwen3.5-397B-A17B-FP8

## Resumen
Qwen3.5-397B-A17B-FP8 es la version cuantizada en FP8 del modelo multimodal Qwen3.5 desarrollado por Alibaba (repositorio replicado por turkishai). Se trata de un modelo de lenguaje y vision de arquitectura hibrida que combina Gated Delta Networks con un Mixture-of-Experts disperso, con 403.397 millones de parametros totales y un modelo base de 397B/A17B (17B activos segun la nomenclatura). La cuantizacion FP8 reduce el peso de almacenamiento a un repositorio de 406,2 GB (aproximadamente la mitad de lo que seria en BF16), lo que lo hace desplegable en infraestructura de GPU de gama alta.

El modelo resuelve tareas de generacion de texto, razonamiento, programacion, agentes y comprension visual dentro de un unico modelo, con un fusionamiento temprano vision-lenguaje que segun la tarjeta del autor iguala o supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. Su relevancia inmediata radica en que combina una ventana de contexto muy amplia (el servicio gestionado Qwen3.5-Plus ofrece 1M tokens por defecto) con una arquitectura de inferencia de alta eficiencia y un soporte ampliado a 201 idiomas y dialectos, todo bajo licencia Apache 2.0.

La cuantizacion utiliza FP8 de grano fino con bloques de 128, y segun la model card sus metricas de rendimiento son practicamente identicas a las del modelo original. Esta replicación concreta de turkishai ha recibido 42 descargas y 0 likes, lo que la convierte en una opcion poco utilizada comparada con la version oficial de Qwen.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hybrcitation: Gated Delta Networks + sparse Mixture-of-Experts (MoE) |
| Parametros totales | 403.397.928.944 (metadatos Hub) |
| Parametros activos | 17B (segun denominacion A17B) |
| Longitud de contexto | No disponible en la model card (1M tokens en el servicio gestionado Qwen3.5-Plus) |
| Tipos de cuantizacion | FP8 de grano fino, block size 128 |
| Idiomas soportados | 201 idiomas y dialectos (segun highlights de Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, transformers; compatible con vLLM, SGLang, KTransformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 406,2 GB |
| Modelo base | Qwen/Qwen3.5-397B-A17B (version FP8 oficial: Qwen/Qwen3.5-397B-A17B-FP8) |

## Arquitectura y entrenamiento
Qwen3.5 emplea una arquitectura hibrida que combina Gated Delta Networks con un Mixture-of-Experts disperso. La idea de las Gated Delta Networks es reducir la complejidad del mecanismo de atencion clasico manteniendo, o incluso mejorando, la capacidad del modelo; al convivir con un MoE disperso, se obtiene un modelo con 403B parametros totales pero donde solo se activan aproximadamente 17B por token, lo que produce inferencia de alto throughput con latencia minima y costes reducidos.

En cuanto al entrenamiento, la model card destaca un fusionamiento temprano de tokens multimodales que, segun el autor, alcanza paridad con Qwen3 y supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Tambien se menciona un escalado de RL sobre entornos de un millon de agentes con distribuciones de tareas progresivamente complejas, y una eficiencia de entrenamiento multimodal cercana al 100% respecto al entrenamiento solo textual. La cuantizacion FP8 es realizada mediante un procedimiento de grano fino con bloques de 128, cuyos resultados casi reproducen el modelo original. No se proporcionan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento multi-turno.
- Generacion de codigo y resolucion de tareas de programacion.
- Comprension visual: el pipeline es image-text-to-text; incluye lectura de graficos y comparacion de valores, como ilustra el ejemplo de la model card (leer un grafico de barras y calcular incrementos entre meses).
- Razonamiento multi-paso y soporte de agentes, con escalado especifico mediante RL sobre millones de entornos de agentes.
- Tool calling y function calling (la version gestionada Qwen3.5-Plus incluye herramientas integradas y uso adaptativo de herramientas).
- Cobertura multilingue de 201 idiomas y dialectos.
- Modo de razonamiento extendido, si la model card lo menciona mediante etiquetas think.
- Compatibilidad con marcos de inferencia: Transformers, vLLM, SGLang y KTransformers.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno complejas y, en la variante gestionada, con contexto de 1M tokens; el contexto largo permite mantener el historial completo de un cliente sin truncar. apto para la variante FP8 por su coste de inferencia reducido en produccion.
- Analisis automatico de documentos con imagenes: desde la extraccion de datos de graficos, tablas o capturas de pantalla hasta la comparacion de series. Es la aplicacion que ilustra directamente la model card con graficos de bibliotecas turcas.
- Generacion de codigo en produccion: el soporte de tool calling y su integracion con vLLM/SGLang permiten incorporarlo en pipelines de CI/CD para revision de codigo, generacion de tests o agentes de programacion.
- Agentes de larga duracion: el entrenamiento con RL sobre entornos de agentes de un millon de tareas lo hace apropiado para workflows automatizados de multiples pasos, por ejemplo orquestacion de herramientas o procesos de investigacion con verificacion intermedia.
- Asistentes de investigacion y analisis tecnico: con 201 idiomas, el modelo puede resumir articulos, comparar documentacion en distintos idiomas o extraer conclusiones de informes con imagenes incluidas.
- Despliegue multilingue: aplicaciones que deben atender a usuarios en muchos idiomas y dialectos sin modelos separados por region; el FP8 reduce el coste asociado a tener un modelo tan grande en produccion.
- Razonamiento sobre datos visuales y scientific: para tratar de manera conjunta texto e imagenes en entornos donde el coste de un modelo multimodal de calidad sea un factor (la cuantizacion FP8 lo reduce frente al BF16).

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks detallados en la informacion proporcionada. La model card incluye una imagen de resultados de benchmark (`qwen3.5_397b_a17b_score.png`) y remite al blog [qwen.ai/blog?id=qwen3.5](https://qwen.ai/blog?id=qwen3.5); en el texto no figuran tablas con valores (MMLU, HumanEval, GSM8K, etc.). La unica afirmacion cuantitativa directa es que la cuantizacion FP8 tiene metricas de rendimiento practicamente identicas a las del modelo original, y que Qwen3.5 supera a los modelos Qwen3-VL en los benchmarks mencionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra directa; los pesos en FP8 ocupan aproximadamente 406 GB (tamano total del repositorio), por lo que se necesita infraestructura multi-GPU de minimo varios centenares de GB de memoria para cargar el modelo completo.
- GPU recomendadas: por tamano del modelo, nodos multi-GPU con GPU de centro de datos como H100 (80 GB), A100 (80 GB) o equivalentes de 80 GB+; con la cuantizacion FP8, el numero de GPU necesario se reduce respecto a BF16.
- ¿Cabe en GPU consumer? No en una sola tarjeta de 24-48 GB; no cabe en una RTX 4090 sin tecnicas de offloading, que serian impracticables para 406 GB de pesos.
- Opciones de despliegue: vLLM, SGLang, KTransformers y Hugging Face Transformers; la model card confirma compatibilidad con los cuatro. No se cita intento de ejecucion con llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card afirma que la arquitectura hibrida y el MoE aportan inferencia de alto throughput y minima latencia, pero sin cifras.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-FP8 (turkishai) | 403B / 17B | no disponible | Apache 2.0 | HF: turkishai | Replicacion con pesos FP8 oficiales de Qwen; 42 descargas |
| Qwen3.5-397B-A17B-FP8 (oficial Qwen) | 403B / 17B | no disponible | Apache 2.0 | HF: Qwen | Mismo modelo oficial, fuente original con mas uso y soporte |
| Qwen3.5-397B-A17B (BF16) | 403B / 17B | no disponible | Apache 2.0 | HF: Qwen | Precision completa; mayor requisito de hardware |
| Qwen3.5-Plus | no disponible | 1M tokens por defecto | Servicio gestionado | Alibaba Cloud Model Studio | Version alojada con contexto de 1M y herramientas integradas |

Los detalles comparativos adicionales, como resultados de benchmarks frente a otras arquitecturas, no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una replicacion subida por turkishai con solo 42 descargas y 0 likes; para produccion conviene usar la fuente oficial Qwen/Qwen3.5-397B-A17B-FP8, que incluye la version de referencia con estrella y el historial de diffs.
- La longitud de contexto real no aparece en la model card; aunque el servicio gestionado Qwen3.5-Plus ofrece 1M tokens, no se confirma que esta copia FP8 herede esa ventana.
- Las metricas de "rendimiento casi identico al original" son una afirmacion de la tarjeta; no se aportan tablas de evaluacion comparativa verificable.
- Riesgo de alucinacion: no documentado explicitamente en la model card, pero presente en modelos de lenguaje de este tamano; las tareas sobre imagenes pueden producir valores incorrectos si el grafico es ambiguo.
- Sesgos: no se documentan sesgos conocidos ni procedimientos de alineacion concretos en la informacion disponible.
- Licencia Apache 2.0 sin restricciones comerciales; la licencia de la copia replica la del modelo base.
- La cuantizacion FP8 requiere backend con soporte de FP8 (vLLM, SGLang, KTransformers); el uso en Transformers depende de kernels compatibles.
- Se advierte que el comando de descarga puede volver a bajar pesos cuantizados en el repositorio local; el repositorio pesa 406,2 GB.

## Enlaces
- Copia en Hugging Face: https://huggingface.co/turkishai/Qwen3.5-397B-A17B-FP8
- Repositorio oficial del modelo FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Modelo base original (BF16): https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Version de referencia citada por el autor: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8/tree/ea5b4f81096f3901c91dea97f81324302495781d
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio: https://modelstudio.alibabacloud.com/
- Guia de usuario de la API: https://www.alibabacloud.com/help/en/model-studio/text-generation
- Dataset para pruebas de graficos en turco: https://huggingface.co/datasets/alpsei/chartqa-turkish-5k
- Tarjeta de experimentacion de turkishai: https://turkishai-blog.static.hf.space/kartlar/qwen3-5-397b-a17b-fp8.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Otros modelos de turkishai: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
