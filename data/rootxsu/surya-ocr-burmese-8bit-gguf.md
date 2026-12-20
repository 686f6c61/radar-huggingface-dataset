# rootxsu/surya-ocr-burmese-8bit-GGUF

## Resumen

`surya-ocr-burmese-8bit-GGUF` es una version cuantizada a 8 bits en formato GGUF de un fine-tune de `datalab-to/surya-ocr-2`, el modelo de OCR de documentos de Datalab. El fine-tune lo ha desarrollado el usuario `rootxsu` (a partir de los pesos MLX de `pndaza`) y esta especializado en OCR de documentos en birmano (Myanmar), con enfasis en textos en pali y en glosas nissaya, incluyendo paginas con tablas y maquetacion multicolumna.

El modelo tiene 632.103.744 parametros y se distribuye en dos ficheros: el modelo de lenguaje en Q8_0 (644 MB) y el proyector de vision en F16 (196 MB). Es un modelo multimodal de tipo image-text-to-text que emite HTML en el formato `high_accuracy_bbox` de surya, con bloques `div` etiquetados con `data-label` y `data-bbox` normalizados en el rango 0-1000. La ventana de contexto operativa en el ejemplo de despliegue es de 8192 tokens.

Su relevancia radica en que reduce el error de caracter (CER) en libros birmanos no vistos de aproximadamente 1,9-2,9 % con el modelo original de surya a 0,2-0,5 % con este fine-tune en Q8_0, manteniendo un rendimiento equivalente a F16 pero con un 40 % menos de tiempo de inferencia segun el autor. Ademas, al estar en GGUF puede ejecutarse en CPU, Apple Silicon (Metal) y CUDA mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text derivado de surya-ocr-2; los metadatos ggml mencionan tensores `ssm_a`, compatible con componentes de tipo SSM) |
| Parametros totales | 632.103.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el proyector de vision (mmproj) |
| Idiomas soportados | birmano (my), pali (pi) |
| Licencia | OpenRAIL-M (modified), heredada de surya |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `datalab-to/surya-ocr-2` con pesos LoRA ya fusionados (no requiere adaptador). Se distribuye como un modelo multimodal con dos componentes: el modelo de lenguaje cuantizado a Q8_0 y el proyector de vision `mmproj` mantenido en F16 por diseno, ya que el autor indica que la cuantizacion del proyector nunca fue validada y su coste es bajo. En los metadatos ggml se detalla que `blk.N.ssm_a` almacena `-exp(A_log)` precalculado en lugar de `A_log` en bruto, un detalle relevante para quien reconstruya los pesos.

El entrenamiento se realizo sobre tres fuentes: libros birmanos escaneados reales con verdad fundamental revisada manualmente (sermones, textos pali y glosas nissaya) del dataset `pndaza/surya-ocr-burmese-books`; documentos reales con maquetacion compleja de `freococo/myanmar_complex_document_layouts` (convertidos automaticamente); y un corpus sintetico propio de paginas renderizadas con prosa, tablas y maquetaciones de revista, usando 8 fuentes birmanas y degradaciones de escaneo. El 2026-12-07 se reentreno el modelo para corregir regresiones de maquetacion de la primera version (2026-11-25): las paginas multicolumna producian bloques colapsados a todo el ancho con bboxes imprecisos y las tablas degeneraban en lineas repetidas; ahora las columnas se delimitan correctamente y las tablas emiten HTML `<table>` nativo con todas sus filas y celdas. No se informa del numero de tokens de entrenamiento ni de si se uso RLHF o DPO.

## Capacidades

- OCR de pagina completa en birmano (Myanmar), con salida en HTML estructurado en formato `high_accuracy_bbox` de surya.
- Deteccion y transcripcion de bloques de texto con etiqueta (`data-label`) y caja delimitadora (`data-bbox`) normalizada en el rango 0-1000.
- Reconocimiento de tablas con salida en HTML `<table>` nativo, incluyendo filas y celdas.
- Manejo de maquetaciones multicolumna y de revista.
- Procesamiento de textos en pali y glosas nissaya.
- Entrada multimodal imagen + texto (pipeline image-text-to-text).
- Compatible con la API OpenAI `/v1/chat/completions` a traves de `llama-server` (endpoints_compatible).
- Inferencia en CPU, Apple Silicon (Metal) y CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalizacion de libros birmanos escaneados: el modelo transcribe paginas completas a HTML estructurado con bboxes, lo que permite reconstruir la maquetacion original y alimentar buscadores o visores de documentos; su CER de 0,2-0,5 % en libros no vistos lo hace adecuado para corpus de investigacion.
- Procesamiento de textos pali y nissaya: para ediciones academicas de textos budistas con glosas interlineales, el modelo reconoce tanto el texto pali como las anotaciones nissaya, tarea que los OCR genericos suelen degradar.
- Extraccion de tablas de documentos administrativos birmanos: al emitir `<table>` HTML nativo, las tablas pueden convertirse directamente a CSV o insertarse en bases de datos sin postprocesado heuristico.
- Digitalizacion de revistas y publicaciones multicolumna: el reentrenamiento de 2026-12-07 corrige el colapso de columnas, por lo que el modelo puede segmentar correctamente paginas de revista y ediciones de texto paralelo.
- Despliegue en entornos sin GPU: al estar en GGUF Q8_0 y funcionar en CPU, es viable para digitalizacion por lotes en servidores modestos o portatiles, con un 40 % menos de tiempo de inferencia que F16 segun el autor.
- Integracion en pipelines de document parsing: la salida HTML con `data-label` y `data-bbox` y la compatibilidad con la API OpenAI de `llama-server` permiten conectarlo a orquestadores existentes de extraccion documental.

## Benchmarks y rendimiento

El autor publica una unica comparativa de CER en modo greedy sobre un libro birmano no visto:

| Modelo | CER |
|---|---|
| surya-ocr-2 original | ~1,9-2,9 % |
| surya-ocr-burmese-8bit (Q8_0) | ~0,2-0,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,85 GB para los pesos (644 MB del modelo Q8_0 mas 196 MB del proyector F16), mas la memoria de activaciones y del contexto de 8192 tokens.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con CUDA, Apple Silicon (Metal) y CPU.
- Cabe en GPU de consumo: si, dado el tamano de los pesos (menos de 1 GB), aunque no se detalla que tarjetas concretas han sido probadas.
- Opciones de despliegue: `llama-server` de llama.cpp (version b4xxx / 0.2.0 o superior), con `--mmproj` para el proyector de vision y `-ngl 99` para descargar todas las capas en GPU; API OpenAI-compatible en `/v1/chat/completions`.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que Q8_0 es aproximadamente un 40 % mas rapido que F16 con el mismo CER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surya-ocr-burmese-8bit-GGUF (este) | 632.103.744 | 8192 | ~0,2-0,5 % (libro birmano no visto) | OpenRAIL-M (modified) | GGUF en Hugging Face |
| datalab-to/surya-ocr-2 (base) | no disponible | no disponible | ~1,9-2,9 % (mismo libro) | OpenRAIL-M (modified) | Hugging Face, build GGUF oficial |
| pndaza/surya-ocr-burmese-8bit-MLX | no disponible | no disponible | no disponible | OpenRAIL-M (modified) | MLX en Hugging Face |

No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se centra en textos birmanos y pali, por lo que el rendimiento fuera de esos idiomas no esta evaluado.
- Riesgo de alucinacion: no se cuantifica; la primera version presentaba degeneracion en tablas (lineas repetidas) y colapso de columnas, corregidos en el reentrenamiento del 2026-12-07. Quien descargara la version inicial debe volver a descargar los pesos.
- Limitaciones de contexto o idioma: solo birmano (my) y pali (pi); la ventana de contexto documentada es de 8192 tokens.
- Restricciones de licencia: OpenRAIL-M (modified) heredada de surya; gratuita para investigacion, uso personal y pequenas startups, pero el uso comercial mas amplio requiere una licencia de Datalab.
- Caveats de produccion: el proyector de vision debe mantenerse en F16 (no se ha validado su cuantizacion); se requiere llama.cpp b4xxx / 0.2.0 o superior; el modelo tiene 0 descargas y 0 likes en el Hub, sin validacion de la comunidad; el autor advierte de que `blk.N.ssm_a` almacena `-exp(A_log)` precalculado, lo que afecta a quien reconstruya los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootxsu/surya-ocr-burmese-8bit-GGUF
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Repositorio MLX de origen: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-MLX
- Dataset de libros birmanos: https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Dataset de maquetaciones complejas: https://huggingface.co/datasets/freococo/myanmar_complex_document_layouts
