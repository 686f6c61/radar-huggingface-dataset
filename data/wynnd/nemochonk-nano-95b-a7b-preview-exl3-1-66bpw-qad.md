# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD es una cuantizacion de WynnD del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture-of-Experts hibrido de 95,2B parametros totales con 6,7B activos y arquitectura multimodal con encoder Pixtral. La cuantizacion aplica ExLlamaV3 v1.7.5 con MCKP por experto a 1,66 bits por peso en las capas MoE enrutadas, junto con QAD (quantization-aware distillation) con backbone BF16 y una re-cuantizacion posterior a 5,0 bpw para capas densas y lm_head.

El objetivo declarado es servir el modelo completo en una unica RTX 3090 de 24 GiB (receta "TP1"), manteniendo contexto nativo de 1M tokens, decodificacion especulativa MTP-3 y la torre de vision. Es relevante porque demuestra cuantizacion MoE agresiva de 1,66 bpw con receptividad de probabilidad del 97% en KLD frente a BF16 en contexto largo de 8K, con resultados verificados en tareas de razonamiento, generacion de codigo y consistencia de ledger a 48K y 136K tokens.

Arquitectura, tamano y contexto estan disponibles en la model card: modelos MoE hibridos de 95,2B totales y 6,7B activos, contexto nativo de 1M, licencia mistral-5-ecosystem-open-weight-license y pesos en formato exllamav3 (safetensors con code custom).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido multimodal (encoder de vision Pixtral conservado, head MTP-3) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (MoE con 14.336 expertos enrutados: 28 capas MoE x 512 expertos) |
| Longitud de contexto | 1M tokens nativos (188.416 KV en VRAM + 811.584 KV en host RAM en la receta de referencia) |
| Tipos de cuantizacion | ExLlamaV3 v1.7.5 PTQ + QAD BF16 backbone (1,66 bpw MoE enrutado; 5,0 bpw densas; 5,0 bpw lm_head; 2,0 bpw MTP-3; 6,0 bpw vision tower; 16,0 bpw BF16 embed_tokens) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" ) |
| Formato de pesos | safetensors con custom_code (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un MoE hibrido multimodal de 95,2B parametros totales con 6,7B activos: 28 capas MoE con 512 expertos por capa (14.336 expertos enrutados), y dispone de encoder de vision Pixtral, head de decodificacion especulativa MTP-3 y embeddings en BF16. El maestro de la cuantizacion es la variante MXFP4 publicada por mrfakename, lo que permite trabajar con referencia de alta precision para la destilacion.

La cuantizacion de WynnD se realizo con ExLlamaV3 v1.7.5 PTQ con MCKP global por experto (modo mul1, Hessianos ponderados por afinidad con -mae 0.01 y guardia monotona refit_scales con max_scale_ratio=8.0), seguida de QAD de 1,0 epoca con backbone BF16 (20,97M tokens reales, 316 pasos, 0 skips) y una re-cuantizacion post-QAD a 5,0/5,0 bpw de capas densas y lm_head calculada con Hessianos FP64 sobre 64 secuencias. Los embed_tokens permanecen en BF16 sin perdida (16 bpw) y se sirven desde RAM del host. La head MTP-3 se conserva a 2,0 bpw y la torre de vision a 6,0 bpw.

## Capacidades

- Generacion de texto, razonamiento y codigo, con trazas de razonamiento y modo de respuesta extendida verificadas en LiveCodeBench y GPQA Diamond.
- Vision entrada de imagen mas texto (image-text-to-text) mediante el encoder Pixtral conservado.
- Decodificacion especulativa MTP-3 para reducir latencia de generacion.
- Ventana de contexto de 1M tokens con atencion de cache repartida entre VRAM y host.
- Multilingue en 10 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh.
- Conversacional multi-turno con procesamiento de contexto largo (verificado a 48K caracteres y 136K tokens).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Comportamiento de agente multi-paso: no disponible de forma explicita, aunque se verifican cadenas de 6 saltos en el caso Estonia.

## Casos de uso

- Generacion de codigo en produccion: LiveCodeBench-60 a 64K con 86,7% de acierto (65,1% Hard, 95,8% Medium) permite usar el modelo para resolver problemas reales de codigo en contextos extensos con 52/60 en la receta de referencia.
- Razonamiento cientifico y tecnico: GPQA Diamond con 86,87% (172/198, IC 95% 81,5-90,9%) con trazas de razonamiento mas cortas (-10% tokens promedio frente a la version V5).
- Analisis de documentos grandes de negocio: LAVD (48K caracteres, consistencia de ledger) con 10/10 respuestas exactas y 15.513 tokens promedio demuestra utilidad para auditoria, conciliacion y extraccion de tablas largas.
- Asistentes conversacionales con memoria extendida: 1M de contexto nativo permite atender conversaciones con historial completo sin truncar, con TTFT en cache de 0,067 s y 144,3 tok/s en decodificacion caliente.
- Procesamiento multimodal de imagenes: encoder Pixtral conservado permite extraer informacion de capturas, facturas o diagramas junto al texto en el mismo flujo de generacion.
- Consultas de cadena de tres a seis saltos: el caso Estonia (cadena de 6 saltos a ~136K tokens) obtuvo 30/30 (100% PASS) con 1.496 tokens promedio, adecuado para investigacion documental con memoria.
- Cuantizacion de referencia y validacion de tecnicas: la telemetria QAD publica y las metricas KLD a 8K/4K permiten a investigadores validar cuantizacion extremadamente baja con FP64.

## Benchmarks y rendimiento

| Prueba | Valor V6 (1,66 bpw-QAD) | Referencia V5 (1,78 bpw-QAD) | Notas |
|---|---|---|---|
| KLD Asst 8K (FP64) | 0,03012 nats (97,03% retencion, 94,68% Top-1) | 0,03543 nats (93,98%) | -15,0% frente a V5 |
| KLD Hard-Token 8K | 0,08611 (81,25% Top-1) | 0,10363 (78,58%) | -16,9% |
| KLD Todos los tokens 8K | 0,10138 nats (p99 1,824) | 0,12220 nats (p99 2,062) | -17,0% |
| KLD Asst 4K-8K | 0,02349 nats (97,68%) | no disponible | code 0,01964; reasoning 0,02127 |
| LiveCodeBench-60 (64K, C=2) | 52/60 (86,7%) | 49/60 (81,7%) | Hard 80,6%; Medium 95,8% |
| GPQA Diamond (198, C=2) | 86,87% (172/198) | 90,91% (180/198) | McNemar p=0,0768; diferencia no significativa |
| Estonia (136K, 30 runs, C=2) | 30/30 (100,0%) | no disponible en la info | avg 1.496 tokens, 94,8 tok/s gen |
| LAVD (48K chars, 10 runs, C=2) | 10/10 (100,0% EXACT) | no disponible en la info | 15.513 tokens avg, 109,8 tok/s gen |

## Requisitos de hardware

- VRAM estimada en la receta de referencia: 21,04 GiB de开支 tronco en GPU (17,69 GiB ruteo MoE 1,66 bpw + 1,93 GiB densas 5,0 bpw + 0,47 GiB lm_head 5,0 bpw + 0,81 GiB MTP-3 + 0,14 GiB routers/indexers/norms) y 1,50 GiB de embed_tokens en RAM del host.
- Configuracion de referencia verificada en una unica RTX 3090 de 24 GiB (ga102-tp1): 21,68 GiB en GPU + 1,50 GiB en RAM mapeada; 188.416 KV en VRAM y 811.584 en RAM hasta completar 1M.
- Se recomienda GPU con al menos 22 GiB efectivos para el tronco MoE; RTX 3090 (24 GiB) es la idea central. No se detalla soporte en consumer GPU de menor VRAM.
- Despliegue: ExLlamaV3 (libreria nativa), con receta de inferencia documentada en hyperflare-ampere-ada-recipes PR #6. No hay informacion sobre vLLM, llama.cpp u Ollama para esta cuantizacion por ser excluyente exllamav3.
- Rendimiento verificado: 144,3 tok/s en decodificacion caliente con C=1; 2.080-2.272 tok/s en prefill frio hasta 145,6K tokens; TTFT en cache de 0,067 s.
- Tamano en disco del repositorio: 25,6 GB (modelo on-disk 23,73 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD (V6) | 95,2B totales / 6,7B activos | 1M | GPQA Diamond 86,87%; LiveCodeBench-60 86,7%; KLD Asst 8K 0,03012 | mistral-5-ecosystem-open-weight-license | Hugging Face (WynnD) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD | 95,2B / 6,7B activos | 1M (no detallado) | GPQA KLD 0,06611 (-15,4% vs V5) | licencia del modelo base | Hugging Face (WynnD) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD | 95,2B / 6,7B activos | no disponible | GPQA KLD 0,05855 (-25,1% vs V5), Physics 97,7% | licencia del modelo base | Hugging Face (WynnD) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | no disponible | referencia BF16 de los cuantizados | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |

## Limitaciones y advertencias

- La cuantizacion a 1,66 bpw en los expertos ruteados introduce perdida frente a BF16 y a la version V5: la ventaja en KLD es frente a V5, no frente al original en BF16, que no se compara en la ficha.
- En GPQA Diamond la version V6 obtiene 86,87% frente a 90,91% de V5; la model card lo atribuye a varianza estadistica (p=0,0768), pero en evaluaciones de una sola pasada los resultados pueden variar.
- La licencia es mistral-5-ecosystem-open-weight-license, con restricciones comerciales especificas que deben revisarse en LICENSE.md antes de uso en produccion.
- Al ser un formato exllamav3 con code custom, no es portable a otros motores de inferencia estandar sin re-convertir; la cuantizacion solo funciona con la libreria exllamav3.
- El contexto de 1M depende de repartir el cache KV en host RAM; la latencia y el throughput se degradan si la configuracion no replica el esquema de cache documentado.
- No hay informacion sobre datos de sesgo, seguridad o alucinacion especificos del modelo; los riesgos serian los del modelo base y no estan publicados en la informacion disponible.
- No hay datos sobre tool calling, function calling ni comportamiento de agente explicito en la informacion proporcionada.
- El tamano de parametros no ha sido verificado y no debe inferirse tamano de pesos ni VRAM a partir del recuento de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante V5: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Variante V7: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD
- Variante V8: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD
- Fuente de maestro MXFP4: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Perfil del autor: https://huggingface.co/WynnD
- Telemetria QAD: https://qad.wynndrahorad.com/nemochonk-v6/
- Receta de inferencia RTX 3090: https://github.com/local-inference-lab/hyperflare-ampere-ada-recipes/pull/6
- Licencia: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD/blob/main/LICENSE.md
