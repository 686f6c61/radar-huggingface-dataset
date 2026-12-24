# Xylolabs/granite-docling-v2-2b-DEEPX

## Resumen

Xylolabs/granite-docling-v2-2b-DEEPX es una conversión cuantizada en 8 bits del modelo de visión-lenguaje Granite Docling V2 2B de IBM, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable con el runtime dx-open-runtime. El modelo base convierte imágenes de páginas en DocLang, un lenguaje de marcado que conserva tipo de elemento, posición, orden de lectura y contenido (texto, tablas, fórmulas, listas, cabeceras) y que puede exportarse a Markdown, HTML o JSON mediante docling-core. Esta versión es un proyecto comunitario de Xylolabs, sin afiliación con DEEPX, pensada para ejecutar OCR documental estructurado en aceleradores de borde de bajo consumo.

La relevancia de esta variante es de despliegue: los 45 grafos del decodificador de texto ocupan 1,62 GiB de DRAM de NPU y los 117 grafos del codificador de visión a 512x512 añaden 0,44 GiB (2,07 GiB en total), con un rendimiento medido de 20,96 tokens por segundo en decodificación y 5,06 s de time-to-first-token sobre una tarjeta DX-M1 M.2 de 4 GB. La licencia es Apache 2.0 heredada del modelo base.

El modelo se publicó el 21 de diciembre de 2026 y el repositorio ocupa 2,8 GB. Está orientado a flujos de digitalización documental en dispositivos o servidores con NPU, no a razonamiento general ni a generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (text decoder + vision encoder con tres cabezas DeepStack); grafos DXNN de 8 bits |
| Parametros totales | Aproximadamente 2 000 M (modelo base Granite Docling V2 2B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 512 tokens en el ejemplo de uso publicado |
| Tipos de cuantizacion | Cuantizacion de 8 bits en grafos DXNN (text decoder y vision encoder) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (pack y graphs) para runtime dxrt/dx-open-runtime; no safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Biblioteca | dxrt |
| Tamano del repositorio | 2,8 GB |
| Modelo base | ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1) |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2 de 4 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización por grafos del Granite Docling V2 2B de IBM, un modelo de visión-lenguaje compacto que sustituye a SmolDocling y a Granite-Docling 258M. La variante de Xylolabs separa el decodificador de texto (45 grafos, 1,62 GiB de DRAM de NPU) del codificador de visión a 512x512 (117 grafos, 0,44 GiB), que incluye tres cabezas DeepStack. La ejecución se realiza con dx_open_llm compilado desde dx-open-runtime v0.5.0 y el driver dx-open-driver, y las imágenes de página se inyectan mediante los parámetros --splice y --deepstack.

La información disponible no detalla el número de tokens de entrenamiento, la composición del conjunto de datos ni si el modelo base usó RLHF o DPO. Sí consta que el objetivo del modelo base es producir DocLang, un formato que combina contenido y estructura (tipo de elemento, caja delimitadora, orden de lectura, celdas de tabla con combinaciones y cabeceras, fórmulas LaTeX, código, pies y cabeceras de página, e imágenes con su pie y el texto impreso en ellas). La conversión publicada no describe un proceso de ajuste adicional más allá de la cuantización a 8 bits y el empaquetado en grafos DXNN.

## Capacidades

- Extracción de texto de imágenes de página con estructura: encabezados, párrafos, listas, tablas con celdas combinadas y cabeceras, fórmulas LaTeX y código.
- Detección y preservación de layout: cada elemento incluye su tipo, su caja delimitadora y el orden de lectura.
- Procesamiento de imágenes: cada imagen mantiene su tipo, su pie de foto y el texto impreso en su interior; el prompt [<detailed>] añade una descripción.
- Exportación del resultado DocLang a Markdown, HTML o JSON mediante docling-core.
- Soporte multilingüe declarado en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Inferencia con prompt de texto y, opcionalmente, imagen de página mediante la inyección de características de visión (--splice) y las tres cabezas DeepStack (--deepstack).
- Decodificación con KV en FP32 y modo --async-reap bit-exacto en el runtime de ejemplo.
- No consta soporte de tool calling, function calling ni razonamiento multi-paso: el modelo está especializado en conversión documento a DocLang.

## Casos de uso

- Digitalización de facturas en dispositivos de borde: el modelo transcribe encabezados, líneas de detalle y totales manteniendo la estructura de tabla, lo que permite pasar de imagen a JSON contable en un DX-M1 sin servidor. En la prueba publicada sobre una factura rinde 20,69 tokens por segundo y recupera texto DocLang literal (32 de 39 tokens exactos).
- Extracción de tablas con celdas combinadas en informes técnicos: al conservar la estructura de celdas y las cabeceras, se puede exportar a HTML o JSON y volcar los datos a bases de datos o hojas de cálculo sin reconstruir el layout a posteriori.
- Conversión de artículos científicos a Markdown con fórmulas LaTeX: el modelo marca fórmulas en línea, subíndices y superíndices dentro del texto, lo que facilita la alimentación de corpus para búsqueda y aprendizaje.
- OCR de documentos multilingües en borde: con 12 idiomas declarados, un mismo nodo DX-M1 puede procesar lotes de contratos, formularios y correo administrativo en inglés, español, alemán, francés o japonés sin cambiar de modelo.
- Descripción de figuras y diagramas en publicaciones: el prompt [<detailed>] añade una descripción textual de cada imagen, útil para accesibilidad o para resúmenes de documentos técnicos donde las figuras contienen información clave.
- Procesamiento previo en pipelines de ingestión para RAG: la salida DocLang exportada a Markdown o JSON conserva el orden de lectura y los bloques estructurados, lo que reduce el ruido de fragmentación antes de trocear y vectorizar.
- Digitalización de formularios y listados administrativos en sedes remotas: al requerir solo 2,07 GiB de DRAM de NPU para decoder y encoder, cabe en una tarjeta M.2 de 4 GB con un host modesto y permite procesar documentos donde no hay conexión estable a la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en el README, medidos en una DX-M1 M.2 (4 GB, PCIe 3.0 x4, firmware 2.7.6) sobre host AMD Ryzen 5 9600X/B850 con 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, dxm1-open 3.2.2 y dx_open_llm (dx-open-runtime@1fe929c, KV en FP32, --fast --spin-us 2000, batch 1, prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones, temperatura <= 70 °C):

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (KV FP32, mediana de 3 ejecuciones) | 20,96 tokens/s (47,70 ms/token) |
| Decodificacion con --async-reap (bit-exacta) | 21,03 tokens/s (47,55 ms/token) |
| TTFT de texto (128 tokens de prompt) | 5,06 s |
| DRAM de NPU residente | 1,62 GiB decoder (45 grafos) + 0,44 GiB vision (117 grafos) |
| WikiText-2 KL / top-1 (512 filas, simulador dxcc-sim) | 0,0123 / 92,2 % |
| Codificador de vision 512x512 (vision/graphs, dxcc-sim) | 0,44 GiB; coseno 0,9796; DeepStack 0,9992 / 0,9886 / 0,9821 |
| OCR de factura (decoder en DX-M1, vision en dxcc-sim) | 20,69 tokens/s, texto DocLang literal (32/39 tokens exactos) |

Datos del modelo base publicados en la model card de Granite Docling V2 2B: 95,8 % de contenido 1 − NED agrupado sobre 20 502 páginas de diez benchmarks, frente a un 23,3 % de distancia de edición en Granite-Docling 258M y un 4,2 % en esta versión, según la afirmación del autor. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta variante.

## Requisitos de hardware

- VRAM/DRAM de NPU: 1,62 GiB para el decodificador de texto (45 grafos) y 0,44 GiB para el codificador de visión a 512x512 (117 grafos); 2,07 GiB combinados.
- Acelerador objetivo: tarjeta DEEPX DX-M1 M.2 de 4 GB con interfaz PCIe 3.0 x4, ejecutada con dxm1-open 3.2.2 y dx_open_llm compilado desde dx-open-runtime v0.5.0 más dx-open-driver.
- Host de referencia: AMD Ryzen 5 9600X con placa B850, 64 GB DDR5-5200 y 2 TB NVMe; no se especifican mínimos de host.
- GPU consumer: no aplica; los grafos DXNN son para NPU DX-M1, no para CUDA ni ROCm.
- Opciones de despliegue: binario dx_open_llm de dx-open-runtime; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ni pesos en safetensors o GGUF para esos motores.
- Latencia y throughput medidos: 47,70 ms por token de decodificación y 5,06 s de TTFT con 128 tokens de prompt; el límite de contexto del ejemplo publicado es de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xylolabs/granite-docling-v2-2b-DEEPX | Aprox. 2 000 M, 8 bits | 512 tokens en el ejemplo | 95,8 % contenido 1 − NED (base); 20,96 tokens/s en DX-M1 | Apache 2.0 | Grafos DXNN para NPU DX-M1 |
| ibm-granite/granite-docling-v2-2b | Aprox. 2 000 M | No disponible | 95,8 % contenido 1 − NED | Apache 2.0 | Formatos estándar del modelo base (no detallados aquí) |
| ibm-granite/granite-docling-258M | 258 M | No disponible | 23,3 % de distancia de edición (4,2 % en la V2 2B) | Apache 2.0 | No disponible |
| docling-project/SmolDocling-256M-preview | 256 M | No disponible | Predecesor de Granite-Docling; sin cifra aquí | No disponible | No disponible |

## Limitaciones y advertencias

- El contexto de ejecución documentado es de 512 tokens; páginas muy densas o con mucho texto pueden requerir troceado o el uso de la configuración completa del modelo base.
- El modelo está especializado en conversión documento a DocLang; no es un modelo de conversación general ni de razonamiento, y no consta soporte de tool calling.
- Riesgo de alucinación en elementos de imagen o texto poco legibles: la prueba de factura recupera 32 de 39 tokens exactos, de modo que hay margen de error en transcripciones literales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La evaluación de visión publicada (coseno 0,9796 y cabezas DeepStack 0,9992/0,9886/0,9821) y la prueba de factura se obtuvieron en parte con el simulador dxcc-sim, no íntegramente en la NPU física.
- La cuantización a 8 bits introduce degradación frente al modelo base (WikiText-2 KL 0,0123 y top-1 92,2 % en simulación), que debe validarse en el caso de uso antes de producción.
- Licencia Apache 2.0 heredada del modelo base; se debe consultar NOTICE para las obligaciones de atribución.
- Proyecto comunitario no afiliado a DEEPX; las marcas DEEPX y DX-M1 pertenecen a DEEPX Co., Ltd.
- El despliegue exige compilar dx_open_llm y disponer de la tarjeta DX-M1; no hay ruta directa por llama.cpp, vLLM u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-DEEPX
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio del modelo base (revision): https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Referencia adicional citada en tags: https://arxiv.org/abs/2305.03393
