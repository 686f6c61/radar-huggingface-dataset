# vcruz305/Ling-3.2-Flash-SAGE-REXL3-1.57bpw

## Resumen

Ling-3.2-Flash-SAGE-REXL3-1.57bpw es una cuantizacion de precision mixta en formato EXL3/REXL3 del modelo inclusionAI/Ling-3.2-flash, publicada por el usuario vcruz305. Se trata de un empaquetado "text-first" que conserva el tronco de texto y la capa MTP (NextN) del modelo original, pero omite la torre de vision. El resultado es un checkpoint de 57.686.059.840 parametros en disco que ocupa 106.25 GiB (114.09 GB) residentes en GPU y esta disenado para caber en un unico dispositivo de memoria unificada de 128 GB o en una GPU de 141 GB o mas (H200, B200, B300).

El modelo base es un MoE de arquitectura BailingMoeV3VLForConditionalGeneration con 72 capas de tronco (63 KDA de atencion lineal + 9 Gated MLA), 512 expertos enrutados con top-8 mas 1 experto compartido, y una capa MTP adicional. La cuantizacion emplea un metodo propio denominado SAGE, no publicado, que reduce el peso a 1.57 bits por peso (1.60 bpw efectivos con texto y MTP) manteniendo una concordancia top-1 del 89.45 % y una KLD media de 0.0996 frente al checkpoint FP8 de referencia.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano con contexto nativo de 262.144 tokens (hasta 1.048.576 con YaRN) en hardware de gama alta single-node, algo inviable con los pesos en BF16 o FP8 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE hibrida: 63 capas KDA de atencion lineal + 9 capas Gated MLA, mas capa MTP NextN) |
| Parametros totales | 57.686.059.840 (metadatos del Hub); la model card del pack cita 572.12B totales de texto + MTP del modelo base |
| Parametros activos | ~25B (segun la model card del pack) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con YaRN |
| Tipos de cuantizacion | EXL3 / REXL3 con valores K mixtos por tensor trellis; 1.57 bpw (1.60 bpw efectivos GPU-resident) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (24 shards, index json), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida denominada BailingMoeV3VL: 72 capas de tronco distribuidas en 63 capas KDA (atencion lineal con estado recurrente fijo de ~0.123 GiB por slot, que no crece con la longitud de contexto) y 9 capas Gated MLA (atencion completa con KV cache de 11.25 KiB/token en BF16). El bloque MoE dispone de 512 expertos enrutados con seleccion top-8 mas 1 experto compartido, y se anade una capa MTP (NextN) en model.layers.72 para decodificacion especulativa. La torre de vision del modelo VL original se ha eliminado en este empaquetado text-first.

La cuantizacion SAGE es un metodo de precision mixta para EXL3 desarrollado por el autor del pack, cuyo detalle no se ha publicado. Los tensores usan valores K mixtos que el cargador lee directamente de cada tensor trellis en tiempo de carga. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, chino y otros idiomas).
- Razonamiento y generacion de codigo, derivados del modelo base Ling-3.2-flash.
- Contexto largo nativo de 262.144 tokens, ampliable a 1.048.576 con YaRN.
- Decodificacion especulativa mediante la capa MTP NextN incluida en el pack.
- Atencion lineal KDA con estado recurrente constante, que reduce el coste de memoria en contextos largos.
- Capacidades de vision: no disponibles en este pack (torre de vision omitida).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 262.144 tokens en una sola pasada, lo que permite resumir o extraer informacion de libros, expedientes o bases de codigo completas sin troceado, gracias a la combinacion de atencion lineal KDA y MLA.
- Atencion al cliente automatizada multi-turno: con contexto largo y soporte multilingue (en, zh), el modelo puede mantener conversaciones extensas con historial completo; requiere validar el soporte de tool calling antes de integrarlo en produccion.
- Generacion de codigo en pipelines: el modelo base esta orientado a texto y codigo, y su cuantizacion a 1.57 bpw permite desplegarlo en un unico H200 o B200 para tareas de autocompletado y revision de codigo.
- Razonamiento sobre corpus tecnicos: la ventana de 1M tokens con YaRN facilita consultas sobre manuales o documentacion extensa en un solo contexto.
- Servicios de inferencia en memoria unificada: el footprint de 106.25 GiB cabe en dispositivos Apple Silicon de 128 GB o en GPUs de 141 GB o mas, lo que habilita despliegues single-node de un MoE de gran tamano.
- Evaluacion comparativa de cuantizaciones: la metrica de concordancia top-1 (89.45 %) y KLD (0.0996) frente al FP8 de referencia permite medir la perdida de calidad al reducir precision en investigacion.
- Procesamiento por lotes de textos largos: la cache KV de MLA (11.25 KiB/token) y el estado recurrente fijo de KDA permiten planificar batching concurrente en GPUs de 180-288 GB como B200 o B300.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Top-1 Agreement (vs. FP8 de referencia) | 89.45 % |
| Mean KLD (vs. FP8 de referencia) | 0.0996 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion respecto al checkpoint FP8 de inclusionAI/Ling-3.2-flash, no el rendimiento de la tarea.

## Requisitos de hardware

- VRAM residente en GPU: 106.25 GiB (114.09 GB) para pesos en 24 shards; 107.45 GiB (115.37 GB) en disco incluyendo embeddings.
- Memoria unificada de 128 GB: cabe con hasta 262.144 tokens de contexto (~114.1 GiB estimados, ~121.69 GiB usables).
- GPU de 141 GB o mas (H200): cabe con 262.144 tokens y ~26 GiB de margen.
- GPU de 180-288 GB (B200 / B300): permite 262.144 tokens o mas con batching concurrente grande.
- Cache KV: 11.25 KiB/token en BF16 para las 9 capas MLA del tronco mas 1.25 KiB/token de MTP; 2.8125 GiB de tronco y 0.3125 GiB de MTP a 262.144 tokens. Las 63 capas KDA usan ~0.123 GiB de estado recurrente fijo por slot.
- No cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) por el tamano del checkpoint.
- Opciones de despliegue: cargadores compatibles con EXL3/REXL3 (libreria exllamav3); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-Flash-SAGE-REXL3-1.57bpw | 57.686.059.840 (metadatos); ~25B activos | 262.144 (1.048.576 con YaRN) | EXL3/REXL3 a 1.57 bpw | MIT | Hugging Face (34 descargas) |
| inclusionAI/Ling-3.2-flash (base) | 572.12B texto + MTP; ~25B activos | 262.144 (1.048.576 con YaRN) | FP8 de referencia | MIT | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | 262.144 | EXL3/REXL3 | MIT | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision del modelo VL original esta omitida: el pack es text-first y no procesa imagenes.
- El metodo de cuantizacion SAGE no esta publicado, lo que impide auditar su comportamiento o reproducirlo.
- La concordancia top-1 del 89.45 % y la KLD de 0.0996 implican una perdida de fidelidad respecto al FP8 de referencia que puede afectar a tareas sensibles a la precision.
- La model card del pack cita 572.12B parametros totales del modelo base, mientras que los metadatos del Hub indican 57.686.059.840; existe una discrepancia no resuelta en la informacion disponible.
- Requiere hardware de gama alta (128 GB de memoria unificada o GPU de 141 GB o mas); no es desplegable en GPUs consumer.
- El soporte de tool calling, agentes y otras capacidades del modelo base no esta documentado en este pack.
- El repositorio tiene 34 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- La licencia MIT se hereda del modelo base; se recomienda citar a inclusionAI para el modelo original.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Ling-3.2-Flash-SAGE-REXL3-1.57bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Commit del modelo base: e3042e5f03c61d012b1574a0956bb03b16f464fc
