# tanphongsudo/qwen35-2b-vlm-ocr-exp12a-v6-6200-21mp-s777

## Resumen

`tanphongsudo/qwen35-2b-vlm-ocr-exp12a-v6-6200-21mp-s777` es un modelo de vision-lenguaje (VLM) derivado mediante ajuste fino supervisado de `Qwen/Qwen3.5-2B`, publicado por el usuario tanphongsudo en Hugging Face. Su proposito concreto es la extraccion estructurada de documentos vietnamitas: convertir imagenes de documentos en JSON guiado por esquema (Part 1 Schema-Guided JSON) y en induccion de esquema a partir de la imagen (Part 2 Schema Induction). No es un modelo generalista, sino un artefacto de investigacion orientado a un benchmark de extraccion documental.

El modelo tiene 2.213.241.664 parametros en formato `bfloat16` fusionado (merged), con un repositorio de 4,4 GB, y se distribuye en safetensors para su uso con la libreria `transformers` bajo el pipeline `image-text-to-text`. Los idiomas declarados son vietnamita (vi) e ingles (en). La model card es extremadamente escueta y no documenta licencia, contexto, datos de entrenamiento detallados ni resultados de benchmarks publicos.

Su relevancia es acotada: sirve como referencia para quien trabaje en OCR y extraccion de documentos en vietnamita con modelos pequenos, y como ejemplo de ajuste fino de la familia Qwen3.5 en tareas de estructura de salida. Para produccion general, la falta de licencia y de evaluacion publica lo convierten en una opcion a validar antes de adoptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo fusionado, merged 16-bit) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 4,4 GB |
| Tipo de exportacion | merged |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de 2,2 mil millones de parametros, y se ha ajustado de forma supervisada (fine-tuning) para tareas de extraccion documental. La exportacion es de tipo `merged`, es decir, los pesos del adaptador se han fusionado con los del modelo base en `bfloat16`, lo que simplifica el despliegue pero impide separar el adaptador del modelo original.

Segun la model card, el experimento se denomina "Exp 12a V6-6200" y se describe como multi-layout: 8 arquetipos de maquetacion, 10 fuentes tipograficas vietnamitas, 30 dominios, 0 trampas de tipo "always-null", resolucion de 2,10 MP, rango de LoRA r16, configuracion `llm_only`, semilla S0 y 517 pasos de entrenamiento. El resultado declarado es un 95,65% de acierto estricto (24/24) en `diag_targeted_24`, frente al 71,81% del experimento Exp10. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; la informacion disponible se limita a la configuracion del ajuste fino y a los metadatos del benchmark interno.

## Capacidades

- Extraccion de documentos guiada por esquema: genera JSON estructurado a partir de imagenes de documentos, condicionado a un esquema predefinido (Part 1 Schema-Guided JSON).
- Induccion de esquema: infiere la estructura del documento y produce un esquema a partir de la imagen (Part 2 Schema Induction).
- Procesamiento multimodal imagen-texto: acepta imagenes de documentos y devuelve texto estructurado.
- OCR orientado a vietnamita: entrenado con 10 fuentes tipograficas vietnamitas y 30 dominios, segun la model card.
- Soporte bilingue vi/en declarado, con enfasis en vietnamita.
- Capacidad conversacional segun los tags del repositorio (`conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue como servicio.
- Tool calling, function calling, agentes multi-paso, vision general, audio o modo thinking: no documentados en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos en el esquema (importe, fecha, proveedor), lo que permite alimentar un ERP sin reglas de extraccion manuales.
- Extraccion de datos de formularios administrativos: dado un esquema de campos, el modelo rellena los valores a partir de la imagen escaneada, adecuado por su entrenamiento en 30 dominios y multiples maquetaciones.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura del documento (Part 2), util para pipelines de ingestion de documentos heterogeneos.
- Procesamiento por lotes de archivos escaneados: con 2,2 mil millones de parametros y pesos en bfloat16, el modelo cabe en GPUs de gama media y permite procesar volumenes moderados de documentos en un servicio interno.
- Validacion de pipelines de OCR en investigacion: sirve como referencia reproducible para comparar tecnicas de extraccion estructurada en vietnamita frente a otros ajustes finos de la misma familia.
- Prototipado rapido de asistentes documentales: su compatibilidad con endpoints y con `transformers` permite integrarlo en demos de atencion al cliente o back-office que necesiten leer documentos y devolver datos estructurados.
- Preprocesado para sistemas RAG sobre archivos escaneados: la salida JSON estructurada se puede indexar directamente en una base de datos vectorial o relacional.

## Benchmarks y rendimiento

La model card unicamente reporta un resultado interno del autor, no un benchmark publico estandar:

| Metrica | Resultado | Referencia |
|---|---|---|
| `diag_targeted_24` (estricto) | 95,65% (24/24) | Exp10: 71,81% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, DocVQA u otros). No se deben extrapolar los datos internos a comparaciones con modelos de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica, entre 6 y 8 GB para imagenes de resolucion moderada.
- Cuantizacion a 8 bits: entorno a 2,2-3 GB de pesos; a 4 bits: aproximadamente 1,2-1,5 GB, aunque no se distribuyen versiones GGUF oficiales.
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16; con cuantizacion, en tarjetas de 6 GB.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp12a-v6-6200-21mp-s777 | 2,21 B | no disponible | vi, en | no disponible | Extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingue | no disponible | VLM generalista |
| Otros ajustes finos de OCR vietnamita de la comunidad | no disponible | no disponible | vi | variable | OCR y extraccion |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento publicos de este modelo ni de sus competidores directos en el mismo benchmark.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor o consultar el repositorio antes de usarlo en produccion.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- Entrenado especificamente para documentos vietnamitas; el rendimiento en otros idiomas o dominios no esta documentado.
- Riesgo de alucinacion en campos no presentes en el documento: el autor indica "0 always-null traps" en el entrenamiento, lo que sugiere que el modelo podria rellenar campos vacios en lugar de dejarlos nulos; conviene validar la salida contra el esquema.
- La model card es muy escueta: no documenta contexto maximo, composicion del dataset, numero de tokens ni evaluacion fuera del conjunto interno.
- El resultado del 95,65% corresponde a un conjunto de diagnostico interno (`diag_targeted_24`) de solo 24 casos, no a un benchmark publico; la generalizacion no esta demostrada.
- Al ser un modelo fusionado (`merged`), no se puede separar el adaptador LoRA del modelo base para reutilizarlo en otros fines.
- No se documentan sesgos conocidos; al entrenarse con fuentes y dominios seleccionados, puede presentar sesgos hacia esos formatos y estilos tipograficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp12a-v6-6200-21mp-s777
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Archivo de metadatos de la entrega: `submission_config.json` en el repositorio
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
