# subs-king/mt_slm_doc_extract-4b-general

## Resumen

mt_slm_doc_extract-4b-general es un modelo de vision-lenguaje de tipo image-text-to-text desarrollado por subs-king y afinado a partir de Qwen/Qwen3.5-4B (licencia Apache 2.0). Su tarea es la extraccion estructurada de documentos: recibe la imagen de una pagina y un JSON Schema, y devuelve los valores solicitados acompañados de la caja (bounding box) donde aparece cada valor en la pagina.

El modelo tiene 4.659.865.088 parametros segun los metadatos del Hub y se distribuye en formato safetensors con la libreria transformers. El preprocesador amplia cada pagina a un minimo de 2.375.680 pixeles para mejorar la lectura de texto pequeño, y cada pagina consume como maximo 2.490 tokens de imagen (el limite del arena es 2.500).

Es relevante ahora porque resuelve un caso de uso muy concreto y exigente en produccion, la extraccion de campos con localizacion espacial sobre documentos de distinto tipo (registros federales, estados financieros, recibos, articulos cientificos), con una puntuacion media de 0,981 sobre 205 paginas publicas de desarrollo, y porque procede de un modelo base reciente de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen/Qwen3.5-4B (vision-lenguaje, image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (maximo de 2.490 tokens de imagen por pagina) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), con enlace a https://www.microtensor.cloud/terms |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 28,0 GB, pipeline image-text-to-text, libreria transformers, tags transformers/safetensors/qwen3_5/conversational/microtensor/endpoints_compatible, region us. Creado el 2026-12-29 y actualizado el 2026-12-30. Descargas y likes registrados: 0.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de 4,66 B de parametros con capacidad de procesar imagenes y texto. Sobre esa base se ha realizado un ajuste fino orientado a la extraccion de documentos con retorno de cajas delimitadoras junto a cada valor extraido, entrenado para el arena `doc_extract-4b-general` de Microtensor.

El proceso de entrenamiento combina pesos de varias ejecuciones consecutivas: los pesos finales son el punto de partida de la ultima ejecucion mas la mitad del cambio medio de sus checkpoints en los pasos 400, 500, 600 y 641; esa ultima ejecucion partio a su vez de la media de los pasos 800, 1000, 1200 y 1400 de la ejecucion anterior (variante de promediado de checkpoints tipo model souping/EMA). El repositorio incluye una carpeta `training/` con el registro de entrenamiento. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. El preprocesador se ha configurado para escalar cada pagina a al menos 2.375.680 pixeles, de modo que el texto pequeño sea legible, manteniendo un tope de 2.490 tokens de imagen por pagina.

## Capacidades

- Extraccion estructurada de documentos: recibe una imagen de pagina y un JSON Schema y devuelve los valores solicitados junto con una caja delimitadora por valor.
- Localizacion espacial: cada dato extraido viene acompañado de su bounding box.
- Documentos heterogeneos: registros federales (notice, proposed rule, rule), estados financieros, recibos, articulos de investigacion y papers.
- Comprension de texto pequeño mediante sobre-escalado de la imagen en el preprocesador.
- Trabajo con esquemas arbitrarios definidos por el usuario en JSON Schema.
- Interfaz conversacional (tag `conversational`) y compatibilidad con endpoints.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Tool calling / function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos en facturas y recibos: se pasa la imagen del recibo y un JSON Schema con campos como fecha, emisor, importe total y base imponible; el modelo devuelve los valores y su posicion en la pagina. Es adecuado para conciliacion contable porque el scoring en recibos es 0,9418 en el dev set, suficiente para un pipeline con revision humana.
- Digitalizacion de estados financieros: con un esquema de partidas y periodos, el modelo localiza cada cifra en la pagina; su puntuacion en financial statements (0,9987) lo hace apto para extraccion masiva de tablas de cuentas con trazabilidad visual.
- Procesamiento de normativa federal (federal register rule, notice, proposed rule): se introduce el JSON Schema del documento administrativo y el modelo devuelve los campos con su ubicacion, con puntuaciones 1.0 y 0.9875 en las categorias publicadas.
- Indexacion de articulos cientificos y papers: extraccion de titulo, autores, afiliaciones, DOI y resumen con cajas delimitadoras; sirve para construir bases de conocimiento con evidencia visual de cada campo (scores 0,9951 y 0,98).
- Verificacion asistida por humano (human-in-the-loop): al devolver bounding boxes, una interfaz puede resaltar cada valor sobre la pagina original y pedir validacion al operador, reduciendo el tiempo de revision.
- Extraccion de formularios administrativos y contratos: cualquier documento con plantilla estable puede procesarse definiendo un JSON Schema por tipo documental, sin necesidad de entrenar un modelo nuevo.
- Automatizacion de intake documental en back-office financiero y legal: encadenando OCR-free extraction sobre lotes de paginas, con el preprocesado configurado para legibilidad de texto pequeño.

## Benchmarks y rendimiento

Puntuacion media en 205 paginas publicas de desarrollo: 0,981.

| Tipo de documento | Score |
|---|---|
| federal register notice | 1.0 |
| federal register proposed rule | 0.9875 |
| federal register rule | 1.0 |
| financial statements | 0.9987 |
| receipt | 0.9418 |
| research article | 0.9951 |
| research paper | 0.98 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); los unicos datos son los anteriores del arena `doc_extract-4b-general`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano del modelo (4,66 B de parametros y repo safetensors de 28,0 GB), una carga en fp32 ocuparia del orden de 18,6 GB de VRAM, en bf16 unos 9,3 GB y en int4 unos 2,5-3 GB, mas el coste de los tokens de imagen (hasta 2.490 por pagina). Estas cifras son estimaciones y no estan publicadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible; por tamano, es plausible en tarjetas de 16-24 GB en bf16 y en tarjetas de 8-12 GB con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4,66 B | no disponible (max. 2.490 tokens de imagen) | 0,981 medio en 205 paginas dev (doc_extract-4b-general) | other (microtensor-submission) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4 B (segun identificador) | no disponible | no disponible para extraccion con cajas | Apache 2.0 | Hugging Face |
| Otros modelos de extraccion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no comercial estandar: `microtensor-submission` (license: other), sujeta a los terminos de https://www.microtensor.cloud/terms; antes de uso comercial hay que revisar dichos terminos, ya que no es una licencia abierta como Apache 2.0.
- El registro del modelo en el Hub muestra 0 descargas y 0 likes; no hay evidencia publica de uso en produccion.
- Rendimiento inferior en recibos (0,9418) frente a estados financieros (0,9987) o registros federales (1.0); en ese tipo de documento conviene prever revision humana.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion en valores no presentes en la pagina: no cuantificado en la informacion disponible; conviene validar por caja delimitadora y con umbral de confianza.
- Longitud de contexto: no declarada; la unica cota es el limite de 2.490 tokens de imagen por pagina impuesto por el arena.
- Idiomas soportados: no disponible; el modelo esta orientado a documentos del arena, en su mayoria en ingles (federal register, research papers), por lo que el comportamiento en otros idiomas no esta verificado.
- Tamano del repositorio de 28,0 GB frente a 4,66 B de parametros: puede deberse a checkpoints adicionales o a la carpeta `training/`, pero no se detalla en la informacion disponible.
- El preprocesador escala la imagen a al menos 2.375.680 pixeles, lo que incrementa el coste de computo por pagina en comparacion con pipelines de OCR clasicos.

## Enlaces

- Hugging Face: https://huggingface.co/subs-king/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://www.microtensor.cloud/terms
- Registro de entrenamiento: carpeta `training/` del repositorio en Hugging Face
- Otros enlaces (papers, blogs, repos, demos): no disponible
