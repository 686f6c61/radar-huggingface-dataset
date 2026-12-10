# tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-050

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-050` es un ajuste fino multimodal (image-text-to-text) derivado de `Qwen/Qwen3.5-2B`, orientado a la extraccion estructurada de documentos vietnamitas. Lo publica el usuario independiente tanphongsudo como un experimento de investigacion ("exp10") y esta pensado para dos tareas concretas: extraccion de JSON guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El modelo se distribuye como un merge en precision de 16 bits (`bfloat16`), con 2.213.241.664 parametros reales segun los safetensors del repositorio, y un tamano de repositorio de 4.4 GB.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card extendida ni resultados de benchmarks publicados. Su interes tecnico reside en el metodo de construccion: un "graft" quirurgico de capas DeltaNet sobre el modelo base, documentado en las notas del autor como una combinacion ponderada de dos variantes experimentales (Exp10 con 96 capas de atencion/MLP y Exp10b con 54 capas solo DeltaNet, verificadas bit a bit sin cambios fuera de DeltaNet).

El modelo declara soporte para vietnamita e ingles, y la licencia no esta disponible en la informacion proporcionada. No debe confundirse con un modelo de produccion: es un artefacto experimental de un autor individual, sin garantias de calidad, soporte ni mantenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-2B, con graft de capas DeltaNet (arquitectura hibrida atencion/DeltaNet segun notas del autor) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El checkpoint se distribuye en `bfloat16` (merged 16-bit); no se declaran otras cuantizaciones oficiales |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se exporta como merge en `bfloat16`. La innovacion declarada es un "surgical DeltaNet-only graft": se combinan dos variantes experimentales, Exp10 (con 96 capas de atencion/MLP) al peso 1.00 y Exp10b (54 capas solo DeltaNet) al peso 0.50, con verificacion bit a bit de que no hay cambios fuera de las capas DeltaNet (0 cambios no-DN). El autor indica "S0, 16.78MP" en las notas, sin mas detalle sobre el significado de esos terminos en la informacion disponible.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar. Tampoco se detalla el esquema de congelacion de capas durante el ajuste fino ni la configuracion exacta del entrenamiento (learning rate, batch size, pasos). El ajuste esta orientado a tareas de OCR y extraccion de documentos vietnamitas, lo que sugiere un dataset de imagenes de documentos con anotaciones JSON, pero esta composicion no se documenta en la model card.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Extraccion estructurada de documentos: generacion de JSON guiado por esquema (Schema-Guided JSON).
- Induccion de esquema: derivacion de la estructura de un documento a partir de su imagen (Schema Induction).
- OCR orientado a documentos vietnamitas, con soporte declarado de vietnamita e ingles.
- Conversacional (tag `conversational` en los metadatos).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se declara soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se declara modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por un esquema previo, lo que permite alimentar sistemas de contabilidad sin definir parsers ad hoc por proveedor.
- Extraccion de datos de formularios administrativos: dado un esquema de campos (nombre, fecha, numero de identificacion), el modelo transcribe los valores desde la imagen, adecuado por su ajuste especifico en documentos vietnamitas.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, util en pipelines de ingestion de documentos heterogeneos.
- Procesamiento de documentos en ingles con campos en vietnamita: el soporte bilingue permite manejar formularios mixtos frecuentes en comercio internacional.
- Prototipado rapido de pipelines de OCR estructurado: al ser un modelo de 2.2B parametros en 16 bits, se puede desplegar en una sola GPU para validar la viabilidad de un producto de extraccion documental antes de invertir en modelos mayores.
- Investigacion sobre arquitecturas hibridas: el graft DeltaNet documentado lo convierte en un artefacto util para estudiar el efecto de sustituir capas de atencion por capas DeltaNet en tareas multimodales.
- Evaluacion comparativa de tecnicas de merge: sirve como referencia para reproducir experimentos de combinacion de checkpoints con verificacion bit a bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4.4 GB solo para los pesos, mas overhead de activaciones y del codificador visual; en la practica, entre 6 y 8 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `bfloat16`; una RTX 4090 o A100 permiten mayor paralelismo y lotes mas grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En GPUs con menos VRAM seria necesario cuantizar, aunque no se publican versiones GGUF oficiales.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-050 | 2.213.241.664 | no disponible | vi, en | no disponible | Checkpoint experimental de autor individual, sin benchmarks |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base del que deriva el ajuste |
| Alternativas OCR/VLM de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental de investigacion: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni metricas de extraccion documental que permitan estimar su calidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Cobertura linguistica limitada a vietnamita e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no declarada: no se puede planificar el procesamiento de documentos largos o multipagina sin verificacion empirica.
- Riesgo de alucinacion en la generacion de JSON: al ser un modelo pequeno ajustado para extraccion, puede inventar campos o valores cuando el esquema no se corresponde con el documento; se recomienda validacion posterior contra el esquema.
- El graft DeltaNet es una modificacion no estandar: puede requerir versiones especificas de transformers o codigo adicional para cargar correctamente el checkpoint.
- Sin garantias de mantenimiento, soporte ni actualizaciones por parte del autor.
- El identificador del modelo incluye referencias a configuraciones de entrenamiento (a100, dn10b) que no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
