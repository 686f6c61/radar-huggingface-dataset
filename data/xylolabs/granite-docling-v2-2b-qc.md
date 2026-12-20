# Xylolabs/granite-docling-v2-2b-QC

## Resumen

Granite Docling V2 2B QC es una cuantizacion y empaquetado especifico para NPU Qualcomm Hexagon del modelo vision-lenguaje ibm-granite/granite-docling-v2-2b, publicado por Xylolabs. El modelo original, desarrollado por el equipo Docling de IBM, convierte la imagen de una pagina en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido: titulos, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con pies y texto impreso, y cabeceras y pies de pagina.

Esta variante QC distribuye binarios de contexto QNN listos para ejecutar en el Hexagon NPU: un codificador visual SigLIP de 512x512 en W8A16 con 256 tokens visuales y DeepStack, acoplado a un decodificador Granite GQA de 24 capas en W4A16 con shards de pesos compartidos AR=64/AR=1, cache KV UINT8, LM head W8A16 y ctx_len=1024. Es relevante porque permite ejecutar OCR y analisis de documentos estructurados en hardware Qualcomm de bajo consumo, sin GPU dedicada.

El modelo base alcanza un 95,8 % de contenido 1 - NED agrupado sobre 20.502 paginas de diez benchmarks, segun la model card, y sustituye a SmolDocling y Granite-Docling 258M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual SigLIP 512x512 con DeepStack (256 tokens visuales) + decodificador Granite GQA de 24 capas |
| Parametros totales | 2B (modelo base); no se detalla el desglose por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantizacion | Vision W8A16; decodificador W4A16 con shards AR=64/AR=1; LM head W8A16; cache KV UINT8 |
| Idiomas soportados | Ingles declarado en la model card; el modelo base se describe como multilingue (chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime); tamano del repo 2.4 GB |

## Arquitectura y entrenamiento

La variante QC es un empaquetado de inferencia, no un reentrenamiento. Mantiene la arquitectura del modelo base: un codificador visual SigLIP que procesa imagenes de 512x512 y produce 256 tokens visuales con DeepStack, y un decodificador tipo transformer Granite con atencion GQA de 24 capas. La cuantizacion aplicada es mixta: W8A16 en vision y LM head, W4A16 en el decodificador con pesos compartidos entre los shards AR=64 y AR=1, cache KV en UINT8 y ventana de contexto de 1024 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta variante no los detalla. El modelo base si documenta una innovacion destacable: la decodificacion especulativa MTP, que segun la model card eleva el rendimiento de unas 7 a unas 10 paginas por segundo en una H100 con vLLM. Esta variante QC no incluye MTP en los binarios descritos.

## Capacidades

- Conversion de imagenes de pagina a DocLang con tipo, bounding box y orden de lectura de cada elemento.
- Extraccion de titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con pies y texto interno, y cabeceras y pies de pagina.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- Prompts selectivos: pedir solo tablas, solo formulas o solo texto con cajas, de modo que el modelo no decodifica el resto.
- Descripcion de imagenes con el prompt `[<detailed>]`.
- Lectura de texto manuscrito y formularios, con menor precision que el texto impreso.
- Capacidades multilingues en el modelo base, especialmente en chino, japones, coreano, hindi, ruso y arabe.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso en esta variante.

## Casos de uso

- Digitalizacion de facturas en dispositivos edge: el modelo lee lineas de texto, tablas y totales de una imagen de factura y devuelve DocLang exportable a JSON, ejecutandose en el Hexagon NPU de un QCS6490 con 241 MB de RSS.
- Extraccion de tablas financieras: con un prompt selectivo de tablas, el modelo decodifica unicamente la estructura de celdas, incluidas celdas combinadas y de cabecera, reduciendo tokens generados y latencia.
- Procesamiento de formularios manuscritos en campo: la capacidad de lectura de manuscritos permite capturar formularios rellenados a mano en dispositivos moviles o industriales sin conexion a GPU.
- Conversion de articulos cientificos a Markdown: el modelo preserva formulas LaTeX, orden de lectura y pies de figura, lo que facilita la ingestion en pipelines de RAG o bases de conocimiento.
- Archivado documental en hardware de bajo consumo: con 752,1 MB de binarios de vision y 1.103,0 MB de texto, cabe en memoria de sistemas embebidos Qualcomm y permite OCR local sin servidor.
- Extraccion de texto impreso en imagenes y diagramas: el prompt `[<detailed>]` anade descripciones de las figuras, util para accesibilidad o catalogacion de documentos tecnicos.
- Pipeline de digitalizacion multilingue: el modelo base rinde especialmente en paginas mixtas chino-ingles, adecuado para documentacion comercial internacional, aunque la model card de esta variante solo declara ingles.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 512x512, ctx_len=1024, pesos compartidos AR=64/AR=1 con Vision PD aislado):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 V + W4A16 T | 752,1 + 1.103,0 MB | 1.457,5 ms | 222,62 tok/s | 11,16 tok/s | 241 MB / 51,6 °C |

Datos de precision del modelo base citados en la model card (no medidos en esta variante QC): 95,8 % de contenido 1 - NED agrupado sobre 20.502 paginas de diez benchmarks, frente al 23,3 % de distancia de edicion de Granite-Docling 258M, que baja al 4,2 %. Aceleracion de aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y aproximadamente 7 sin ella. No se han publicado resultados de benchmarks comparativos adicionales para esta variante cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los binarios QNN ocupan 752,1 MB (vision) y 1.103,0 MB (texto); el RSS medido en ejecucion es de 241 MB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing); no esta pensado para GPU.
- No cabe en GPU consumer en el sentido habitual porque el formato es QNN, no safetensors ni GGUF.
- Despliegue: ONNX Runtime con el proveedor QNN (paquetes `onnxruntime` y `onnxruntime-qnn`), con script de ejemplo `run_granite_docling_qcs6490.py`. El modelo base se ejecuta en Transformers, vLLM y MLX.
- Latencia y throughput medidos en QCS6490: vision 1.457,5 ms, prefill 222,62 tok/s, decode 11,16 tok/s, temperatura 51,6 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B QC (esta variante) | 2B | 1024 tokens (QNN) | 11,16 tok/s decode en QCS6490; 95,8 % 1 - NED del base | Apache 2.0 | Hugging Face, formato QNN |
| Granite-Docling 258M | 258M | no disponible | 23,3 % de distancia de edicion (1 - NED 76,7 %) | Apache 2.0 | Hugging Face |
| Granite Docling V2 500M | 500M | no disponible | 94,0 % 1 - NED a unas 18,5 paginas/s en H100 | Apache 2.0 | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | predecesor, sin cifras en la informacion disponible | no disponible | Hugging Face |

Otros sistemas mencionados en la model card del base (dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3, Nemotron 3.5 Parse) se citan como comparadores en el grafico de precision frente a velocidad, pero no se aportan sus cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion W4A16/W8A16 y el contexto reducido a 1024 tokens pueden degradar la precision respecto al modelo base de 2B, especialmente en paginas densas o tablas complejas.
- La model card de esta variante declara solo ingles, aunque el modelo base es multilingue; el soporte real de otros idiomas en los binarios QNN no esta verificado.
- El texto manuscrito se lee con menor precision que el texto impreso, segun la model card del base.
- Riesgo de alucinacion en la descripcion de imagenes con el prompt `[<detailed>]` y en formulas o tablas mal segmentadas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Dependencia de hardware especifico: los binarios QNN solo son utiles en NPU Hexagon compatibles; para otros entornos debe usarse el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/granite-docling-v2-2b-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-qc/
- Benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo en Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- docling-core: https://github.com/docling-project/docling-core
