# OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview (SiOQ v0.9.8) es una recuantizacion del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario OpenSiOQ bajo el formato propietario SiOQ (SIOQ0001, receta P3_INT8_EXACT) y la libreria tensorfold. Se trata de un modelo MoE de vision-lenguaje con 435,47B de parametros totales (aproximadamente 24B activos, segun el sufijo A24B) y una ventana de contexto maxima de 1M tokens, pensado para ejecutarse en Apple Silicon con memoria unificada de 512 GiB mediante mmap sin copia (zero-copy).

La relevancia de esta ficha radica en que el autor proporciona una variante cuantizada concreta (4.4bpw-nax) que reduce el peso a 224,31 GiB en 16 shards, con una receta de precision mixta documentada tensor a tensor y benchmarks verificados sobre un Apple M3 Ultra de 512 GiB. El repositorio no incluye todavia descargas ni likes, y el tamano declarado del repo en Hugging Face es de 0,0 GB, por lo que los pesos deben obtenerse de los subdirectorios referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (92 capas GDP) con DSA, MoE de 512 expertos, MTP-3 y vision encoder Pixtral 30L ViT |
| Parametros totales | 435,47B (422B segun el nombre del modelo) |
| Parametros activos | Aproximadamente 24B (sufijo A24B; no se detalla el reparto exacto) |
| Longitud de contexto | 1M tokens maximos |
| Tipos de cuantizacion | SiOQ v0.9.8 (P3_INT8_EXACT): MXFP4 para expertos enrutados y MTP, HI6 + LUT int8 de 64B para atencion/indexer/output, HI6 uniforme para expertos compartidos y FFN denso, BF16/FP32 para embeddings, ViT, routers y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ0001 v0.9.8 (libreria tensorfold), 16 shards, 4.4bpw-nax, alineacion 16 KiB, layout_abi=1 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 92 capas con GDP (probablemente gated delta product o variante similar), atencion DSA (deferred/decoupled sparse attention, segun la nomenclatura del autor), una capa MoE con 512 expertos y MTP-3 (multi-token prediction con 3 cabezas). Para la parte visual integra un encoder Pixtral de 30 capas ViT. El total declarado es de 435,47B de parametros, con unos 24B activos por token.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base. La recuantizacion SiOQ se aplica sobre los pesos del modelo base sin reentrenamiento: los expertos enrutados y MTP (74 tensores, 95,8% de los parametros) se almacenan en MXFP4 (E2M1 + UE8M0 con escalas 1x32 en passthrough sin 0xFF), las capas de atencion, indexer y salida (233 tensores, 2,2% de parametros) en HI6 con LUT int8 de 64B y rotacion ROT_H128, y los expertos compartidos, FFN denso y wo_gate (120 tensores, 1,0%) en HI6 uniforme. Embeddings, ViT, routers y normas permanecen en BF16/FP32. El autor reporta SQNR de 32,14-32,34 dB para el bloque de atencion y 31,73-31,74 dB para el bloque denso.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card indica que los benchmarks se ejecutaron con thinking=off; el modelo soporta etiquetas think).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el encoder Pixtral 30L ViT.
- Procesamiento de contexto largo: ventana de hasta 1M tokens con atencion DSA.
- Prediccion multi-token (MTP-3), que puede aprovecharse para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Determinismo en decodificacion greedy (T=0) verificado por el autor.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o articulos de hasta 1M tokens junto con figuras y tablas escaneadas, gracias a la combinacion de contexto largo y encoder ViT.
- Revision de codigo y documentacion tecnica en repositorios grandes: la ventana de 1M tokens permite cargar ficheros completos y multiples modulos en una sola pasada sin trocear.
- Asistente multimodal de escritorio en Apple Silicon: la variante 4.4bpw-nax esta disenada para un Mac con 512 GiB de UMA, con 251,63 GiB cableados y unos 256 GiB de margen, lo que permite ejecucion local sin swap.
- Procesamiento de imagenes medicas o tecnicas de baja resolucion: los probes del autor con PNG de 128x128 pasan 2/2, aunque no hay datos de resoluciones mayores.
- Evaluacion comparativa de cuantizaciones: los ficheros SHA256SUMS, pack_receipt.json y params.json permiten reproducir la receta y comparar SQNR frente a otras cuantizaciones.
- Investigacion sobre atencion dispersa y contexto largo: los tests NIAH a 4K y 16K (2/2 PASS) y ruler_32k (3/3) sirven como punto de partida para estudiar degradacion con la longitud.
- Generacion aumentada por recuperacion con contexto masivo: al admitir 1M tokens, se pueden inyectar corpus completos sin pipeline de chunking.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre Apple M3 Ultra 512 GiB UMA (Metal 3.2 SIMD fallback, 0 swapouts, 0 errores GPU/API):

| Metrica | Resultado |
|---|---|
| quality_suite (228) con thinking=off | 211/228 (92,5%): gsm8k 95/100, mmlu 88/100, instructions 20/20, long_context 8/8 |
| sioq-bench lite (62), c=4 | 49/62 (79,0%), 77,5% macro, 96,0% completed-only, ruler_32k 3/3 (100%) |
| Pixtral 30L ViT Vision | 2/2 PASS (probes PNG 128x128) |
| Admision de contexto 1M DSA | 251,63 GiB cableados, 26,4 s de arranque, ~256 GiB libres en 512 GiB UMA; NIAH 4K/16K 2/2 PASS |
| Determinismo T=0 | PASS (ejecuciones greedy identicas bit a bit) |

No hay comparaciones publicadas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/UMA estimada: 224,31 GiB de pesos en 16 shards para la variante 4.4bpw-nax; 251,63 GiB cableados en carga con contexto de 1M.
- Hardware objetivo declarado: Apple Silicon con 512 GiB de memoria unificada (M3 Ultra probado), con Metal 3.2 SIMD y 4.1 NAX.
- GPU consumer: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.); tampoco en A100 80 GB ni H100 80 GB en una sola unidad.
- Opciones de despliegue: la libreria tensorfold con mmap zero-copy y layout_abi=1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta un tiempo de arranque de 26,4 s para la admision de contexto 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (SiOQ 4.4bpw) | 435,47B totales, ~24B activos | 1M | quality_suite 92,5%, mmlu 88/100, gsm8k 95/100 | Apache 2.0 | Hugging Face (OpenSiOQ) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 435,47B totales, ~24B activos | 1M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Mistral AI) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0,0 GB; los pesos reales residen en el subdirectorio 4.4bpw-nax, que debe verificarse con SHA256SUMS.
- La cuantizacion es agresiva en los expertos (MXFP4) y en atencion (HI6 con LUT int8); aunque el autor reporta SQNR de 31,7-32,3 dB, no hay evaluacion independiente del impacto en calidad.
- Los benchmarks son autoinformados por el autor, con conjuntos propios (quality_suite, sioq-bench lite) y sin comparacion contra el modelo base en precision completa.
- El soporte de idiomas no esta documentado; no se puede asumir un rendimiento multilingue concreto.
- No se documenta soporte de tool calling, function calling ni uso en agentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE.md en el subdirectorio por si el autor anade condiciones.
- El despliegue esta atado a Apple Silicon con 512 GiB de UMA y a la libreria tensorfold; no hay ruta documentada para GPUs NVIDIA o AMD.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-20) y la ausencia de descargas sugieren un artefacto muy reciente o de prueba, no un modelo validado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Subdirectorio de pesos: https://huggingface.co/OpenSiOQ/NemoChonk-Flash-422B-A24B-Preview/tree/main/4.4bpw-nax
- Ficheros de integridad: SHA256SUMS, pack_receipt.json, params.json, tekken.json y LICENSE.md dentro del subdirectorio 4.4bpw-nax
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
