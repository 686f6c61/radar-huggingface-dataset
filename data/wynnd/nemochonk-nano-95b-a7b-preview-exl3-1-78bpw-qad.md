# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD es una cuantización de precisión mixta (1,78 bits por peso efectivos) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture-of-Experts híbrido de 95,2 mil millones de parámetros totales y 6,7 mil millones activos. La cuantización la firma el usuario WynnD y se distribuye en formato ExLlamaV3 (EXL3), con el objetivo declarado de ejecutar el modelo completo de 40 capas dentro de 24 GiB de VRAM en una única GPU de consumo.

El interés de esta ficha radica en el compromiso extremo entre tamaño y fidelidad: mediante una receta asimétrica por componente (4,0 bpw en atención y expertos compartidos, 1,5-2,0 bpw en los expertos enrutados del MoE) más un proceso de destilación cuantizada (QAD) de dos etapas con unos 28,1 millones de tokens reales, el autor reporta una retención de probabilidad del 96,47 % frente al profesor MXFP4 en tokens de asistente de contexto largo. Además, conserva la torre de visión Pixtral y la cabeza especulativa MTP-3, lo que permite decodificación especulativa y entrada de imagen en el mismo espacio de 24 GiB.

El modelo base es un MoE híbrido con 1.048.576 tokens de contexto nativo (1M), capacidades multilingües en diez idiomas y atención dispersa DSA, y se publica bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (8 capas de atención DSA + 32 capas recurrentes GDP) con torre de visión Pixtral y cabeza especulativa MTP-3 |
| Parametros totales | 95,2 mil millones (modelo base) |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; probado en vivo a 256K-512K en 24 GiB |
| Tipos de cuantizacion | EXL3 con precisión mixta: 4,0 bpw (atención, expertos compartidos, FFN denso, embeddings), 3,5 bpw (lm_head), 2,0 bpw (w2 en 22 capas, MTP-3), 1,5 bpw (w1 en 28 capas, w2 en 6 capas intermedias), 6,0 bpw (torre de visión); bitrate efectivo 1,78 bpw |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (EXL3), 3 shards principales + model-mtp.safetensors; tamaño en disco 22,6 GiB (repo 47,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts híbrido de 40 capas que combina 8 capas de atención DSA (atención dispersa, con `dsa_topk=2048` en las pruebas de contexto largo) y 32 capas recurrentes GDP, con 28 capas MoE en las que se enrutan expertos y se mantienen expertos compartidos. La cabeza especulativa MTP-3 se conserva a 2,0 bpw (0,81 GiB) y la torre de visión Pixtral a 6,0 bpw (1,19 GiB), fijada en RAM del host mediante `EXL3_VISION_PINNED=1`.

La cuantización se realizó con ExLlamaV3 v1.7.5 mediante PTQ con libro de códigos `mul1`, Hessianos de expertos ponderados por afinidad (`-mae 0.01`), guarda monotónica `refit_scales` y receta asimétrica, seguida de una etapa de QAD (Quantization-Aware Distillation) de solo escalas a 4K con aproximadamente 28,1 millones de tokens reales. El profesor fue la versión MXFP4 nativa del modelo. Los embeddings se transmiten desde la caché de páginas del sistema operativo (`EXL3_EMBED_STREAM=1`) para no ocupar VRAM.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text) gracias a la torre de visión Pixtral conservada.
- Razonamiento de múltiples pasos y cadenas largas de dependencias: el autor reporta 30/30 aciertos en una cadena de 6 saltos de ~136K tokens.
- Generación de código y uso de herramientas: la evaluación de 4 dominios incluye `code`, `reasoning`, `tool_use` y `prose`, con KLD de 0,02937 en código y 0,06588 en tool_use.
- Soporte multilingüe en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificación especulativa mediante la cabeza MTP-3 preservada, ejecutable en GPU o en CPU (`draft_moe_cpu_offload=1`).
- Contexto largo nativo de 1M tokens con atención dispersa DSA y caché KV cuantizada (k_bits=4, v_bits=4).
- Consistencia sobre documentos extensos: 10/10 EXACT en la prueba LAVD de 48K caracteres.

## Casos de uso

- Asistente local de contexto largo en una sola RTX 3090: con 256K-512K tokens de ventana y 95-108 tok/s de decodificación, permite cargar repositorios, expedientes o libros completos y mantener conversaciones multi-turno sin truncar el contexto.
- Análisis de documentos con imágenes: la torre Pixtral a 6,0 bpw permite procesar capturas, diagramas o páginas escaneadas junto con texto en el mismo modelo, útil para extracción de datos de informes técnicos.
- Agente de uso de herramientas en local: el dominio `tool_use` mantiene un 90,71 % de acuerdo Top-1 con el profesor, suficiente para pipelines de function calling en entornos con requisitos de privacidad donde no se puede usar API en la nube.
- Razonamiento científico asistido: con 90,91 % en GPQA Diamond (180/198), el modelo es adecuado para borradores de respuesta en biología, química y física que luego revisa un especialista.
- Generación y revisión de código en producción: el KLD de 0,02937 en código (93,92 % Top-1) lo hace viable para autocompletado, revisión de PR y generación de tests integrados en pipelines de CI/CD locales.
- Auditoría de consistencia sobre registros extensos: la prueba LAVD de 48K caracteres con 10/10 EXACT apunta a casos de conciliación de libros contables, verificación de contratos o control de coherencia en documentación normativa.
- Despliegue en estaciones de trabajo con una única GPU de 24 GiB: al caber el modelo principal completo en VRAM, se evita el offload a RAM y se mantienen latencias de carga de 9-12 segundos.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 90,91 % (180/198) | Biología 84,2 %, Química 89,2 %, Física 94,2 % |
| Estonia (cadena de 6 saltos, ~136K tokens) | 30/30 PASS (100 %) | 30 ejecuciones |
| LAVD (consistencia de registro, 48K caracteres) | 10/10 EXACT (100 %) | 10 ejecuciones |
| KLD de asistente en contexto largo 8K | 0,03594 nats | 96,47 % retención de probabilidad, 93,80 % Top-1; 89.904 tokens reservados |
| KLD de cola de asistente 4K-8K (dsa_topk=2048) | 0,02836 nats | 97,20 % retención; respuesta final 0,01334 nats (98,68 %) |
| KLD de asistente 1K en 4 dominios | 0,05113 (equiponderado) / 0,04237 (ponderado por tokens) | 92,72 % Top-1; code 0,02937, reasoning 0,05813, tool_use 0,06588 |
| KLD WikiText-2 PTQ (referencia) | 0,09536 nats | El QAD reduce un 62,3 % frente a esta referencia |

Rendimiento en vivo en una RTX 3090 (24 GiB, pool CUDA utilizable de 23,55 GiB, Ryzen 7 5800X, 60 GiB DDR4, exllamav3 1.7.5):

| Configuración | Contexto | MTP-3 | VRAM en nvidia-smi | Tiempo de carga | Velocidad |
|---|---:|---|---:|---:|---:|
| 100 % VRAM + MTP-3 en GPU | 256K | GPU | 23,19 GiB | 9,8 s | 107,9 tok/s |
| Modelo principal 100 % VRAM + MTP-3 en CPU | 512K | CPU (0,75 GiB RAM) | 22,95 GiB | 12,4 s | 95,9 tok/s |
| 100 % VRAM sin MTP-3 | 512K | Desactivado | 22,76 GiB | 9,1 s | 95,0 tok/s |

El autor reporta además 2.616-2.770 tok/s en prefill en frío hasta 128K y 194,7 tok/s de decodificación a 1M de contexto mediante el núcleo Flare ga102.

## Requisitos de hardware

- VRAM: el modelo principal completo ocupa entre 22,76 y 23,19 GiB según la configuración de MTP-3; el tamaño en disco es de 22,6 GiB.
- GPU objetivo: NVIDIA RTX 3090 (sm_86) y RTX 4090 (sm_89), con compatibilidad declarada desde Ampere sm_86 hasta Blackwell sm_120.
- Cabe en GPU de consumo de 24 GiB; no se proporcionan datos para GPUs de 16 GiB o menos.
- Despliegue: ExLlamaV3 >= 1.7.5 (librería exllamav3); puede requerir fijar `tokenizers<1.0`.
- Variables de entorno relevantes: `EXL3_VISION_PINNED=1`, `EXL3_EMBED_STREAM=1`, `EXL3_SPARSE_KV_SYSMEM=1`, `EXL3_QSA_HOT_TOKENS=0`, `draft_moe_cpu_offload=1`.
- Caché KV cuantizada a 4 bits en clave y valor (`CacheLayer_quant(k_bits=4, v_bits=4)`).
- Latencia y throughput: 107,9 tok/s a 256K con MTP-3 en GPU; 95,9 tok/s a 512K con MTP-3 en CPU; 95,0 tok/s a 512K sin MTP-3; carga en 9,1-12,4 s.
- RAM del sistema: el autor usó 60 GiB DDR4; la torre de visión y, opcionalmente, la cabeza MTP-3 residen en RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD | 95,2B totales / 6,7B activos | 1M | GPQA Diamond 90,91 %; 107,9 tok/s a 256K en RTX 3090 | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato EXL3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M | No disponible en la información proporcionada | Mistral 5 Ecosystem Open-Weight | Hugging Face, pesos completos |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF (MXFP4) | 95,2B totales / 6,7B activos | 1M | Profesor de referencia; métricas propias no disponibles | No disponible | Hugging Face, MXFP4 |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_2.12bpw) | 95,2B totales / 6,7B activos | 1M | No disponible; origen de la cabeza MTP-3 transplantada | No disponible | Hugging Face, EXL3 |

La comparativa se limita a variantes del mismo modelo base, ya que no se han proporcionado datos de modelos de otras familias con los que contrastar.

## Limitaciones y advertencias

- La cuantización a 1,78 bpw introduce pérdida de fidelidad: el KLD medio de 0,05113 nats en 4 dominios implica un 92,72 % de acuerdo Top-1 con el profesor, por lo que no es equivalente al modelo sin cuantizar.
- El dominio `tool_use` es el peor preservado (KLD 0,06588, 90,71 % Top-1), lo que puede traducirse en errores en llamadas a herramientas en producción.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar.
- La cuantización requiere ExLlamaV3 >= 1.7.5 y GPUs NVIDIA desde sm_86; no hay soporte declarado para llama.cpp, Ollama, TGI ni aceleradores AMD.
- El contexto de 1M tokens solo se ha probado en vivo hasta 512K en 24 GiB; los resultados a 1M proceden del núcleo Flare ga102, no de la configuración estándar.
- El modelo base es una versión "Preview", lo que implica que puede cambiar y que las capacidades finales no están garantizadas.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El tamaño de parámetros del recuento de Hugging Face no está verificado; las cifras de 95,2B/6,7B provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión MXFP4 (profesor): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Cuantización EXL3 de turboderp (origen del MTP-3): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Núcleo Flare ga102: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102
- Perfil del autor: https://huggingface.co/WynnD
- Licencia: LICENSE.md en el repositorio del modelo
