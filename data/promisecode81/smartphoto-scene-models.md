# promisecode81/smartphoto-scene-models

## Resumen

`promisecode81/smartphoto-scene-models` es un paquete de modelos ONNX de uso en escritorio creado por el usuario promisecode81 para la aplicacion SmartPhoto. No es un unico modelo generativo, sino un conjunto de cuatro capacidades independientes empaquetadas con manifiestos JSON que listan tamano y SHA-256 de cada fichero: busqueda de fotos por contenido (OpenCLIP ViT-B/32 con codificador de texto XLM-RoBERTa), retoque por inpainting (LaMa big-lama), recorte de sujeto (BiRefNet lite) y colorizacion de fotos en blanco y negro (DDColor-L).

El componente principal, orientado a la pipeline `zero-shot-image-classification`, es una exportacion ONNX comprimida de `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k`: un codificador de imagen ViT-B/32 en fp16 (176 MB, entrada 224x224 RGB, salida de 512 dimensiones) y un codificador de texto int8 con cuantizacion dinamica (279 MB, salida de 512 dimensiones), mas el tokenizador de XLM-RoBERTa (17 MB). Los embeddings se normalizan L2 y la similitud se calcula como producto escalar.

Su relevancia practica esta en que ofrece un paquete multimodal multilingue listo para inferencia local en CPU o DirectML, con licencias permisivas (MIT y Apache-2.0) y sin dependencia de servicios en la nube. El repositorio ocupa 1,3 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/32 para imagen + transformer de texto XLM-RoBERTa base) para busqueda; LaMa para inpainting; BiRefNet lite para matting; DDColor-L para colorizacion |
| Parametros totales | no disponible (el repo empaqueta cuatro modelos; el codificador de imagen ViT-B/32 ronda los 87 M y el de texto XLM-R base los 278 M, pero no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitado por el tokenizador XLM-RoBERTa; no se especifica ventana) |
| Tipos de cuantizacion | fp16 (codificador de imagen), int8 dinamica en MatMul y Gather (codificador de texto), fp16 con cast a fp32 en carga para BiRefNet y DDColor |
| Idiomas soportados | multilingue via XLM-RoBERTa (el autor etiqueta el modelo como multilingual; no se lista el conjunto exacto de idiomas) |
| Licencia | MIT y Apache-2.0 (licencia compuesta, `mit-and-apache-2.0`, con un fichero LICENSE en cuatro partes) |
| Formato de pesos | ONNX (con tokenizer.json y manifiestos JSON) |

## Arquitectura y entrenamiento

El componente de busqueda es un CLIP con torre de imagen ViT-B/32 y torre de texto basada en XLM-RoBERTa base, entrenado originalmente sobre LAION-5B (variante `laion5B-s13B-b90k`). La exportacion a ONNX proviene de los ficheros de `immich-app/XLM-Roberta-Base-ViT-B-32__laion5b_s13b_b90k`. La torre de imagen usa fp16 y produce vectores de 512 dimensiones a partir de entradas de 224x224; la torre de texto aplica cuantizacion dinamica int8 sobre operaciones MatMul y Gather. No se documenta un proceso de RLHF ni DPO: es un modelo contrastivo entrenado con pares imagen-texto.

Los otros tres modelos son exportaciones de modelos ya publicados, con modificaciones de compatibilidad y rendimiento. LaMa (big-lama, Samsung Research, entrenado en Places2) se convirtio desde `Carve/LaMa-ONNX` fijando la dimension de batch a 1, plegando constantes con `ORT_ENABLE_BASIC` y reescribiendo 144 nodos MatMul de cinco dimensiones como Reshape + MatMul tridimensional + Reshape para ejecutarse en DirectML; la salida en CPU es identica bit a bit a la original. BiRefNet lite sustituye 20 convoluciones deformables (exportadas como im2col + GatherND) por un GridSample por fila de kernel mas una convolucion 1x1, reduciendo el tiempo de 12,5 s a 0,26 s en una GTX 1080, con pesos fp16 y computo fp32; el alpha difiere como maximo 0,018 respecto al original en CPU. DDColor-L se exporto con `torch.onnx.export` a 512x512 fijo, opset 17, con pesos fp16 y cast a fp32, y desviacion maxima de 1,2 en los canales a/b (rango +-128).

## Capacidades

- Busqueda de fotos por contenido en lenguaje natural, multilingue, mediante similitud coseno entre embeddings de imagen y texto.
- Clasificacion zero-shot de imagenes (pipeline declarado: `zero-shot-image-classification`).
- Inpainting para eliminar manchas y personas que aparecen en la foto; entrada 512x512 RGB en 0..1 mas mascara binaria, salida 512x512 RGB en 0..255.
- Recorte de sujeto con canal alfa (matting) para generar PNG transparentes y stickers; entrada 1024x1024 normalizada ImageNet, salida de logits a los que se aplica sigmoide.
- Colorizacion de fotos en blanco y negro o desvaidas: el modelo predice solo los canales Lab a/b y la aplicacion conserva la luminancia original.
- Inferencia local en CPU o en GPU via DirectML, sin necesidad de red.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de vision generativa.

## Casos de uso

- Busqueda semantica en bibliotecas fotograficas personales: indexar cada imagen con `image-encoder.onnx` y consultar con texto en varios idiomas usando `text-encoder.onnx`; la similitud por producto escalar sobre vectores L2-normalizados permite busquedas tipo "playa al atardecer" sin etiquetado previo.
- Clasificacion y organizacion automatica de archivos: usar el componente CLIP para asignar categorias zero-shot (documento, paisaje, retrato, comida) y ordenar carpetas en aplicaciones de gestion de fotos.
- Eliminacion de objetos no deseados en editor fotografico: pasar la imagen y una mascara de 512x512 a `lama.onnx` para rellenar la zona marcada; el modelo esta entrenado en Places2 y funciona bien en escenas naturales y urbanas.
- Generacion de stickers y retratos con fondo transparente: aplicar `birefnet_lite.onnx` a 1024x1024, obtener el logit y umbralizar con sigmoide para exportar PNG con alfa, util en apps de mensajeria o tiendas de pegatinas.
- Restauracion de archivo familiar: colorizar fotos historicas en blanco y negro con `ddcolor.onnx` manteniendo la luminancia original, de modo que no se pierde detalle aunque el modelo se equivoque en el tono.
- Procesado por lotes en escritorio sin conexion: empaquetar los cuatro modelos en una app Electron o Tauri con ONNX Runtime y DirectML, evitando costes de API y problemas de privacidad al no salir las fotos del equipo.
- Catalogacion en archivos y museos: combinar la busqueda multilingue con la colorizacion para digitalizar fondos documentales y permitir consultas por contenido en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comparativas de rendimiento de sus propias modificaciones: BiRefNet lite pasa de 12,5 s a 0,26 s en una GTX 1080 con DirectML, y las diferencias numericas frente a los modelos originales son de 0,018 en el alpha de BiRefNet y de 1,2 en los canales a/b de DDColor. No hay cifras de MMLU, HumanEval, GSM8K ni metricas de recuperacion para el componente CLIP.

## Requisitos de hardware

- VRAM estimada: el codificador de imagen (176 MB fp16) y el de texto (279 MB int8) caben holgadamente en cualquier GPU con 2 GB o mas; LaMa, BiRefNet lite y DDColor anaden unos cientos de MB cada uno, de modo que el paquete completo se ejecuta en torno a 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU compatible con DirectML (GTX 1080 en adelante, RTX 20/30/40) o con ONNX Runtime CUDA; el autor cita explicitamente la GTX 1080 como referencia de rendimiento para BiRefNet.
- Cabe en GPU de consumo: si, incluida la gama baja; en CPU tambien es viable porque las entradas estan fijadas a 224, 512 y 1024 pixeles.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), integracion en apps de escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponible salvo el dato de BiRefNet lite (0,26 s en GTX 1080 con DirectML tras la optimizacion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `promisecode81/smartphoto-scene-models` | Paquete ONNX (CLIP + LaMa + BiRefNet + DDColor) | no disponible (repo 1,3 GB) | no disponible | MIT y Apache-2.0 | Hugging Face, ONNX |
| `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k` | CLIP original en PyTorch | ~365 M (ViT-B/32 + XLM-R base) | no aplica (contrastivo) | MIT | Hugging Face |
| `immich-app/XLM-Roberta-Base-ViT-B-32__laion5b_s13b_b90k` | CLIP en ONNX sin comprimir | ~365 M | no aplica | MIT | Hugging Face |
| `Carve/LaMa-ONNX` | Inpainting ONNX | no disponible | no aplica | Apache-2.0 | Hugging Face |
| `onnx-community/BiRefNet_lite-ONNX` | Matting ONNX | no disponible | no aplica | MIT | Hugging Face |

Frente a los modelos originales, este paquete anade cuantizacion int8 en el codificador de texto, pesos fp16 en imagen, reescritura de operadores para DirectML y manifiestos con SHA-256; no mejora la calidad respecto a los originales, solo la portabilidad y el rendimiento en escritorio.

## Limitaciones y advertencias

- El modelo CLIP hereda los sesgos de LAION-5B, con posibles sesgos de genero, etnia y estereotipos en las asociaciones imagen-texto.
- La cuantizacion int8 del codificador de texto puede degradar ligeramente la precision de recuperacion respecto al modelo original; el autor no publica la perdida.
- LaMa, BiRefNet y DDColor trabajan a resoluciones fijas (512x512 y 1024x1024), por lo que las imagenes de mayor tamano requieren redimensionado previo y pueden perder detalle.
- DDColor solo predice crominancia: la calidad depende de la luminancia original y puede producir colorizaciones poco realistas en escenas con iluminacion mixta o texturas ambiguas.
- La licencia es compuesta (`mit-and-apache-2.0`) con un fichero LICENSE en cuatro partes; para uso comercial conviene revisar cada seccion, aunque MIT y Apache-2.0 son permisivas.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en diciembre de 2026 segun los metadatos, por lo que no existe validacion externa ni comunidad que reporte problemas.
- No se documenta soporte de tool calling, agentes ni generacion de texto libre: es un conjunto de modelos de vision y recuperacion, no un LLM.
- No se especifica la lista completa de idiomas soportados por el tokenizador XLM-RoBERTa, solo la etiqueta "multilingual".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/promisecode81/smartphoto-scene-models
- Modelo base CLIP: https://huggingface.co/laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k
- Exportacion ONNX de referencia: https://huggingface.co/immich-app/XLM-Roberta-Base-ViT-B-32__laion5b_s13b_b90k
- Tokenizador: https://huggingface.co/FacebookAI/xlm-roberta-base
- LaMa (codigo): https://github.com/advimman/lama
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- BiRefNet (codigo): https://github.com/ZhengPeng7/BiRefNet
- BiRefNet lite ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- DDColor (codigo): https://github.com/piddnad/DDColor
- DDColor modelos: https://huggingface.co/piddnad/DDColor-models
