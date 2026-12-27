# Xylolabs/granite-docling-v2-2b-DEEPX

## Resumen

Granite-docling-v2-2b-DEEPX es una redistribucion cuantizada a 8 bits del modelo vision-lenguaje ibm-granite/granite-docling-v2-2b, publicada por Xylolabs el 21 de diciembre de 2026 y pensada para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. Convierte la imagen de una pagina en DocLang, un lenguaje de marcado que conserva el tipo, la posicion y el orden de lectura de cada elemento (encabezados, parrafos, listas, tablas, formulas LaTeX, codigo, imagenes con sus leyendas y texto incrustado, cabeceras y pies) y que puede exportarse a Markdown, HTML o JSON con docling-core.

El modelo base lo desarrolla el equipo Docling de IBM y cuenta con 2.000 millones de parametros y 12 idiomas declarados (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt). Esta variante incluye un decodificador de texto y un codificador visual en grafos DXNN de 8 bits; con el codificador en vision/graphs/ ocupa 2,07 GiB y se distribuye con licencia Apache 2.0.

Su relevancia radica en que lleva la extraccion documental de alta precision a hardware de borde sin GPU, con un consumo de DRAM de 1,62 GiB para el decodificador y 0,44 GiB para la vision, y con resultados de fidelidad verificados frente al modelo original (KL 0,0123 y top-1 del 92,2% en WikiText-2 segun el simulador dxcc-sim).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder visual + decodificador de texto transformer) en grafos DXNN de 8 bits para NPU DEEPX DX-M1 |
| Parametros totales | 2B (según el nombre del modelo; el desglose exacto no está disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | 8 bits (decodificador de texto y codificador visual en grafos DXNN); el repositorio ocupa 2,8 GB |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 (heredada de ibm-granite/granite-docling-v2-2b) |
| Formato de pesos | Grafos DXNN (dxrt / dx-open-runtime); pack con tokenizer.json y ejemplos en .f32 |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje compacto de 2B que recibe una imagen de pagina y genera DocLang en una sola pasada, codificando estructura, cajas delimitadoras y contenido textual simultaneamente. Esta variante DEEPX cuantiza a 8 bits tanto el decodificador de texto (45 grafos) como el codificador visual (117 grafos) para ejecutarse sobre la NPU DX-M1; el repositorio incluye ademas tensores de ejemplo (splice y tres capas DeepStack) que alimentan al grafo con las caracteristicas visuales precalculadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card del modelo base menciona que el codificador visual produce tres salidas DeepStack, integradas como entradas independientes en el pipeline de inferencia.

## Capacidades

- Conversion de imagenes de pagina a DocLang con tipos de elemento, posiciones y orden de lectura.
- Extraccion de estructura documental: encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas LaTeX, codigo, imagenes con pies y texto impreso dentro de imagenes, y cabeceras y pies de pagina.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de 12 idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Ejecucion en NPU de borde DX-M1 con el runtime dx-open-runtime y la libreria dxrt.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo lee una imagen de factura y devuelve DocLang con importes, fechas y lineas de detalle; el benchmark incluido sobre invoice.png alcanza 20,69 tokens por segundo y reproduce el texto DocLang literal (32 de 39 tokens exactos).
- Extraccion de tablas complejas para analisis financiero: las celdas combinadas y de cabecera se conservan en la estructura de salida, lo que permite exportar a JSON e integrar el resultado en almacenes de datos relacionales sin postprocesado manual de la tabla.
- Conversion de articulos academicos con formulas: el modelo genera LaTeX para las expresiones matematicas inline y en bloque, util para reconstruir bibliotecas de documentos tecnicos en Markdown o HTML.
- Archivado de documentacion multilingue: con soporte para 12 idiomas, un mismo pipeline puede procesar contratos o manuales en ingles, espanol, aleman, arabe o japones sin modelos separados por idioma.
- Procesamiento en el borde sin GPU: el modelo corre en una NPU DX-M1 con 1,62 GiB de DRAM residente para el decodificador y 0,44 GiB para la vision, lo que permite digitalizar documentos en dispositivos con restricciones termicas y de memoria.
- Alimentacion de bases de conocimiento y RAG: la salida DocLang con orden de lectura y cajas delimitadoras mejora la segmentacion de pasajes antes de indexarlos en un motor de busqueda semantica.

## Benchmarks y rendimiento

Mediciones realizadas por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con host Ryzen 5 9600X, dxm1-open 3.2.2 y dx_open_llm (build de desarrollo de dx-open-runtime v0.1.2, KV en FP32, --fast --spin-us 2000, batch 1), sobre un prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 3 ejecuciones, <= 70 grados C):

| Metrica | Valor |
|---|---|
| Decodificacion de texto (KV FP32) | 20,96 tokens/s (47,70 ms/token) |
| Decodificacion de texto (--async-reap, bit-exact) | 21,03 tokens/s (47,55 ms/token) |
| TTFT de texto (128 tokens de prompt) | 5,06 s |
| DRAM residente en NPU | 1,62 GiB decodificador (45 grafos) + 0,44 GiB vision (117 grafos) |
| Calidad WikiText-2 (512 filas, simulador dxcc-sim) | KL 0,0123 / top-1 92,2% |
| Codificador visual (512x512, vision/graphs/) | 0,44 GiB (dxcc-sim cos 0,9796; DeepStack 0,9992 / 0,9886 / 0,9821) |
| OCR de factura (decodificador en DX-M1, grafo visual en dxcc-sim) | 20,69 tokens/s, texto DocLang literal (32/39 tokens exactos) |

La model card de IBM reporta ademas un 95,8% de contenido 1 - NED agrupado sobre 20.502 paginas de diez benchmarks para el modelo base Granite Docling V2 2B, frente al 23,3% de distancia de edicion de Granite-Docling 258M; dicha metrica corresponde al modelo base, no a esta cuantizacion.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) como objetivo de ejecucion; el decodificador consume 1,62 GiB de DRAM residente.
- El codificador visual anade 0,44 GiB (117 grafos) y requiere 2,07 GiB en total con vision/graphs/.
- Host de referencia: Ubuntu 26.04 x86-64 con CPU AVX2/FMA, dxm1-open 3.2.2, curl y uv; Ryzen 5 9600X como equipo de benchmark.
- No cabe en GPU consumidora porque el formato de pesos es DXNN (grafo propio de la NPU) y no puede cargarse con vLLM, llama.cpp, Ollama ni TGI sin reconvertir al modelo base.
- Despliegue: dx-open-runtime v0.7.2 (instalacion con --prebuilt) y el binario dx_open_llm; los grafos de vision pueden simularse con dxcc-sim.
- Latencia y throughput medidos: 20,96-21,03 tokens/s de decodificacion, TTFT de 5,06 s con 128 tokens de prompt y 20,69 tokens/s en OCR de factura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-docling-v2-2b-DEEPX | 2B (8 bits DXNN) | No disponible | 95,8% contenido 1 - NED (modelo base, 10 benchmarks) | Apache 2.0 | Hugging Face, requiere runtime DX-M1 |
| Granite Docling V2 2B | 2B | No disponible | 95,8% contenido 1 - NED | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite-Docling 258M | 258M | No disponible | 23,3% de distancia de edicion | Apache 2.0 | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | No disponible | No disponible | Hugging Face (docling-project) |

## Limitaciones y advertencias

- El runtime no puede preparar imagenes propias todavia: el ejemplo utiliza embeddings precalculados (example/invoice.png); la entrada de imagenes arbitrarias no esta soportada en la version documentada.
- El repo es una cuantizacion de 8 bits; la fidelidad medida con el simulador dxcc-sim (cos 0,9796 en vision) implica una perdida pequena pero no nula respecto al modelo original en FP32.
- El proyecto es comunitario e independiente: no esta afiliado, avalado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Las cifras de calidad de la tarea DocLang (95,8% de contenido 1 - NED) corresponden al modelo base de IBM y no se han medido sobre esta cuantizacion.
- Riesgo de errores de transcripcion en documentos manuscritos, con bajo contraste o con tablas muy densas: no se han publicado evaluaciones de robustez en estos escenarios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero impone conservar avisos de copyright y de licencia (ver NOTICE).
- Requiere hardware DEEPX DX-M1 y entorno Ubuntu 26.04 x86-64 con AVX2/FMA; no es portable a otros aceleradores sin recompilar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-DEEPX
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- Repositorio Docling Core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
