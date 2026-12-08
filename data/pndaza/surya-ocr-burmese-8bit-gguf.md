# pndaza/surya-ocr-burmese-8bit-GGUF

## Resumen

surya-ocr-burmese-8bit-GGUF es una compilacion en formato GGUF, cuantizada a 8 bits, de un ajuste fino del modelo de OCR surya-ocr-2 de Datalab, especializado en la transcripcion de documentos birmanos (myanmar). El modelo resuelve un problema concreto: la mayoria de sistemas OCR comerciales y open source rinden mal sobre escrituras no latinas, y el birmano, con su silabario circular y sus convenciones tipograficas, es especialmente problematico. Este ajuste se centra ademas en textos en pali (pi) y en glosas nissaya, un genero de comentario tradicional budista que intercala texto pali y birmano.

El autor, pndaza, publica esta version GGUF para poder ejecutar el modelo en llama.cpp sobre CPU, Apple Silicon (Metal) y CUDA, con un peso de 644 MB para el modelo de lenguaje y 196 MB para el proyector visual. El modelo base, surya-ocr-2, es un modelo multimodal de tipo image-text-to-text con arquitectura hibrida (combina atencion con componentes de estado recurrente, segun los detalles de ggml mencionados en la model card) y 632.103.744 parametros totales. La version distribuida aqui incorpora el LoRA ya fusionado en los pesos, de modo que no se necesita adaptador separado.

La relevancia actual del modelo esta en que consigue una tasa de error de caracteres (CER) de aproximadamente 0,2-0,5% sobre un libro birmano no visto, frente al 1,9-2,9% del surya-ocr-2 sin ajustar, y ademas emite HTML estructurado con etiquetas de bloque, coordenadas de bounding box normalizadas y tablas nativas en HTML. La actualizacion del 7 de diciembre de 2026 corrige regresiones de maquetacion de la primera version (columnas multiples y tablas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text derivada de surya-ocr-2; componentes de estado recurrente (referencias a `ssm_a` en los pesos ggml) |
| Parametros totales | 632.103.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Configurada a 8192 tokens en el ejemplo de despliegue con llama-server |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el proyector visual (mmproj) |
| Idiomas soportados | Birmano (my) y pali (pi) |
| Licencia | OpenRAIL-M (modificada), heredada de surya-ocr-2 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y proyector visual) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del surya-ocr-2 de Datalab, un modelo multimodal que recibe una imagen de pagina completa y genera directamente una representacion HTML del documento, con cada bloque envuelto en un `div` que lleva atributos `data-label` y `data-bbox` (coordenadas normalizadas de 0 a 1000). Los pesos ggml incluyen tensores `blk.N.ssm_a` que almacenan `-exp(A_log)` precalculado, lo que indica la presencia de capas con estado recurrente propias de arquitecturas hibridas atencion-SSM. El ajuste se realizo mediante LoRA, que posteriormente se fusiono en los pesos finales, por lo que el GGUF no requiere adaptador.

Los datos de entrenamiento combinan tres fuentes: el dataset pndaza/surya-ocr-burmese-books, con libros birmanos escaneados reales (sermones, textos pali y glosas nissaya) y ground truth revisado manualmente; el dataset freococo/myanmar_complex_document_layouts, con maquetaciones documentales complejas convertidas automaticamente; y un corpus sintetico interno de paginas renderizadas con ocho tipografias birmanas y degradaciones de escaneo, que cubre prosa, tablas y maquetacion de revista. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO. La actualizacion de diciembre de 2026 reentreno el modelo para corregir el colapso de bloques en paginas a multiples columnas y la degeneracion de tablas en lineas repetidas.

## Capacidades

- OCR de pagina completa en birmano, con salida en el formato HTML `high_accuracy_bbox` de surya.
- Reconocimiento de texto pali y de glosas nissaya, generos con mezcla de escrituras y convenciones de interlineado propias.
- Deteccion y transcripcion de tablas con salida en HTML nativo (`<table>` con filas y celdas).
- Manejo de maquetacion a multiples columnas, incluidas revistas y ediciones de texto paralelo.
- Localizacion de bloques de texto mediante bounding boxes normalizadas (0-1000) en atributos `data-bbox`.
- Entrada multimodal imagen-texto a traves de un endpoint compatible con OpenAI (`/v1/chat/completions`).
- Ejecucion en CPU, Apple Silicon (Metal) y CUDA mediante llama.cpp.
- Soporte de conversacion multi-turno en el formato de chat, aunque el uso previsto es de una sola peticion por pagina.

## Casos de uso

- Digitalizacion de fondos bibliotecarios birmanos: el modelo procesa paginas escaneadas de libros y devuelve HTML estructurado con bloques y coordenadas, lo que permite reconstruir el orden de lectura y conservar la maquetacion original en un visor o en un repositorio digital.
- Preservacion de textos pali y nissaya: para colecciones monasticas y academicas, el ajuste especifico sobre glosas nissaya reduce los errores en un dominio donde los OCR genericos fallan por la mezcla de escrituras y las convenciones de comentario interlineal.
- Extraccion de tablas en documentos administrativos o estadisticos birmanos: la salida en `<table>` HTML nativo permite alimentar directamente un pipeline de parseo a CSV o base de datos sin postprocesado geometrico adicional.
- Procesamiento de revistas y publicaciones a multiples columnas: tras la correccion de diciembre de 2026, el modelo delimita correctamente las columnas, lo que evita el texto mezclado entre columnas y facilita la segmentacion por articulo.
- OCR en dispositivos sin GPU dedicada: al pesar 644 MB en Q8_0 y funcionar en CPU, el modelo puede desplegarse en servidores modestos o en estaciones de trabajo sin acelerador, con llama.cpp como unico requisito.
- Integracion en pipelines de ingestión documental: el endpoint compatible con OpenAI permite sustituir un servicio OCR en la nube por una instancia local, con control total sobre los datos y sin coste por pagina.
- Investigacion en OCR de escrituras de baja representacion: el modelo y sus datos de entrenamiento publicados sirven como punto de partida para ajustes en otras escrituras del sudeste asiatico con estrategias similares de datos sinteticos y reales.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de CER sobre un libro birmano no visto, en decodificacion greedy:

| Modelo | CER |
|---|---|
| surya-ocr-2 sin ajustar | ~1,9-2,9% |
| surya-ocr-burmese-8bit (Q8_0) | ~0,2-0,5% |

La model card indica ademas que la cuantizacion Q8_0 mantiene el mismo CER que F16 y es aproximadamente un 40% mas rapida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable en un modelo especializado en OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,2 GB en Q8_0 sumando modelo de lenguaje (644 MB) y proyector visual F16 (196 MB), mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; funciona en RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeno como para no necesitarlas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante, RTX 3060, RTX 4060, etc.), y tambien en Apple Silicon mediante Metal.
- Despliegue: llama.cpp (llama-server) como opcion principal documentada; el endpoint es compatible con OpenAI, por lo que puede integrarse con clientes que hablen ese protocolo. No se documentan recetas para vLLM ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la model card solo afirma que Q8_0 es aproximadamente un 40% mas rapido que F16 con el mismo CER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surya-ocr-burmese-8bit (este) | 632 M | 8192 (configurado) | OCR birmano/pali, salida HTML con bboxes | OpenRAIL-M modificada | GGUF en HF |
| datalab-to/surya-ocr-2 (base) | 632 M | no disponible | OCR multimodal generico, salida HTML | OpenRAIL-M modificada | HF, GGUF oficial |
| pndaza/surya-ocr-burmese-8bit-MLX | 632 M | no disponible | Mismo ajuste, formato MLX | OpenRAIL-M modificada | MLX en HF |

La comparativa se limita a la familia surya porque la informacion proporcionada no incluye otros modelos de OCR birmano con los que contrastar parametros, contexto y rendimiento. Frente a surya-ocr-2, la diferencia medible es el CER sobre birmano (0,2-0,5% frente a 1,9-2,9%); frente a la version MLX, los pesos son los mismos, solo cambia el formato de distribucion.

## Limitaciones y advertencias

- El modelo esta especializado en birmano y pali; no se ha validado su rendimiento en otras escrituras y probablemente degrade respecto al surya-ocr-2 generico fuera de ese dominio.
- La licencia OpenRAIL-M modificada permite investigacion, uso personal y pequenas startups, pero el uso comercial mas amplio requiere una licencia de Datalab; conviene revisar los terminos antes de desplegarlo en produccion.
- Riesgo de alucinacion en paginas con ruido extremo, degradaciones de escaneo severas o tipografias no representadas en el corpus sintetico (que cubre ocho tipografias birmanas).
- La primera version (25 de noviembre de 2026) tenia regresiones conocidas en columnas multiples y tablas; quien haya descargado esos pesos debe volver a descargar la version del 7 de diciembre de 2026.
- El proyector visual se distribuye en F16 de forma deliberada: no se ha validado su cuantizacion, por lo que reducirla puede degradar la calidad sin ahorro significativo de memoria.
- La ventana de contexto de 8192 tokens debe cubrir la representacion HTML de la pagina completa; documentos muy densos o con muchas tablas podrian truncarse.
- No se han publicado evaluaciones de sesgo, robustez frente a adversariales ni comportamiento en documentos manuscritos; la model card no menciona ninguno de estos aspectos.
- El modelo requiere llama.cpp en version reciente (b4xxx o 0.2.0 en adelante) por el soporte de los tensores recurrentes y del proyector multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-GGUF
- Version MLX del mismo ajuste: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-MLX
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Dataset de libros birmanos: https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Dataset de maquetaciones complejas: https://huggingface.co/datasets/freococo/myanmar_complex_document_layouts
