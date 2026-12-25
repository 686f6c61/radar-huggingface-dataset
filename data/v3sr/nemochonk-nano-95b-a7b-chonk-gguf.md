# V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-chonk-GGUF es una cuantización en formato GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario V3sr el 18 de diciembre de 2026. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B de parámetros activos por token, según indica el sufijo A7B de su nomenclatura. Está pensado para generación de texto conversacional y compatible con endpoints.

El modelo base pertenece a un linaje híbrido con componente Nemo (familia de Mistral/NVIDIA) y capacidad multimodal: la model card indica que las capacidades de visión requieren añadir un projector `mmproj` separado, disponible en el repositorio de ggml-org. El peso total del repositorio es de 153,0 GB, con archivos cuantizados individuales que rondan los 45-53 GB.

Su relevancia actual radica en que permite ejecutar un MoE de 95B con solo 7B activos en GPUs de consumo (desde una RTX 3060 de 12 GB hasta una RTX 5090 de 32 GB) mediante offloading a RAM del host, con decodificación especulativa (MTP, Multi-Token Prediction) y volcado de sesión de n-gramas, lo que produce throughput de decodificación de hasta 623,40 tok/s en una RTX 5090. La descarga acumulada (122.364 descargas) y la fecha de actualización (25 de diciembre de 2026) indican una adopción reciente y activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer (no se detalla en la informacion proporcionada si es híbrida con SSM) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (según el sufijo A7B de la nomenclatura; no se especifica cifra exacta) |
| Longitud de contexto | No especificada en la model card; los benchmarks usan contextos de 8.192, 16.384 y 33.792 tokens |
| Tipos de cuantizacion | Q8_0-MXFP4, Q6_K-MXFP4, Q6K-F16p-DualBank-H128-IQ3_S-im256; además MTP Q3Kout-Q2Kexp y projector Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors del modelo base no publicados en este repo de cuantización) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95.192.439.439 parámetros con 7B activos por token. El sufijo "Nano" y "A7B" sugiere una variante de eficiencia de la familia Nemo/Chonk, y la existencia de un projector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` en el repo de ggml-org confirma capacidad de procesamiento de imagen (vision-language) cuando se añade dicho projector.

El número de tokens de entrenamiento, la composición del dataset así como el uso de RLHF, DPO u otras técnicas de alineación no se detallan en la model card. Como innovaciones técnicas destacables, la cuantización incluye un modelo auxiliar de Multi-Token Prediction (MTP) que permite decodificación especulativa (drafting), y una variante "DualBank-H128" que requiere la variable de entorno `CHONK_DUALBANK_ENABLE=1`. Están disponibles métricas de fidelidad de la cuantización: KLD medio de 0,00211 para Q8_0-MXFP4, 0,00475 para Q6_K-MXFP4 y 0,030447 para Q6K-F16p-DualBank-H128-IQ3_S-im256, todas medidas contra referencias BF16-MXFP4 o Q6_K-MXFP4.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: la model card reporta pruebas con tareas cortas de código y ediciones de código de 512 tokens.
- Edición de código: benchmarks de edición con coincidencia exacta de 512 tokens greedy en casos Code Edit 1 y Code Edit 2.
- Capacidades multimodales (visión): soportadas mediante el projector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` y los flags `--mmproj FILE --no-mmproj-offload`.
- Decodificación especulativa con Multi-Token Prediction (MTP) para acelerar la generación.
- Soporte de agentes: los tests descritos incluyen escenarios de ocho agentes con tasa de éxito 8/8 en ejecución paralela y serial.
- Concurrencia multi-petición: probado con hasta 32 peticiones concurrentes por lotes.
- Capacidades multilingües: no disponibles / no documentadas.
- Tool calling / function calling: no consta explícitamente; la model card no lo menciona.
- Etiquetas think: la model card no menciona el uso de etiquetas de razonamiento.

## Casos de uso

- Inferencia local de modelos MoE grandes en GPUs de consumo: el modelo puede ejecutarse en RTX 3060 12 GB o RTX 3090 24 GB con volcado selectivo a RAM (hasta 1,5-2 TB de RAM del host según los registros de la model card) y rendimientos de 14,94-218,53 tok/s en primer decode según la GPU, lo que permite servir un MoE de 95B sin infraestructura de datacenter.
- Generación de código en estaciones de trabajo: los benchmarks de edición de código (512 tokens greedy con coincidencia 512/512 en edit 1 y edit 2 en RTX 3090/4090/5090) muestran utilidad para tareas de edición de ficheros de código con ventanas de contexto de 8-16K.
- Asistentes conversacionales con contexto largo: los experimentos con contextos de 16.384 y hasta 33.792 tokens permiten gestionar conversaciones multi-turno con historial extenso.
- Servicio multi-cliente concurrente: con 32 peticiones simultáneas y contexto de 512/4.096 tokens por slot, el rendimiento agregado alcanza 733,5 tok/s (5090), 443,8 tok/s (4090) y 431,8 tok/s (3090), lo que permite atender peticiones cortas en entornos de desarrollo y pruebas.
- Orquestación de agentes paralelos: los tests con ocho agentes en paralelo y 8/8 PASS a 261,7 tok/s en una RTX 5090 encajan con workflows de automatización de tareas donde múltiples agentes ejecutan acciones concurrentes.
- Análisis multimodal de capturas o documentos escaneados: añadiendo el projector `mmproj`, el modelo puede combinarse con prompts de imagen (los detalles cualitativos de la modalidad vision no están documentados en la model card).
- Aplicaciones de edición asistida de código en producción: la combinación de MTP y edición con coincidencia exacta permite integrar el modelo en pipelines de revisión y corrección de ficheros, siempre que se cumplan los requisitos de VRAM y RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas internas de cuantización (KLD, PPL y coincidencia greedy) contra referencias; no se reportan MMLU, HumanEval, GSM8K ni otras suites estándar.

Datos cuantitativos de rendimiento reportados por el autor (no son benchmarks de calidad):

| Metrica | Valor |
|---|---|
| KLD medio, Q8_0-MXFP4 | 0,00211 (vs BF16-MXFP4) |
| KLD medio, Q6_K-MXFP4 | 0,00475 (vs BF16-MXFP4) |
| KLD medio, Q6K-F16p-DualBank-H128-IQ3_S-im256 | 0,030447 (vs Q6_K-MXFP4, 32 chunks WikiText-2) |
| WikiText-2, Q6_K-MXFP4 vs stock logits | 572 chunks (292.864 tokens), KLD 0,001809 ± 0,000025, PPL 6,6908 vs 6,6890, SameTopP 98,045% |
| Primer decode cold / warm, RTX 5090 | 218,53 / 623,40 tok/s |
| Primer decode cold / warm, RTX 4090 | 112,92 / 236,85 tok/s |
| Primer decode cold / warm, RTX 3090 | 102,64 / 216,71 tok/s |
| Primer decode cold / warm, RTX A4000 | 40,34 / 67,29 tok/s |
| Primer decode cold / warm, RTX 3060 | 14,94 / 28,11 tok/s |
| Prefill PP4K / PP32K, RTX 5090 | 2.879 / 3.852 tok/s |
| Agregado 32 peticiones, RTX 5090 / 4090 / 3090 | 733,5 / 443,8 / 431,8 tok/s (incluye prefill) |
| Ocho agentes paralelos vs serial, RTX 5090 | 6,9 s vs 16,2 s (2,33x, 261,7 tok/s) |

## Requisitos de hardware

- VRAM pico registrada por GPU (Linux CUDA, Q8_0-MXFP4, con MTP):
  - RTX 3060 12 GB: 10.019 MiB de VRAM con 251,73 GiB de RAM del host, contexto 8.192.
  - RTX A4000 16 GB: 12.967 MiB de VRAM con 2.003,89 GiB de RAM, contexto 16.384.
  - RTX 3090 24 GB: 21.672 MiB de VRAM con 125,66 GiB de RAM, contexto 16.384.
  - RTX 4090 24 GB: 21.626 MiB de VRAM con 503,51 GiB de RAM, contexto 16.384.
  - RTX 5090 32 GB: 30.100 MiB de VRAM con 123,47 GiB de RAM, contexto 16.384.
- GPU recomendadas: RTX 5090 (mejor rendimiento, hasta 623,40 tok/s en decode repetido), RTX 4090 o RTX 3090 (rendimiento intermedio), RTX A4000 (40,34 tok/s), RTX 3060 12 GB (14,94 tok/s).
- El modelo cabe en GPUs de consumo desde RTX 3060 12 GB, pero requiere mucha RAM del host (hasta ~2 TB en el caso de la A4000) porque los pesos residen parcialmente en memoria del sistema. La variante DualBank-H128 (42,38 GiB) necesita `CHONK_DUALBANK_ENABLE=1`.
- Opciones de despliegue: el autor provee `chonk.cpp` v2.0.0, un runtime propio basado en ggml con servidor, flags `-m`, `-md` (MTP), `-c` (contexto), `-np` (paralelismo de peticiones), `--mmproj` y `--no-mmproj-offload`. El formato GGUF también es compatible con el ecosistema ggml/llama.cpp; el projector de visión procede del repo ggml-org.
- Latencia y throughput: ver tabla de benchmarks. El primer decode (cold) en RTX 5090 es de 218,53 tok/s; con warmup y n_match=12 asciende a 623,40 tok/s. El prefill de 32K prompts alcanza 3.852 tok/s en la 5090.

## Comparativa con modelos similares

La model card incluye una comparación aislada con un modelo denominado "Qwen4-35B-A3B" (cuantización UD-IQ4_XS de Unsloth), pero no se dispone de comparación con alternativas de igual tamaño y contexto. Los datos disponibles son limitados:

| Modelo | Parametros | Contexto | Rendimiento destacado (RTX 3090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (esta ficha) | 95,19B totales, ~7B activos | Hasta 33.792 tokens en pruebas | 102,64 tok/s cold decode; 216,71 warm; KLD 0,00211 en Q8_0-MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (V3sr), 122.364 descargas |
| Qwen4-35B-A3B (según model card, cuantizacion UD-IQ4_XS) | No disponible en la informacion proporcionada | No disponible | 195,66 tok/s decode tras warmup en RTX 3090 (según datos del autor) | No disponible | Referencia cruzada en la model card |

No se dispone de comparación con alternativas de la misma categoría (MoE ~95B con ~7B activos) como Mixtral, Qwen-MoE o DeepSeek, por lo que esta sección queda incompleta.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card.
- Riesgo de alucinación: no evaluado explícitamente; las métricas publicadas son de cuantización (KLD/PPL) y no de calidad generativa.
- Limitación de idioma: los idiomas soportados no están especificados.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other" y no se detalla su texto en la model card (enlace a LICENSE.md); es necesario revisarla antes de uso comercial.
- En el benchmark de edición de código, los casos short 1 y short 2 no coincidieron en todas las GPUs (6/12 exact overall); las tareas cortas tienen más variabilidad de salida que las ediciones largas.
- El modelo no incluye projector multimodal: para visión debe descargarse aparte `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` y cargarlo con `--no-mmproj-offload`.
- Muy sensible a la infraestructura: requiere GPU con mucha memoria y, sobre todo, RAM del host muy abundante (hasta ~2 TB en los tests de la A4000); velocidades reportadas con `temp=0` y `cache_prompt=false` en Linux CUDA; Windows WDDM puede cambiar los ratios.
- La cuantización DualBank-H128 requiere una variable de entorno específica (`CHONK_DUALBANK_ENABLE=1`).
- El ejemplo de enjambre (`chonk_swarm_demo.py`) ejecuta código Python generado sin aislamiento; debe correrse en entornos desechables sin secretos.
- Los tests de agentes y concurrencia no están calificados en calidad (189/189 peticiones "ungraded"); el rendimiento agregado se mide incluyendo prefill.
- El modelo base es una "Preview", con el riesgo implícito que ello conlleva para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime chonk.cpp v2.0.0: https://github.com/V3sr/chonk.cpp/releases/tag/v2.0.0
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Benchmarks: https://github.com/V3sr/chonk.cpp/blob/main/docs/BENCHMARKS.md
- Ejemplo de enjambre de agentes: https://github.com/V3sr/chonk.cpp/blob/v2.0.0/examples/chonk_swarm_demo.py
- Projector de vision (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf
- Graficas referenciadas en la model card: `assets/card2_multigpu_nemochonk_dark.png`, `assets/card3_quality_and_vram_envelope_dark.png`, `assets/card4_multiuser_scaling_dark.png`, `assets/chonk_v2_5090_8agent_race_readme.gif`, `assets/social_preview_v2.png`
