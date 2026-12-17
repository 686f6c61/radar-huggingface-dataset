# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M (artefacto NInfer v3) es una cuantización extrema del modelo Qwen3.8-Flash-Next de Alibaba, preparada por el usuario WaveCut sobre el GGUF intermedio de ISTA-DASLab. Se trata de un modelo de lenguaje multimodal (texto e imagen) de arquitectura híbrida MoE con 48 capas, diseñado específicamente para generación de código, uso agéntico de herramientas, visión y razonamiento espacial.

El artefacto aplica poda de expertos (se conservan 256 de los 512 expertos enrutados por capa, seleccionados mediante RCO frente al modelo completo) y cuantización de precisión mixta de aproximadamente 3,5 bits por peso, lo que da lugar a una media efectiva de 1,89 bits por parámetro respecto al modelo original. El nombre IQ1_M describe esa tasa efectiva, no un tipo de bloque ggml concreto: los tensores conservan sus bloques originales byte a byte (salvo las proyecciones de hiperconexión, requantizadas de BF16 a Q8_0).

Es relevante porque permite ejecutar un modelo MoE de gran tamaño con torre de visión en una GPU de consumo como la RTX 3090, a costa de requerir un fork específico del motor de inferencia (NInfer-all) que soporta estos formatos y el bloque MTP con el drafter DFlash2 para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), con hiperconexiones y bloque MTP |
| Parametros totales | no disponible (el repo ocupa 129,5 GB; el modelo base tiene 512 expertos enrutados por capa, podados a 256) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta ~3,5 bits/peso (1,89 bits/parámetro efectivos): IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0; router en BF16; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura híbrida que combina 36 capas de Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención dispersa QSA, además de proyecciones de hiperconexión y un bloque MTP (multi-token prediction). Los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. La torre de visión es la de Qwen3.5/3.6: 27 bloques de ancho 1152 que fusionan parches 2×2 sobre las 2560 dimensiones del modelo de texto, con los preprocesadores de imagen y vídeo del checkpoint original.

El proceso de compresión combina dos técnicas: poda de expertos mediante RCO (se eliminan la mitad de los expertos enrutados por capa, conservando los 256 que el análisis con el modelo completo identifica como necesarios para código, uso agéntico de herramientas, visión y razonamiento espacial) y cuantización de precisión mixta con distintos tipos ggml por capa y proyección. No se dispone de información sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. Como innovaciones de inferencia, el artefacto incluye el bloque MTP y el drafter DFlash2 de incoai para decodificación especulativa, y una tabla de n-gramas referenciada por SHA-256 (publicada aparte) que el motor NInfer-all puede sustituir por cualquier tabla con las mismas constantes de hash y geometría.

## Capacidades

- Generación de texto y razonamiento, con especial énfasis en código (la release "Coder" está optimizada para esta tarea).
- Uso agéntico de herramientas (tool calling / function calling) y razonamiento multi-paso.
- Comprensión de imagen y vídeo mediante la torre de visión BF16 (pipeline image-text-to-text).
- Razonamiento espacial, explícitamente citado como criterio de selección de expertos.
- Decodificación especulativa con DFlash2 y predicción multi-token (MTP) para acelerar la generación.
- Salida estructurada (structured output) soportada por el motor NInfer.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en una RTX 3090 gracias a la cuantización de 1,89 bits por parámetro efectivos, integrándose en editores o pipelines de revisión sin depender de la nube.
- Agentes de código con tool calling: su entrenamiento orientado a uso agéntico de herramientas permite construir agentes que ejecutan comandos, consultan documentación y encadenan pasos de razonamiento.
- Atención al cliente con contexto visual: al aceptar entrada de imagen y texto, puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o documentos escaneados.
- Análisis de capturas y diagramas técnicos: la torre de visión y el razonamiento espacial lo hacen adecuado para interpretar diagramas de arquitectura, interfaces de usuario o planos en tareas de soporte y QA.
- Generación de código en producción con salida estructurada: el soporte de structured output del motor permite producir JSON o formatos fijos para integrarse en pipelines de CI/CD y automatización.
- Despliegue en estaciones de trabajo con GPU de consumo: para equipos que necesitan un modelo multimodal y de código sin conexión a internet ni costes de API, el artefacto está probado específicamente para RTX 3090.
- Procesamiento de vídeo e imagen en lote: la configuración de preprocesador de imagen y vídeo del checkpoint permite tareas de descripción y extracción de información sobre contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 129,5 GB, pero el artefacto está diseñado y probado para RTX 3090 (24 GB), lo que implica que la mayor parte de los expertos se descargan desde host (host experts) y el motor multiplica los bloques en su sitio.
- GPU recomendadas: RTX 3090 (objetivo declarado del artefacto); no hay datos para otras GPU.
- Cabe en GPU de consumo: sí, en RTX 3090 según la documentación del autor.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master desde el commit 5395ec30b; build compatible 2026-12-17.4; imagen Docker ghcr.io/iamwavecut/ninfer-all). Las builds estándar de NInfer rechazan estos ficheros. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El motor soporta hasta ocho peticiones concurrentes, reutilización de prefijo de prompt y decodificación especulativa con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M (este artefacto) | 256 de 512 expertos por capa, ~1,89 bits/parametro efectivos | no disponible | sin benchmarks publicados | qwen-community-license-1.0 | GGUF para NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (base) | mismos expertos podados, cuantizacion mayor (~3,5 bits/peso) | no disponible | sin benchmarks publicados | qwen-community-license-1.0 | GGUF estándar |
| Qwen3.8-Flash-Next sin podar | 512 expertos enrutados por capa | no disponible | sin benchmarks publicados | qwen-community-license-1.0 | releases de Qwen |

La comparativa se limita a las variantes de la misma familia presentes en la información disponible; no hay datos de benchmarks ni de modelos de otras familias para contrastar.

## Limitaciones y advertencias

- La poda del 50 % de los expertos enrutados y la cuantización a ~1,89 bits por parámetro efectivos implican una pérdida de calidad frente al modelo completo que no está cuantificada con benchmarks.
- El artefacto solo funciona con NInfer-all (fork no oficial); las builds estándar de NInfer lo rechazan, lo que supone una dependencia de mantenimiento de un proyecto personal.
- La tabla de n-gramas no está incluida en el repo: se referencia por SHA-256 y debe descargarse por separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all).
- La licencia qwen-community-license-1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no disponible en la documentación proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del inglés.
- El autor solicita patrocinio para costear las GPU de pruebas, lo que indica que el soporte del motor puede no ser sostenible a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- NInfer upstream: https://github.com/Neroued/ninfer
- Artículos referenciados: arxiv:2604.18556, arxiv:2605.00649
