# ShUnYA200/ShunyaOCR-v1

## Resumen

ShunyaOCR v1.0 es un conjunto de seis modelos ONNX cuantizados en INT8 desarrollados por ShUnYA200 para comprension de documentos en ingles de forma totalmente offline, sobre CPU y en WebAssembly dentro del navegador. El paquete ocupa 17,55 MB en su nucleo (22,85 MB incluyendo el modulo de resumen), lo que lo situa en la categoria de modelos ultraligeros para despliegue en entornos con recursos muy limitados.

El sistema cubre la cadena completa de procesamiento documental: deteccion de texto y segmentacion de layout (con deteccion de orientacion, tipo de documento y marca de texto manuscrito), reconocimiento de lineas impresas y cursivas mediante CTC con busqueda de haz sobre lexico, extraccion de tablas (filas, columnas, cabeceras y celdas combinadas), orden de lectura 2D y etiquetado de entidades sin etiquetar, extraccion de spans verbatim guiada por prompt con rechazo de campos ausentes, y resumen extractivo de frases clave.

Es relevante porque propone una alternativa de 22,85 MB frente a pipelines OCR basados en modelos de vision de gran tamano, con licencia MIT para codigo y pesos y soporte nativo de ejecucion en navegador via WebAssembly. Todos los modelos se entrenaron desde cero ("from-scratch") segun la model card, y el proyecto publica hoja de ruta para OCR multilingue (scripts indios y globales) y mejora de escritura manuscrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de 6 modelos ONNX; el reconocedor usa CTC con busqueda de haz sobre lexico; el modulo de spans y resumen usa tokenizer BPE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos ONNX cuantizados) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | ONNX (INT8); tokenizer en JSON (BPE) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de cada uno de los seis modelos, solo su rol funcional y el formato de exportacion (ONNX en INT8). El conjunto se organiza en modulos especializados: deteccion de texto y layout (`shunyadet_int8.onnx`, 3,48 MB), reconocimiento de lineas impresas y cursivas (`shunyarec_ctc_int8.onnx`, 4,50 MB) que emplea decodificacion CTC con busqueda de haz sobre lexico, extraccion de tablas (`shunyatable_int8.onnx`, 1,48 MB), orden de lectura 2D y etiquetado de entidades (`shunyaunderstand_int8.onnx`, 1,75 MB), extraccion de spans guiada por prompt (`shunyaspan_int8.onnx`, 6,34 MB) con capacidad de rechazar campos ausentes, y resumen extractivo (`shunyasum_ext_int8.onnx`, 5,30 MB), que comparte un tokenizer BPE (`shunyasum_bpe.json`, 0,56 MB) con el modulo de spans.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de alineamiento como RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del uso de cuantizacion INT8 y la ejecucion en WebAssembly.

## Capacidades

- Deteccion de texto, segmentacion de layout, deteccion de orientacion, clasificacion de tipo de documento y marcado de texto manuscrito.
- Reconocimiento de lineas en ingles, tanto impresas como en cursiva, mediante CTC y busqueda de haz sobre lexico.
- Extraccion estructurada de tablas: filas, columnas, cabeceras y celdas combinadas (merged spans).
- Determinacion del orden de lectura 2D y etiquetado de entidades sin etiqueta predefinida.
- Extraccion de spans verbatim guiada por prompt, con rechazo explicito cuando un campo solicitado no esta presente.
- Resumen extractivo basado en seleccion de frases clave.
- Ejecucion en CPU y en navegador mediante WebAssembly (tags `cpu` y `wasm`).
- Salida descargable en JSON y CSV a traves de la demo publica.
- No se indica soporte de tool calling, function calling ni razonamiento multi-paso, ni capacidades de vision o audio mas alla del propio pipeline OCR.

## Casos de uso

- Digitalizacion de facturas y albaranes en entornos sin conexion: el modulo de tablas extrae cabeceras, filas y celdas combinadas en CPU, y el modulo de spans puede recuperar campos especificos mediante prompts, todo con 22,85 MB de huella en disco.
- Extraccion de formularios con campos variables: `shunyaspan_int8.onnx` recupera valores verbatim prompt a prompt y devuelve rechazo cuando el campo no existe, lo que evita alucinaciones en campos ausentes.
- Procesamiento de documentos en el cliente web: los modelos corren en WebAssembly, de modo que una aplicacion de navegador puede hacer OCR y extraccion sin enviar datos a un servidor, reduciendo exposicion de informacion sensible.
- Archivo y catalogacion masiva: `shunyaunderstand_int8.onnx` determina orden de lectura 2D y etiqueta entidades, lo que permite indexar documentos escaneados por contenido sin modelos de lenguaje adicionales.
- Resumen de documentos largos: `shunyasum_ext_int8.onnx` produce resumenes extractivos seleccionando frases clave, adecuado para previsualizaciones en gestores documentales.
- Conversion de tablas escaneadas a CSV/JSON: el flujo de reconocimiento mas extraccion de tablas y la demo publica que exporta JSON y CSV permiten generar ficheros estructurados desde imagenes de tablas.
- Reconocimiento de notas manuscritas en cursiva: el reconocedor CTC esta entrenado para texto impreso y cursivo en ingles y la deteccion marca el texto manuscrito, aunque la propia hoja de ruta reconoce que la precision en escritura "desordenada" esta pendiente de mejora.
- Despliegue en dispositivos o entornos con GPU ausente: la cuantizacion INT8 y la ejecucion en CPU permiten integrar OCR en equipos sin acelerador y en servicios con restricciones de memoria severas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requieren GPU; el conjunto esta disenado para CPU y WebAssembly. La huella total de pesos es de 17,55 MB en el nucleo y 22,85 MB con resumen, en INT8.
- GPU recomendadas: no disponible; no se publican requisitos ni aceleracion GPU.
- Cabe en cualquier consumer GPU y en equipos sin GPU dedicada, dado el tamano de los modelos (el mayor es de 6,34 MB).
- Opciones de despliegue: ejecucion directa sobre ONNX Runtime (libreria `onnx`), uso en navegador via WebAssembly, y CLI/UI del repositorio Git (`shunyaocr pull`, `shunyaocr ui`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano / pesos | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaOCR v1.0 | 17,55 MB nucleo / 22,85 MB con resumen, ONNX INT8 | ingles | no disponible | MIT | Hugging Face + GitHub + demo en Spaces |
| Modelos OCR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay OCR multilingue en la version actual (la ampliacion a scripts indios y globales figura en la hoja de ruta de fase 2).
- La precision en escritura manuscrita no restringida (notas y formularios "desordenados") es limitada segun la propia model card, que la senala como area de mejora.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no hay evidencia numerica de precision en tareas de deteccion, reconocimiento o extraccion de tablas.
- No se detalla la arquitectura interna ni el dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura de dominios documentales.
- El repositorio de Hugging Face figura con 0,0 GB y 0 descargas, y no parece contener aun los ficheros de pesos listados en la model card; la obtencion de pesos se realiza mediante `shunyaocr pull` desde el repositorio Git.
- La licencia MIT permite uso comercial y redistribucion, siempre que se incluya el aviso de copyright y la licencia.
- Riesgo de alucinacion: el modulo de spans declara rechazo de campos ausentes, pero el resumen es extractivo y no generativo; aun asi, cualquier salida estructurada debe validarse en pipelines de produccion.
- No se especifican longitudes de contexto ni limites de tamano de imagen o documento; conviene probar en el dominio objetivo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaOCR-v1
- Repositorio GitHub: https://github.com/Shunya2003/Shunya-OCR
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ShUnYA200/ShunyaOCR
