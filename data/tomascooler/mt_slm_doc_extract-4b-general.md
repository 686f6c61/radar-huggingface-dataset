# tomascooler/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo de extraccion estructurada de documentos desarrollado por el usuario `tomascooler` (organizacion Microtensor) a partir del modelo base `Qwen/Qwen3.5-4B`. Su tarea concreta es recibir una imagen de pagina completa, el prompt de sistema de la arena `doc_extract-4b-general` y el JSON Schema de los campos a extraer (con notas por campo), y devolver un unico objeto JSON con los valores extraidos y una lista de citas con bounding boxes por linea impresa.

El modelo es un fine-tuning LoRA (rango 128, alpha 256) aplicado sobre todas las proyecciones del modelo de lenguaje y sobre el vision tower, fusionado posteriormente en los tensores del modelo base, de modo que la arquitectura, el vision tower y las formas de los tensores permanecen sin cambios respecto a Qwen3.5-4B. El resultado es un modelo multimodal de 4.659.865.088 parametros en safetensors bf16 (el repo ocupa 18,7 GB) que trabaja con imagenes de pagina de lado largo 1280 px y un presupuesto de unos 2300 image tokens por pagina.

Es relevante para equipos que necesitan extraccion de datos con trazabilidad: no solo devuelve el valor de cada campo, sino que exige devolver `null` si la pagina no muestra el dato y una cita por cada linea impresa con su `bbox` en fracciones de pagina, lo que facilita la verificacion automatica y la auditoria humana en pipelines documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision tower) segun Qwen3.5-4B; arquitectura y vision tower sin cambios respecto al base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de imagen: ~2300 image tokens por pagina, por debajo del limite de 2500 de la arena) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; los tensores float32 del base se mantienen en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos: modelo base `Qwen/Qwen3.5-4B` en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; pipeline `image-text-to-text`; entrada de imagen de lado largo 1280 px, escalada por el processor a al menos 2.355.200 pixeles antes del vision tower (configurado en `preprocessor_config.json`).

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B conservando intactos la arquitectura, el vision tower y las formas de los tensores. Sobre esa base se aplico un LoRA de rango 128 y alpha 256 en todas las proyecciones del modelo de lenguaje y en el vision tower; los adaptadores se fusionaron despues en los tensores base manteniendo los dtypes originales. El cambio fusionado es la media ponderada de dos ejecuciones propias: r3a con peso 0,5 (entrenada al tamano de imagen del modelo base) y r6a con peso 0,5 (entrenada al tamano aumentado de 2.355.200 pixeles minimos).

Los datos de entrenamiento proceden del split de train de `microtensor-io/doc-extract-4b-general` y contienen, por ejemplo, imagen de pagina, JSON Schema, notas de campo, valores verdaderos y cajas. En inferencia se usa el prompt especialista de la arena (`slm.prompt` en `arena.yaml`) con el modo de razonamiento desactivado (thinking off). La salida esperada es un JSON con la clave `output` (valores literales o `null` si la pagina no los muestra) y `citations`, con entradas `{path, page, bbox, quote}` en las que el bbox se expresa como fracciones x, y, width y height del total de la pagina medidas desde la esquina superior izquierda. No se informa de tecnicas de RLHF o DPO, ni de decodificacion especulativa.

## Capacidades

- Extraccion estructurada de campos a partir de una imagen de pagina, guiada por un JSON Schema externo.
- Salida de un unico objeto JSON con `output` y `citations`, apta para consumo directo por pipelines.
- Localizacion de lineas: cita por cada linea impresa que alimenta un valor, con `quote` y `bbox` en fracciones de pagina.
- Gestion explicita de ausencias: devuelve `null` para los campos que la pagina no muestra, en lugar de inferir.
- Comprension de documentos escaneados o renderizados con lado largo 1280 px y resolucion efectiva minima de 2.355.200 pixeles.
- Funciona con el prompt especialista de la arena, sin modo de razonamiento activado.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades de audio u otras modalidades: no disponible en la informacion.

## Casos de uso

- Extraccion de datos de facturas adelantadas a un ERP: se pasa la imagen de la factura, un schema con campos como numero, fecha, base imponible, IVA y total, y el modelo devuelve el JSON con valores exactamente como estan impresos; las citas con bbox permiten que un revisor vea sobre la pagina de donde sale cada numero antes de contabilizarlo.
- Procesamiento de formularios y solicitudes administrativas: el schema describe las casillas del formulario y las notas de campo aclaran formatos; los campos ausentes salen como `null`, lo que evita rellenar huecos con valores alucinados y permite enrutar solo los expedientes incompletos a revision manual.
- Captura de polizas y siniestros en seguros: cada campo extraido lleva cita por linea con su caja, de modo que un sistema de cumplimiento puede almacenar la evidencia visual junto al valor y reproducir en que linea del documento se baso la decision.
- Digitalizacion de contratos con clausulas relevantes: se define un schema con campos como partes, vigencia y clausulas de penalizacion; la salida `null` explicita los huecos y las citas localizan la clausula impresa para busqueda posterior sobre el PDF.
- Cola de revision humana asistida: la interfaz muestra la pagina, los campos extraidos y las cajas de cita; los gestores solo corrigen los campos marcados como ausentes o con citas no visibles, reduciendo el tiempo de validacion frente a rellenar todo el formulario manualmente.
- Generacion de conjuntos de datos etiquetados: dado que la salida incluye bbox y quote por linea, la extraccion se puede usar para crear pares texto-caja posteriormente anotados, o para contrastar con anotaciones previas en un control de calidad de un proceso OCR.
- Extraccion en lote dentro de la propia arena Microtensor: el modelo usa el prompt y las dimensiones de la arena `doc_extract-4b-general` (imagenes de 1280 px de lado largo y menos de 2500 image tokens), por lo que puede evaluarse o desplegarse con la misma configuracion de para comparar frente a otras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: 4.659.865.088 parametros exigen aproximadamente 9,3 GB solo en pesos, mas cache KV y activaciones debidas a los ~2300 image tokens por pagina, lo que sitúa el requisito practico en torno a 12-16 GB; son estimaciones calculadas a partir del numero de parametros, no datos publicados.
- GPU recomendadas: A100/H100 para servir en lote con vLLM o TGI; L40S o A100 40 GB para despliegue de produccion; en consumer, RTX 4090 (24 GB) es la opcion comoda.
- Cabe en consumer GPU: si, en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090, RTX 5090). En tarjetas de 16 GB seria ajustado en bf16 y no se dispone de datos para cuantizaciones.
- Opciones de despliegue: vLLM, Hugging Face TGI y transformers (este ultimo es la libreria declarada); llama.cpp, Ollama y variantes GGUF no estan confirmadas porque no se documentan pesos cuantizados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida con citas y bbox | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4.659.865.088 | no disponible | Si (cita por linea con bbox en fracciones) | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | No de forma nativa; seria la base usada y el propio modelo base como referencia | Apache 2.0 (declarado como licencia del fine-tune) | Hugging Face |
| Otros modelos de extraccion documental de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks para comparar el rendimiento frente a alternativas de la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el modelo base Qwen3.5-4B, puede arrastrar los sesgos de ese modelo.
- Riesgo de alucinacion: el modelo esta entrenado para devolver `null` cuando la pagina no muestra el valor, pero no se publican tasas de acierto ni datos de evaluacion que cuantifiquen ese comportamiento; la validacion contra el schema y la revision de citas siguen siendo necesarias.
- Resolucion de imagen: la entrada se escala a un minimo de 2.355.200 pixeles (aproximadamente 2300 image tokens por pagina, por debajo de 2500); las paginas densas pueden verse limitadas por ese presupuesto y no se documenta un limite de contexto adicional del modelo base.
- Idioma y multilingue: no se documentan idiomas soportados; se recomienda probar antes de usarlo con documentos en idiomas distintos del dominante en el conjunto `microtensor-io/doc-extract-4b-general`.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del conjunto de datos de entrenamiento antes de un despliegue comercial.
- Estado de publicacion: el repo se creo el 28 de diciembre de 2026 y tiene 0 descargas y 0 likes, por lo que no hay evidencia externa de calidad ni de estabilidad en produccion; los scripts de datos, entrenamiento y fusion se encuentran en `training/scripts/` del propio repositorio.
- Modo de razonamiento: el modelo se entrenó con thinking off y el prompt especialista de la arena, por lo que su comportamiento fuera de esa configuracion no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tomascooler/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Conjunto de datos de entrenamiento: `microtensor-io/doc-extract-4b-general` (split de train; no se dispone de URL en la informacion proporcionada)
- Scripts de datos, entrenamiento y fusion: carpeta `training/scripts/` en el repositorio del modelo ({no se dispone de URL directa en la informacion proporcionada})
- Papers, blogs y demos: no disponible
