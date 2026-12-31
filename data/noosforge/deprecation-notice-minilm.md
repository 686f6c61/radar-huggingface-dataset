# noosforge/deprecation-notice-minilm

## Resumen

`noosforge/deprecation-notice-minilm` es un clasificador binario de texto en ingles que decide si una linea de changelog, una nota de version o un anuncio de proveedor comunica que algo deja de existir: una retirada, una eliminacion o el fin de soporte. Lo desarrolla el autor `noosforge` (vinculado al proyecto NoosBridge) mediante un fine-tuning en tres rondas sobre `sentence-transformers/all-MiniLM-L6-v2`, con 22,7 millones de parametros y una ventana practica de unos 400 caracteres (96 tokens con truncado).

Su relevancia es operativa mas que academica: no pretenden sustituir a un LLM, sino filtrar el ruido de las busquedas por palabras clave. Segun la model card, de las lineas que una expresion regular marca como candidatas, solo el 42-60 % son avisos reales; el modelo reordena esas candidatas para que con unas 664 lineas leidas (en lugar de 1.281) aparezca el 95 % de los avisos correctos en el conjunto de Microsoft. Es una herramienta barata, pequena y rapida para pipelines de vigilancia de deprecaciones.

El modelo es de dominio muy acotado, solo en ingles, sin capacidades generativas ni de razonamiento, y esta pensado para ejecutarse en CPU o en una GPU de gama baja con muy baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, derivado de `sentence-transformers/all-MiniLM-L6-v2`) para clasificacion de secuencias |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens con truncado; equivalente a unos 400 caracteres; la model card recomienda tomar inicio y posicion candidata separados por ` \| ` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de transformers/optimum) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |
| Tarea (pipeline) | `text-classification` (etiquetas `yes`/`no` implícitas) |
| Modelo base | `sentence-transformers/all-MiniLM-L6-v2` |
| Tamano del repositorio | ~0,1 GB |
| Compatibilidad | Text Embeddings Inference, endpoints compatible |
| Descargas / likes | 0 / 0 (a fecha de la informacion proporcionada) |

## Arquitectura y entrenamiento

Parte de `sentence-transformers/all-MiniLM-L6-v2`, un MiniLM de 6 capas y 22,7 millones de parametros, y se reutiliza como encoder para clasificacion con cabecera de texto-clasificacion. El fine-tuning se hizo con NoosBridge 0.6.1 en tres rondas, con criterio de promocion explicito: una version nueva solo sustituye a la anterior si obtiene mejor puntuacion.

Los datos son etiquetas curadas, no generadas por IA. Por un lado, lineas de changelogs de proyectos publicos bajo licencias MIT, Apache-2.0 y BSD-3-Clause (listados en `sources.txt`), donde el encabezado de la seccion (`Removed`, `Fixed`, etc.) determina la etiqueta. Por otro, notas de version de Google Cloud hasta 2025, publicadas por Google bajo CC BY 4.0, usando la categoria otorgada por Google y eliminando marcas y enlaces. Ademas se anaden 3.244 textos sinteticos generados a partir de plantillas de "fin" con sustituciones lexicas (por ejemplo, `sunset` por `removed`), que conservan la etiqueta original.

Los conjuntos de evaluacion no participaron en el entrenamiento: la lista publica de actualizaciones de Azure con marcado propio de retiradas y las notas de version de Google Cloud de 2026.

## Capacidades

- Clasificacion binaria de frases o lineas de texto como aviso de deprecacion o no.
- Deteccion de terminos de retirada/no soporte como `deprecat`, `sunset`, `end of life`, `EOL`, `retir`, `discontinu`, `remov`, `shutdown`, `no longer`, `will stop`, `drop support`.
- Reordenacion/ranking de candidatas encontradas por una expresion regular (pre-filtro + scoring).
- Ejecucion en pipeline de `transformers` con `pipeline("text-classification", ...)`, `truncation=True`, `max_length=96`, `top_k=None`.
- Comportamiento sobre segmentos concatenados: inicio del texto y fragmento candidato unidos por ` | `.
- Compatible con Text Embeddings Inference y con endpoints tipo Hugging Face.
- No dispone de generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues, vision ni audio.

## Casos de uso

- Vigilancia de dependencias en un monorepo: pasar las release notes de cada libreria por el modelo y abrir automaticamente un issue cuando la puntuacion de `yes` supera el umbral.
- Alertas en CI/CD: tras un `npm outdated` o un `pip-compile`, clasificar los anuncios del gestor y bloquear la actualizacion si contiene una retirada de API en uso.
- Monitorizacion de proveedores cloud (AWS, GCP, Azure): sustituir alertas genericas por avisos priorizados segun la confianza del modelo, con la limitacion de que solo lee ingles.
- Analisis de changelogs de proyectos open source: agregar un corpus de repos y parcharlo con la etiqueta de retirada para construir un indice temporal de cambios que rompen compatibilidad.
- Pre-cribado en soporte tecnico: dado un texto de un cliente o de una nota de version, marcar si el aviso contiene una retirada antes de que lo lea un ingeniero.
- Automatizacion de documentacion: generar diffs de la documentacion marcando secciones que devem ser revisadas porque mencionan una deprecacion.
- Busqueda interna: crear un campo booleano "deprecation" en un indice Elastic para filtrar resultados de bateas de anuncios o incidencias.

## Benchmarks y rendimiento

Datos de la propia model card (textos de prueba no usados en entrenamiento):

| Test | Textos | Candidatas de la regla | Precisión de la regla | Candidatas con el modelo | Precisión con el modelo |
|---|---|---|---|---|---|
| microsoft | 10.265 | 1.281 | 49 % | 664 | 89 % |
| google | 2.600 | 196 | 40 % | 78 | 97 % |
| projects | 9.200 | 1.210 | 60 % | 856 | 81 % |

Segun la model card, en el test `microsoft` el 95 % de los aciertos tenia una puntuacion de 0,961 o superior. Sobre un conjunto de 74 proveedores, el modelo conserva 128 de 134 avisos con el 54 % de las lineas que una busqueda por palabras devuelve, y los 134 con el 70 %. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- VRAM: menos de 0,2 GB en FP32; una cuantizacion a int8 o incluso a int4 reduce el peso por debajo de 50 MB, pero no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; se ejecuta sin problemas en una RTX 3060 o RTX 4090, y con latencia aun menor en A10/T4 o H100 para lotes masivos.
- Consumer GPU: si, en practicamente cualquier GPU de los ultimos 8-10 anos; tambien funciona en CPU sin penalizacion relevante para este tamano.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` lo indica), Hugging Face Inference Endpoints, y exportacion generica a ONNX o cuantizacion con `optimum` (no documentada oficialmente).
- Latencia y throughput: no disponible en los datos proporcionados; por tamano (22,7 M de parametros, max_length=96) se espera por debajo de 10 ms por muestra en GPU y en el entorno de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso frente a este |
|---|---|---|---|---|
| `noosforge/deprecation-notice-minilm` | 22,7 M | 96 tokens | Apache 2.0 | Clasificador binario especializado en avisos de deprecacion, en ingles |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | 22,7 M | 512 tokens | Apache 2.0 | Embeddings de frases; mas general, pero no clasifica avisos |
| LLMs pequenos (p. ej. `Qwen2.5-0.5B-Instruct`) | ~0,5 B | 32k tokens | Apache 2.0 | Pueden etiquetar via prompt, pero con mayor coste, latencia y sin umbral calibrado |
| Clasificadores multilingue de deprecaciones | no disponible | no disponible | no disponible | No se han encontrado en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: pese a la licencia Apache 2.0, no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Puede perder avisos: sobre 74 proveedores, deja escapar 6 de 134 al 54 % de lineas de la regla; los recupera al alargar la lectura al 70 %.
- Es menos seguro con frases sin palabra habitual de fin (por ejemplo, `will stop populating`) y con fechas que desplaza.
- Clasifica el texto, no la verdad del anuncio; hay que leer la pagina del proveedor antes de actuar.
- Es un modelo de 2026 de un autor con 0 descargas y 0 likes: riesgo de soporte y mantenimiento es bajo, pero no hay garantia comunitaria.
- La ventana de 96 tokens obliga a pre-procesar; si se pasa el texto entero se trunca al inicio y se pierde el aviso.
- El umbral (0,961 para 95 % de precision en `microsoft`) no esta fijado en la model card; se debe calibrar en el dominio propio.
- Sesgos: hereda los del modelo base MiniLM y de la distribucion de changelogs (proyectos MIT/Apache/BSD y Google Cloud), por lo que puede fallar con lenguajes de anuncios empresariales o no ingleses.
- No es un clasificador multietiqueta: una misma frase de changelog solo recibe `yes`/`no`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noosforge/deprecation-notice-minilm
- Proyecto NoosBridge: https://github.com/Noosforge-Laboratory/noosbridge
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Ficheros auxiliares citados en la model card: `scores.json` y `sources.txt` (alojados en el repositorio del modelo)
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
