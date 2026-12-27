# Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix

## Resumen
Granite Docling V2 2B Tenstorrent Tensix es una cuantización en formatos nativos de Tensix (`bfloat8_b` y `bfloat4_b`) del modelo IBM Granite Docling V2 2B, publicada por Xylolabs. El modelo original es un VLM compacto de 2.000 millones de parámetros creado por el equipo Docling de IBM que convierte una imagen de página en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. Esta variante cuantizada empaqueta 308 matrices en `bfloat8_b` y `bfloat4_b` para su ejecución en chips Tenstorrent (Blackhole), manteniendo en BF16 el resto de capas (embeddings, LM head, MLPs de visión de anchura 4304, normalizaciones y sesgos).

El modelo base destaca por su precisión en extracción estructurada de documentos: alcanza un 95,8 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, frente al 23,3 % de distancia de edición de Granite-Docling 258M. Es relevante ahora porque demuestra que la conversión de documentos se puede llevar a hardware alternativo al ecosistema CUDA con pérdidas controladas: la cuantización `bfp8-packed` mantiene una KL de 0,029 sobre WikiText-2 y un 92,26 % de top-1, mientras que la cuantización `bfp4-packed` reduce el tamaño a 2,80 GB con una KL de 0,253 y un 69,70 % de top-1.

El proyecto es comunitario e independiente, sin afiliación con Tenstorrent Inc., y publica sus pesos bajo licencia Apache-2.0. Su utilidad principal está en pipelines de digitalización de documentos sobre Blackhole que prioricen eficiencia de memoria y soberanía de hardware frente a la infraestructura de GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (image-text-to-text) basada en transformer; cuantizacion tile-packed para Tenstorrent Tensix |
| Parametros totales | 2B (modelo base); 308 matrices cuantizadas, resto en BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed); embeddings, LM head, MLPs de vision (anchura 4304), norms y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed (bfp8-packed/, bfp4-packed/) |
| Tamano del repo | 6,4 GB (bfp8-packed: 3,63 GB; bfp4-packed: 2,80 GB) |
| Modelo base | ibm-granite/granite-docling-v2-2b (revision 1188de9c73d1) |
| Hardware objetivo | Tenstorrent Blackhole (Tensix) |
| Runtime asociado | tensix-runner >= 0.2.1 (solo texto) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura de vision-language model compacta de 2.000 millones de parámetros que procesa imagen de página y genera DocLang. La cuantización de Xylolabs transforma 308 matrices lineales en representaciones tile-packed compatibles con el formato de bloque de Tensix. En `bfp8-packed/`, todas las matrices usan `bfloat8_b`. En `bfp4-packed/`, las 192 matrices del decodificador de texto emplean `bfloat4_b` con calibración por activaciones, mientras que las 116 matrices de visión y conector se mantienen en `bfloat8_b`. Los elementos no aptos para cuantización (embeddings, LM head, MLPs de visión de anchura 4304, normas y sesgos) permanecen en BF16.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO en el modelo original. La innovación técnica principal de esta distribución es el pipeline de cuantización desarrollado en el repositorio `tensix-bfp-gptq`, que permite empaquetar, verificar y desempaquetar los pesos a BF16 (`python -m tensix_bfp.packed unpack`). La cuantización se evaluó sobre NVIDIA H200 con PyTorch 2.15.0+cu132 sin TF32, midiendo KL, top-1 y PCC frente a BF16 en WikiText-2, texto reservado y un prompt de página DocLang.

## Capacidades
- Conversión de páginas a DocLang con estructura: tipo de elemento, bounding box y orden de lectura.
- Extracción de encabezados, párrafos, listas y tablas con celdas combinadas y cabeceras detectadas.
- Reconocimiento de fórmulas LaTeX, código, marcas de subíndice y superíndice dentro del texto.
- Procesamiento de imágenes: tipo de imagen, caption y texto impreso dentro de la imagen.
- Extracción de cabeceras y pies de página de documento.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Generación dirigida por prompt: se puede pedir solo el contenido deseado.
- Modo adicional de descripción detallada de imágenes con el prompt `[<detailed>]`.
- En esta variante concreta, el runtime `tensix-runner` solo admite texto: no lee imágenes ni documentos.

## Casos de uso
- Digitalización masiva de archivo administrativo: el modelo convierte cada imagen de página en DocLang con estructura y bounding boxes, permitiendo reconstruir el orden de lectura y exportar a Markdown o JSON sin heurísticas de layout ad hoc.
- Extracción de tablas de informes financieros: la preservación de celdas combinadas y cabeceras permite llevar tablas a JSON para análisis posterior sin reescribir la estructura en código a medida.
- Conversión de documentación técnica con fórmulas LaTeX: el modelo marca matemáticas en línea, subíndices y superíndices, adecuado para manuales científicos donde arrastrar errores de notación es crítico.
- OCR de etiquetas y texto en imágenes: al conservar el texto impreso dentro de imágenes y figuras, es útil en catálogos, prospectos y publicaciones que mezclan gráficos con leyendas.
- Despliegue sobre hardware Tenstorrent Blackhole: las cuantizaciones `bfp8-packed/` y `bfp4-packed/` están preparadas para ejecutarse en chips Tensix con 3,63 GB y 2,80 GB de peso respectivamente, útiles en entornos que priorizan soberanía de hardware o eficiencia energética.
- Verificación y desempaquetado para integración en PyTorch: el pipeline `tensix-bfp-gptq` permite validar los pesos tile-packed y descomprimirlos a BF16 para pruebas de integración en un stack transformers estándar.
- Evaluación de la pérdida de precisión de cuantización: los informes `quant_report.json` y `BENCHMARKS.md` del repositorio permiten estimar el impacto de `bfp4-packed/` (KL 0,253 y top-1 69,70 % sobre WikiText-2) frente a `bfp8-packed/` (KL 0,029 y top-1 92,26 %) antes de desplegar.

## Benchmarks y rendimiento
Resultados publicados de precisión de la cuantización frente a BF16 (medidos sobre NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado):

| Carpeta | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out | DocLang tokens | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| bfp8-packed/ | 3,63 GB | 0,029164 | 92,26 % | 0,014018 | 93,44 % | 70/70 | 0,999787 |
| bfp4-packed/ | 2,80 GB | 0,252727 | 69,70 % | 0,409505 | 68,81 % | 66/70 | 0,990294 |

Rendimiento del modelo base en la tarea de conversión de documentos: 95,8 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks (frente al 23,3 % de distancia de edición de Granite-Docling 258M). Este dato procede del modelo base y no de la versión cuantizada.

No se publican resultados de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput específicas de esta cuantización en la información disponible.

## Requisitos de hardware
- VRAM/Peso de modelo: `bfp8-packed/` ocupa 3,63 GB y `bfp4-packed/` 2,80 GB en disco. No se especifican requisitos de memoria de activaciones.
- GPU recomendadas: Tenstorrent Blackhole es el objetivo principal (se ejecuta con `tensix-runner` >= 0.2.1). Para verificación o experimentación de la cuantización se cita NVIDIA H200, aunque no se indica compatibilidad general con GPU CUDA.
- ¿Cabe en consumer GPU? No se especifica; el diseño objetivo es el acelerador Tensix, no GPU de consumo.
- Opciones de despliegue: `tensix-runner` (v0.2.1 o superior; solo texto en esta versión), `tensix-bfp-gptq` para verificar y desempaquetar a BF16 y, tras desempaquetar, potencial uso en transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B (esta cuantizacion) | 2B | No disponible | image-text-to-text (DocLang) | Apache-2.0 | Pesos tile-packed `bfp8`/`bfp4` para Tensix; solo texto en `tensix-runner` actual |
| ibm-granite/granite-docling-v2-2b | 2B | No disponible | image-text-to-text (DocLang) | Apache-2.0 | Modelo original en BF16; 95,8 % de contenido 1 − NED agrupado |
| ibm-granite/granite-docling-v2-500m | 500M (según nombre) | No disponible | image-text-to-text | Apache-2.0 | Hermano pequeño del modelo base |
| Granite-Docling 258M | 258M | No disponible | conversión de documentos | No disponible | Distancia de edición del 23,3 % frente al 4,2 % de V2 2B |
| SmolDocling-256M-preview | 256M | No disponible | conversión de documentos | No disponible | Predecesor del modelo base |

## Limitaciones y advertencias
- `tensix-runner` solo admite texto en esta versión: no puede leer imágenes ni documentos, por lo que la tarea principal (DocLang desde imagen) no está operativa con ese runtime en las instrucciones publicadas.
- La cuantización `bfp4-packed/` degrada notablemente la precisión: KL de 0,2527 y top-1 del 69,70 % en WikiText-2 frente a KL de 0,0292 y 92,26 % de `bfp8-packed/`; además obtiene 66/70 tokens DocLang correctos frente a 70/70 de `bfp8-packed/`.
- Los benchmarks publicados miden fidelidad de cuantización, no una evaluación completa de precisión de extracción de documentos de la versión cuantizada.
- Riesgo de alucinación en el modelo base al ser un VLM pequeño de 2B; no se documenta evaluación específica de tasas de alucinación.
- No se informa de los idiomas soportados ni de sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar `NOTICE` para conocer la revisión origen y las modificaciones aportadas por Xylolabs.
- Proyecto comunitario independiente, sin respaldo de Tenstorrent Inc. (marcas mencionadas en el aviso legal).
- Dependencia de hardware específico (Tensix/Blackhole) y de las herramientas propias de Xylolabs; no se documenta compatibilidad con entornos CUDA de producción ni con servidores de inferencia como vLLM, TGI u Ollama.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico (arXiv): https://arxiv.org/abs/2611.37727
- Benchmark Explorer Docling: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Referencia arXiv adicional citada en tags: https://arxiv.org/abs/2305.03393
