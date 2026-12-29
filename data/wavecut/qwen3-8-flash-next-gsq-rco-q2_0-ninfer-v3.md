# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-NInfer-v3 es un artefacto cuantizado en formato NInfer v3 (basado en GGUF) de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125B parámetros desarrollado por el equipo Qwen. Esta versión concreta, publicada por WaveCut, aplica cuantización GSQ-RCO a 2.40 bits por peso en los pesos del transformer, con el objetivo de reducir la huella de memoria lo suficiente como para ejecutar el modelo en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El modelo emplea una arquitectura híbrida con 48 capas de expertos enrutados (512 expertos por capa, 10 activos por token, unos 6B parámetros activos), combinando 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA). Incluye una torre de visión de 27 bloques en BF16 (0.9 GB) para entrada imagen-texto, un bloque MTP y el drafter DFlash2 para decodificación especulativa. Su relevancia actual radica en que permite desplegar un modelo de 125B parámetros con capacidades multimodales en hardware de consumo, a costa de requerir un fork específico del motor de inferencia (NInfer-all).

La licencia es la Qwen Community License 1.0, lo que impone restricciones para uso comercial en determinados escenarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), 48 capas totales |
| Parametros totales | 125B |
| Parametros activos | ~6B (512 expertos enrutados por capa, 10 activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados), Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, IQ4_XS, IQ4_NL (expertos compartidos, capas GDN/QSA, cabeza de salida); BF16/FP32 (router, controles GDN, normas, convolución); Q8_0 (proyecciones hyper-connection) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (qwen-community-license-1.0) |
| Formato de pesos | GGUF empaquetado como artefacto NInfer v3 (ninfer), más mmproj BF16 para la torre de visión |
| Ratio de cuantizacion | 2.40 bits por peso en pesos del transformer |
| Tamano del repo | 41.0 GB |
| Torre de vision | Qwen3.5/3.6, 27 bloques, ancho 1152, fusión 2x2 patches a 2,560 |
| Decodificacion especulativa | DFlash2 drafter + bloque MTP incluidos |

## Arquitectura y entrenamiento

Qwen3.8-Flash-Next es una mezcla de expertos de 125B parámetros con 48 capas, cada una con 512 expertos enrutados de los que se activan 10 por token, resultando en unos 6B parámetros activos. La arquitectura combina 36 capas Gated DeltaNet (un mecanismo recurrente eficiente) con 12 capas de atención dispersa QSA, una configuración híbrida que reduce el coste de la atención frente a un transformer estándar de contexto largo. Los expertos enrutados se almacenan en formato Q2_0 (expert-major, un experto por rango contiguo de bytes) mientras que los expertos compartidos usan bloques ggml propios por tensor; el router se mantiene en BF16.

El artefacto preserva los bloques ggml del GGUF base byte a byte (excepto las proyecciones hyper-connection, requantizadas de BF16 a Q8_0) y el motor multiplica los bloques in-place. La cuantización Q2_0 fue elegida para priorizar velocidad, evitando formatos con tablas de búsqueda. Incluye la torre de visión en BF16 (0.9 GB) y un bloque MTP. No se dispone de datos sobre la composición del dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO, ya que la model card del cuantizador no los detalla.

## Capacidades

- Generación de texto y razonamiento mediante arquitectura MoE de activación dispersa.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text), con torre de visión Qwen3.5/3.6 y preprocesadores de imagen y vídeo incluidos.
- Decodificación especulativa con DFlash2 drafter y bloque MTP, que acelera la generación.
- Soporte de salida estructurada (structured output) indicado en el motor NInfer.
- Servicio concurrente de hasta 64 peticiones simultáneas con reutilización de prefijo de prompt.
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling / function calling: no detallado en la información disponible.

## Casos de uso

- **Inferencia multimodal en GPU de consumo**: el modelo puede procesar imágenes y texto en una RTX 4090 o RTX 5090 gracias a la cuantización a 2.40 bits por peso, adecuado para prototipado de asistentes visuales sin acceso a verdaderas GPUs de datacenter.
- **Generación de código y razonamiento con presupuesto de VRAM limitado**: los 6B parámetros activos reducen el cómputo por token, permitiendo generar en una tarjeta de 24 GB con latencia razonable mediante NInfer-all.
- **Servicio multiusuario con salida estructurada**: el motor admite hasta 64 peticiones concurrentes con reutilización de prefijos, útil para APIs de extracción de datos estructurados en producción.
- **Análisis de documentos con imágenes**: la torre de visión procesa imágenes incrustadas en documentos, adecuada para extracción de información de formularios, capturas o gráficos.
- **Prototipos de agentes con decodificación especulativa**: el drafter DFlash2 y el bloque MTP permiten acelerar la generación en flujos de razonamiento multi-paso.
- **Evaluación de cuantización extrema**: el artefacto permite comparar calidad frente al modelo base en BF16 para investigar el impacto de comprimir un MoE a 2 bits.
- **Despliegue edge con Docker**: la imagen cuda13.4 (o cuda12.9 para Pascal/Volta) permite reproducir el entorno en máquinas de usuario sin compilar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repo ocupa 41.0 GB, de modo que la carga completa de pesos requiere al menos ~41 GB de VRAM o descarga parcial con expertos en host; la model card menciona que los expertos pueden residir en memoria de host. No se proporcionan cifras exactas de VRAM pico.
- **GPUs objetivo citadas**: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. La RTX 3090 (24 GB) y la RTX 4090 (24 GB) requieren gestión de expertos en memoria host, mientras que la RTX Pro 6000 (96 GB) puede alojar la mayor parte del modelo.
- **Consumer GPU**: sí cabe parcialmente en GPUs de consumo, según los tags del autor, pero no se garantiza la carga completa en tarjetas de 24 GB.
- **Opciones de despliegue**: exclusivamente NInfer-all (fork iamwavecut/ninfer-all, rama master, commit 5395ec30b o posterior) en régimen nativo, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal/Volta). El NInfer upstream no soporta el artefacto.
- **Latencia y throughput**: no disponibles. La model card indica soporte de decodificación especulativa DFlash2 para mejorar throughput, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NInfer-v3 (este) | 125B totales / ~6B activos | no disponible | Q2_0 a 2.40 bpw + Q3-Q8 mixta | Qwen Community License 1.0 | Hugging Face, solo via NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next GSQ-RCO (base cuantizada) | 125B totales / ~6B activos | no disponible | GSQ-RCO (GGUF) | no disponible | Hugging Face |
| Qwen3.8-Flash-Next (modelo original) | 125B totales / ~6B activos | no disponible | BF16 | Qwen Community License 1.0 | no disponible en la informacion |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- **Requiere un fork específico del motor**: solo funciona con NInfer-all (rama master). NInfer upstream rechaza estos archivos; versiones anteriores a la fecha de publicación del commit `5395ec30b` también fallan.
- **Licencia con restricciones comerciales**: Qwen Community License 1.0 puede limitar el uso comercial en función del tamaño de la empresa y del caso de uso, con la obligación habitual de atribución.
- **Cuantización agresiva a 2.40 bits por peso**: la degradación de calidad frente al modelo en BF16 no está documentada en la model card, por lo que no puede garantizarse.
- **Riesgo de alucinación**: inherente a modelos de lenguaje; sin benchmarks publicados no hay base para estimar la tasa en esta cuantización.
- **Idiomas no documentados**: no se especifica la cobertura idiomática, por lo que el rendimiento en castellano no puede evaluarse.
- **Longitud de contexto no disponible**: la ventana real de contexto y su efectividad con atención dispersa QSA no se detallan.
- **Dependencia de un ecosistema minoritario**: el ecosistema NInfer-all es un desarrollo individual, con la financiación de GPU señalada como inestable por el propio autor.
- **Descarga del componente n-gram**: la tabla n-gram se publica aparte (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all), añadiendo un paso de instalación.
- **Caveats de inferencia en host**: cuando los expertos residen en memoria host, la latencia puede degradarse notablemente.

## Enlaces

- [Hugging Face: WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3)
- [Modelo base cuantizado: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Tabla n-gram: WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all)
- [NInfer (motor upstream)](https://github.com/Neroued/ninfer)
- [NInfer-all (fork de WaveCut)](https://github.com/iamwavecut/ninfer-all)
- [Commit mínimo requerido 5395ec30b](https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Contacto del autor para patrocinio](https://selit.ski/#contact)
