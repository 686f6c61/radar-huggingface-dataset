# tanphongsudo/qwen35-2b-vlm-ocr-soup2-exp8-035-exp5-030

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup2-exp8-035-exp5-030` es un ajuste fino de tipo vision-language (VLM) derivado de `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo y publicado en Hugging Face. Su proposito concreto es la extraccion estructurada de documentos vietnamitas, cubriendo dos tareas: extraccion guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). Se trata de un modelo de 2.213.241.664 parametros (aproximadamente 2,2 mil millones) exportado en precision completa bfloat16 mediante fusion de pesos.

El ajuste se ha construido mediante una tecnica de "model soup" en el espacio de deltas (Delta-space float32 Model Soup 2), combinando dos experimentos previos: Exp8 (repaired3614, llm_full, r32, con 87,26 por ciento) y Exp5 (html3770, llm_only, r16 gentle, con 87,62 por ciento), con pesos de 0,35 y 0,30 respectivamente y un alpha_sum efectivo de 0,65. El resultado es un unico checkpoint fusionado en 16 bits que integra ambas contribuciones.

El modelo es relevante en el nicho de digitalizacion de documentos en vietnamita, un idioma con menor cobertura en modelos de OCR y extraccion estructurada que el ingles o el chino. Su tamano compacto (2,2 B) lo hace desplegable en hardware modesto, aunque su alcance esta deliberadamente acotado a las tareas de extraccion de documentos para las que fue entrenado. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged-16bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y hereda su arquitectura multimodal de tipo image-text-to-text, orientada a procesar imagenes de documentos y generar texto estructurado. No se detallan en la informacion proporcionada la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable es el proceso de fusion: un Model Soup 2 en espacio de deltas float32 que combina dos ajustes finos independientes (Exp8 con LoRA r32 sobre llm_full y Exp5 con LoRA r16 gentle sobre llm_only) con coeficientes 0,35 y 0,30. El checkpoint final se exporta como modelo fusionado en bfloat16. La model card menciona un "native 16.78MP S0", lo que sugiere procesamiento de imagenes de alta resolucion (hasta aproximadamente 16,78 megapixeles) en la etapa inicial, aunque no se aporta detalle adicional sobre el pipeline de vision.

## Capacidades

- Extraccion estructurada de documentos vietnamitas con salida JSON guiada por esquema (schema-guided JSON).
- Induccion de esquema: generacion del esquema de extraccion a partir del documento de entrada.
- Procesamiento de imagenes de documentos (pipeline image-text-to-text).
- Generacion de texto conversacional en vietnamita e ingles.
- Capacidad multimodal de lectura de documentos escaneados o fotografias de alta resolucion (referencia a 16,78 MP).
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON estructurado con los campos definidos por el esquema, adecuado para integrarse en un pipeline de contabilidad automatizada.
- Extraccion de datos de formularios administrativos: dado un esquema de campos (nombre, fecha, direccion, numero de identificacion), el modelo rellena el JSON directamente desde la imagen del formulario, reduciendo la necesidad de plantillas OCR especificas por tipo de documento.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede generar la estructura de campos a extraer, lo que facilita la incorporacion de nuevos tipos documentales sin reentrenamiento.
- Procesamiento de documentos de alta resolucion: la referencia a imagenes de hasta 16,78 MP permite trabajar con escaneos de calidad y documentos densos en texto sin reescalado agresivo.
- Construccion de bases de datos documentales: extraccion masiva de campos desde archivos historicos en vietnamita para poblar sistemas de gestion documental o busquedas estructuradas.
- Despliegue en entornos con recursos limitados: con 2,2 B de parametros en bfloat16, el modelo puede ejecutarse en una unica GPU de gama media-alta, lo que lo hace viable para procesamiento por lotes en infraestructura modesta.
- Asistencia bilingue vietnamita-ingles en extraccion: documentos mixtos con campos en ambos idiomas pueden procesarse dentro de las dos lenguas declaradas.

## Benchmarks y rendimiento

La model card unicamente aporta las cifras internas de los dos experimentos fusionados, que corresponden a metricas del proceso de seleccion y no a benchmarks estandar publicos:

| Componente | Configuracion | Metrica reportada |
|---|---|---|
| Exp8 | repaired3614, llm_full, LoRA r32 | 87,26 % |
| Exp5 | html3770, llm_only, LoRA r16 gentle | 87,62 % |
| Modelo fusionado | 0,35 * Exp8 + 0,30 * Exp5 (alpha_sum 0,65) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni la definicion exacta de la metrica porcentual empleada en cada experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas memoria para el codificador visual, el procesador de imagenes y la cache KV; en la practica, entre 8 y 12 GB para documentos de resolucion moderada.
- La referencia a imagenes de hasta 16,78 MP implica un coste de memoria adicional significativo en el procesador visual, por lo que documentos muy grandes pueden requerir mas VRAM o troceado.
- GPU recomendadas: A100 o H100 para procesamiento por lotes de alta resolucion; RTX 4090 (24 GB) para inferencia comoda; RTX 3090 o 4080 (16-24 GB) como opcion consumer viable.
- Cabe en GPU consumer de gama alta; en tarjetas de 8 GB puede requerir cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad de endpoints indicada en los tags; vLLM, llama.cpp u Ollama no estan confirmados para esta arquitectura multimodal concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-soup2-exp8-035-exp5-030 | 2,2 B | no disponible | Extraccion de documentos vietnamitas (VLM) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2,2 B | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Otros VLM de ~2-3 B para OCR (p. ej. variantes de Qwen2-VL-2B) | 2-3 B | 32k en algunos casos | OCR y documentos multilingues | Apache 2.0 en el caso de Qwen2-VL | Hugging Face |

La comparacion con alternativas concretas queda limitada porque la informacion proporcionada no incluye datos de rendimiento del modelo fusionado ni de sus competidores directos. El modelo base Qwen3.5-2B es el referente inmediato, pero no se dispone de sus especificaciones de contexto o licencia en esta ficha.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion de documentos vietnamitas; su rendimiento fuera de ese dominio o en otros idiomas no esta garantizado.
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion en la generacion de JSON: al ser un modelo de 2,2 B, puede inventar campos o valores no presentes en el documento, por lo que se recomienda validacion posterior del esquema.
- La metrica del 87 por ciento de los experimentos no esta definida en la model card; no debe interpretarse como exactitud global del modelo fusionado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- El modelo tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- La resolucion nativa de 16,78 MP implica alto coste computacional en el procesador visual; documentos muy grandes pueden degradar la latencia o exceder la memoria disponible.
- No se confirma soporte de tool calling, agentes ni modo thinking, por lo que no debe asumirse en disenos de sistemas agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup2-exp8-035-exp5-030
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Configuracion de la submission: `submission_config.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
