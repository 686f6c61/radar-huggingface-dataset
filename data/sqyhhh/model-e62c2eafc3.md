# sqyhhh/model-e62c2eafc3

## Resumen

`sqyhhh/model-e62c2eafc3` es un checkpoint de investigación derivado de Qwen2.5-Coder-14B-Instruct mediante un ajuste fino supervisado (SFT) de dos épocas y 296 actualizaciones. Lo publica el usuario `sqyhhh` en Hugging Face con licencia Apache 2.0 y pesos en BF16 completos (14.770.033.664 parámetros), empaquetados en seis shards safetensors que suman 29,6 GB de repositorio.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y la ventana de contexto de su base, y está orientado a generación de código y conversación técnica. Su interés práctico es limitado: se trata de un experimento de fine-tuning con 66 descargas y sin model card detallada, por lo que debe tratarse como un artefacto reproducible de investigación más que como un modelo listo para producción.

La relevancia actual es la de un caso de estudio sobre SFT de un modelo de código de 14B con trazabilidad explícita (revisión base, semilla de evaluación, identificador de checkpoint y digests SHA-256 de los ficheros), lo que facilita reproducir o auditar el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-14B-Instruct) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, BF16, 29,6 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de `Qwen/Qwen2.5-Coder-14B-Instruct` (revisión `aedcc2d42b622764e023cf882b6652e646b95671`), con arquitectura transformer decoder-only propia de la familia Qwen2. El entrenamiento consistió en dos épocas de SFT, equivalentes a 296 pasos de actualización, según indica la model card. No se documenta el dataset utilizado, la composición de las muestras, el número de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

La model card aporta trazabilidad inusual para un checkpoint de investigación: identifica la semilla de evaluación (20261004), el identificador del checkpoint (`62881afcf71c7eb59852c523e0fca53b7f6709587d64d805d9f30f10a6d5f5a7`) y remite a `snapshot_sha256.json` para los digests de cada fichero. Los seis shards de pesos coinciden con el checkpoint usado en la evaluación. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de las propias de la base.

## Capacidades

- Generación de texto y código en formato conversacional, heredadas del ajuste instruct de Qwen2.5-Coder-14B-Instruct.
- Razonamiento sobre código y tareas de programación (el tag `code` está presente en los metadatos).
- Soporte de conversación multi-turno, según el tag `conversational` y la naturaleza instruct de la base.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, según los tags del Hub.
- Capacidades de tool calling, agentes, matemáticas o visión: no disponibles en la información proporcionada para este checkpoint concreto.

## Casos de uso

- Evaluación de experimentos de SFT: el checkpoint sirve para comparar el efecto de 296 pasos de ajuste supervisado frente al Qwen2.5-Coder-14B-Instruct original en tareas de código, usando la semilla de evaluación documentada.
- Reproducción de investigación: los digests SHA-256 y el identificador de checkpoint permiten verificar que los pesos evaluados son exactamente los publicados.
- Generación de código asistida en entornos de laboratorio: puede cargarse con Transformers y el tokenizer incluido para probar completados de código y revisar manualmente la salida antes de usarla.
- Benchmarking interno de modelos de 14B: como punto de comparación en pipelines de evaluación propios frente a otros fine-tunes de la misma base.
- Estudio de deriva tras fine-tuning: analizar si el SFT degrada capacidades conversacionales o de instrucciones del modelo base.
- Base para nuevos ajustes: al estar en BF16 completo y con licencia Apache 2.0, puede reutilizarse como punto de partida para SFT o LoRA adicionales en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 30 GB de pesos, por lo que se necesitan aproximadamente 32-40 GB de VRAM considerando caché KV y overhead.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o A6000 (48 GB).
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); sería necesario cuantizar a 8 bits (aprox. 15-16 GB) o 4 bits (aprox. 8-9 GB), aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: Transformers (soporte confirmado por la model card y el tokenizer incluido), text-generation-inference (tag `text-generation-inference`), y en principio vLLM o llama.cpp si se generan conversiones, no documentadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sqyhhh/model-e62c2eafc3 | 14,77B | no disponible | Apache 2.0 | SFT de 2 épocas (296 updates) sobre Qwen2.5-Coder-14B-Instruct; 66 descargas |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,77B | no disponible en esta ficha | Apache 2.0 | Modelo base oficial, ampliamente evaluado y con cuantizaciones publicadas |
| Qwen2.5-Coder-7B-Instruct | ~7,6B | no disponible en esta ficha | Apache 2.0 | Alternativa más ligera de la misma familia, apta para GPU de consumo en cuantización |

La comparación con otros fine-tunes de la misma base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación sin model card detallada: no se documentan dataset, hiperparámetros completos ni evaluación de regresiones.
- Riesgo de alucinación y de código incorrecto: la propia model card advierte de revisar el código generado antes de usarlo.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado para este ajuste.
- Longitud de contexto no documentada en la ficha; debe consultarse la del modelo base antes de asumir valores.
- Sin cuantizaciones oficiales: el despliegue en GPU de consumo exige conversión propia.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tune no auditado conviene validar su comportamiento antes de integrarlo en producción.
- Con 66 descargas y 0 likes, no hay evidencia comunitaria de calidad ni reportes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/sqyhhh/model-e62c2eafc3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
