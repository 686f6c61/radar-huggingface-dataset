# tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-a100

## Resumen

`tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-a100` es un modelo de vision-lenguaje (VLM) de 2.213 millones de parametros obtenido por ajuste fino supervisado del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen. El autor, el usuario de Hugging Face `tanphongsudo`, lo ha entrenado especificamente para extraccion estructurada de documentos vietnamitas, cubriendo dos tareas: extraccion guiada por esquema hacia JSON (Part 1 Schema-Guided JSON) e induccion de esquema a partir del documento (Part 2 Schema Induction). El modelo se distribuye como exportacion fusionada en `bfloat16` (merged 16-bit), lista para cargarse con la libreria `transformers`.

La relevancia del modelo es acotada pero concreta: se trata de un ajuste de un modelo pequeno orientado a OCR y extraccion de documentos en vietnamita, un nicho en el que la mayoria de VLM multilingues genericos rinden por debajo de lo deseable. Al partir de una base de solo 2B de parametros, el coste de inferencia es bajo y puede desplegarse en GPUs de consumo, lo que resulta atractivo para pipelines de digitalizacion documental a escala. La model card es muy escueta y no documenta licencia, datos de entrenamiento detallados ni resultados de benchmarks.

El checkpoint corresponde al experimento 3 (exp3) de una serie de ajustes, entrenado sobre 3.770 registros en formato HTML30+V2, con la torre visual (ViT) congelada y un ajuste de tipo LoRA con rango 32 sobre las capas del modelo de lenguaje, incluyendo 18 capas DeltaNet. El modelo no cuenta con descargas ni likes en el momento de la consulta, lo que sugiere que es un artefacto de investigacion o de competicion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5, con capas DeltaNet en el modelo de lenguaje y torre visual ViT congelada |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en `bfloat16` (merged 16-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 4,4 GB) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) |
| Tipo de ajuste | LoRA (r=32) fusionado, ViT congelada, exportacion merged |
| Preprocesador | `preprocessor_config` nativo de 16,78 MP |
| Datos de entrenamiento | 3.770 registros HTML30+V2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-2B: un codificador visual ViT acoplado a un modelo de lenguaje transformer. Segun la model card, el ajuste fino se realizo sobre el modelo de lenguaje completo (llm_full) con 150 capas, de las cuales 18 son capas DeltaNet, una variante de atencion lineal recurrente que reduce el coste computacional en secuencias largas. El ajuste se aplico mediante LoRA con rango 32 y la torre visual permanecio congelada, lo que concentra el aprendizaje en la alineacion texto-imagen y en la tarea de extraccion documental.

El entrenamiento utilizo 3.770 registros del conjunto HTML30+V2 con una estrategia de muestreo S0 y una fusion WiSE-FT con alpha=1,00, es decir, sin interpolacion con los pesos originales del modelo base. El preprocesador opera a una resolucion nativa de 16,78 megapixeles, adecuada para documentos escaneados de alta resolucion. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se detalla la funcion de perdida ni el numero de epocas.

## Capacidades

- Extraccion estructurada de documentos: genera JSON guiado por un esquema proporcionado por el usuario (Part 1 Schema-Guided JSON).
- Induccion de esquema: infiere la estructura de un documento sin esquema previo (Part 2 Schema Induction).
- Comprension de imagen y texto (image-text-to-text): procesa documentos escaneados o fotografias y produce texto estructurado.
- OCR en vietnamita e ingles: orientado a documentos vietnamitas con salida en ambos idiomas.
- Generacion de HTML estructurado: el nombre del checkpoint sugiere entrenamiento con representaciones HTML30, aunque la model card no detalla el formato de salida exacto.
- Conversacional: la etiqueta `conversational` indica soporte de dialogos multi-turno, aunque no se documenta su alcance.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse en la infraestructura de Inference Endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni vision mas alla de la lectura de documentos.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema JSON de campos (numero de factura, fecha, importe, proveedor) y devuelve el JSON relleno, lo que permite integrarlo en un pipeline de contabilidad automatizada.
- Extraccion de datos de formularios administrativos: dado un formulario escaneado, el modelo induce el esquema de campos y genera una representacion estructurada, util para organismos publicos que digitalizan expedientes en vietnamita.
- Procesamiento de documentos de identidad y contratos: con la resolucion nativa de 16,78 MP, el modelo puede leer documentos densos en texto y extraer entidades concretas hacia un esquema predefinido.
- Enriquecimiento de archivos documentales: uso en pipelines ETL que convierten PDFs escaneados en registros JSON normalizados para bases de datos relacionales.
- Asistencia a la revision documental: el modelo puede generar una representacion HTML o JSON de un documento para que un revisor humano la valide, reduciendo el trabajo manual de transcripcion.
- Prototipado en entornos con recursos limitados: al ser un modelo de 2,21B en `bfloat16` (unos 4,4 GB de pesos), puede ejecutarse en una unica GPU de consumo para pruebas de concepto de OCR estructurado sin depender de APIs externas.
- Investigacion en extraccion de documentos de bajo resource: sirve como punto de partida para experimentos de ajuste fino en otros idiomas o dominios documentales con presupuesto computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4,5-5 GB solo para los pesos, mas el coste de activaciones y del preprocesador de imagen a 16,78 MP, que puede anadir varios GB adicionales segun el tamano del lote y la resolucion de entrada.
- GPU recomendadas: A100 (40/80 GB) o H100 para lotes grandes y documentos de alta resolucion; RTX 4090 (24 GB) para inferencia comoda con lotes moderados; RTX 3090/4080 (16-24 GB) para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para lotes pequenos y resoluciones moderadas; en 6-8 GB puede requerir reducir la resolucion de entrada o el tamano de lote.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), y previsiblemente vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp y Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-a100 | 2,21B | no disponible | vi, en | no disponible | Ajuste especifico para OCR documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingue | no disponible en la informacion | Modelo base sin ajuste documental |
| Qwen2.5-VL-3B | ~3B | no disponible en la informacion | multilingue | no disponible en la informacion | VLM generico de tamano similar, sin especializacion en vietnamita |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- El modelo se ha ajustado sobre solo 3.770 registros de un unico conjunto (HTML30+V2), por lo que su generalizacion a otros dominios documentales, idiomas o formatos es incierta.
- Los idiomas declarados son vietnamita e ingles; no hay evidencia de soporte para castellano ni para otros idiomas.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-2B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion en campos no presentes en el documento: al generar JSON guiado por esquema, el modelo podria inventar valores para campos ausentes; se recomienda validacion posterior.
- El checkpoint es un artefacto de experimento (exp3) sin descargas ni validacion de la comunidad; no hay garantias de estabilidad ni de calidad en produccion.
- No se documenta la longitud de contexto, lo que limita la planificacion de pipelines con documentos muy extensos.
- La resolucion nativa de 16,78 MP incrementa el coste de memoria y latencia en comparacion con preprocesadores de menor resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
