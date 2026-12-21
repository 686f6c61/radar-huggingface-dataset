# Xylolabs/granite-docling-v2-2b-DEEPX

## Resumen

Granite Docling V2 2B DEEPX es una conversión cuantizada a 8 bits del modelo visión-lenguaje ibm-granite/granite-docling-v2-2b, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo original, desarrollado por el equipo Docling de IBM, convierte una imagen de página en DocLang, un lenguaje de marcado que registra tipo de elemento, posición, orden de lectura y contenido (encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con pies y texto incrustado, y cabeceras y pies de página). La versión DEEPX empaqueta el decodificador de texto y el codificador de visión como grafos DXNN de 8 bits, con 45 grafos para el decodificador (1,62 GiB de DRAM de NPU) y 117 grafos para el codificador de visión a 512x512 con tres cabezas DeepStack (0,44 GiB; 2,07 GiB combinados).

Es relevante porque demuestra que un modelo de extracción documental de 2B parámetros puede ejecutarse íntegramente en una NPU de borde de 4 GB (tarjeta M.2 DX-M1), con un rendimiento medido de 20,96 tokens por segundo en decodificación de texto y 20,69 tokens por segundo en OCR de facturas, manteniendo una fidelidad de salida casi exacta respecto al modelo original (KL de 0,00215 en Chat-8 y 92,19% de top-1 en WikiText-2). El modelo base reporta un 95,8% de precisión de contenido (1 − NED agrupado sobre 20.502 páginas de diez benchmarks), por delante de sistemas de más del doble de tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (decodificador de texto + codificador de visión con cabezas DeepStack), cuantizado a 8 bits en grafos DXNN |
| Parametros totales | 2B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | 8 bits (grafos DXNN para NPU DX-M1); cuantización GPTQ/BFP mencionada en el repositorio de Xylolabs |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (librería dxrt) y paquete pack; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un vision-language model compacto de 2B parámetros que procesa una imagen de página y genera DocLang como salida autorregresiva. La conversión DEEPX separa el modelo en dos componentes: un decodificador de texto de 45 grafos DXNN (1,62 GiB de DRAM de NPU) y un codificador de visión de 117 grafos a resolución 512x512 con tres cabezas DeepStack (0,44 GiB). El codificador de visión se valida con coseno de 0,9796 en dxcc-sim y las cabezas DeepStack con 0,9992 / 0,9886 / 0,9821. La decodificación usa KV cache en FP32 y soporta las opciones --fast, --spin-us y --async-reap del runtime dx_open_llm.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La model card del modelo base menciona que sucede a SmolDocling y Granite-Docling 258M del equipo Docling de IBM, y que la salida DocLang puede exportarse a Markdown, HTML o JSON mediante docling-core.

## Capacidades

- Conversión de imagen de página a DocLang con tipo de elemento, bounding box y orden de lectura.
- Extracción de encabezados, párrafos, listas, tablas (con celdas combinadas y de cabecera), fórmulas LaTeX, código, imágenes con pie y texto impreso dentro de ellas, y cabeceras y pies de página.
- Marcado de matemáticas en línea, subíndices y superíndices dentro del texto.
- OCR multilingüe en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Exportación de la salida DocLang a Markdown, HTML o JSON mediante docling-core.
- Procesamiento de imágenes a 512x512 mediante el codificador de visión con cabezas DeepStack.
- Ejecución en NPU de borde DEEPX DX-M1 con runtime dx-open-runtime.
- No se menciona soporte de tool calling, agentes, modo de razonamiento ni audio en la información disponible.

## Casos de uso

- Digitalización de facturas y documentos financieros en dispositivo de borde: el modelo extrae texto verbatim en DocLang (medido en la model card con 32/39 tokens exactos y 20,69 tokens por segundo en una DX-M1 en vivo), adecuado para pipelines de contabilidad que requieren procesamiento local sin enviar documentos a la nube.
- Extracción de tablas con estructura completa: conserva celdas combinadas y de cabecera, útil para convertir informes financieros o científicos a JSON estructurado mediante docling-core.
- Conversión de artículos académicos con fórmulas: el modelo marca matemáticas en línea, subíndices y superíndices y fórmulas LaTeX, lo que permite generar Markdown o HTML listo para publicación.
- Procesamiento de documentos escaneados multilingües: con 12 idiomas soportados, puede gestionar archivos administrativos o legales en entornos con mezcla de idiomas (por ejemplo, alemán, francés y español en la misma organización).
- Digitalización de archivos históricos o de acceso restringido en el borde: al ejecutarse en una NPU DX-M1 de 4 GB sin conexión, es apto para entornos con requisitos de privacidad o conectividad limitada.
- Extracción de contenido de imágenes y figuras: el modelo describe cada imagen con su tipo, pie y texto impreso, útil para bases de datos documentales que necesitan indexar figuras.
- Automatización de ingesta documental en pipelines de CI/CD o ETL: el runtime dx_open_llm permite invocar el modelo desde scripts con prompt.ids y salida a fichero, integrándose en procesos batch de conversión de documentos.

## Benchmarks y rendimiento

Resultados medidos en una tarjeta DX-M1 M.2 (4 GB, PCIe 3.0 x4, 8 GT/s, firmware 2.7.6) sobre host AMD Ryzen 5 9600X / B850 (64 GB DDR5-5200, 2 TB NVMe, Ubuntu 26.04.1 LTS) con dxm1-open 3.2.2 y dx_open_llm (dx-open-runtime@1fe929c, KV FP32, --fast --spin-us 2000, batch size 1), prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 3 ejecuciones, <= 70 °C):

| Metrica | Valor |
|---|---|
| Decodificación de texto (KV FP32, mediana 3 ejecuciones) | 20,96 tokens/s (47,70 ms/token) |
| Decodificación de texto (--async-reap, bit-exact) | 21,03 tokens/s (47,55 ms/token) |
| TTFT de texto (128 tokens de prompt) | 5,06 s |
| DRAM residente en NPU | 1,62 GiB decodificador (45 grafos) + 0,44 GiB visión (117 grafos) |
| Chat-8 KL / top-1 / top-5 (DX-M1 en vivo) | 0,00215 / 8/8 / 8/8 |
| WikiText-2 KL / top-1 / top-5 (512 tokens, dxcc-sim) | 0,01234 / 92,19% / 100,00% |
| Codificador de visión (512x512, vision/graphs/) | 0,44 GiB (dxcc-sim cos 0,9796; DeepStack 0,9992 / 0,9886 / 0,9821) |
| OCR de factura (DX-M1 en vivo, 117g vis + 45g dec) | 20,69 tokens/s, texto DocLang verbatim (32/39 tokens exactos) |

Precisión del modelo base según la model card: 95,8% de contenido (1 − NED agrupado) sobre 20.502 páginas de diez benchmarks; la distancia de edición baja del 23,3% de Granite-Docling 258M al 4,2% en esta versión.

## Requisitos de hardware

- VRAM/DRAM de NPU: 1,62 GiB para el decodificador (45 grafos) y 0,44 GiB para el codificador de visión (117 grafos); 2,07 GiB combinados. Cabe en una tarjeta DX-M1 M.2 de 4 GB.
- Hardware objetivo: NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4). No está pensado para GPU convencional en este formato; para GPU se usaría el modelo base ibm-granite/granite-docling-v2-2b.
- Host de referencia: AMD Ryzen 5 9600X, placa B850, 64 GB DDR5-5200, 2 TB NVMe, Ubuntu 26.04.1 LTS.
- Software: dx-open-runtime (commit 1fe929c o posterior), dx-open-driver, binario dx_open_llm compilado con cargo (Rust), dxm1-open 3.2.2.
- Latencia y throughput medidos: 20,96–21,03 tokens/s en decodificación de texto; TTFT de 5,06 s con 128 tokens de prompt; 20,69 tokens/s en OCR de factura.
- Opciones de despliegue: dx_open_llm con --pack y --graphs, y flags --splice y --deepstack para imágenes de página. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B DEEPX | 2B | no disponible | 95,8% contenido (modelo base); 20,96 tok/s en DX-M1 | Apache 2.0 | Hugging Face (grafos DXNN) |
| Granite-Docling 258M | 258M | no disponible | 23,3% de distancia de edición (referencia en la model card) | no disponible en la información | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible en la información | Hugging Face |
| Granite Docling V2 500M | 500M | no disponible | no disponible | no disponible en la información | Hugging Face (hermano citado en la model card) |

## Limitaciones y advertencias

- El formato de pesos es DXNN y requiere la NPU DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU o CPU sin reconvertir al modelo base.
- La cuantización a 8 bits introduce pequeñas desviaciones frente al modelo original (KL de 0,00215 en Chat-8 y 0,01234 en WikiText-2), aunque la salida se describe como bit-exact con --async-reap.
- La longitud de contexto no se detalla en la información disponible; el ejemplo de uso emplea --ctx 512, lo que sugiere ventanas reducidas en la práctica.
- El modelo está orientado a documentos; no se documentan capacidades de conversación general, tool calling ni agentes.
- Riesgo de alucinación en OCR de documentos degradados o con tipografías inusuales; la model card no reporta tasas de error por tipo de documento.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Los benchmarks se midieron en un host y firmware concretos; el rendimiento puede variar en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-DEEPX
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
