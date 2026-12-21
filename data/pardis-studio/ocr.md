# pardis-studio/ocr

## Resumen

Pardis Studio OCR es un paquete de modelos de OCR y parsing de documentos empaquetados y cuantizados por Pardis Studio para inferencia en CPU mediante el formato propietario `PRDS0001` (`.prds`). No es un unico modelo, sino un bundle de siete modelos nativos de OCR: tres variantes persas de la familia Bina 0.4 (Koochik, Microscopy y Rizeh), OCRia-Nano 1.5, Granite-Docling V2 500M, Nemotron-3.5-Parse y Surya OCR 2.5. Todos ellos son modelos vision-language (VLM) de tipo image-to-text orientados a extraccion de texto y estructuracion de documentos.

El valor diferencial del repositorio no reside en una arquitectura nueva, sino en el empaquetado: los pesos se preparan en contenedores `PRDS0001` con paginas alineadas a 4 KiB, paneles SIMD preempaquetados, arenas estaticas `PLAN0001` y hashes SHA-256 embebidos, disenados para `mmap` en solo lectura sobre CPU. El autor reporta aceleraciones de entre 1,16x y 15,97x frente a PyTorch u ONNX Runtime, con reducciones de memoria de hasta 3,8x, y tasas de error de caracter (CER) cercanas a cero en los casos verificados.

El repositorio ocupa 10,5 GB e incluye cuantizaciones en `bf16`, `q8_0`, `q4_0` y `mixed`, con tamanos que van desde 10,8 MiB (Bina 0.4 Microscopy en q8_0) hasta 1323,6 MiB (Surya OCR 2.5 en bf16). La licencia global es "other", con licencias upstream heterogeneas por subdirectorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM image-to-text (familia de modelos OCR empaquetados; arquitectura interna de cada upstream no disponible) |
| Parametros totales | No disponible de forma agregada; Granite-Docling V2 500M indica 500M en el nombre; el resto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, q8_0, q4_0, mixed |
| Idiomas soportados | Persa (Bina 0.4), multilingue (OCRia-Nano 1.5 y Surya OCR 2.5); lista completa no disponible |
| Licencia | other (por subdirectorio: OpenMDW-1.1, CC-BY-NC-4.0, Apache-2.0, licencias propias upstream) |
| Formato de pesos | PRDS0001 (`.prds`) y `.ocrp` (Granite-Docling V2) |

## Arquitectura y entrenamiento

El repositorio agrupa modelos VLM de terceros ya entrenados, por lo que no se aportan datos de entrenamiento propios: no se especifica numero de tokens, composicion del dataset ni si hubo RLHF o DPO en ninguno de los siete modelos. La innovacion tecnica del paquete es el formato de contenedor `PRDS0001`: ficheros de solo lectura con paginas alineadas a 64 bytes y 4 KiB, paneles SIMD preempaquetados para ejecucion vectorizada en CPU, arenas estaticas `PLAN0001` y verificacion de integridad mediante SHA-256 embebido. Cada subdirectorio incluye su propio `LICENSE` y un `manifest.json` que enlaza con el repositorio y la revision exacta del modelo upstream fijado.

El motor de ejecucion es `pardis-studio`, distribuido desde github.com/pardis-studio, con una CLI (`pardis-studio ocr --model ... --input page.png --threads 4 --format text`) y un indice legible por maquina (`catalog.json`) pensado para el gestor de modelos de la CLI y de una futura GUI. Los modelos incluidos cubren tres casos de uso diferenciados: OCR de persa (Bina 0.4 en tres variantes de tamano y precision), OCR multilingue rapido (OCRia-Nano 1.5) y parsing estructurado de documentos tecnicos y tablas (Granite-Docling V2, Nemotron-3.5-Parse y Surya OCR 2.5).

## Capacidades

- Conversion de imagen de documento a texto (pipeline `image-to-text`).
- OCR de persa con tres perfiles: Microscopy (rapido, 10,8 MiB en q8_0), Rizeh (alta precision, 79,6 MiB en q8_0) y Koochik (VLM de documentos, 700 MiB en q8_0).
- OCR multilingue de pagina rapido con OCRia-Nano 1.5 (29,2 MiB en cuantizacion mixed).
- Parsing estructurado de documentos tecnicos con Granite-Docling V2 500M.
- Parsing de documentos estructurados con Nemotron-3.5-Parse.
- OCR estructurado y extraccion de tablas con Surya OCR 2.5.
- Inferencia en CPU con `mmap` de solo lectura y paralelismo por hilos (`--threads`).
- Salida en formato texto mediante la opcion `--format text` de la CLI.
- Soporte de tool calling, agentes, modo thinking, vision generalista o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivo persa: usar Bina 0.4 Rizeh en q8_0 (79,6 MiB, 867 ms a 8 hilos, CER 0.0000) para convertir paginas escaneadas en persa a texto en servidores sin GPU, con una huella de memoria aproximadamente 3,22x menor que PyTorch.
- Procesamiento masivo de formularios y paginas en persa: Bina 0.4 Microscopy en q8_0 (10,8 MiB, 302 ms a 8 hilos) permite ejecutar OCR de pagina completa en contenedores pequenos o dispositivos de borde con CPU, con 2,24x menos RAM que ONNX Runtime FP32.
- Extraccion de contenido de documentos tecnicos: Granite-Docling V2 500M en q8_0 (668 MiB, 739 ms a 8 hilos, licencia Apache-2.0) es adecuado para pipelines de ingestion documental donde se requiere una licencia permisiva y salida estructurada.
- Parsing estructurado de documentos empresariales: Nemotron-3.5-Parse en q8_0 (700 MiB, 1053 ms a 8 hilos, 4,90x mas rapido que PyTorch) o q4_0 (452 MiB, 990 ms) para extraer campos y estructura de documentos en entornos con CPU dedicada.
- OCR multilingue de bajo coste: OCRia-Nano 1.5 en cuantizacion mixed (29,2 MiB, 155 ms a 8 hilos, 110 MB de RSS pico, CER 0.0078) para preprocesado o clasificacion rapida de paginas antes de enviarlas a un modelo mayor.
- Extraccion de tablas y documentos estructurados multilingues: Surya OCR 2.5 en q8_0 (782 MiB, 542 ms a 8 hilos, CER 0.0101) o q4_0 (498 MiB, 503 ms) para documentos con tablas, verificando antes los terminos comerciales de su licencia OpenRAIL modificada.
- Despliegue en servidor sin GPU: el uso de `mmap` de solo lectura con paginas alineadas a 4 KiB permite compartir pesos entre procesos y reducir el RSS en servicios de OCR multi-tenant.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son mediciones de CPU del propio autor (8 hilos), no benchmarks academicos estandar:

| Modelo (cuantizacion) | Tamano | Latencia @ 8T | Aceleracion vs referencia | CER | Memoria |
|---|---:|---:|---|---:|---|
| Bina 0.4 Koochik q8_0 | 700 MiB | 283 ms | 14,13x vs PyTorch | 0.0000 | no disponible |
| Bina 0.4 Koochik q4_0 | 452 MiB | 251 ms | 15,97x vs PyTorch | no disponible | no disponible |
| Bina 0.4 Microscopy q8_0 | 10,8 MiB | 302 ms | 1,16x vs ORT FP32 | 0.0000 | 2,24x menos RAM que ORT |
| Bina 0.4 Rizeh q8_0 | 79,6 MiB | 867 ms | 2,13x vs PyTorch | 0.0000 | 3,22x menos RAM que PyTorch |
| Granite-Docling V2 500M q8_0 | 668 MiB | 739 ms | 1,22x vs PyTorch | 0.0000 | 2,29x menos RAM que PyTorch |
| Nemotron-3.5-Parse q8_0 | 700 MiB | 1.053 ms | 4,90x vs PyTorch | no disponible | 3,8x menos RAM que PyTorch |
| Nemotron-3.5-Parse q4_0 | 452 MiB | 990 ms | 5,22x vs PyTorch | no disponible | no disponible |
| OCRia-Nano 1.5 mixed | 29,2 MiB | 155 ms | 1,45x vs ORT | 0.0078 | 110 MB RSS pico |
| Surya OCR 2.5 q8_0 | 782 MiB | 542 ms | 2,18x vs PyTorch | 0.0101 | no disponible |
| Surya OCR 2.5 q4_0 | 498 MiB | 503 ms | 2,35x vs PyTorch | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU segun la documentacion; no se menciona soporte GPU.
- VRAM: no aplica; el consumo relevante es RAM. El modelo mas pequeno (Bina 0.4 Microscopy q8_0) ocupa 10,8 MiB y el mayor (Surya OCR 2.5 bf16) 1323,6 MiB.
- OCRia-Nano 1.5 reporta 110 MB de RSS pico en su configuracion mixed.
- Cabe en cualquier CPU consumer moderna; el cuello de botella sera el numero de hilos, no la memoria.
- Despliegue mediante la CLI `pardis-studio` con el motor homonimo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida a 8 hilos: entre 155 ms (OCRia-Nano) y 1.053 ms (Nemotron-3.5-Parse q8_0) por pagina en los casos verificados.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano (q8_0) | Licencia | Latencia @ 8T | CER | Enfoque |
|---|---:|---|---:|---:|---|
| Bina 0.4 Koochik | 700 MiB | OpenMDW-1.1 | 283 ms | 0.0000 | OCR persa (VLM documentos) |
| Bina 0.4 Rizeh | 79,6 MiB | upstream (ver repo) | 867 ms | 0.0000 | OCR persa alta precision |
| Bina 0.4 Microscopy | 10,8 MiB | CC-BY-NC-4.0 | 302 ms | 0.0000 | OCR persa rapido |
| Granite-Docling V2 500M | 668 MiB | Apache-2.0 | 739 ms | 0.0000 | Documentos tecnicos |
| Nemotron-3.5-Parse | 700 MiB | OpenMDW-1.1 | 1.053 ms | no disponible | Documentos estructurados |
| OCRia-Nano 1.5 | 29,2 MiB (mixed) | upstream | 155 ms | 0.0078 | OCR multilingue rapido |
| Surya OCR 2.5 | 782 MiB | OpenRAIL modificada | 542 ms | 0.0101 | Tablas y estructura |

La comparativa relevante es interna al propio bundle: para persa, Microscopy prioriza velocidad y tamano, Rizeh prioriza precision y Koochik ofrece un VLM de documentos mas completo. Para documentos tecnicos con licencia permisiva, Granite-Docling V2 (Apache-2.0) es la opcion mas clara. No se dispone de datos comparativos frente a modelos OCR externos al repositorio.

## Limitaciones y advertencias

- Licencias heterogeneas: Bina 0.4 Microscopy es CC-BY-NC-4.0, lo que prohibe uso comercial; Surya OCR 2.5 usa una OpenRAIL modificada cuyos terminos comerciales deben verificarse upstream; Bina 0.4 Rizeh y OCRia-Nano 1.5 remiten a licencias upstream no detalladas.
- El formato `PRDS0001` y la CLI `pardis-studio` son propietarios del autor; no hay interoperabilidad documentada con ecosistemas estandar (GGUF, safetensors, ONNX).
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera de los dominios de entrenamiento.
- No se especifica la longitud de contexto ni el conjunto completo de idiomas soportados; solo se confirma persa y "multilingue" para dos modelos.
- Los datos de rendimiento y CER son mediciones del propio autor, sin verificacion independiente ni detalle del hardware de referencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El paquete ocupa 10,5 GB en total; desplegar todos los modelos simultaneamente puede ser excesivo para entornos con almacenamiento limitado.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir capacidades de VLM generalista mas alla del OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/ocr
- Motor y codigo fuente: https://github.com/pardis-studio
- Upstream Bina 0.4 Koochik: https://huggingface.co/Reza2kn/Bina-0.4-Koochik
- Upstream Bina 0.4 Microscopy: https://huggingface.co/Reza2kn/Bina-0.4-Microscopy
- Upstream Bina 0.4 Rizeh: https://huggingface.co/Reza2kn/Bina-0.4-Rizeh
- Upstream Granite-Docling V2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Upstream Nemotron-3.5-Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Upstream OCRia-Nano: https://huggingface.co/llamaindex/OCRia-nano
- Upstream Surya OCR 2.5: https://huggingface.co/datalab-to/surya-ocr-2.5
