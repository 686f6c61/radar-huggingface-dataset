# Xylolabs/granite-docling-v2-2b-QC

## Resumen

Granite Docling V2 2B QC es una variante cuantizada para NPU de Qualcomm del modelo vision-language Granite Docling V2 2B de IBM Granite, empaquetada por el proyecto comunitario Xylolabs en formato ONNX Runtime QNN para aceleradores Hexagon (HTP v68). El modelo original convierte una imagen de pagina en DocLang, un lenguaje de marcado estructural que registra tipo de elemento, posicion, orden de lectura y contenido (texto, tablas con celdas combinadas, formulas LaTeX, codigo y descripcion de imagenes), exportable a Markdown, HTML o JSON mediante `docling-core`. Exito de SmolDocling y Granite-Docling 258M del equipo Docling de IBM.

Esta variante QC comprime el encoder de vision SigLIP de 512x512 a W8A16 y el decodificador Granite GQA de 24 capas a W4A16, con cache KV en UINT8 y cabecera LM en W8A16, usando shards de peso compartido AR=64/AR=1 y una longitud de contexto de 1024 tokens. El paquete pesa 753,0 MB para vision y 1.095,0 MB para texto (repo de 2,4 GB) y su proposito es ejecutar OCR y extraccion de estructura documental completamente en dispositivo en hardware Qualcomm Dragonwing (QCS6490).

Su relevancia radica en la reduccion de coste y privacidad: el benchmark publicado sobre QCS6490 reporta 1.489,6 ms para el encoder de vision, 218,78 tok/s en prefill y 12,58 tok/s en decodificacion, con 274 MB de RSS y 51,2 C. Sin embargo, la precision cae considerablemente respecto al modelo original con tiling (62,6 % de texto encontrado y 70,9 % correcto), porque el pack ve la pagina completa como una unica imagen de 512x512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: encoder SigLIP 512x512 con DeepStack + decodificador Granite GQA de 24 capas |
| Parametros totales | 2B en el modelo base; no disponible el recuento tras cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision W8A16; decoder W4A16 (shards compartidos AR=64/AR=1); KV cache UINT8; LM head W8A16; formato QNN |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `ibm-granite/granite-docling-v2-2b`) |
| Formato de pesos | Binarios de contexto QNN (`onnxruntime-qnn`), libreria `onnxruntime` |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de vision SigLIP que opera sobre imagenes de 512x512 y produce 256 tokens visuales con mecanismo DeepStack, emparejado con un decodificador autoregresivo Granite GQA de 24 capas. El modelo base se entreno para generar DocLang, una representacion estructurada de la pagina que incluye tipo y caja delimitadora de cada elemento, orden de lectura, tablas con estructura completa de celdas, formulas LaTeX, codigo, titulos de imagenes y texto impreso dentro de las imagenes, ademas de cabeceras y pies de pagina. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion de este paquete QC es el particionado para el acelerador Hexagon NPU: pesos compartidos con factor de agrupacion AR=64 y AR=1, cache KV cuantizada a UINT8 y ejecucion mediante `onnxruntime-qnn`. El modelo base declara 95,8 % de contenido (1 - NED agrupado) sobre 20.502 paginas de diez benchmarks, con distancia de edicion de 4,2 % frente a 23,3 % de Granite-Docling 258M. El paquete QC introduce una degradacion sustancial al procesar cada pagina como una sola imagen de 512x512 sin tiling, lo que reduce el detalle de la letra pequena.

## Capacidades

- Conversion de imagen de pagina a DocLang con tipos de elemento, posiciones y orden de lectura.
- Extraccion de texto: titulos, parrafos, listas, cabeceras y pies de pagina.
- Deteccion y reconstruccion de tablas, incluidas celdas combinadas y de cabecera.
- Reconocimiento de formulas en LaTeX y de bloques de codigo.
- Descripcion de imagenes y transcripcion del texto impreso dentro de ellas.
- Exportacion del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Ejecucion en dispositivo en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte limitado a ingles.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Digitalizacion de facturas en dispositivo: el script de ejemplo del paquete procesa una factura dibujada y extrae texto y estructura, adecuado para escenarios con requisitos de privacidad donde la pagina no debe salir del dispositivo.
- Extraccion de tablas de documentos financieros escaneados: el modelo reconstruye celdas combinadas y de cabecera, exportables a JSON; en el benchmark encuentra 97,0 % y 100 % del texto en dos tablas sueltas, por lo que es viable con tablas grandes y claras.
- Procesamiento de formularios de oficina en edge: aunque con limitaciones (encuentra como maximo 9,3 % del texto en ocho formularios escaneados), sirve para tareas de captura parcial en terminales sin nube.
- Pipeline OCR en terminales industriales o de campo con NPU Qualcomm: ejecucion con 274 MB de RSS y 51,2 C permite operar en dispositivos con memoria y disipacion restringidas.
- Archivado de documentos a Markdown/HTML en equipos con Dragonwing QCS6490: unico requisito es una imagen por pagina, con 1024 tokens de contexto por salida.
- Clasificacion y deteccion de bloques de pagina en tiempo casi interactivo: el encoder de vision tarda 1.489,6 ms y el prefill corre a 218,78 tok/s, apto para flujos con hasta cientos de paginas por jornada en lotes.
- Prototipado de agentes de codigo que despliegan el modelo en NPU: la model card ofrece un prompt para agentes y el comando de instalacion via `fastrpc`.

## Benchmarks y rendimiento

Rendimiento publicado sobre QCS6490 DragonWing (Hexagon HTP v68, modo burst, un nucleo Cortex-A78, entrada 512x512):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 V + W4A16 T | 753,0 + 1.095,0 MB | 1.489,6 ms | 218,78 tok/s | 12,58 tok/s | 274 MB / 51,2 C |

Precision sobre 32 paginas escaneadas y fotos, hasta 400 tokens por pagina. Se define *Found* como la proporcion del texto de la pagina que aparece en la salida y *Right* como la proporcion de la salida que esta en la pagina:

| Modelo | Imagen | Found | Right |
|---|---|---:|---:|
| Original, BF16 | pagina partida en tiles | 62,6 % | 70,9 % |
| Original, BF16 | una imagen 512x512 | 17,9 % | 31,1 % |
| Este paquete, QCS6490 DragonWing | una imagen 512x512 | 16,6 % | 27,0 % |

El paquete ve cada pagina como una unica imagen de 512x512, por lo que se pierde la letra pequena. En los ocho formularios escaneados encuentra como maximo 9,3 % del texto; en dos tablas sueltas, 97,0 % y 100 %. El modelo base declara 95,8 % de contenido (1 - NED) sobre 20.502 paginas de diez benchmarks, dato no replicado en esta variante QC.

## Requisitos de hardware

- Acelerador: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta ejecucion en GPU ni CPU.
- Memoria: 274 MB de RSS en ejecucion; tamano de pesos 753,0 MB (vision) + 1.095,0 MB (texto); repositorio de 2,4 GB.
- No cabe en GPU de consumo estandar porque los binarios son especificos de QNN/Hexagon.
- Despliegue: `onnxruntime` y `onnxruntime-qnn`, `tokenizers<1`, `numpy`, `pillow` y `huggingface-hub`; en placa con `fastrpc` 1.0.7, instalar `fastrpc-dev`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder de vision 1.489,6 ms; prefill 218,78 tok/s; decode 12,58 tok/s; temperatura 51,2 C.
- Requiere afinidad de cores: el comando de ejemplo usa `taskset -c 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B QC (este) | 2B base, cuantizado W4A16/W8A16 | 1024 | Found 16,6 % / Right 27,0 % (512x512) | Apache 2.0 | ONNX Runtime QNN, Hexagon NPU |
| ibm-granite/granite-docling-v2-2b (original BF16) | 2B | No disponible | Found 62,6 % / Right 70,9 % con tiling | Apache 2.0 | Hugging Face, pesos safetensors |
| ibm-granite/granite-docling-258M | 258M | No disponible | Distancia de edicion 23,3 % (1 - NED 76,7 %) | Apache 2.0 | Hugging Face |
| docling-project/SmolDocling-256M-preview | 256M | No disponible | No disponible en la informacion | No disponible | Hugging Face |

## Limitaciones y advertencias

- Precision degradada: con 512x512 sin tiling el modelo encuentra 16,6 % del texto frente a 62,6 % del original con tiling; en formularios escaneados rinde como maximo 9,3 %.
- Solo funciona en hardware Qualcomm Hexagon mediante QNN; no hay ruta documentada para GPU o CPU.
- Contexto de 1024 tokens, suficiente para paginas de salida de hasta ~400 tokens pero no para documentos muy densos.
- Solo idioma ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y perdida de texto en letra pequena al comprimir la pagina a una unica imagen.
- Restricciones de versiones: `tokenizers<1` necesario; con `fastrpc` 1.0.7 se requiere `fastrpc-dev`.
- Cambio del 2026-12-29: los scripts `run_granite_docling_qcs6490.py` y `qnn_multipd.py` se sustituyeron; si la NPU rechaza un fichero de pesos, los scripts terminan con error, mientras que las versiones antiguas podian bloquear la placa. Hay que volver a descargar los pesos anteriores al 2026-12-27.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia Apache 2.0 heredada del modelo base; no se identifican restricciones adicionales para uso comercial, aunque conviene revisar `NOTICE` y las condiciones del proyecto original.
- Sin descargas ni likes registrados y fecha de creacion reciente (2026-12-20), por lo que la validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-qc/
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
