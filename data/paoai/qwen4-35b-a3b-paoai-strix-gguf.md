# PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF

## Resumen

Qwen4-35B-A3B-PaoAI-STRIX-GGUF es una cuantización comunitaria en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales de visión y una ventana de contexto nativa de 1.048.576 tokens. El modelo base fue desarrollado por el equipo Qwen, mientras que esta versión cuantizada y optimizada es obra de PaoAI, orientada específicamente al hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151).

El repositorio unifica cuatro niveles de cuantización Hessian-aware (STRIX-Q4-2.0, Q5-2.0, Q6-2.0 y Q8-2.0) con un cabezal MTP de decodificación especulativa integrado en el propio GGUF (sin fichero draft adicional), shards compartidos de Per-Layer Embedding (PLE) en dos variantes, y un proyector multimodal opcional. Su relevancia radica en que permite ejecutar un modelo MoE de 20.480.458.752 parámetros con contexto de 1M tokens en equipos de 32-128 GB de memoria unificada, con velocidades de lectura superiores a 3.000 t/s y escritura de 64-158 t/s según el tier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención GQA=8 y capacidades de visión |
| Parametros totales | 20.480.458.752 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, pero la cifra exacta no se detalla en la información) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | STRIX-Q4-2.0, STRIX-Q5-2.0, STRIX-Q6-2.0, STRIX-Q8-2.0 (trunks); PLE-Q8_0 y PLE-IQ4_NL (shards); mmproj-F16; DFlash2 Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer de tipo mixture-of-experts con atención de tipo grouped-query (GQA=8) y una ventana de contexto nativa de 1.048.576 tokens. Esta versión cuantizada introduce varias optimizaciones propias: cuantización dinámica Hessian-aware ("STRIX") que ajusta la precisión por capa según la importancia estimada, un cabezal MTP (multi-token prediction) integrado directamente en el GGUF para decodificación especulativa sin fichero draft adicional, y shards modulares de Per-Layer Embedding (PLE) que se cargan por separado para reducir el consumo de memoria.

El repositorio también ofrece un sidecar opcional DFlash2 (0.43 GB) para edición de código en ráfagas, y un proyector multimodal mmproj-F16 (0.90 GB) que habilita la entrada de imágenes. El motor de ejecución es paoai-engine 2.3.0 (licencia MIT), con caché KV en Q8_0 por defecto y opción de F16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y modo de pensamiento (thinking mode), con etiquetas think integradas.
- Generación y edición de código, incluyendo edición en ráfagas con el sidecar DFlash2.
- Capacidades multimodales de visión (image-text-to-text) mediante el proyector mmproj-F16.
- Decodificación especulativa integrada (MTP 1207) con cero deriva del sampler (0.000000).
- Soporte de tool calling y function calling (etiqueta endpoints_compatible).
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingüe limitado al inglés según los metadatos del modelo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana nativa, lo que permite mantener el historial completo de interacciones sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión, generación y edición de código, con la opción DFlash2 para edición rápida en ráfagas.
- Análisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar libros completos, informes o bases de código enteras en una sola pasada, con velocidades de lectura de ~3.000 t/s en hardware Strix Halo.
- Procesamiento multimodal de imágenes: con el proyector mmproj-F16, el modelo puede analizar capturas de pantalla, diagramas o fotografías para tareas de descripción, extracción de información o respuesta a preguntas visuales.
- Asistentes de investigación y razonamiento: el modo de pensamiento y la capacidad de razonamiento multi-paso lo hacen adecuado para tareas analíticas complejas que requieren descomposición y verificación.
- Despliegue en equipos de escritorio con memoria unificada: las variantes Q4 + PLE-IQ4_NL (37,09 GB) y Q4 + PLE-Q8_0 (47,33 GB) permiten ejecutar el modelo en sistemas de 32-64 GB, como portátiles o mini-PCs con Ryzen AI Max+ 395.
- Automatización de agentes con herramientas: la compatibilidad con endpoints y tool calling permite construir agentes que invocan APIs externas y ejecutan flujos multi-paso.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia en hardware AMD Strix Halo (gfx1151, 128 GB, caché KV Q8_0, `-b 8192 -ub 8192`), no benchmarks de calidad tipo MMLU o HumanEval.

| Tier + PLE | KLD vs BF16 | Same Top-1 | 64K Lectura / Escritura (t/s) | 1M Needle (t/s) |
|---|---:|---:|---:|---:|
| STRIX-Q4-2.0 + PLE-Q8_0 | 0,039999 | 92,00% | 3.153,6 / 85,9 | 2.347,8 / 64,4 |
| STRIX-Q4-2.0 + PLE-IQ4_NL | 0,042417 | 91,92% | — | — |
| STRIX-Q5-2.0 + PLE-Q8_0 | 0,026462 | 93,75% | 3.202,0 / 89,5 | 2.335,7 / 59,3 |
| STRIX-Q6-2.0 + PLE-Q8_0 | 0,020569 | 94,16% | 3.156,0 / 76,6 | 2.310,0 / 55,3 |
| STRIX-Q8-2.0 + PLE-Q8_0 | 0,017814 | 94,48% | 3.235,3 / 77,2 | 2.346,3 / 58,4 |

Rendimiento adicional medido en el tier Q4-2.0 + PLE-Q8_0: 3.161 / 77,8 t/s en prosa de 9,7K tokens (TTFT 3,07 s), 3.307 / 105,9 t/s en código de 8K, 3.246 / 158,5 t/s en edición de 8K, 3.198 / 88,7 t/s en modo think de 8K, 2.980 / 79,8 t/s en needle de 256K y 2.661 / 81,3 t/s en needle de 512K. Con el sidecar DFlash2 se alcanzan hasta 238,7 t/s en escritura. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 37,09 GB mínimo (Q4-2.0 + PLE-IQ4_NL) para sistemas de 32 GB; 47,33 GB (Q4-2.0 + PLE-Q8_0) para 64 GB; hasta 60,02 GB (Q8-2.0 + PLE-Q8_0) para 128 GB.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) es el objetivo principal; no se detallan recomendaciones para GPUs NVIDIA o de otro tipo.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 32 GB o superior (Q4 + PLE-IQ4_NL). No se indica compatibilidad con GPUs de consumo discretas de 24 GB.
- Opciones de despliegue: llama.cpp (librería declarada) y el motor paoai-engine 2.3.0 (contenedor Docker `ghcr.io/guevae2/paoai-engine:2.3.0`).
- Latencia y throughput: lectura de ~3.100-3.300 t/s y escritura de 64-158 t/s según tier y longitud de contexto; TTFT de ~2,4-3,1 s en contextos cortos y de ~7,4 minutos en 1M tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 20.480.458.752 | 1.048.576 | Apache 2.0 | safetensors (presumible) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-PaoAI-STRIX-GGUF | 20.480.458.752 | 1.048.576 | Apache 2.0 | GGUF | Hugging Face (PaoAI) |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente en inglés, es probable que presente sesgos propios de ese corpus.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad.
- Limitaciones de idioma: los metadatos indican únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es una cuantización comunitaria de PaoAI no afiliada al equipo Qwen; conviene verificar la licencia del modelo base.
- Caveats para producción: el motor paoai-engine está optimizado para AMD Strix Halo (gfx1151); el rendimiento en otras GPUs no está documentado. El repositorio ocupa 280,4 GB, por lo que requiere descarga selectiva por tier. Los ficheros v1 `-1.0.gguf` están reemplazados por `-2.0.gguf`; es necesario actualizar los comandos de descarga. La decodificación especulativa con MTP integrado requiere el motor paoai-engine 2.3.0 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor paoai-engine (MIT): https://github.com/guevae2/paoai-engine/tree/engine-35b
- Contenedor del motor: ghcr.io/guevae2/paoai-engine:2.3.0
