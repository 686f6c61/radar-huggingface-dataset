# tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-wise065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-wise065` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo. Se trata de un modelo de vision-lenguaje (VLM) especializado en extraccion estructurada de documentos vietnamitas, con capacidad de OCR y generacion de JSON guiado por esquema. El modelo se distribuye como un merge en precision 16 bits (bfloat16) de los pesos ajustados sobre el modelo base.

El modelo aborda dos tareas concretas: la extraccion de datos estructurados en formato JSON a partir de documentos (Parte 1: Schema-Guided JSON) y la induccion de esquemas, es decir, la inferencia de la estructura del documento sin un esquema predefinido (Parte 2: Schema Induction). Esta orientacion lo hace relevante para pipelines de digitalizacion y procesamiento documental en vietnamita, un idioma con menor cobertura en el ecosistema de modelos abiertos.

Con 2.213.241.664 parametros (aproximadamente 2.200 millones) y un tamano de repositorio de 4,4 GB, el modelo esta pensado para despliegues con requisitos de hardware moderados. La model card es extremadamente escueta y no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones tecnicas no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en bfloat16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merge 16-bit en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text de la familia Qwen3.5, y se ha publicado como un merge en bfloat16 de los pesos ajustados. La informacion disponible no detalla la arquitectura interna del modelo base (dimensiones de las capas, mecanismo de atencion, codificador visual) ni el numero de tokens de entrenamiento.

El ajuste fino se realizo mediante LoRA con rango 32 (r32) y una estrategia de escalado "wise" con alpha=0.65, segun la nomenclatura del identificador del modelo. La model card menciona que se trata de un control "llm_only", lo que sugiere que el ajuste se aplico unicamente a la parte de lenguaje del modelo, manteniendo congelado el codificador visual. El entrenamiento combino datos de tipo HTML30 y V2, con un total de 3770 muestras, y una resolucion nativa de hasta 16,78 megapixeles para las imagenes de entrada. No se documenta si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Extraccion estructurada de documentos: generacion de JSON guiado por un esquema predefinido a partir de imagenes de documentos.
- Induccion de esquemas: inferencia de la estructura de un documento sin esquema previo.
- OCR sobre documentos en vietnamita, con soporte de imagenes de alta resolucion (hasta 16,78 MP segun la configuracion de entrenamiento).
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Generacion de texto conversacional en vietnamita e ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a vietnamita e ingles segun los metadatos.
- Capacidades especiales (thinking mode, audio, vision adicional): vision integrada; el resto no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo puede recibir la imagen de una factura y devolver un JSON con los campos definidos por el esquema (fecha, importe, emisor), lo que permite alimentar sistemas de contabilidad sin transcripcion manual.
- Extraccion de datos de formularios administrativos: dado un esquema de campos, el modelo transforma la imagen del formulario en datos estructurados listos para su validacion y carga en base de datos.
- Induccion de esquemas en documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento, util para explorar lotes de documentos heterogeneos antes de definir un pipeline fijo.
- Procesamiento de documentos de identidad y contratos: extraccion de campos clave en vietnamita para procesos de KYC o gestion documental, aprovechando el ajuste especifico al idioma.
- Construccion de pipelines OCR-to-JSON: integracion del modelo como etapa de conversion de imagenes a JSON dentro de flujos ETL documentales, sustituyendo la combinacion de OCR generico mas reglas manuales.
- Prototipado rapido en entornos con recursos limitados: con 2.200 millones de parametros y pesos en bf16, el modelo puede ejecutarse en una unica GPU de gama media-alta, lo que facilita pruebas de concepto de extraccion documental sin infraestructura de gran escala.
- Investigacion en extraccion estructurada multilingue: como punto de partida para experimentos de ajuste fino en otros idiomas o dominios documentales, dado su tamano reducido y su naturaleza abierta en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5-5 GB solo para los pesos, mas el coste del codificador visual y las activaciones; en la practica se recomienda al menos 8-10 GB de VRAM para imagenes de alta resolucion.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o A100 para cargas por lotes; cualquier GPU con 10 GB o mas de VRAM deberia ser suficiente para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se gestionen bien las resoluciones de imagen.
- Opciones de despliegue: transformers (libreria indicada en la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta variante concreta y requeririan verificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-wise065 | 2,21 B | no disponible | vi, en | no disponible | Ajuste especifico para extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | no disponible | multilingue | no disponible | Modelo generalista image-text-to-text sin especializar |
| Alternativas OCR/VLM de ~2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion cuantitativa con otros modelos de la misma categoria no esta disponible, ya que no se han publicado benchmarks ni se han identificado alternativas directas con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente con documentos vietnamitas, el rendimiento fuera de ese dominio puede degradarse significativamente.
- Riesgo de alucinacion en la generacion de JSON: el modelo puede inventar campos o valores cuando la imagen es de baja calidad o el esquema no se corresponde con el contenido.
- Longitud de contexto no documentada, lo que impide garantizar el procesamiento de documentos muy extensos o de multiples paginas en una sola pasada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B y del propio repositorio antes de usarlo en produccion.
- El ajuste "llm_only" sugiere que el codificador visual no se adapto al dominio documental vietnamita, lo que puede limitar la calidad del OCR en imagenes ruidosas o con tipografias poco comunes.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de robustez en produccion.
- La resolucion nativa de entrenamiento (16,78 MP) es alta; imagenes de mayor resolucion o muy degradadas pueden requerir preprocesado adicional.
- Idiomas limitados a vietnamita e ingles: no hay garantia de comportamiento correcto en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Configuracion de la submission: archivo `submission_config.json` dentro del repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
