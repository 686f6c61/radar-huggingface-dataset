# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T1 es una cuantización de tipo WSQ (Weight-Sparsity Quantization) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de la familia Qwen4 con arquitectura MoE (Mixture of Experts) y capacidad multimodal visión-texto. La desarrolla el usuario thelogicalgate y está específicamente empaquetada para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, la librería de inferencia de Apple para su framework MLX.

El modelo base parte de una arquitectura qwen4_moe con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), e incorpora un codificador visual Qwen3-VL en BF16 y una cabeza de decodificación especulativa MTP (Multi-Token Prediction). La variante T1 comprime los 120 bancos de expertos enrutados a 2,65 bits, mantiene las capas densas y de atención en 8 bits y conserva el codificador visual en BF16, logrando un tamaño en disco de 29,5 GB y un consumo de RAM activa de entre 17,4 y 18,7 GiB con contexto de 64K.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE multimodal de 35B en un Mac de 24 GB de RAM unificada, algo imposible con cuantizaciones convencionales de 4 u 8 bits. El precio es una dependencia crítica de un plugin nativo de código cerrado (wsq.dylib) que debe instalarse manualmente y que constituye un vector de riesgo importante para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts) con vision encoder Qwen3-VL ViT y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar en esta variante) |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | 64K tokens (referenciado en los cálculos de RAM activa) |
| Tipos de cuantizacion | WSQ-T1: MoE a 2,65 bits, capas densas/atención/MTP a 8 bits g64, visión BF16, tabla n-gram a 4 bits g32; 3,59 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX, requiere plugin wsq.dylib para decodificar los bancos de expertos) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B emplea una arquitectura MoE de tipo qwen4_moe con 120 bancos de expertos enrutados y un mecanismo de atención densa complementado con GDN (Gated DeltaNet, según la nomenclatura de la model card). Incluye una cabeza de decodificación especulativa MTP nativa que permite decodificación especulativa exacta en MLX-Serve, y un codificador visual Qwen3-VL ViT completo en BF16 para tareas de imagen-a-texto. El modelo base se presenta como una variante de "pensamiento corto" (shorter-thinking) de Qwen4-35B-A3B, lo que sugiere un ajuste orientado a reducir la longitud de las cadenas de razonamiento.

La cuantización WSQ aplicada por thelogicalgate es una técnica propietaria que combina compresión de pesos con sparsity estructurada. Mantiene en alta precisión (8 bits g64) las capas sensibles —atención densa, GDN, expertos compartidos, lm_head y la cabeza MTP—, preserva en BF16 los embeddings, routers, normas y el codificador visual, y comprime únicamente los 120 bancos de expertos enrutados a 2,65 bits. La tabla n-gram de 12,8 GB se almacena a 4 bits g32 y se mapea en CPU bajo demanda (0 VRAM GPU salvo que se active PLE-GPU). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode), heredado del modelo base ThinkingCap de "pensamiento corto".
- Generación de código verificada en la model card mediante pruebas de humo (generación de código Python).
- Comprensión multimodal imagen-texto: OCR y descripción de imágenes mediante el codificador Qwen3-VL ViT en BF16.
- Salida JSON estricta verificada en las pruebas de humo del autor.
- Recuperación en contexto largo (needle retrieval) verificada a 64K tokens.
- Decodificación especulativa exacta gracias a la cabeza MTP nativa incluida en 8 bits.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking lo hace plausible.

## Casos de uso

- Asistencia de código en local para desarrolladores con Mac: el modelo genera código Python (verificado en las pruebas del autor) y puede integrarse en flujos de trabajo de edición asistida sin enviar datos a la nube, aprovechando la licencia Apache-2.0 y la ejecución 100% local en Apple Silicon.

- Procesamiento de documentos con OCR y extracción estructurada: el codificador visual BF16 permite leer imágenes y PDFs escaneados y devolver JSON estricto (capacidad verificada), útil para digitalización de facturas, formularios o tickets en entornos con requisitos de privacidad.

- Análisis de repositorios y documentación larga: con 64K tokens de contexto y recuperación needle verificada, el modelo puede resumir o responder preguntas sobre bases de código, contratos o manuales extensos en una sola pasada.

- Prototipado de agentes conversacionales multi-turno: el contexto de 64K y el modo thinking permiten mantener conversaciones largas con razonamiento intermedio, adecuado para demos y pruebas de concepto en estaciones de trabajo Mac.

- Inferencia de privacidad crítica en el borde: al ejecutarse íntegramente en un Mac de 24 GB sin conexión, encaja en escenarios sanitarios, legales o financieros donde los datos no pueden salir del dispositivo.

- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de WSQ en calidad frente a MLX 8-bit pueden usar las tres variantes (T0, T1, T2) del mismo modelo base para medir la degradación por bits.

- Generación de código en pipelines de CI/CD locales: la cabeza MTP y la decodificación especulativa aceleran la generación en MLX-Serve, lo que permite incorporar el modelo a tareas de autocompletado o revisión de parches en runners macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "376-item WSQ reference benchmarks" en el repositorio del plugin, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numéricas en esta ficha. Tampoco se detallan latencias ni throughput medidos para esta variante T1 específica.

## Requisitos de hardware

- RAM activa estimada: 17,4–18,7 GiB con contexto de 64K sin visión; añadir 0,83 GiB si se carga el codificador visual BF16.
- Tamaño en disco: 29,5 GB (15,8 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4-bit).
- Hardware objetivo: Macs con Apple Silicon de 24 GB de RAM unificada (punto óptimo calidad/RAM según el autor); funciona en 16 GB con la variante T0 y `--no-vision`.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato es MLX y requiere Apple Silicon.
- Despliegue: exclusivamente mediante MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo `wsq.dylib` instalado. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | RAM activa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 | 35B totales / ~3B activos | 64K | WSQ 2,65-bit MoE + 8-bit denso | ~17,4–18,7 GiB | Apache-2.0 | MLX-Serve + plugin cerrado |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 | 35B totales / ~3B activos | 64K | WSQ 2,15-bit MoE | ~15,4 GiB | Apache-2.0 | MLX-Serve + plugin cerrado |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | 35B totales / ~3B activos | 64K | WSQ 3,15-bit MoE | ~19,1–19,5 GiB | Apache-2.0 | MLX-Serve + plugin cerrado |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 64K | BF16 | no disponible (muy superior a 24 GB) | Apache-2.0 | MLX / safetensors estándar |

Las tres variantes WSQ comparten arquitectura y solo difieren en la precisión de los expertos enrutados y, por tanto, en huella de RAM y calidad. El modelo base en BF16 no cabe en un Mac de 24 GB. No se dispone de datos de rendimiento comparado con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un binario nativo de código cerrado: `wsq.dylib` no se compila desde fuentes y se ejecuta en proceso con permisos del usuario. El propio autor advierte "instalar bajo tu propio riesgo" y recomienda verificar el SHA-256 y los símbolos importados antes de habilitarlo.
- Sin el plugin `wsq.dylib` en la versión exacta de MLX-Serve, el modelo no puede decodificar los bancos de expertos y es inutilizable.
- La cuantización a 2,65 bits de los expertos MoE puede degradar la calidad frente al modelo base BF16; no se publican métricas de esa degradación en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento multilingüe adecuado sin validación empírica.
- Soporte de tool calling y function calling no documentado; no asumir su disponibilidad en producción.
- Exclusivo para Apple Silicon: no desplegable en GPUs NVIDIA, AMD ni en servidores x86 convencionales.
- El modelo base es una variante de "pensamiento corto", lo que puede limitar tareas que requieran cadenas de razonamiento largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni ecosistema de soporte.
- Licencia Apache-2.0 permite uso comercial, pero la licencia del plugin nativo y su distribución no están cubiertas por ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Variante T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin para MLX-Serve v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.1-mlx-serve-26.12.4
- Release del plugin para MLX-Serve v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Informe VirusTotal del binario v26.12.2: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
