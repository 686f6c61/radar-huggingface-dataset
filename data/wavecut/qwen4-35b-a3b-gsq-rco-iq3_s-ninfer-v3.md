# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, con aproximadamente 3.000 millones de parametros activos por token. La ficha que nos ocupa, sin embargo, no es el modelo original, sino un artefacto de cuantizacion en formato propietario NInfer v3 creado por el usuario WaveCut a partir del GGUF IQ3_S publicado por ISTA-DASLab (IST Austria). El artefacto empaqueta el modelo completo en un unico fichero de 16,48 GiB que incluye la torre de vision, el bloque MTP (multi-token prediction) y el cabezal de propuesta, y esta pensado para ejecutarse en una unica GPU consumer, concretamente una RTX 3090 segun las etiquetas del repositorio.

El modelo base emplea una arquitectura hibrida poco habitual: 40 capas compuestas por 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa mas un experto compartido, de los cuales se activan ocho por token. Incorpora ademas un embedding de n-gramas con hashing (PLE), una torre de vision para entrada image-text-to-text y un bloque MTP que permite decodificacion especulativa. La cuantizacion GSQ-RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano, con un promedio de 3,50 bits por peso.

La relevancia de este artefacto es fundamentalmente practica: permite ejecutar un MoE de 35B con capacidades multimodales y decodificacion especulativa en hardware de gama alta consumer, algo que los pesos originales en BF16 no permitirian. No obstante, requiere un motor especifico (NInfer-all, rama master del fork de iamwavecut) y una tabla de n-gramas externa, lo que limita su portabilidad frente a formatos estandar como GGUF en llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (8 de 256 expertos enrutados + 1 experto compartido por token) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de ejecucion; maximo nativo no disponible) |
| Tipos de cuantizacion | IQ3_S como receta global (3,50 bits por peso); por tensor: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3), no compatible con GGUF estandar |
| Tamano del artefacto | 17.693.411.072 bytes (16,48 GiB), fichero unico |
| Repositorio | 17,7 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B combina dos mecanismos de atencion en 40 capas: 30 capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en contextos largos, y 10 capas de atencion dispersa (QSA, probablemente "Qwen Sparse Attention") con indexador BF16. El componente MoE consta de 256 expertos enrutados por capa mas un experto compartido, con ocho expertos activos por token, lo que da los ~3B parametros activos. Adicionalmente incorpora un embedding de n-gramas con hashing (PLE, "n-gram projections") en BF16, una torre de vision (procedente de Unsloth, `mmproj-BF16.gguf`, 0,9 GB) y un bloque MTP (bloque 40 del GGUF original) con cabezal de propuesta para decodificacion especulativa.

Sobre el entrenamiento no se dispone de informacion en la documentacion proporcionada: no se indica el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable del artefacto es la cuantizacion GSQ-RCO: GSQ cuantiza cada tensor individualmente y RCO le asigna un tipo ggml bajo un presupuesto de tamano global. El artefacto NInfer conserva los bloques ggml byte a byte (excepto las matrices de hiper-conexion, recuantizadas a Q8_0) y el motor multiplica los bloques in situ. La tabla de n-gramas no se incluye en el fichero: se publica por separado y el motor la referencia por hash SHA-256.

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento (etiquetas think) segun la plantilla de chat del release.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida en el artefacto.
- Decodificacion especulativa mediante el bloque MTP: el motor genera dos tokens por ronda usando el cabezal de propuesta y verifica cada borrador con el cabezal completo.
- Soporte de contexto largo de hasta 32.768 tokens en la configuracion de ejemplo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la documentacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la documentacion disponible.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.

## Casos de uso

- Inferencia local en GPU consumer: el artefacto cabe en una RTX 3090 (24 GB) con todos los expertos y la torre de vision en VRAM, permitiendo ejecutar un MoE de 35B en hardware de escritorio sin servidores dedicados.
- Asistente multimodal de escritorio: la torre de vision integrada permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un flujo local sin enviar datos a la nube.
- Procesamiento de documentos largos: con 32.768 tokens de contexto, el modelo puede resumir contratos, articulos o informes extensos en una sola pasada, aprovechando la atencion lineal de las capas Gated DeltaNet para reducir el coste en contextos largos.
- Servicio de inferencia con decodificacion especulativa: el bloque MTP y el cabezal de propuesta permiten servir peticiones con dos tokens generados por ronda, mejorando el throughput en escenarios de un solo usuario o baja concurrencia.
- Despliegue con expertos en memoria host: la opcion `--expert-residency host` permite mantener los expertos en memoria paginada del host y cachear en GPU solo los mas usados, habilitando GPUs con menos VRAM a costa de latencia.
- Experimentacion en investigacion: al ser un artefacto abierto (Apache 2.0) con receta de cuantizacion documentada, sirve para estudiar el impacto de la cuantizacion mixta GSQ-RCO en modelos MoE hibridos con atencion lineal.
- Prototipado de aplicaciones de vision-lenguaje: la combinacion de torre de vision y contexto de 32K permite construir prototipos de analisis de imagenes con dialogo multi-turno sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,5 GB para el fichero de pesos; con overhead de contexto de 32.768 tokens y cache KV, se estima una huella total en torno a 20-22 GB, compatible con una RTX 3090 (24 GB) segun la etiqueta del repositorio.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo declarado; GPUs con mas VRAM (RTX 4090, A100, H100) permiten mayor contexto o concurrencia.
- Cabe en GPU consumer: si, en RTX 3090 con todos los expertos en VRAM; en GPUs con menos VRAM puede usarse `--expert-residency host` para mantener los expertos en memoria del host.
- Opciones de despliegue: exclusivamente NInfer-all (rama master del fork de iamwavecut, commit `bd95713857` o release 2026-12-06.2). El NInfer estandar rechaza este fichero. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la decodificacion especulativa con MTP genera dos tokens por ronda en modo de un solo request.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / motor | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | safetensors / transformers | no disponible |
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B | ~3B | no disponible | GGUF (3,50 bpw) / llama.cpp y derivados | Apache 2.0 |
| Este artefacto (WaveCut NInfer v3) | 35B | ~3B | 32.768 (configurado) | `.ninfer` / NInfer-all | Apache 2.0 |

La diferencia principal frente al GGUF de ISTA-DASLab es el formato y el motor: el GGUF puede ejecutarse en llama.cpp y ecosistema asociado, mientras que este artefacto requiere NInfer-all y una tabla de n-gramas externa. Frente al modelo original en BF16, la ventaja es el tamano (16,48 GiB frente a decenas de GB) y la posibilidad de ejecucion en una sola GPU consumer.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con NInfer-all (rama master del fork de iamwavecut); el NInfer estandar lo rechaza y no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Dependencia externa: la tabla de n-gramas se publica en un repositorio separado y debe descargarse aparte; sin ella el modelo no funciona correctamente.
- Cuantizacion agresiva: con 3,50 bits por peso promedio y tensores en IQ1_M e IQ2_XXS, es esperable cierta degradacion de calidad frente al modelo en BF16, especialmente en tareas sensibles a la precision.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Tool calling y agentes: no confirmados en la documentacion; verificar antes de usar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un motor de terceros cuyo mantenimiento y estabilidad no estan garantizados.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; artefacto reciente (diciembre de 2026) sin validacion comunitaria.
- Las matrices de hiper-conexion se recuantizan a Q8_0, lo que introduce una discrepancia respecto al GGUF original.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Tabla de n-gramas (Q8_0): https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- GGUF base de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (torre de vision): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit del motor: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release del motor: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Documentacion del modelo en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Paper GSQ (arXiv): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv): https://arxiv.org/abs/2605.00649
