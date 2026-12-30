# Xylolabs/granite-docling-v2-2b-DEEPX

## Resumen

Granite-docling-v2-2b-DEEPX es una conversión cuantizada a 8 bits del modelo vision-language ibm-granite/granite-docling-v2-2b, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo original, desarrollado por el equipo Docling de IBM a partir de la familia Granite, convierte una imagen de página en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con pies y texto incrustado, y cabeceras y pies de página.

La relevancia de esta variante reside en el despliegue en el borde: los grafos DXNN de 8 bits del decodificador de texto y del codificador de visión ocupan 2,07 GiB en la NPU, con 1,62 GiB residentes para el decodificador (45 grafos) y 0,44 GiB para la visión (117 grafos). El modelo base declara una precisión de contenido del 95,8 % (métrica 1 − NED agrupada sobre 20.502 páginas de diez benchmarks), frente al 23,3 % de distancia de edición de Granite-Docling 258M, reducida al 4,2 %. Licencia Apache 2.0, doce idiomas declarados y un pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (decodificador de texto y codificador de visión, ambos en grafos DXNN de 8 bits) |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa --ctx 512 |
| Tipos de cuantizacion | 8 bits (grafos DXNN para NPU DX-M1); KV en FP32 en los benchmarks |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 (heredada de ibm-granite/granite-docling-v2-2b) |
| Formato de pesos | Grafos DXNN empaquetados con dx-open-runtime (directorio pack/ y graphs/), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits del decodificador de texto y del codificador de visión de Granite Docling V2 2B, compilada a grafos DXNN para la NPU DEEPX DX-M1 con el runtime dx-open-runtime (librería dxrt). El pipeline es image-text-to-text: la imagen de la página se procesa con el codificador de visión, cuyas características se inyectan en el decodificador mediante mecanismos DeepStack (tres niveles, con correlación coseno de 0,9992, 0,9886 y 0,9821 en simulación dxcc-sim). El prompt de ejemplo utiliza 256 tokens de imagen, etiquetas de rol del tokenizador y el token especial `<doclang>`.

La model card de esta conversión no detalla el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La cuantización se presenta como un empaquetado listo para inferencia en el borde, con ficheros de embeddings preparados para ejemplo (invoice.f32 y ds0/ds1/ds2.f32). La arquitectura concreta del transformer subyacente (número de capas, dimensiones, atención) no está disponible en la información proporcionada.

## Capacidades

- Conversión de imágenes de página a DocLang: un solo paso genera encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con pies y texto impreso dentro de ellas, y cabeceras y pies de página.
- Conservación de la estructura: cada elemento incluye tipo y bounding box, y se preserva el orden de lectura.
- Exportación del resultado a Markdown, HTML o JSON mediante docling-core.
- Procesamiento de matemáticas en línea, subíndices y superíndices marcados en la salida.
- OCR multilingüe en doce idiomas declarados (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Inferencia en NPU de borde DX-M1 con grafos precompilados, pensada para ejecución local sin GPU.
- Soporte de decodificación incremental con KV en FP32 y modo --fast con opción --async-reap bit-exacta.
- No se documenta soporte de tool calling, function calling, agentes ni modo de pensamiento en la información disponible.

## Casos de uso

- Digitalización de facturas en el borde: el ejemplo incluido procesa invoice.png y produce texto DocLang literal (32 de 39 tokens exactos en el benchmark declarado). Es adecuado por su tamaño reducido (2,07 GiB en NPU) y su capacidad de extraer tablas y campos estructurados sin salida a la nube.
- Archivado documental con metadatos de estructura: cada elemento lleva tipo y bounding box, lo que permite indexar páginas escaneadas conservando el orden de lectura y exportar a JSON para un buscador posterior.
- Extracción de tablas financieras o técnicas con celdas combinadas: la salida DocLang mantiene la estructura completa de celdas y cabeceras, exportable a Markdown o HTML para su consumo en hojas de cálculo o bases de datos.
- Procesamiento de literatura científica con fórmulas: la conversión de fórmulas a LaTeX y la preservación de subíndices y superíndices facilitan la ingesta en repositorios de investigación o pipelines de revisión bibliográfica.
- Digitalización de documentos multilingües (por ejemplo, contratos o manuales en español, alemán, francés o árabe): los doce idiomas declarados cubren la mayoría de los documentos empresariales europeos y asiáticos.
- Integración en dispositivos de borde para OCR privado: el despliegue en NPU DX-M1 permite procesar documentos confidenciales localmente, sin GPU dedicada, con 20,96 tokens/s de decodificación y 1,62 GiB de DRAM residente para el decodificador.
- Accesibilidad documental: la descripción de imágenes y pies generada por el modelo puede alimentar lectores de pantalla o sistemas de resumen de páginas completas.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden a la ejecución en NPU DX-M1 (tarjeta M.2, PCIe 3.0 x4, firmware 2.7.6) con host Ryzen 5 9600X, dxm1-open 3.2.2 y dx_open_llm (build de desarrollo de dx-open-runtime v0.1.2, KV FP32, --fast --spin-us 2000, batch 1), sobre un prompt WikiText-2 de 128 tokens y 128 tokens greedy.

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (KV FP32) | 20,96 tokens/s (47,70 ms por token) |
| Decodificacion de texto (--async-reap, bit-exact) | 21,03 tokens/s (47,55 ms por token) |
| TTFT de texto (prompt de 128 tokens) | 5,06 s |
| DRAM residente en NPU | 1,62 GiB decodificador (45 grafos) + 0,44 GiB visión (117 grafos) |
| WikiText-2 KL / top-1 (512 filas, simulador dxcc-sim) | 0,0123 / 92,2 % |
| Codificador de visión (512x512, vision/graphs) | 0,44 GiB (dxcc-sim cos 0,9796; DeepStack 0,9992 / 0,9886 / 0,9821) |
| OCR de factura (decodificador en DX-M1, visión en dxcc-sim) | 20,69 tokens/s, texto DocLang literal (32/39 tokens exactos) |

El modelo base declara, en su model card, un 95,8 % de precisión de contenido (1 − NED agrupada sobre 20.502 páginas de diez benchmarks) frente a un 23,3 % de distancia de edición de Granite-Docling 258M (4,2 % en el modelo V2). No se facilita la tabla de resultados por benchmark individual.

## Requisitos de hardware

- NPU DEEPX DX-M1: 2,07 GiB totales con el codificador de visión (1,62 GiB para el decodificador y 0,44 GiB para la visión); es el entorno objetivo de la conversión.
- Host de referencia: Ubuntu 26.04 x86-64 con AVX2/FMA, dxm1-open y curl; los benchmarks se ejecutaron en un Ryzen 5 9600X.
- GPU: no aplica; los grafos DXNN no están pensados para GPU convencional ni se documenta soporte en A100, H100 o RTX 4090.
- Opciones de despliegue: dx-open-runtime (dxrt), con dx_open_llm; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y rendimiento: 20,96–21,03 tokens/s de decodificación, 5,06 s de TTFT con 128 tokens de prompt y --ctx 512; más de 70 °C no medido en el benchmark declarado (temperatura registrada <= 70 °C).
- El repositorio ocupa 2,8 GB, por encima de los 2,07 GiB en memoria residente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-2b-DEEPX | 2B | no disponible | Grafos DXNN (8 bits) | Apache 2.0 | Conversión de Xylolabs para NPU DX-M1 |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | no disponible (repositorio Hugging Face del modelo base) | Apache 2.0 | Modelo original de IBM |
| Granite-Docling 258M | 258M | no disponible | no disponible | no disponible | Predecesor; 23,3 % de 1 − NED según la model card |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible | Predecesor del equipo Docling |

No hay datos de benchmarks individuales de los modelos comparables en la información proporcionada aparte de las cifras agregadas citadas en la model card del modelo base.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce pérdida: la simulación dxcc-sim reporta KL de 0,0123 y top-1 de 92,2 % en WikiText-2, y solo 32 de 39 tokens exactos en la factura de ejemplo.
- La model card no documenta sesgos conocidos, ni tasas de alucinación, ni limitaciones lingüísticas específicas más allá de la lista de idiomas.
- El modelo está diseñado para páginas de documentos; no se garantiza el comportamiento con fotografías naturales, vídeo o imágenes fuera del dominio documental.
- Restricción de plataforma: los grafos DXNN solo son ejecutables en NPU DEEPX DX-M1 con dx-open-runtime; no son portables a GPU ni a otros runtime (vLLM, llama.cpp, Ollama).
- La licencia Apache 2.0 permite uso comercial; el componente de marca (DEEPX, DX-M1) es de DEEPX Co., Ltd. y el proyecto es independiente, no afiliado ni patrocinado por dicha empresa.
- La longitud de contexto máxima no está documentada; el ejemplo usa 512 tokens.
- La librería dxrt y el runtime son de desarrollo (dx_open_llm es un build de desarrollo de dx-open-runtime v0.1.2), lo que implica riesgo de cambios de interfaz.

## Enlaces

- https://huggingface.co/Xylolabs/granite-docling-v2-2b-DEEPX
- https://huggingface.co/ibm-granite/granite-docling-v2-2b
- https://huggingface.co/ibm-granite/granite-docling-v2-500m
- https://huggingface.co/docling-project/SmolDocling-256M-preview
- https://huggingface.co/ibm-granite/granite-docling-258M
- https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- https://arxiv.org/abs/2611.37727
- https://arxiv.org/abs/2305.03393
- https://docling.ai/benchmarks
- https://github.com/docling-project/docling
- https://github.com/docling-project/docling-core
- https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-deepx/
- https://github.com/XylolabsInc/dx-open-runtime
- https://github.com/XylolabsInc/tensix-bfp-gptq
