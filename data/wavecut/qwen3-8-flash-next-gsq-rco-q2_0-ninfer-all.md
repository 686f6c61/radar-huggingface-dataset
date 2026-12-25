# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all

## Resumen

WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all es un artefacto cuantizado del modelo Qwen3.8-Flash-Next de ISTA-DASLab, empaquetado específicamente para el motor de inferencia NInfer-all (un fork de NInfer mantenido por WaveCut). El modelo subyacente es un mixture of experts (MoE) de 125.000 millones de parámetros totales con aproximadamente 6.000 millones de parámetros activos por token, compuesto por 48 capas con 512 expertos enrutados cada una, de los cuales se activan 10 por token.

El artefacto usa cuantización mixta GGUF con una media de 2,40 bits por peso sobre los pesos del transformer, combinando tipos Q2_0, Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, IQ4_XS e IQ4_NL según el tensor. La variante Q2_0 está optimizada para velocidad al evitar formatos de tabla de búsqueda (lookup tables). Incluye bloque MTP y el drafter DFlash2 de incoai para decodificación especulativa, además de un vision tower en BF16 que habilita el pipeline image-text-to-text.

Su relevancia radica en que permite ejecutar un MoE de 125B activando solo ~6B parámetros con un peso de 2,40 bits, orientado a GPU de consumo y workstation (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000). No obstante, depende estrictamente de NInfer-all: las builds estándar de NInfer rechazan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con capas híbridas: 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (~6B), 10 de 512 expertos enrutados activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0, Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, IQ4_XS, IQ4_NL (media de 2,40 bits por peso); BF16/FP32 en router y controles; Q8_0 en proyecciones hyper-connection |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (motor NInfer v3; copia los bloques ggml byte a byte) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 48 capas con 512 expertos enrutados por capa, 10 activos por token, y un total de 125B parámetros de los que ~6B se activan en cada paso. La composición de capas es híbrida: 36 capas de Gated DeltaNet (atención lineal recurrente) y 12 capas de atención dispersa denominadas QSA. Incorpora además un bloque MTP (multi-token prediction) y un drafter DFlash2 de incoai para decodificación especulativa.

La cuantización GSQ-RCO de ISTA-DASLab mantiene cada tensor con su tipo ggml asignado (los bancos de gate, up y down de los expertos enrutados van en Q2_0, con layout expert-major para que cada experto sea un rango contiguo de bytes). Las proyecciones hyper-connection se recuantizan de BF16 a Q8_0, mientras que router, normas, convoluciones y controles GDN (`A_log`, `dt_bias`) se conservan en BF16/FP32. El vision tower es el de Qwen3.5/3.6, con 27 bloques de anchura 1152 y fusión de parches 2x2 sobre la dimensión del modelo de texto (2560), en BF16 (0,9 GB). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text), con soporte de preprocesado de imagen y vídeo según la configuración del checkpoint.
- Razonamiento y generación de código: no hay detalles específicos publicados en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está informado.
- Decodificación especulativa con DFlash2 (drafter incluido) y bloque MTP.
- Salida estructurada y reutilización de prefijo de prompt (prefijo caching) soportadas por el servidor NInfer.
- Hasta 64 peticiones concurrentes en el servidor NInfer.
- Componente `ngram` referenciado: la tabla n-gram se publica por separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all).

## Casos de uso

- Servicio multimodal de imagen y texto en local: el modelo recibe imágenes y texto y devuelve descripciones o respuestas; con cuantización de 2,40 bits por peso cabe en GPU de 24 GB (RTX 3090/4090), lo que permite un portátil/workstation de inferencia sin depender de la nube.
- Generación de descripciones y etiquetado de catálogos de imágenes: integrado como servidor NInfer con reutilización de prefijo y hasta 64 peticiones concurrentes, adecuado para procesar lotes de imágenes de forma sostenida en una estación de trabajo.
- Asistente de código y razonamiento en IDE: un MoE de ~6B activos se comporta como un modelo de 6B en coste por token, permitiendo ejecución interactiva en consumer GPU con la latencia de decodificación especulativa de DFlash2.
- Prototipado de agentes con salida estructurada: NInfer ofrece salida estructurada, útil para integrar el modelo en pipelines de automatización que requieren respuestas en JSON o formatos definidos.
- Análisis de documentos con imágenes (capturas, escaneos, diagramas): combinando el vision tower BF16 con el modelo de texto de 125B (6B activos) para extraer información y responder preguntas sobre contenido visual.
- Investigación en cuantización extrema: el artefacto sirve como referencia reproducible para evaluar el impacto de 2,40 bits por peso en un MoE de 125B con capas híbridas Gated DeltaNet/QSA, manteniendo los bloques ggml originales byte a byte.
- Evaluación de decodificación especulativa: el drafter DFlash2 y el bloque MTP permiten medir el speedup real del muestreo especulativo en un MoE con expertos en host o en dispositivo (releases posteriores al 2026-12-24.5 soportan expertos 100% en memoria de dispositivo para una petición).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 41,0 GB (incluye el vision tower BF16 de 0,9 GB y el bloque MTP/DFlash2). El peso del transformer es de 2,40 bits por peso, lo que reduce sensiblemente el espacio frente a un 4-bit o BF16.
- GPU objetivo declaradas en las etiquetas y la model card: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- VRAM estimada: no disponible como cifra publicada; por el tamaño del repo (41,0 GB) el conjunto completo excede 24 GB si se carga íntegro, aunque el motor despacha expertos en host por defecto. Para implicación completa en 24 GB sería necesario descargar parte de los expertos a memoria del sistema.
- Compatibilidad con consumer GPU: sí, en GPU de 24 GB o más con expertos parcialmente en host; las releases posteriores al 2026-12-24.5 de NInfer permiten cargar todos los expertos en memoria de dispositivo para una sola petición (en GPU de mayor capacidad).
- Despliegue: exclusivamente en NInfer-all (rama `master`, build posterior al commit 5395ec30b). Imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Las builds estándar de NInfer no cargan estos ficheros.
- Características de servidor: hasta 64 peticiones concurrentes, reutilización de prefijo, salida estructurada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all | 125B totales, ~6B activos | no disponible | Qwen Community License 1.0 | Hugging Face, motor NInfer-all | Cuantización mixta 2,40 bpp; dependiente de NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (modelo base) | 125B totales, ~6B activos | no disponible | Qwen Community License 1.0 | Hugging Face | Artefacto GGUF original de ISTA-DASLab; mismos pesos |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face | Tabla n-gram auxiliar referenciada por el componente `ngram` |

Otras alternativas de la misma categoría (MoE de ~100B con ~6B activos) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Restricción de motor: el artefacto solo funciona en NInfer-all (rama `master`). Las builds oficiales de NInfer rechazan estos ficheros. Requiere compilar `master` desde el commit 5395ec30b o usar la imagen Docker indicada.
- Formato propietario: no es GGUF estándar consumible por llama.cpp/Ollama; los bloques ggml se conservan byte a byte pero el contenedor y el formato `gguf_*` son específicos de la línea NInfer-all.
- Cuantización extrema: 2,40 bits por peso con Q2_0 en los expertos enrutados puede degradar de forma notable la calidad frente al checkpoint original BF16. No hay benchmarks publicados que cuantifiquen la pérdida.
- Licencia Qwen Community License 1.0: verificar las condiciones de uso comercial (hay cláusulas de umbral y requisitos de atribución); no es una licencia permisiva tipo Apache 2.0.
- Idiomas: el campo de idiomas no está informado; se debe validar el rendimiento en castellano antes de uso en producción.
- Contexto: longitud de contexto no disponible; validar la ventana real antes de decidir usos con prompts largos.
- Salida estructurada y 64 peticiones concurrentes son capacidades del servidor NInfer; requieren configuración adecuada.
- Riesgo de alucinación: no se han publicado evaluaciones de robustez ni tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Madurez: el autor pide financiación y el proyecto (NInfer-all) depende de un fork personal; valorar el riesgo de mantenimiento a largo plazo.
- Componente `ngram`: la tabla se publica por separado; sin descargarla, el componente `ngram` no estará disponible.

## Enlaces

- [WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all)
- [ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (modelo base)](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all)
- [NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [NInfer-all releases](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Commit 5395ec30b](https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d)
- [Commit 57395b20b (tabla n-gram)](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ff)
- [NInfer (upstream)](https://github.com/Neroued/ninfer)
- [arXiv:2604.18556](https://arxiv.org/abs/2604.18556)
- [arXiv:2605.00649](https://arxiv.org/abs/2605.00649)
