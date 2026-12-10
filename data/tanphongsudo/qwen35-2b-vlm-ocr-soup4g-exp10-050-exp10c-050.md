# tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-050-exp10c-050

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-050-exp10c-050` es un ajuste fino de tipo vision-language (image-text-to-text) construido sobre `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo. Su proposito declarado es la extraccion estructurada de documentos vietnamitas, concretamente dos tareas: extraccion guiada por esquema a JSON (Part 1) e induccion de esquema (Part 2). El modelo se publica como un merge en precision de 16 bits (`bfloat16`) a partir de un checkpoint afinado con LoRA (se menciona r16 en las notas), lo que facilita su uso directo con `transformers` sin necesidad de aplicar adaptadores.

Con 2.213.241.664 parametros totales y un repositorio de 4,4 GB, se trata de un modelo pequeno orientado a despliegue ligero y a tareas de OCR/document extraction en vietnamita e ingles. La relevancia actual reside en que combina percepcion visual (lectura de documentos) con generacion de JSON estructurado, un caso de uso muy demandado en automatizacion de back-office, pero con un alcance linguistico y de tarea muy acotado.

Es importante senalar que se trata de un modelo experimental (el nombre incluye referencias a experimentos y "soup", es decir, mezcla de pesos), con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin benchmarks publicados. Debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (image-text-to-text) basado en Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aprox. 2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en `bfloat16` (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, fijado en la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, y se presenta como un modelo multimodal de tipo image-text-to-text, es decir, capaz de recibir imagenes junto con texto y generar texto. El ajuste fino se realizo presumiblemente mediante LoRA (las notas mencionan "r16"), y posteriormente los adaptadores se fusionaron en un checkpoint unico de 16 bits (`merged`, `bfloat16`), lo que simplifica la inferencia al no requerir cargar adaptadores por separado.

Las notas del autor hacen referencia a una "soup" de modelos (mezcla de pesos) con identificadores como `soup4g-exp10-050-exp10c-050`, y a un candidato final "V4 4777 gentle llm_only r16". No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectonicas propias mas alla de las heredadas del modelo base Qwen3.5-2B. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto multimodal: procesa imagenes de documentos junto con instrucciones textuales y produce texto de salida.
- Extraccion estructurada de documentos: genera JSON guiado por un esquema predefinido (Part 1 Schema-Guided JSON).
- Induccion de esquema: capacidad de inferir la estructura de un documento sin esquema previo (Part 2 Schema Induction).
- OCR orientado a documentos vietnamitas, segun los tags del repositorio (`ocr`, `vietnamese`, `document-extraction`).
- Soporte bilingue limitado a vietnamita e ingles.
- Conversacional (`conversational` en los tags), aunque el enfasis esta en tareas de extraccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision avanzada, audio: no disponible (solo se confirma entrada de imagen y salida de texto).

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema, adecuado para pipelines contables automatizados.
- Extraccion de datos de formularios administrativos: dado un esquema de campos (nombre, fecha, importe), el modelo rellena el JSON a partir de la imagen escaneada, reduciendo la introduccion manual.
- Induccion de esquema en documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, util para catalogar archivos historicos.
- Procesamiento de documentos en lote para archivos: al ser un modelo de ~2,2B parametros, puede desplegarse en hardware modesto para procesar grandes volumenes de imagenes de documentos.
- Asistencia a la revision documental: integrado en una interfaz, el modelo preextrae campos y un humano valida, agilizando flujos de compliance o auditoria.
- Normalizacion bilingue vi/en: en documentos mixtos vietnamita-ingles, el modelo puede extraer y estructurar contenido en ambos idiomas.
- Prototipado rapido de pipelines OCR+JSON: su tamano reducido y formato `transformers` permiten integrarlo rapidamente en pruebas de concepto de extraccion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4,5-5 GB solo para pesos, mas memoria para el codificador visual, activaciones y cache KV; en la practica, se recomienda al menos 8-10 GB de VRAM para imagenes de resolucion moderada.
- Cuantizacion a 8 bits: en torno a 2,5-3 GB de pesos; a 4 bits, alrededor de 1,5 GB, aunque no se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: NVIDIA RTX 3090/4090, A10, L4 o A100/H100 para mayor throughput; tambien es viable en GPUs de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, 4060 Ti 16 GB, 4070) usando `bfloat16` o cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo del repositorio), potencialmente vLLM o TGI si el modelo base Qwen3.5-2B esta soportado; llama.cpp/Ollama requeririan conversion a GGUF, no disponible oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-050-exp10c-050 | ~2,2B | no disponible | vi, en | no disponible | Ajuste especifico para extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | no disponible | no disponible | Base generalista multimodal del que deriva |
| Alternativas OCR/VLM pequenas (p. ej. variantes tipo Donut, PaddleOCR-VL) | variable | variable | variable | variable | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el nombre incluye referencias a "soup" y experimentos; no hay evidencia de validacion publica ni benchmarks.
- Cero descargas y cero likes: sin senales de adopcion ni validacion por la comunidad.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor o verificar el repositorio antes de usarlo en produccion.
- Alcance linguistico limitado a vietnamita e ingles; el rendimiento en otros idiomas no esta garantizado.
- Tarea muy especifica (extraccion documental y induccion de esquema); no es un modelo generalista fiable para otras tareas.
- Riesgo de alucinacion en la generacion de JSON: puede inventar campos o valores si la imagen es de baja calidad o el esquema es ambiguo; se recomienda validacion posterior.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados.
- Longitud de contexto y limites de resolucion de imagen no especificados.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-050-exp10c-050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen en GitHub (referencia del modelo base): https://github.com/QwenLM/Qwen
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
