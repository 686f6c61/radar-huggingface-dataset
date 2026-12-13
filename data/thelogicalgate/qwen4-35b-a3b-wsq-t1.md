# thelogicalgate/Qwen4-35B-A3B-WSQ-T1

## Resumen

Qwen4-35B-A3B-WSQ-T1 es una cuantización de tipo WSQ (tier T1) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario thelogicalgate para su ejecución en Macs con Apple Silicon mediante el runtime MLX-Serve. El modelo base es un transformer MoE multimodal (image-text-to-text) con licencia Apache-2.0, y esta variante comprime los bancos de expertos enrutados a 2,65 bits manteniendo capas densas, atención, cabezas MTP y el codificador visual en 8 bits o BF16.

El objetivo del empaquetado es doble: reducir el peso en disco a 29,5 GB y permitir que un modelo de clase 35B-A3B (con visión y decodificación especulativa nativa) quepa y funcione con fluidez en Macs de 24 GB de RAM unificada, con 17,4 GiB de RAM activa a 64K de contexto. Según la model card, retiene el 102,2 % de la calidad del MLX 8-bit de referencia y alcanza 146 tok/s de decodificación (182 tok/s con PLE en GPU) y 2.719 t/s de prefill a 16K en un M5 Max de 40 núcleos GPU.

La relevancia actual radica en que demuestra una vía práctica para servir modelos MoE multimodales de gran tamaño en hardware de consumo Apple, algo históricamente limitado por VRAM y por la falta de soporte de cuantizaciones extremas en los runtimes estándar. No obstante, requiere un plugin nativo cerrado (`wsq.dylib`) que debe instalarse manualmente, lo que introduce un caveat importante de seguridad y portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabezas MTP para decodificación especulativa; runtime MLX |
| Parametros totales | 7.276.276.491 (según safetensors del repo); el nombre comercial indica 35B-A3B, discrepancia no aclarada en la información disponible |
| Parametros activos | 3B (según nomenclatura A3B del modelo base); no confirmado en la model card |
| Longitud de contexto | 64K (medido en benchmarks de RAM activa); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | WSQ-T1: MoE enrutado a 2,65 bits, densas/atención/MTP a 8-bit g64, visión BF16, embeddings/routers/norms BF16, tabla n-gram 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere plugin `wsq.dylib` para decodificar los bancos MoE WSQ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que procesa entradas de imagen y texto y genera texto, con un codificador visual Qwen3-VL ViT en BF16 y una cabeza MTP (multi-token prediction) nativa de 8 bits para decodificación especulativa exacta en MLX-Serve. La variante WSQ-T1 no reentrena el modelo: aplica una cuantización por capas que preserva en alta precisión las partes sensibles (atención densa, GDN, expertos compartidos, `lm_head`, routers, norms y embeddings en BF16/8-bit) y comprime únicamente los 120 bancos de expertos enrutados a 2,65 bits, logrando 3,59 bits por peso efectivos en el tronco.

El empaquetado incluye además una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda, que actúa como mecanismo de predicción de tokens (PLE) y puede moverse a GPU con `--ple-gpu` para acelerar la decodificación. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en el modelo base; la model card solo describe el proceso de cuantización y el runtime.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta pares imagen-texto y produce respuestas textuales.
- Comprensión de imágenes mediante el codificador Qwen3-VL ViT en BF16 (desactivable con `--no-vision`).
- Decodificación especulativa nativa gracias a la cabeza MTP de 8 bits, que acelera la generación en MLX-Serve.
- Predicción de tokens asistida por tabla n-gram (PLE) mapeada en CPU o GPU.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia multimodal local en Mac: un desarrollador puede cargar el modelo en un Mac de 24 GB y consultar capturas de pantalla, diagramas o documentos escaneados junto con preguntas en lenguaje natural, aprovechando el codificador visual BF16 y los 64K de contexto.
- Prototipado de agentes con visión en Apple Silicon: el modelo sirve para validar pipelines image-text-to-text antes de migrar a infraestructura GPU, gracias a su integración con MLX-Serve y a la decodificación especulativa que reduce la latencia percibida.
- Generación de código asistida en local: con 182 tok/s en tareas de código usando PLE en GPU, es viable para autocompletado y revisión de parches en entornos de desarrollo sin conexión.
- Análisis de documentos largos con imágenes: los 64K de contexto permiten procesar informes con gráficos, tablas y texto en una sola pasada, útil para extracción de datos y resúmenes.
- Investigación en cuantización extrema: el empaquetado WSQ-T1 es un caso de estudio para medir la degradación de calidad de MoE a 2,65 bits frente a 8-bit, con métricas publicadas de retención (102,2 %).
- Demos y docencia en hardware de consumo: permite mostrar un modelo multimodal de clase 35B en un portátil Apple sin GPU dedicada, con un footprint de 29,5 GB en disco y 17,4 GiB de RAM activa.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite comparar throughput con y sin especulación en MLX-Serve sobre el mismo hardware.

## Benchmarks y rendimiento

La model card reporta métricas de calidad y velocidad del empaquetado, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Metrica | WSQ-T1 | WSQ-T0 | WSQ-T2 | Referencia MLX 8-bit |
|---|---|---|---|---|
| Calidad retenida (376 items) | 102,2 % (+2,1 pp) | 100,2 % (+0,2 pp) | 101,5 % (+1,4 pp) | 100 % (base) |
| Decodificación 1 slot | 146 tok/s (182 con GPU PLE) | 163 tok/s | 167 tok/s | no disponible |
| Prefill 16K | 2.719 t/s | 2.857 t/s | 2.893 t/s | no disponible |
| Tamano en disco | 29,5 GB | 27,4 GB | 31,5 GB | no disponible |
| RAM activa @ 64K | 17,4 GiB | 15,4 GiB | 19,1 GiB | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 17,4 GiB activos a 64K de contexto sin visión; 18,2 GiB con el codificador visual BF16 activo (+0,83 GiB).
- Hardware objetivo: Macs con Apple Silicon y 24 GB de RAM unificada o superior (T1 es el punto dulce calidad/RAM según el autor); T0 para 16–24 GB y T2 para 24–32 GB+.
- Cabe en GPU de consumo Apple: sí, en Macs de 24 GB; no está pensado para GPUs NVIDIA/AMD ni para CUDA.
- Opciones de despliegue: MLX-Serve v26.12.2 con el plugin nativo `wsq.dylib` instalado; no compatible con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido en M5 Max 40-GPU: 146 tok/s de decodificación (182 tok/s con PLE en GPU), 2.719 t/s de prefill a 16K.
- La tabla n-gram de 12,8 GB se mapea en CPU por defecto (0 VRAM GPU) y puede moverse a GPU con `--ple-gpu`, consumiendo RAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-T1 | 35B-A3B (7,28B en safetensors) | 64K | 102,2 % vs MLX 8-bit; 146 tok/s | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| Qwen4-35B-A3B-WSQ-T0 | 35B-A3B | 64K | 100,2 % vs MLX 8-bit; 163 tok/s | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| Qwen4-35B-A3B-WSQ-T2 | 35B-A3B | 64K | 101,5 % vs MLX 8-bit; 167 tok/s | Apache-2.0 | Hugging Face, requiere plugin cerrado |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B-A3B | no disponible | referencia | Apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un plugin nativo cerrado: `wsq.dylib` es un binario precompilado de código no abierto que se ejecuta en proceso con mlx-serve bajo los permisos del usuario; el propio autor advierte "instalar y ejecutar bajo tu propio riesgo".
- Verificación manual obligatoria: SHA-256 esperado `78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15`, comprobación con `otool -L` y `nm -u`; sin estas verificaciones no hay garantía de integridad.
- Discrepancia de parámetros: el nombre indica 35B-A3B pero los safetensors del repo suman 7,28B; conviene validar la arquitectura real antes de confiar en el etiquetado.
- Plataforma única: solo Apple Silicon con MLX-Serve v26.12.2; no hay soporte para CUDA, ROCm ni runtimes estándar de Hugging Face.
- Sin datos de benchmarks académicos: la calidad se mide solo contra MLX 8-bit en 376 items internos, no contra MMLU, HumanEval o GSM8K.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe ni comportamiento en castellano.
- Riesgo de alucinación y sesgos: no evaluado en la model card; aplican los del modelo base Qwen4-35B-A3B, no documentados aquí.
- Contexto: 64K medido en benchmarks de RAM, pero el máximo real del modelo base no se especifica.
- Uso comercial: la licencia Apache-2.0 del empaquetado no cubre el binario `wsq.dylib`, cuya licencia no se indica.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Variante T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del binario: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Verificación VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
