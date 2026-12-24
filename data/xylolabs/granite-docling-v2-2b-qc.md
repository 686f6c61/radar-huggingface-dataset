# Xylolabs/granite-docling-v2-2b-QC

## Resumen
Xylolabs/granite-docling-v2-2b-QC es una cuantizacion empaquetada para NPU de Qualcomm Hexagon del modelo vision-language ibm-granite/granite-docling-v2-2b, un VLM compacto de 2B parametros especializado en conversion de imagenes de pagina a DocLang (OCR estructurado con layout, tablas, formulas y figuras). El modelo original lo desarrolla el equipo Docling de IBM y esta optimizado para tareas de document understanding.

Este paquete concreto, distribuido por Xylolabs como proyecto comunitario independiente, ofrece binarios de contexto QNN en formato ONNX Runtime (onnxruntime-qnn) para ejecutar el modelo sobre el Hexagon NPU del chip QCS6490 DragonWing. Separa el codificador visual SigLIP 512x512 en W8A16 del decodificador Granite GQA de 24 capas en W4A16, con KV cache UINT8 y ventana de contexto de 1024 tokens.

Es relevante ahora porque permite desplegar OCR de documentos de alta calidad en hardware embebido de bajo consumo (RSS medido de 241 MB, 51.6 °C) sin GPU. No obstante, existe un problema conocido documentado el 2026-12-23 que afecta a la lectura de digitos en QCS6490 (21 aciertos sobre 24 numeros frente a 23 del modelo FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP 512x512 + decodificador Granite GQA de 24 capas |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W8A16 (vision encoder y LM head), W4A16 (decodificador, shards AR=64/AR=1), KV cache UINT8 |
| Idiomas soportados | en (segun metadata; el modelo base declara capacidades multilingues en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / QNN context binaries |
| Tamano del repo | 2.4 GB |
| Libreria | onnxruntime (onnxruntime-qnn) |
| Hardware objetivo | Qualcomm Hexagon NPU (QCS6490 DragonWing, HTP v68) |
| Tokens visuales | 256 con DeepStack |

## Arquitectura y entrenamiento
El modelo base es un VLM compacto que combina un codificador visual SigLIP de 512x512 (con DeepStack y 256 tokens visuales) con un decodificador Granite GQA de 24 capas, 2B parametros y ventana de contexto de 1024 tokens. La salida del modelo es DocLang, un lenguaje de marcado que codifica cada elemento por tipo, posicion y orden de lectura: encabezados, parrafos, listas, tablas con celdas combinadas y de encabezado, formulas LaTeX, codigo, figuras con pie y texto impreso, y cabeceras/pies de pagina.

No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El paquete cuantizado redistribuye la arquitectura original manteniendo 24 capas y separando el codificador visual en W8A16 y el decodificador en W4A16 con shards compartidos AR=64/AR=1. No se describe en la informacion proporcionada ningun metodo adicional de decodificacion en este paquete concreto.

## Capacidades
- Conversion de pagina a DocLang con deteccion de tipo, posicion y orden de lectura de cada elemento.
- Reconocimiento de estructuras tabulares completas, incluidas celdas combinadas y de encabezado.
- Deteccion de matematicas en linea y en bloque, con formulas en LaTeX y marcas de subindice y superindice.
- Descripcion y lectura de figuras: tipo, pie de figura y texto impreso dentro de la imagen; el prompt `[<detailed>]` anade descripcion.
- OCR de texto impreso y capacidad de lectura de escritura manuscrita (superior al 258M segun la model card).
- Filtrado de salida mediante prompt: se puede pedir solo tablas, solo formulas o solo texto con cajas sin decodificar el resto.
- Exportacion a Markdown, HTML o JSON con docling-core.
- Soporte de idiomas segun la model card del base (ingles, chino, japones, coreano, hindi, ruso, arabe); la metadata del paquete cuantizado declara solo `en`.
- No se documenta soporte de tool calling ni modo thinking en la informacion disponible.

## Casos de uso
- Digitalizacion masiva de facturas en dispositivos edge: el paquete QNN procesa imagenes de pagina en NPU con 241 MB de RSS y 11.16 tok/s de decodificacion en QCS6490, suficiente para pipelines de captura offline; debe verificarse la lectura de cifras por el problema conocido de digitos.
- Extraccion de tablas financieras complejas: la salida DocLang conserva la estructura celular (cabeceras, celdas combinadas) y exporta a JSON, apropiado para auditoria contable.
- Procesamiento de formularios manuscritos: la model card del base reporta mayor precision que el 258M en notas manuscritas; util en entornos donde no se usa GPU.
- Indexacion de documentacion tecnica con formulas: la deteccion de formulas LaTeX permite construir bases de conocimiento con notacion matematica exacta.
- OCR de publicaciones cientificas con figuras: la capacidad de leer texto dentro de figuras y pies permite alimentar motores de busqueda sobre contenido grafico.
- Extraccion selectiva de una seccion: con prompts dirigidos se obtiene solo contenido tabular o matematico, reduciendo tokens y latencia en dispositivos termicamente restringidos.
- Sustitucion de OCR clasico en flujos con documentos multiidioma: el base reporta mejoras notables en chino, japones, coreano, hindi, ruso y arabe frente al modelo anterior.

## Benchmarks y rendimiento

Benchmarks medidos por el autor del paquete en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 512x512, ctx_len=1024):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 V + W4A16 T | 752.1 + 1,103.0 MB | 1,457.5 ms | 222.62 tok/s | 11.16 tok/s | 241 MB / 51.6 °C |

Verificacion de lectura de digitos reportada por el autor (2026-12-23): 21 aciertos sobre 24 numeros en cuatro tablas sinteticas, frente a 23 del modelo FP32.

Datos del modelo base (segun su model card): 95.8% de precision (1 − NED agregado) sobre 20,502 paginas de diez benchmarks, con distancia de edicion del 4.2% frente al 23.3% de Granite-Docling 258M; aproximadamente 10 paginas/s en una H100 con vLLM y decodificacion especulativa MTP (7 sin ella).

## Requisitos de hardware
- VRAM/RAM estimada: el paquete QNN ocupa 752.1 MB (binario vision) + 1,103.0 MB (binario texto) en disco; el proceso en ejecucion usa 241 MB de RSS en QCS6490.
- GPU: el paquete cuantizado esta pensado para NPU Hexagon; no se documenta ejecucion en GPU (NVIDIA/AMD) para estos binarios.
- GPU de consumo: no aplica para los binarios QNN. El modelo base FP32/FP16 puede ejecutarse en GPUs de consumo segun documentacion de docling/Transformers, aunque no se detallan cifras en la informacion disponible.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn y el script `run_granite_docling_qcs6490.py`. El modelo base soporta Transformers, vLLM y MLX, con exportacion via docling-core.
- Latencia y throughput medidos en QCS6490: vision 1,457.5 ms, prefill 222.62 tok/s, decode 11.16 tok/s, temperatura 51.6 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
| --- | ---: | ---: | --- | --- | --- |
| Xylolabs/granite-docling-v2-2b-QC | 2B | 1024 | NPU Qualcomm (QCS6490) | Apache 2.0 | Cuantizado W8A16/W4A16; problema conocido con digitos en QCS6490 |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | GPU/CPU general | Apache 2.0 | Modelo base FP32; 95.8% 1-NED en su evaluacion, ~10 pag/s en H100 |
| ibm-granite/granite-docling-258M | 258M | no disponible | CPU/GPU | Apache 2.0 | 23.3% de distancia de edicion; menor precision multilingue y manuscrita |
| docling-project/SmolDocling-256M-preview | 256M | no disponible | CPU/GPU | no disponible | Predecesor en la linea Docling |

## Limitaciones y advertencias
- Problema conocido documentado el 2026-12-23: en QCS6490 el paquete puede leer mal los digitos (21/24 aciertos frente a 23/24 del FP32); debe verificarse cualquier cifra critica contra el documento y esta en preparacion una version corregida.
- Ventana de contexto corta (1024 tokens), restrictiva para paginas densas.
- La metadata del paquete declara solo `en` como idioma; las capacidades multilingues pertenecen al modelo base y no han sido verificadas en esta cuantizacion.
- La cuantizacion W4A16 y la KV cache UINT8 pueden degradar la precision respecto al modelo FP32; no se detallan estudios de ablacion.
- Riesgo de alucinacion habitual en VLMs en documentos de baja calidad o degradados.
- Limitado a hardware Qualcomm Hexagon; no es directamente reutilizable en GPU sin recurrir al modelo base.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial; revisar LICENSE y NOTICE del repo.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- Descargas cero y vistas cero en el momento de la consulta; repo creado el 2026-12-20, actualizado el 2026-12-22, sin validacion de terceros documentada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo base, revision citada: https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico arXiv: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Referencia arXiv:2305.03393 (no detallada en la informacion disponible)
