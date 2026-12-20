# Xylolabs/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es una cuantización en formato GGUF del modelo Ling-3.2-flash (inclusionAI), publicada por Xylolabs para su uso con llama.cpp a partir de la versión "abliterated" de hletrd. El modelo subyacente es un mixture-of-experts multimodal nativo de 560.000 millones de parámetros totales y 25.000 millones activos por token, con una ventana de contexto de 1 millón de tokens y soporte de entrada de texto, imagen y vídeo.

La relevancia de esta publicación reside en que ofrece pesos Q8_0 (8,51 bits por peso, 599,64 GB repartidos en 14 ficheros) junto con sidecars de Multi-Token Prediction de la capa 72 para decodificación especulativa en llama.cpp (b13072+). El modelo base destaca en tareas de ingeniería multi-paso sobre repositorios (72,1% en DeepSWE), extracción de documentos (92,1 en OmniDocBench 1.5) y flujos agénticos con ficheros profesionales. La licencia es MIT, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida lineal (63 capas KDA + 9 Gated MLA, proporción 7:1) |
| Parametros totales | 563.946.483.520 (metadatos del Hub); 560B según model card |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | Q8_0 (referencia completa, 14 particiones); sidecars MTP en Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos de arquitectura del modelo base: 4 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 64 cabezas de atención, tamaño oculto 4096, tamaño intermedio de experto 1280 y tamaño intermedio denso 10240.

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura MoE híbrida que combina 63 capas de atención lineal KDA (Kernelized/Key-value Decoupled Attention) con 9 capas de Gated MLA (Multi-head Latent Attention), en una proporción 7:1, más 4 capas densas. El enrutamiento de expertos activa 8 de 512 expertos enrutados por token, además de 1 experto compartido, lo que da lugar a 25B parámetros activos sobre un total de 560B. Es un modelo multimodal nativo que acepta texto, imagen y vídeo con una ventana de contexto de 1M tokens.

La versión publicada aquí es una cuantización Q8_0 de la variante "abliterated" (hletrd/Ling-3.2-flash-Uncensored), que elimina las direcciones de rechazo del modelo original. La cuantización se realizó con llama.cpp y se acompaña de sidecars de Multi-Token Prediction de la capa 72 (`--spec-type draft-mtp`) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento multi-paso y resolución de tareas de ingeniería sobre bases de código existentes (72,1% en DeepSWE).
- Capacidades agénticas: ejecución de flujos de trabajo en terminal (Terminal-Bench-Science 0.1) y transformación de ficheros fuente en hojas de cálculo, presentaciones y memorandos (AA-Briefcase v1.1, Elo 1.534).
- Procesamiento de documentos profesionales largos (GDP.pdf, tasa all-pass del 24,8%) y extracción de texto, tablas y fórmulas (OmniDocBench 1.5: 92,1).
- Entrada multimodal nativa: texto, imagen y vídeo.
- Decodificación especulativa mediante MTP de capa 72 con tasa de aceptación del 59,0%.
- Variante "uncensored/abliterated": sin direcciones de rechazo, lo que reduce las negativas a peticiones (0/20 en la prueba de rechazo reportada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de ingeniería de software: el modelo resuelve el 72,1% de tareas multi-paso en repositorios existentes (DeepSWE), por lo que es adecuado para pipelines de parcheo automático, revisión de código y resolución de issues en CI/CD.
- Automatización de flujos científicos en terminal: con un 19,1% de éxito en Terminal-Bench-Science 0.1, puede orquestar comandos y scripts en entornos de análisis reproducibles.
- Extracción estructurada de documentos: su puntuación de 92,1 en OmniDocBench 1.5 lo hace apto para convertir PDFs, tablas y fórmulas en datos estructurados en pipelines de digitalización.
- Generación de entregables profesionales: con Elo 1.534 en AA-Briefcase v1.1, puede transformar ficheros fuente en hojas de cálculo, presentaciones y memorandos dentro de un agente.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o expedientes completos sin troceado, manteniendo coherencia entre secciones.
- Asistente conversacional sin filtros de rechazo: la variante abliterated es útil en investigación sobre comportamiento de modelos, evaluación de sesgos y aplicaciones donde las negativas del modelo base resultan un obstáculo (con las advertencias legales correspondientes).
- Inferencia en servidor con decodificación especulativa: el sidecar MTP Q4_K_M (6,20 GB) eleva el throughput de 11,00 a 12,28 tok/s (1,12x) en una H200, útil para despliegues con llama-server.

## Benchmarks y rendimiento

Resultados del modelo base Ling-3.2-flash reportados en la model card:

| Benchmark | Ling-3.2-flash | Referencia |
|---|---|---|
| DeepSWE | 72,1% | Ling-3.1-flash-1019: 59,7% |
| Terminal-Bench-Science 0.1 | 19,1% | Ling-3.1-flash-1019: 4,3% |
| Artificial Analysis Intelligence Index v5.0.2 | 33 | Ling-3.1-flash-1019: 30 |
| GDP.pdf (all-pass) | 24,8% | Ling-3.1-flash-1019: 12,6% |
| OmniDocBench 1.5 | 92,1 | el más alto de 7 modelos comparados |
| AA-Briefcase v1.1 (Elo) | 1.534 | GLM-5.3-Flash (max effort): 1.448 |

Métricas de la cuantización Q8_0 frente a FP8 upstream (WikiText-2 80x512 / texto held-out 40x512 / chat 40x512):

| Metrica | Valor |
|---|---|
| KL WikiText-2 | 0,1216 |
| KL held-out | 0,0943 |
| KL chat | 0,5710 |
| Top-1 agreement | 87,46% |
| Answers | 6/7 |
| Refusal (20) | 0/20 |

Rendimiento de decodificación especulativa en una NVIDIA H200 (`-ngl 99 -ot 'exps=CPU' --spec-draft-ngl 99 --spec-draft-n-max 3`):

| Sidecar | Tamano | Tasa de aceptacion | Decode (tok/s) |
|---|---:|---:|---|
| mtp Q4_K_M | 6,20 GB | 59,0% | 1,12x (11,00 -> 12,28) |
| mtp Q8_0 | 10,07 GB | 59,0% | 0,89x (11,00 -> 9,81) |

## Requisitos de hardware

- VRAM estimada: el peso Q8_0 ocupa 599,64 GB en disco; la model card indica que requiere un host de 640 GB o más, con las capas no-expertas en una GPU de 24 GB o superior y los expertos enrutados en RAM del host (`-ot 'exps=CPU'`).
- GPU recomendadas: NVIDIA H200 para las pruebas reportadas; cualquier GPU con 24 GB o más para las capas no-expertas.
- No cabe en GPU de consumo como unidad completa; solo es viable con offload masivo de expertos a RAM del sistema.
- Opciones de despliegue: llama.cpp (b13072 o superior) mediante `llama-cli` y `llama-server`; los tags incluyen `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo API.
- Throughput estimado: 11,00 tok/s en H200 sin MTP; 12,28 tok/s con MTP Q4_K_M y 9,81 tok/s con MTP Q8_0.
- Los 14 ficheros de `Q8_0/` deben mantenerse juntos; las métricas por partición y checksums están en BENCHMARKS.md, accuracy-by-size.csv y MANIFEST.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-GGUF (este) | 560B totales / 25B activos | 1M | MIT | Cuantización Q8_0 abliterated, llama.cpp |
| inclusionAI/Ling-3.2-flash | 560B totales / 25B activos | 1M | MIT | Modelo base original, FP8 |
| Ling-3.1-flash-1019 | no disponible | no disponible | no disponible | Predecesor: DeepSWE 59,7%, AA Index 30 |
| GLM-5.3-Flash (max effort) | no disponible | no disponible | no disponible | AA-Briefcase Elo 1.448 |

No se dispone de datos de benchmarks de la cuantización frente a otros modelos de la misma categoría más allá de las comparaciones del modelo base recogidas arriba.

## Limitaciones y advertencias

- La variante "abliterated/uncensored" elimina los mecanismos de rechazo del modelo original (0/20 en la prueba de rechazo), lo que implica mayor riesgo de generar contenido inapropiado o dañino y responsabilidad legal sobre el uso.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- La cuantización Q8_0 introduce una deriva medible frente a FP8 (KL de 0,5710 en chat y Top-1 agreement del 87,46%), lo que puede degradar tareas sensibles a la precisión.
- Los idiomas soportados no están documentados; no se garantiza calidad multilingüe fuera de los idiomas del entrenamiento original.
- Requisitos de hardware extremos (host de 640 GB o más, GPU de 24 GB o más para capas no-expertas): no es desplegable en estaciones de trabajo convencionales.
- La licencia MIT se hereda del modelo upstream; conviene revisar LICENSE y NOTICE por si existen condiciones adicionales de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026: es una publicación muy reciente sin validación comunitaria.
- El sidecar MTP Q8_0 reduce el throughput (0,89x) frente a no usar decodificación especulativa; solo el Q4_K_M aporta ganancia.

## Enlaces

- https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF
- https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- https://huggingface.co/inclusionAI/Ling-3.2-flash
- https://huggingface.co/inclusionAI
- https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- https://computrix.ai/sg/models/modelservice-1793847516851001818
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
