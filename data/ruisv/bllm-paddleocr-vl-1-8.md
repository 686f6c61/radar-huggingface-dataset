# ruisv/bllm-paddleocr-vl-1.8

## Resumen

`ruisv/bllm-paddleocr-vl-1.8` es una build compilada y cuantizada del reconocedor de 0,9B de `PaddlePaddle/PaddleOCR-VL-1.8`, preparada por el autor `ruisv` para la NPU BPU Nash de D-Robotics (placa RDK S100P). No es un checkpoint cargable con `transformers`, sino un binario compilado para BPU que se ejecuta mediante BLLM, un runtime on-device que controla la BPU directamente sin GPU ni llamadas a la nube.

El modelo resuelve el reconocimiento de elementos de documento (texto, tablas, fórmulas y gráficos) en el borde, con una torre de visión NaViT basada en SigLIP-400M (27 capas) y un decodificador ERNIE-4.5-0.3B (18 capas, mrope), ambos ejecutados en la BPU. La cuantización es int8 en pesos (por canal) con activaciones int16 y caché KV int8, con una ventana de contexto de 4096 tokens.

Su relevancia radica en que demuestra OCR de documentos de calidad cercana al modelo en coma flotante (NED 0,059 en texto y 0,175 en fórmulas sobre 145 elementos de OmniDocBench) en hardware embebido de bajo consumo, con 4,00 GiB de memoria BPU y ~65 tok/s de decodificación. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder NaViT (SigLIP-400M, 27 capas) + proyector 2×2-merge + decodificador ERNIE-4.5-0.3B (18 capas, mrope) |
| Parametros totales | ~0,9B (reconocedor) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (`cache_len=4096`) |
| Tipos de cuantizacion | int8 pesos (per channel), int16 activaciones, caché KV int8 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Binario compilado BPU (`.hbm`), más `embed_tokens.bin`, `pos_embed.bin`, `tokenizer.json` y `model.json`; no es safetensors ni GGUF |
| Tamano del repo | 4,3 GB |
| Hardware objetivo | D-Robotics RDK S100P (`nash-m`) |
| Runtime | BLLM >= 0.13 (nativo) |
| Resolucion de imagen | Relación de aspecto preservada; hasta 1024 parches (~200 k píxeles) |

## Arquitectura y entrenamiento

La arquitectura combina una torre de visión NaViT (SigLIP-400M, 27 capas) con un proyector de fusión 2×2 y un decodificador ERNIE-4.5-0.3B de 18 capas con mrope. La torre de visión está compilada para un tamaño fijo de 1024 parches; las imágenes más pequeñas se rellenan y se enmascaran en la atención, de modo que el padding no afecta al resultado. Las imágenes más grandes se escalan hasta ~200 k píxeles, frente al 1,0 M del modelo original. El preprocesado (`smart_resize` a múltiplos de 28 y redimensionado bicúbico con Pillow) se ha reimplementado en C++ y verificado bit a bit contra el original.

El modelo se distribuye como binario compilado para BPU, con dos grafos principales: `model.hbm` (decodificador, con chunked-prefill de 256 y grafos de decodificación, 417 MB) y `visual.hbm` (torre de visión y proyector, 1024 parches, 14 grafos parciales, 3,40 GB). Los embeddings de tokens (f32, 424 MB) se consultan en el host. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo RLHF/DPO; esos datos pertenecen al modelo base `PaddlePaddle/PaddleOCR-VL-1.8` y no están detallados en la información proporcionada.

## Capacidades

- Reconocimiento OCR de elementos de documento: texto, tablas, fórmulas y gráficos.
- Reconocimiento de tablas con salida en formato OTSL (`<fcel>`, `<nl>`, etc.), igual que el modelo original.
- Reconocimiento de fórmulas matemáticas.
- Reconocimiento de gráficos (`Chart Recognition:`).
- Procesamiento de imagen con relación de aspecto preservada y hasta 1024 parches.
- Prompts de tarea propios del modelo: `OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`.
- Procesa un elemento de layout por llamada (un párrafo, una tabla, una fórmula); el parseo de página completa requiere un detector de layout previo.
- Capacidades multilingües (en, zh, multilingual).
- Ejecución on-device en BPU sin GPU ni conexión a la nube.
- No se menciona soporte de tool calling, agentes, modo thinking, visión general fuera de OCR ni audio.

## Casos de uso

- Digitalización de documentos en el borde: el modelo reconoce párrafos, tablas y fórmulas directamente en una RDK S100P, sin enviar imágenes a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Extracción de tablas en facturas y formularios: con el prompt `Table Recognition:` y salida en OTSL, se pueden convertir tablas impresas en estructuras parseables para pipelines contables o de ERP.
- Procesamiento de fórmulas científicas: con `Formula Recognition:` se extraen expresiones matemáticas de artículos y libros técnicos para su conversión a LaTeX o MathML.
- Pipelines de OCR por etapas: al procesar un elemento de layout por llamada, el modelo encaja detrás de un detector de layout (como el de PaddleOCR) para construir un sistema completo de parseo de página.
- Lectura de documentos en dispositivos embebidos: con 4,00 GiB de memoria BPU y ~65 tok/s de decodificación, es viable en placas RDK S100P con el layout ION `balanced` (15 GiB) compartiendo memoria con otras tareas.
- Automatización de archivo y clasificación documental: el reconocimiento de texto y tablas en local permite indexar documentos escaneados en sistemas de gestión documental sin depender de servicios externos.
- Análisis de gráficos en informes: con `Chart Recognition:` se pueden extraer datos de gráficos incluidos en informes técnicos o financieros.

## Benchmarks y rendimiento

Evaluación sobre 145 elementos de layout de OmniDocBench no usados en la calibración (80 bloques de texto, 40 fórmulas, 25 tablas), decodificación greedy, con el modelo en coma flotante ejecutado con el mismo límite de 1024 parches como referencia:

| Metrica | Texto | Formulas | Tablas |
|---|---|---|---|
| NED frente a ground truth — esta build | 0,059 | 0,175 | — |
| NED frente a ground truth — modelo float | 0,054 | 0,178 | — |
| Respuestas idénticas al modelo float | 81% | 73% | 56% |
| NED frente a la respuesta del modelo float | 0,014 | 0,035 | 0,009 |

Las tablas se comparan solo con el modelo float (salida OTSL). Los dos runtimes de BLLM (bpurt y libdnn) dan respuestas idénticas en los 145 elementos.

Desglose por capas:

| Capa | Medido | Referencia |
|---|---|---|
| Torre de visión sola | coseno de fila 0,9958 de media (40 elementos) | filas de la torre float |
| Decodificador solo, alimentado con filas de la torre float | 31 de 40 respuestas idénticas | modelo float |
| Extremo a extremo | tabla anterior | modelo float y ground truth |

Velocidad y memoria en RDK S100P (`bllm` sobre bpurt, libdnn entre paréntesis), greedy, mejor de 3 rondas:

| Elemento | Tokens de imagen | Torre de visión | Primer token | Decodificación |
|---|---|---|---|---|
| Línea de texto | 3 × 58 | 576 ms (578) | 0,73 s (0,74) | 62,3 tok/s (60,7) |
| Párrafo | 11 × 23 | 585 ms (587) | 0,90 s (0,90) | 65,7 tok/s (63,9) |
| Fórmula | 4 × 42 | 574 ms (576) | 0,73 s (0,74) | 64,9 tok/s (63,0) |
| Tabla | 9 × 26 | 593 ms (595) | 0,75 s (0,75) | 65,9 tok/s (64,0) |

La torre de visión incluye el preprocesado en host y tarda lo mismo en todas las imágenes porque siempre se ejecuta a sus 1024 parches compilados. Memoria BPU con el modelo cargado y ejecutado una vez: 4,00 GiB en bpurt y 4,12 GiB en libdnn; `visual.hbm` ocupa 3,16 GiB de ese total.

## Requisitos de hardware

- Hardware objetivo: D-Robotics RDK S100P (`nash-m`), con software `sw >= 4.0.5`.
- Memoria BPU: 4,00 GiB con bpurt / 4,12 GiB con libdnn, con el modelo cargado y ejecutado una vez.
- Layout de memoria: requiere un carveout ION ampliado (`hb_switch_ion.sh balanced` y reinicio); cabe en el layout `balanced` de 15 GiB junto a otras tareas.
- No cabe en GPU de consumo: es un binario compilado para BPU, no ejecutable en CUDA ni en CPU.
- Runtime: BLLM >= 0.13 (nativo), instalable con `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm`.
- Opciones de despliegue: BLLM sobre bpurt o libdnn; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token entre 0,73 s y 0,90 s; decodificación entre 62,3 y 65,9 tok/s según el tipo de elemento.
- Descarga: `hf download ruisv/bllm-paddleocr-vl-1.8 --include "s100p/ctx4k/*" --local-dir bllm-paddleocr-vl-1.8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/bllm-paddleocr-vl-1.8` | ~0,9B | 4096 | BPU RDK S100P | Apache-2.0 | HF (build compilada) |
| `PaddlePaddle/PaddleOCR-VL-1.8` (base) | ~0,9B | no disponible | GPU/CPU (transformers) | Apache-2.0 | HF |
| Otros modelos OCR-VL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base `PaddlePaddle/PaddleOCR-VL-1.8`, del que esta build deriva: comparte arquitectura, licencia y capacidades, pero esta versión está cuantizada a int8/int16 y compilada para BPU, con una ligera pérdida de precisión (NED 0,059 frente a 0,054 en texto; 0,175 frente a 0,178 en fórmulas) y un límite de 1024 parches (~200 k píxeles) frente al 1,0 M del original. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en RDK S100P (`nash-m`); no hay build para S100 (`nash-e`) ni S600 (`nash-p`).
- Es un binario compilado para BPU, no un checkpoint cargable con `transformers`; no hay widget de Inference API.
- Procesa un elemento de layout por llamada; el parseo de página completa necesita un detector de layout previo.
- Límite de 1024 parches (~200 k píxeles): las imágenes mayores se reducen, lo que afecta más a tablas grandes (60% de las 25 tablas evaluadas se leen idénticas, con 1,1% de NED de diferencia).
- La cuantización introduce divergencias frente al modelo float: 81% de respuestas idénticas en texto, 73% en fórmulas y 56% en tablas.
- Requiere `sw >= 4.0.5`, BLLM >= 0.13 y un carveout ION ampliado (`hb_switch_ion.sh balanced` y reinicio).
- Idiomas soportados: en, zh y multilingual; no se detalla la lista completa de idiomas.
- Riesgo de alucinación en OCR: no se han publicado tasas específicas en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de las dependencias de runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una build reciente (creada el 2026-12-19) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bllm-paddleocr-vl-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Runtime BLLM: https://github.com/ruisv/bllm
- Documentación de modelos de BLLM: `docs/MODELS.en.md` en el repositorio de BLLM
- Mirror de conda: https://mirrors.ruis.ai/conda
