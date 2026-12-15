# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un artefacto de cuantización y empaquetado para el motor de inferencia NInfer-all: una conversión del modelo base ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (familia Qwen3.8-Flash-Next) a un formato propietario de NInfer v3, con cuantización mixta IQ3_S y un peso medio de 3,50 bits por peso sobre los pesos del transformer. Lo publica el usuario WaveCut y está pensado exclusivamente para su fork NInfer-all; las builds estándar de NInfer rechazan estos ficheros.

El modelo subyacente es un mixture of experts de 125.000 millones de parámetros con 48 capas, 512 expertos enrutados por capa y 10 activos por token, lo que da unos 6.000 millones de parámetros activos. Incluye 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), además de una torre de visión basada en la torre Qwen3.5/3.6 (27 bloques de ancho 1152) y un bloque MTP junto con el drafter DFlash2 para decodificación especulativa.

Su relevancia es de nicho pero muy concreta: permite ejecutar un MoE multimodal de 125B en GPUs de consumo y estaciones de trabajo (RTX 3090, RTX 5090, RTX PRO 6000, según las etiquetas del autor) gracias a la cuantización agresiva a ~3,5 bits y a la reutilización de bloques ggml sin recuantizar. El repo ocupa 397,7 GB y acumula 12.744 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) híbrida: 48 capas con 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA); bloque MTP y drafter DFlash2 |
| Parametros totales | 125B (125.000 millones) |
| Parametros activos | ~6B (10 de 512 expertos enrutados activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0; media de 3,50 bits por peso sobre los pesos del transformer |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (artefacto NInfer v3, con bloques ggml por tensor) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 125B parámetros con 48 capas y 512 expertos enrutados por capa, de los cuales se activan 10 por token (unos 6B activos). La arquitectura combina dos tipos de capa: 36 capas Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención dispersa QSA, un esquema híbrido que reduce el coste de atención sobre contextos largos. El artefacto conserva los bloques ggml originales por tensor con una asignación de tipo por capa y proyección: las proyecciones gate y up de los expertos usan IQ2_S (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1); las proyecciones down usan IQ4_NL (39) y Q2_0 (9). Los expertos se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes.

Las únicas recuantizaciones respecto al GGUF base son las proyecciones de hyper-connection (de BF16 a Q8_0) y el bloque MTP, que se mantiene tal cual en su GGUF. El router se conserva en BF16. Los controles GDN, normalizaciones, convolución, `A_log` y `dt_bias` se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp (value heads agrupadas, `w` en lugar de `1 + w`, `A_log` derivado de `-exp(A_log)` y query/gate intercalados por cabeza). La torre de visión se incluye como `mmproj-Qwen3.8-Flash-Next-BF16.gguf` en BF16 (0,9 GB), con 27 bloques de ancho 1152 que fusionan parches 2×2 sobre los 2560 del modelo de texto. La tabla de n-gramas no va en este fichero: se publica aparte en WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all, identificada por la SHA-256 `dd55c289…6cc3` de sus filas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un MoE de 125B con ~6B parámetros activos por token.
- Procesamiento de imagen y vídeo: pipeline `image-text-to-text` con torre de visión de 27 bloques de ancho 1152 y preprocesadores de imagen y vídeo del checkpoint.
- Decodificación especulativa mediante el bloque MTP y el drafter DFlash2 de incoai (activo por defecto con expertos en host salvo que `--spec` indique lo contrario).
- Servicio concurrente: NInfer-all sirve hasta ocho peticiones simultáneas con reutilización de prefijo de prompt.
- Salida estructurada (structured output) soportada por el motor.
- Atención híbrida: 36 capas Gated DeltaNet más 12 capas QSA, orientada a contextos largos con coste de atención reducido.
- Componente de n-gramas externo, referenciado por hash, para la tabla de n-gramas del modelo.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal de 125B en GPU de consumo: con ~3,50 bits por peso, el artefacto está etiquetado para RTX 3090, RTX 5090 y RTX PRO 6000, lo que permite ejecutar en una sola GPU lo que en BF16 requeriría cientos de gigabytes.
- Servicio de chat multimodal con concurrencia: NInfer-all atiende hasta ocho peticiones simultáneas con reutilización de prefijo de prompt, adecuado para un asistente con system prompt largo y muchas consultas repetidas.
- Descripción y análisis de imágenes y vídeo: la torre de visión en BF16 (0,9 GB) con preprocesadores de imagen y vídeo del checkpoint permite tareas image-text-to-text sobre capturas, documentos o fotogramas.
- Generación con salida estructurada: el soporte de structured output del motor lo hace apto para extracción de campos JSON desde texto o imagen en pipelines de datos.
- Decodificación especulativa de baja latencia: el bloque MTP y el drafter DFlash2 reducen el coste por token en generación autoregresiva cuando los expertos residen en host.
- Evaluación e investigación de cuantización extrema en MoE: el artefacto documenta capa por capa la asignación de tipos ggml (IQ2_S a IQ4_XS en expertos, Q4_K a Q6_K en capas de atención), útil para estudiar el impacto de la precisión mixta en un MoE de 512 expertos.
- Despliegue en estaciones de trabajo con RTX PRO 6000: el tamaño del repo (397,7 GB) y las etiquetas del autor apuntan a este perfil de hardware como objetivo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 397,7 GB en disco; con 3,50 bits por peso sobre los pesos del transformer, el peso en memoria ronda los 55 GB para 125B parámetros, más la torre de visión en BF16 (0,9 GB), el router en BF16 y los estados de las capas Gated DeltaNet.
- GPU recomendadas por el autor (etiquetas del repo): RTX 3090, RTX 5090 y RTX PRO 6000.
- Cabe en GPU de consumo: sí, según las etiquetas, en RTX 3090 (24 GB) y RTX 5090 (32 GB) presumiblemente con expertos en host; no se detalla la configuración exacta de offload en la información disponible.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, desde el commit `5395ec30b`; para la tabla de n-gramas, desde `57395b20b`), o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan estos ficheros. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El motor declara hasta ocho peticiones concurrentes, reutilización de prefijo de prompt y decodificación especulativa con DFlash2, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3 (este) | 125B totales, ~6B activos | no disponible | qwen-community-license-1.0 | GGUF NInfer v3, solo NInfer-all | Cuantización mixta ~3,50 bits/peso, incluye torre de visión BF16, MTP y DFlash2 |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B totales, ~6B activos | no disponible | no disponible | GGUF | Modelo base del que deriva este artefacto; el autor recomienda IQ3_S como la variante más fuerte de las cuatro |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | no aplica | no aplica | no disponible | Tabla de n-gramas | Componente auxiliar externo, mismo hash de filas que el resto de releases Flash-Next |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all (fork de iamwavecut), no con NInfer upstream ni con llama.cpp, vLLM u otros motores. Requiere el commit `5395ec30b` o posterior.
- Dependencia externa: la tabla de n-gramas no está incluida; hay que descargar WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all y verificar la SHA-256 `dd55c289…6cc3`.
- Cuantización agresiva: los expertos usan IQ2_S en 20 capas y IQ3_XXS en 17, con media de 3,50 bits por peso; es esperable degradación de calidad frente al modelo en BF16, aunque no se publican métricas que la cuantifiquen.
- Licencia: qwen-community-license-1.0 (campo `license: other`), con términos comunitarios que deben revisarse antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Sesgos y riesgo de alucinación: no hay información publicada específica para este artefacto; deben asumirse los del modelo base Qwen3.8-Flash-Next.
- Torre de visión en BF16: añade 0,9 GB y requiere que el motor cargue el `mmproj` correspondiente.
- Repo de gran tamaño (397,7 GB): la descarga y el almacenamiento son un cuello de botella práctico.
- Proyecto mantenido por un único autor que solicita patrocinio para costear el alquiler de GPU; riesgo de continuidad del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit para tablas de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Artículos referenciados en las etiquetas: arxiv:2604.18556, arxiv:2605.00649
