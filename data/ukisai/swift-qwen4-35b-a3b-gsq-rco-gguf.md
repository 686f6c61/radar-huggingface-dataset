# ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Swift Qwen4-35B-A3B-GSQ-RCO-GGUF es la version cuantizada en GGUF del modelo Swift Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI orientado a razonamiento eficiente en tokens. El modelo parte de una arquitectura MoE con atencion hibrida (hibrido entre atencion y bloques MoE/MLP enrutados) y aplica un post-entrenamiento especifico para reducir el "sobrepensamiento" patologico: segun la model card, consume un 54,2 % menos de tokens de pensamiento en mediana en Terminal-Bench 2.1 (48,2 % menos en media) mientras mejora al modelo base en codigo, matematicas, seguimiento de instrucciones y tareas agenticas.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF de precision mixta (GSQ-RCO) listas para llama.cpp, con un repositorio de 194,4 GB que contiene multiples variantes de cuantizacion. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal, y la licencia es Apache 2.0. Con 638.954 descargas y 534 likes en el momento de la consulta, es una de las publicaciones mas populares de su categoria.

La ficha se centra en la version GGUF; los detalles de arquitectura y entrenamiento provienen de la model card del modelo base y de las referencias citadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (hybrid-attention MoE), segun la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta GSQ-RCO (per-tensor allocations); variantes concretas no detalladas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida. Swift Qwen4-35B-A3B se obtiene mediante post-entrenamiento que combina destilacion on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. El autor introduce ademas una destilacion on-policy desacoplada por modulos adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y mejoras en matematicas y codigo, mientras que las capas de atencion se anclan con KL del modelo base para preservar la precision en tareas agenticas de horizonte largo.

El mecanismo clave es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos sin recompensar directamente una longitud de razonamiento mas corta. La cuantizacion GSQ-RCO de este repositorio se construye sobre las asignaciones por tensor y los tensores GSQ-RCO sin modificar de la publicacion de ISTA-DASLab (Qwen4-35B-A3B-GSQ-RCO-GGUF), e incluye una matriz de importancia (imatrix) para mejorar la precision de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Codigo y matematicas: mejoras reportadas de +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 frente al modelo base.
- Tareas agenticas y de terminal: +7,0 pp en Terminal-Bench 2.1 con un 54,2 % menos de tokens de pensamiento en mediana.
- Ingenieria de software: +1,2 pp en DeepSWE v1.1.
- Seguimiento de instrucciones (instruction following), segun la model card.
- Capacidad multimodal image-text-to-text (pipeline declarado en el Hub).
- Compatible con endpoints del Hub (tag endpoints_compatible) y con llama.cpp.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de DevOps: el modelo esta optimizado para Terminal-Bench 2.1 y reduce el consumo de tokens de pensamiento, lo que abarata ejecuciones agenticas multi-paso en entornos de linea de comandos.
- Generacion de codigo en produccion: las mejoras en LiveCodeBench y DeepSWE lo hacen adecuado para pipelines de CI/CD que generan parches o tests; la cuantizacion GGUF permite desplegarlo en llama.cpp sin GPU de datacenter.
- Razonamiento matematico con presupuesto de tokens ajustado: el modo de pensamiento eficiente reduce el coste por consulta en tareas de AIME y problemas de competicion.
- Asistentes de programacion en local: al caber en GPUs de consumo en cuantizaciones bajas (ver requisitos de hardware), sirve para autocompletado y revision de codigo en estaciones de trabajo.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Evaluacion comparativa de tecnicas de cuantizacion: al estar construido sobre los tensores GSQ-RCO de ISTA-DASLab, es util como referencia para medir el impacto de la precision mixta en modelos MoE.
- Investigacion en razonamiento eficiente: los metodos de destilacion on-policy y entropy-sparing documentados permiten reproducir y comparar estrategias de reduccion de tokens de pensamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando Swift Qwen4-35B-A3B con Qwen4-35B-A3B (medias de cinco semillas, 0-4, en evaluaciones de un turno):

| Benchmark | Diferencia frente al base | Reduccion de tokens de pensamiento |
|---|---|---|
| Terminal-Bench 2.1 | +7,0 pp | 54,2 % (mediana) / 48,2 % (media) |
| LiveCodeBench | +7,1 pp | no disponible |
| AIME 2026 | +1,3 pp | no disponible |
| DeepSWE v1.1 | +1,2 pp | no disponible |

Los valores absolutos por benchmark no aparecen en la informacion proporcionada; solo se publican las diferencias. Los protocolos de evaluacion estan en el repositorio de configuraciones del autor (github.com/UkisAI/Benchmark_configs).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 56,4 mil millones de parametros totales y 3B activos, la huella depende de la cuantizacion; el repositorio de 194,4 GB sugiere multiples variantes, pero no se detallan tamanos por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el tamano total de parametros hace improbable que las cuantizaciones altas quepan en GPUs de consumo, pero las variantes bajas podrian ser viables (dato no disponible).
- Opciones de despliegue: llama.cpp (formato GGUF), endpoints compatibles del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales (3B activos segun nombre) | no disponible | +7,0 pp Terminal-Bench 2.1, +7,1 pp LiveCodeBench frente al base | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B segun nombre | no disponible | Referencia de comparacion; inferior en los benchmarks citados | no disponible en la informacion | Safetensors en Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B-A3B segun nombre | no disponible | Tensores GSQ-RCO sin modificar; sin post-entrenamiento Swift | no disponible en la informacion | GGUF en Hugging Face |

No se dispone de datos de benchmarks absolutos ni de contexto para una comparativa numerica completa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo de razonamiento con modo de pensamiento, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se recomienda asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE-APACHE-2.0 del repositorio y las condiciones del modelo base Qwen4-35B-A3B.
- La cuantizacion GGUF introduce perdida de precision frente a los pesos safetensors; los benchmarks reportados corresponden al modelo base Swift, no necesariamente a cada variante cuantizada.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades multimodales concretas ni su calidad tras la cuantizacion.
- Los datos de parametros activos (3B) provienen del nombre del modelo y no estan confirmados en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Swift (safetensors): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/LICENSE-APACHE-2.0
