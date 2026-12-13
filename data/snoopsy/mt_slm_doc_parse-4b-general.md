# snoopsy/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario snoopsy bajo licencia Apache 2.0. Se trata de un modelo especializado en el pipeline de "doc_parse" de la plataforma Microtensor, orientado a la extraccion y el parseo estructurado de documentos. El modelo conserva la arquitectura y el tamano del modelo base (aproximadamente 4.660 millones de parametros en BF16) y se distribuye en formato safetensors con un repositorio de 18,7 GB.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo derivado de una familia reciente (Qwen3.5) y afinado para una tarea vertical (parseo de documentos), lo que lo hace interesante para quienes necesitan procesar documentos de forma local o dentro de un pipeline propio. Al estar construido sobre una base de 4B, es susceptible de desplegarse en hardware de gama media si se cuantiza, aunque el repositorio solo ofrece pesos en BF16.

La informacion publicada por el autor es muy escasa: la model card apenas contiene metadatos y una frase descriptiva. Por tanto, muchos de los datos tecnicos de esta ficha (idiomas, benchmarks, composicion del dataset de entrenamiento) se marcan como no disponibles. El modelo tiene un uso muy bajo (17 descargas, 0 likes) en el momento de la consulta, lo que conviene tener en cuenta a la hora de valorar su madurez y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); detalles no disponibles |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio publicado en BF16; sin GGUF ni AWQ oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen/Qwen3.5-4B, por lo que hereda su arquitectura transformer decoder-only. No se han publicado detalles sobre la arquitectura interna (atencion, posibles innovaciones como atencion lineal o decodificacion especulativa) ni sobre el proceso de ajuste: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. La unica informacion disponible es que se trata de un especialista para la tarea "doc_parse-4b-general" de Microtensor y que los pesos se distribuyen en BF16.

Tampoco se documenta el proceso de tokenizacion, el vocabulario, ni si se realizo alguna modificacion estructural respecto al modelo base. A efectos practicos, debe asumirse que el comportamiento arquitectonico es el de Qwen3.5-4B, con el sesgo de especializacion introducido por el fine-tuning hacia el parseo de documentos.

## Capacidades

- Generacion de texto y procesamiento de lenguaje natural, heredadas del modelo base Qwen3.5-4B.
- Parseo y extraccion estructurada de documentos (funcion principal declarada del ajuste fino).
- Razonamiento y comprension de instrucciones, en la medida en que lo soporte el modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos estructurados de facturas y albaranes: el modelo puede recibir el texto de un documento y devolver campos clave (importe, fecha, proveedor) en un formato serializado, aprovechando su especializacion en doc_parse.
- Procesamiento por lotes de documentos internos: al ser un modelo de 4B, puede ejecutarse en servidores con GPU de gama media y procesar volumenes moderados de documentos sin depender de APIs externas.
- Digitalizacion de archivos historicos: util para convertir documentos escaneados (previamente pasados por OCR) en registros estructurados dentro de un pipeline de ingestion.
- Clasificacion y enrutado de documentos: el modelo puede identificar el tipo de documento y dirigirlo al flujo de procesamiento adecuado dentro de una organizacion.
- Normalizacion de campos en bases de datos: extraer y homogeneizar formatos de direcciones, identificadores fiscales o referencias de contrato a partir de texto libre.
- Prototipado de pipelines de document AI: por su tamano contenido y licencia Apache 2.0, es adecuado para pruebas de concepto y entornos de desarrollo donde se quiera evitar costes de API.
- Extraccion de metadatos en repositorios documentales: generar titulos, autores y fechas a partir del cuerpo de un documento para indexacion y busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4,66 B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, se recomienda al menos 16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 3 GB (aunque no se ofrecen pesos cuantizados oficiales en el repositorio).
- GPU recomendadas: A100, H100 o L40S para produccion en BF16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso en BF16 con margen; RTX 4060 Ti (16 GB) o superiores para cuantizaciones.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM, especialmente si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (estos ultimos requieren conversion a GGUF, no incluida en el repositorio), asi como transformers con PyTorch.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4,66 B | no disponible | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | no disponible | Hugging Face |
| Otros especialistas doc-parse de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta dataset de entrenamiento, idiomas, contexto ni evaluaciones, lo que dificulta validar su calidad en produccion.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede inventar campos o valores en el parseo de documentos, especialmente con documentos fuera de distribucion.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.5-4B, que tampoco se detallan aqui.
- Limitaciones de contexto e idioma: no disponibles; conviene verificar empiricamente el comportamiento en castellano y en documentos largos antes de desplegarlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado conviene revisar las condiciones del modelo base Qwen3.5-4B y de la plataforma Microtensor.
- Madurez: con 17 descargas y 0 likes, no hay evidencia de uso en produccion ni comunidad que lo respalde; se recomienda tratar como experimental.
- Formato: solo se publican pesos safetensors en BF16; no hay versiones cuantizadas oficiales, lo que obliga a convertirlas si se quiere desplegar en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snoopsy/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Microtensor: no disponible en la informacion proporcionada.
