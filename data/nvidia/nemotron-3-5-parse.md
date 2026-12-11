# nvidia/Nemotron-3.5-Parse

## Resumen

Nemotron 3.5 Parse es un modelo de vision-lenguaje (VLM) especializado en el parseo estructurado de documentos, desarrollado por NVIDIA. Su funcion principal es convertir imagenes de paginas (escaneos, PDFs renderizados, diapositivas, formularios e informes) en informacion estructurada: texto, tablas, datos de graficos, orden de lectura, clases semanticas y cajas delimitadoras (bounding boxes). El resultado puede exportarse como Markdown, HTML o JSON estructurado.

Con 630,8 millones de parametros totales, es un modelo deliberadamente compacto y rapido, pensado para desplegarse a escala sobre grandes volumenes de documentos. Emplea la arquitectura propietaria `nemotron_parse` (requiere `trust_remote_code`) y se distribuye con pesos en safetensors dentro de un repositorio de 5,4 GB. Su relevancia actual reside en que combina una puntuacion lider en ParseBench (75,20 con parseo de triple pasada) con cobertura multilingue amplia (163 entradas de idioma/escritura en 26 grupos de escritura, mas 10 idiomas indicos) y un esquema opcional de decodificacion especulativa nativa DFlash2 que acelera la generacion.

El modelo se publica bajo licencia OpenMDW-1.1, con soporte de primera clase en transformers y vLLM, y se ofrece tambien via NVIDIA Build API y despliegue en Baseten. Esta orientado a pipelines de extraccion documental en produccion, no a conversacion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_parse` (VLM especializado en parseo documental; requiere `trust_remote_code`) |
| Parametros totales | 630.800.504 (0,631B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en BF16) |
| Idiomas soportados | 163 entradas de idioma/escritura en 26 grupos de escritura, mas 10 idiomas indicos (evaluados en OCR) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla del identificador `nemotron_parse` y su naturaleza de VLM image-text-to-text. El modelo consume imagenes de pagina RGB y produce secuencias con tokens de control que codifican las distintas tareas de parseo: `predict_bbox`, `predict_classes`, `output_markdown` y `predict_text_in_pic`. Estos tokens deben conservarse en la salida cruda para el postprocesado, lo que indica que el modelo genera directamente las estructuras (cajas, clases, texto) en lugar de depender de un pipeline externo de deteccion.

El repositorio incluye un drafter opcional de decodificacion especulativa DFlash2 de 89,3 millones de parametros, publicado el 4 de noviembre de 2026 en el subdirectorio `dflash2/`. Segun la model card, este drafter se integra de forma nativa en vLLM mediante `--speculative-config` con metodo `dflash` y 32 tokens especulativos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de texto desde imagenes de pagina, con soporte de orden de lectura.
- Deteccion y reconstruccion de tablas, con postprocesado documentado para su conversion a formatos estructurados.
- Extraccion de datos de graficos y figuras.
- Prediccion de cajas delimitadoras (bounding boxes) por elemento.
- Clasificacion semantica de elementos de la pagina (clases).
- Salida en Markdown, HTML o JSON estructurado.
- Reconocimiento de texto en imagenes embebidas dentro de la pagina (`predict_text_in_pic`).
- OCR multilingue amplio: 163 entradas de idioma/escritura y 10 idiomas indicos.
- Procesamiento de escaneos, PDFs renderizados, diapositivas, formularios, informes y maquetas mixtas.
- Modos de parseo de una, dos o tres pasadas, con mayor precision a costa de mas computo.
- Compatibilidad con API compatible con OpenAI en vLLM.
- Decodificacion especulativa nativa DFlash2 para acelerar la generacion.

No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso tipo agente, audio ni modo thinking.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo convierte cada pagina renderizada en Markdown o JSON con orden de lectura y cajas, lo que permite indexar y buscar sobre fondos documentales historicos sin rehacer el OCR manualmente.
- Extraccion de tablas financieras: en informes anuales y estados contables renderizados como imagen, el modelo detecta tablas, extrae sus celdas y las exporta en JSON para su carga en bases de datos o hojas de calculo.
- Procesamiento de formularios y reclamaciones: sobre escaneos de formularios con maquetas variables, la prediccion de clases semanticas y bounding boxes permite mapear cada campo a un esquema interno de forma automatizada.
- Conversion de PDFs a Markdown para RAG: al renderizar cada pagina y ejecutar el modelo, se obtiene texto con estructura (titulos, listas, tablas) adecuado para trocear e indexar en pipelines de recuperacion aumentada.
- Analisis de diapositivas y material corporativo: la extraccion de texto en imagenes y de datos de graficos facilita la reutilizacion del contenido de presentaciones en bases de conocimiento internas.
- Digitalizacion multilingue de documentos administrativos: la cobertura de 163 entradas de idioma/escritura y 10 idiomas indicos permite tratar lotes documentales heterogeneos con un unico modelo en lugar de encadenar OCR por idioma.
- Servicio de parseo de alta concurrencia: con 0,631B de parametros y el drafter DFlash2 de 89,3M, el modelo cabe en una sola GPU y puede servirse con vLLM para atender volumenes altos de paginas por unidad de tiempo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ParseBench (precision global) | 75,20 | Parseo de triple pasada; maxima puntuacion entre los sistemas de la comparativa reportada por el autor |
| Rendimiento de decodificacion especulativa | no disponible en cifras | 1x H200, BF16, 2.078 paginas, mediana de tres ejecuciones, mejor longitud de borrador nativa por nivel de concurrencia |

La model card remite a `dflash2/performance/README.md` para el protocolo y los datos del benchmark de throughput, pero no incluye las cifras en el texto disponible. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto general, lo cual es coherente con la naturaleza especializada del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,631B de parametros en BF16, los pesos ocupan aproximadamente 1,3 GB; el repositorio completo (5,4 GB) incluye ademas el drafter y artefactos auxiliares. La VRAM real depende del backend y de la resolucion de imagen de entrada.
- GPU recomendadas: H200 para los benchmarks de referencia del autor; cualquier GPU moderna con suficiente VRAM para el modelo y las activaciones de vision.
- GPU de consumo: por tamano, el modelo es apto para GPUs de consumo con al menos 8 GB de VRAM, aunque la model card no confirma configuraciones concretas.
- Despliegue: transformers (con `trust_remote_code=True`, `torchvision` y `timm`) y vLLM con soporte nativo de Parse y DFlash2. La model card no menciona llama.cpp, Ollama ni TGI.
- Aceleracion: decodificacion especulativa DFlash2 con drafter de 89,3M de parametros y 32 tokens especulativos, configurada via `--speculative-config '{"method":"dflash",...}'`.
- Latencia y throughput: la model card publica graficos de rendimiento por concurrencia (DFlash2, MTP e inferencia base) pero no incluye las cifras en el texto disponible; se indica que el benchmark directo de motor es distinto de las mediciones HTTP por modo de pasada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye una tabla comparativa con modelos alternativos de parseo documental, y no se dispone de datos verificables de otros sistemas para comparar parametros, contexto, rendimiento y licencia en esta ficha.

## Limitaciones y advertencias

- El modelo consume imagenes de pagina, no PDFs directamente: es necesario renderizar cada pagina antes de la inferencia.
- Requiere `trust_remote_code=True` y codigo personalizado (`nemotron_parse`), lo que implica revisar el codigo remoto antes de desplegarlo en produccion.
- Los tokens de control deben conservarse en la salida cruda (`skip_special_tokens=False`) para el postprocesado; descartarlos rompe el flujo de extraccion.
- El parseo de triple pasada mejora la precision pero multiplica el coste computo; hay que elegir el modo segun el equilibrio precision/throughput requerido.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones especificas de longitud de contexto.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card no detalla en el texto disponible las restricciones concretas de explotacion.
- No se han publicado cifras de latencia o throughput en el texto disponible, por lo que la planificacion de capacidad requiere consultar los artefactos de rendimiento del repositorio.
- El modelo esta especializado en parseo documental; no debe emplearse como modelo conversacional generalista ni para razonamiento de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- NVIDIA Build API: https://build.nvidia.com/nvidia/nemotron-3.5-parse
- Despliegue en Baseten: https://www.baseten.co/library/nemotron-35-parse/
- Drafter DFlash2 (subdirectorio del repositorio): https://huggingface.co/nvidia/Nemotron-3.5-Parse/tree/main/dflash2
- Protocolo de rendimiento DFlash2: https://huggingface.co/nvidia/Nemotron-3.5-Parse/blob/main/dflash2/performance/README.md
- Ejemplos de salida: https://huggingface.co/nvidia/Nemotron-3.5-Parse/blob/main/assets/hero-examples.md
- Web de NVIDIA: https://www.nvidia.com/
- Wikipedia (NVIDIA): https://en.wikipedia.org/wiki/Nvidia
