# tanphongsudo/qwen35-2b-vlm-ocr-exp8-repaired3614-llmfull-r32-a100

## Resumen

Este modelo es un ajuste fino (fine-tune) de tipo vision-language (VLM) construido sobre `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo y publicado en Hugging Face. Su proposito concreto es la extraccion estructurada de documentos vietnamitas: convertir imagenes de documentos en JSON guiado por esquema (Part 1) y, adicionalmente, inducir el esquema a partir del propio documento (Part 2). El modelo se distribuye como un merge de pesos en precision de 16 bits (`bfloat16`), pensado para su uso directo con la libreria `transformers`.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de un autor individual, con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni resultados de benchmarks publicados. El repo ocupa 4,4 GB y declara 2.213.241.664 parametros reales en safetensors, coherente con la base de 2B. El pipeline declarado es `image-text-to-text` y los idiomas soportados segun el autor son vietnamita (vi) e ingles (en).

No debe confundirse con un modelo generalista: las etiquetas `vlm`, `ocr`, `vietnamese` y `document-extraction` delimitan su proposito. La informacion disponible sobre datos de entrenamiento, hiperparametros y evaluacion es practicamente nula mas alla del nombre del experimento y de la metadata de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged (fusion de adaptadores) |
| Tamano del repositorio | 4,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal que combina un codificador visual con un modelo de lenguaje. Sobre esa base, el autor ha aplicado un ajuste fino supervisado y ha fusionado los adaptadores en un unico checkpoint de 16 bits. El nombre del repositorio sugiere un entrenamiento tipo LoRA con rango 32 (`r32`), con el modulo del LLM completo entrenado (`llmfull`), ejecutado sobre GPU A100, y una fase de reparacion o correccion (`repaired3614`). El sufijo `exp8` indica que se trata del octavo experimento de una serie.

La model card no aporta informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La unica nota relevante es "HTML30_repaired+V2 3614 S0 merged bf16 alpha=1.00 native 16.78MP S0", que sugiere un conjunto de datos de reparacion con 3614 muestras, un factor alpha de fusion de 1.00 y un procesamiento de imagenes a 16,78 megapixeles en resolucion nativa. No hay detalle sobre la estrategia de aumentacion ni sobre el preprocesado de las imagenes de documentos.

## Capacidades

- Extraccion estructurada de documentos: generacion de JSON guiado por un esquema predefinido a partir de imagenes de documentos (Part 1).
- Induccion de esquema: derivacion del esquema de campos a partir del propio documento, sin esquema previo (Part 2).
- Comprension de imagen y texto: pipeline `image-text-to-text`, con entrada de imagen y salida de texto estructurado.
- OCR orientado a documentos vietnamitas: el ajuste esta especializado en texto en vietnamita, con soporte declarado tambien de ingles.
- Conversacional: la etiqueta `conversational` indica que el modelo puede mantener formato de dialogo, aunque no se detalla su calidad.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades especiales (thinking mode, audio, vision adicional): no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema (numero de factura, fecha, importe, proveedor), lo que permite alimentar directamente un ERP o un sistema contable sin post-procesado manual.
- Extraccion de datos de formularios administrativos: para tramites con campos fijos, se define el esquema una vez y el modelo rellena los valores a partir de la imagen escaneada, reduciendo el trabajo de transcripcion.
- Induccion de esquema en documentos desconocidos: cuando no se conoce la estructura del documento, la variante Part 2 permite que el modelo proponga los campos presentes, util para catalogar lotes heterogeneos antes de definir un esquema estable.
- Pipeline de ingestion documental con validacion: el JSON generado se puede validar contra un JSON Schema en un servicio posterior, usando el modelo como primer paso de extraccion y reservando la validacion a codigo determinista.
- Procesamiento de documentos de alta resolucion: la nota de la model card menciona procesamiento nativo a 16,78 MP, lo que resulta adecuado para escaneos de documentos densos en texto donde una resolucion baja perderia caracteres.
- Prototipado rapido en entornos de investigacion: al ser un checkpoint merged de 2B en bfloat16 (4,4 GB), se puede cargar en una unica GPU para experimentar con extraccion estructurada en vietnamita sin infraestructura grande.
- Traduccion asistida de documentos: combinado con un modelo de traduccion posterior, el JSON extraido en vietnamita puede pasarse a otro sistema para generar la version en ingles, aprovechando el soporte bilingue declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4,5-5 GB solo para los pesos, mas el coste del codificador visual y de las activaciones; en la practica se recomienda al menos 8-10 GB para imagenes de alta resolucion.
- Cuantizacion a 8 bits: aproximadamente 2,5-3 GB de pesos; a 4 bits, en torno a 1,5 GB, aunque no se distribuyen versiones GGUF ni cuantizadas en el repositorio.
- GPU recomendadas: A100 o H100 para lotes grandes y documentos de alta resolucion; RTX 4090, RTX 3090 o RTX A6000 para inferencia individual.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en bfloat16 para una sola imagen; en 4 bits podria caber en 6 GB, pero requeriria convertir los pesos, ya que el repo solo ofrece safetensors en 16 bits.
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con la API de OpenAI (`endpoints_compatible` en los tags); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp8 | 2,21B | no disponible | vi, en | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingue | segun Qwen (no verificada aqui) | Hugging Face |
| Qwen2.5-VL-3B | ~3B | no disponible | multilingue | segun Qwen (no verificada aqui) | Hugging Face |
| Donut (OCR documental) | ~0,2B | no disponible | en (principalmente) | MIT (segun version) | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo ajustado ni de evaluaciones que permitan situarlo frente a alternativas. La diferencia principal frente a la base es la especializacion en extraccion estructurada de documentos vietnamitas; frente a Donut, el modelo aqui descrito declara soporte de vietnamita y de induccion de esquema, pero carece de benchmarks publicos que lo respalden.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en extraccion, OCR ni JSON valido; cualquier uso en produccion exige una evaluacion propia.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o asumir riesgo legal.
- Modelo experimental de un autor individual: cero descargas y cero likes, sin proceso de revision; la model card es minima y no documenta el dataset de entrenamiento.
- Riesgo de alucinacion en campos: al generar JSON, el modelo puede inventar valores o claves no presentes en el documento, especialmente con imagenes de baja calidad o esquemas ambiguos.
- Sesgo idiomatico: el ajuste esta orientado a vietnamita; el rendimiento en ingles u otros idiomas no esta verificado y probablemente sea inferior.
- Contexto y resolucion no documentados: se desconoce la ventana de contexto y el comportamiento con documentos de muchas paginas; la nota de 16,78 MP sugiere imagenes grandes, con el coste de memoria asociado.
- Formato unico: solo se distribuyen pesos merged en bfloat16; no hay GGUF ni cuantizaciones listas, lo que limita el despliegue en hardware modesto.
- Fecha de creacion futura en la metadata (2026-12-09): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.
- Sin garantias de mantenimiento: al ser un artefacto de un experimento concreto (`exp8`), no hay compromiso de actualizaciones ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp8-repaired3614-llmfull-r32-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Metadata de la submission: `submission_config.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
