# tanphongsudo/qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-wise065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-wise065` es un ajuste fino (fine-tune) de tipo merged en bfloat16 sobre la base `Qwen/Qwen3.5-2B` de Alibaba Qwen. Lo desarrolla el usuario independiente tanphongsudo y esta especializado en extraccion estructurada de documentos vietnamitas, con soporte OCR y salida en JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). Es un modelo de vision-lenguaje (image-text-to-text) orientado a tareas de document AI.

El modelo resuelve el problema de convertir imagenes de documentos en estructuras JSON validas siguiendo un esquema predefinido, una tarea tipica en digitalizacion de facturas, formularios y documentos administrativos. Con 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y un peso de repositorio de 4,4 GB, esta disenado para ser ligero y desplegable en hardware modesto, lo que resulta relevante para pipelines de extraccion documental en produccion donde el coste por inferencia importa.

La relevancia actual radica en su enfoque bilingual vietnamita-ingles y en su caracter de experimento reproducible (exp9, rango LoRA r16, semilla 2026), aunque se trata de un modelo con cero descargas y cero likes, sin licencia declarada y sin benchmarks publicados, lo que limita su adopcion en entornos comerciales sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-2B; vision-lenguaje para image-text-to-text |
| Parametros totales | 2.213.241.664 (aprox. 2,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bfloat16 (merged 16-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), merged bfloat16 |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged |
| Tamano del repositorio | 4,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, una arquitectura transformer multimodal de Qwen que combina un codificador visual con un decodificador de lenguaje. El ajuste fino se realizo mediante LoRA (rango r16) y posteriormente se fusiono (merge) en un checkpoint unico en bfloat16, con hiperparametros documentados: lr=8e-5, weight decay=0.10, dropout=0.10, semilla 2026 y alpha=0.65. La configuracion se etiqueta como "llm_only r16 gentle", lo que sugiere que el entrenamiento se centro en el componente de lenguaje con un regimen conservador de ajuste.

El dataset de entrenamiento se referencia como "HTML30_repaired+V2 3614", un conjunto de 3614 ejemplos orientados a extraccion documental, con resolucion nativa de 16,78 MP (S0). La tarea se divide en Part 1 (Schema-Guided JSON), donde el modelo debe producir JSON valido conforme a un esquema dado, y Part 2 (Schema Induction), donde debe inferir el esquema a partir del documento. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; el ajuste parece ser exclusivamente supervisado (SFT) sobre el conjunto citado.

## Capacidades

- Extraccion estructurada de documentos a JSON guiado por esquema (schema-guided JSON).
- Induccion de esquema a partir de imagenes de documentos (schema induction).
- OCR y comprension de documentos en vietnamita e ingles.
- Generacion de texto conversacional en vietnamita e ingles.
- Procesamiento de imagenes de alta resolucion (hasta 16,78 MP en el entrenamiento documentado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas vietnamitas: el modelo recibe la imagen de una factura y devuelve un JSON con campos como numero de factura, fecha, importe e IVA, siguiendo un esquema predefinido; su entrenamiento especifico en schema-guided JSON lo hace adecuado para este flujo.
- Extraccion de formularios administrativos: dado un formulario escaneado en vietnamita, el modelo genera la estructura de datos correspondiente, lo que permite automatizar la entrada de datos en sistemas de gestion documental.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede inferir la estructura de campos del documento (Part 2 Schema Induction), util para catalogar lotes heterogeneos de documentos.
- Procesamiento por lotes de archivos escaneados: con 2,2 mil millones de parametros y pesos bf16 de 4,4 GB, puede desplegarse en GPUs de consumo para pipelines de digitalizacion masiva con coste controlado.
- Enriquecimiento de bases de datos documentales: extraer campos estructurados de PDFs e imagenes para poblar bases de datos relacionales o motores de busqueda, aprovechando la salida JSON directamente consumible.
- Asistencia a la revision humana de documentos: el modelo pre-rellena la extraccion y un revisor valida o corrige, reduciendo el tiempo de transcripcion manual en flujos de back-office.
- Procesamiento bilingue vietnamita-ingles: documentos mixtos o traducciones de campos entre ambos idiomas, dado el soporte declarado de los dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas memoria para el codificador visual y el cache KV; en la practica, entre 6 y 10 GB segun resolucion de imagen y longitud de contexto.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o L40S para produccion de volumen medio.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) usando bf16 o cuantizacion a 8 bits; en 4 bits podria caber en GPUs de 6-8 GB, aunque no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan documentados para este modelo y requeririan verificacion, especialmente por el componente visual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp9 (este) | 2,2 mil millones | no disponible | no disponible | OCR y extraccion JSON en vietnamita |
| Qwen/Qwen3.5-2B (base) | aprox. 2 mil millones | no disponible | no disponible en esta ficha | VLM generalista multilingue |
| Qwen2.5-VL-3B | aprox. 3 mil millones | no disponible en esta ficha | no disponible en esta ficha | VLM generalista con OCR |
| Donut (OCR-free document understanding) | variable (aprox. 200 M en variantes base) | no disponible | MIT en variantes publicas | Comprension documental OCR-free |

La comparativa se limita a modelos de la misma categoria (VLM ligeros para documentos); los datos de contexto y licencia de las alternativas no se han verificado en la informacion disponible y deben consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de un despliegue en produccion.
- Modelo experimental con cero descargas y cero likes: no hay evidencia de validacion por la comunidad ni de robustez fuera del conjunto de entrenamiento.
- Entrenado sobre un conjunto pequeno (3614 ejemplos) y centrado en vietnamita; el rendimiento en otros idiomas o dominios documentales es incierto.
- Riesgo de alucinacion en la extraccion: puede inventar campos o valores cuando el documento es ilegible o el esquema no encaja, por lo que se recomienda validacion de esquema (JSON Schema) y revision humana.
- Sesgos desconocidos: no se documenta analisis de sesgos ni evaluacion de equidad.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar documentos muy largos o conversaciones multi-turno extensas.
- El nombre del repositorio incluye "repaired" y "gentle", lo que sugiere iteraciones de correccion; conviene verificar la coherencia de los pesos con la configuracion declarada antes de usarlos.
- No se documentan pesos cuantizados oficiales (GGUF, AWQ, GPTQ); el despliegue eficiente requerira conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Configuracion de la submission: archivo `submission_config.json` en el repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
