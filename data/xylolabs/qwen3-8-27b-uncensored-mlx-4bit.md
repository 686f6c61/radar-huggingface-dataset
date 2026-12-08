# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una conversión y modificación del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs (la model card referencia internamente la cuenta hletrd). Se trata de una versión "abliterated": se ha eliminado de los pesos la dirección de rechazo (refusal direction) del modelo original, de modo que el modelo deja de negarse a responder ante determinadas peticiones. Sobre esa base se ha realizado una cuantización a 4 bits en formato MLX, pensada para su ejecución en hardware Apple Silicon mediante la librería mlx-lm.

El modelo conserva la arquitectura del Qwen3.8-27B original (familia qwen3_5, transformer denso de aproximadamente 26.900 millones de parámetros), pero la conversión es solo de texto: la torre de visión y la capa MTP (multi-token prediction) del modelo base se han dejado fuera. El resultado es un checkpoint de 16,81 GB que ocupa 16,8 GB en el repositorio.

Su relevancia es doble: por un lado, ofrece una vía práctica de ejecutar un modelo de ~27B en equipos Mac con memoria unificada de 36 GB o más; por otro, documenta con métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 la pérdida de calidad introducida por la cuantización a 4 bits. Es un modelo orientado a experimentación e investigación, no a despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5), conversión MLX; sin torre de visión ni capa MTP |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 121K tokens en configuración de 36 GB de memoria unificada; hasta 256K con 64 GB o más (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (este repositorio); existe una variante de 8 bits publicada por el mismo autor (28,58 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 26,9 mil millones de parámetros. La intervención del autor consiste en tres pasos: eliminación de la dirección de rechazo de los pesos (técnica conocida como abliteration), conversión al formato MLX para su uso con mlx-lm y cuantización a 4 bits. No se ha realizado un reentrenamiento ni un ajuste fino supervisado adicional según la información disponible; se trata, por tanto, de una modificación de pesos, no de un nuevo entrenamiento. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

Como innovaciones técnicas destacables, la conversión excluye la torre de visión y la capa MTP del modelo original, lo que reduce el tamaño y simplifica el despliegue a costa de perder capacidades multimodales y de predicción multi-token. El modelo conserva el modo de razonamiento (thinking) activado por defecto: la model card indica que "piensa" de serie y que puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`. El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo modificado (no frente al Qwen original): divergencia KL de 0,039687 en WikiText-2 con un acuerdo top-1 del 90,82%, KL de 0,045670 en chat con top-1 del 91,76% y KL de 0,040544 en un conjunto held-out con top-1 del 89,25%. En una prueba de siete preguntas, la versión 4 bits acierta 7/7, igual que BF16.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat.
- Razonamiento con modo thinking activado por defecto, desactivable por configuración de plantilla de chat.
- Respuestas sin rechazo ante peticiones que el modelo base declinaría, por la eliminación de la dirección de rechazo.
- Ejecución local en Apple Silicon mediante mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Capacidades multimodales (visión): no disponibles en esta conversión, la torre de visión se ha excluido.
- Predicción multi-token (MTP): no disponible, la capa se ha excluido.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo al que se le ha eliminado la dirección de rechazo, comparando respuestas con el Qwen3.8-27B original en tareas controladas de evaluación de sesgos y negativas.
- Despliegue local en Mac: con 16,81 GB de pesos cabe en un Mac Studio con 36 GB de memoria unificada, lo que permite ejecutar un modelo de ~27B en hardware de sobremesa Apple sin GPU dedicada.
- Prototipado de asistentes conversacionales: el modo chat de mlx-lm y el contexto de hasta 121K tokens en configuraciones de 36 GB permiten mantener conversaciones largas con historial extenso durante el desarrollo.
- Generación de texto creativo sin restricciones: útil para experimentar con escritura de ficción, guiones o contenido donde el modelo base aplicaría filtros de rechazo, siempre con revisión humana posterior.
- Evaluación de cuantización: las métricas KL y top-1 publicadas permiten usar este checkpoint como referencia para medir el impacto de la cuantización 4 bits frente a 8 bits o BF16 en pipelines propios.
- Experimentos de razonamiento con y sin thinking: la posibilidad de activar o desactivar el modo de razonamiento por configuración facilita comparar latencia y calidad en tareas de razonamiento de varios pasos.
- Base para ajuste fino ligero: al estar en formato MLX y licencia Apache 2.0, puede servir como punto de partida para LoRA o adaptaciones locales en flujos de mlx-lm.

## Benchmarks y rendimiento

La model card no incluye resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo publica métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo modificado:

| Metrica | Valor (MLX 4-bit) |
|---|---|
| Tamano | 16,81 GB |
| WikiText-2 KL | 0,039687 |
| WikiText-2 top-1 | 90,82% |
| Chat KL | 0,045670 |
| Chat top-1 | 91,76% |
| Held-out KL | 0,040544 |
| Held-out top-1 | 89,25% |
| Prueba de 7 preguntas | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,81 GB de pesos en 4 bits; la model card indica que funciona con 36 GB de memoria unificada (Mac Studio M5 Max, GPU de 32 núcleos) con contexto de 121K tokens.
- Para contexto completo de 256K se recomienda 64 GB de memoria unificada o más (Mac Studio M5 Max de 40 núcleos, M5 Ultra de 96 GB o superior).
- Variante de 8 bits: 28,58 GB, requiere 48 GB de memoria unificada como mínimo según la tabla del autor.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX está pensado para Apple Silicon. No hay información sobre conversiones a otros backends.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de al menos 36 GB.
- Opciones de despliegue: mlx-lm 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | ~26,9B | 121K (36 GB) / 256K (64 GB+) | 4 bits MLX | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B (base) | ~26,9B | no disponible | BF16 y otras | Apache 2.0 (segun el modelo base) | Hugging Face |
| Variante MLX 8-bit del mismo autor | ~26,9B | 80K-256K segun memoria | 8 bits MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento real frente al modelo base ni frente a otras alternativas de la misma categoría. La comparación se limita a parámetros, contexto, cuantización y licencia.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo (abliteration) reduce los mecanismos de seguridad del modelo base; puede generar contenido dañino, ilegal o sesgado sin filtros. No es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no se documenta ninguna evaluación específica; al ser una modificación de pesos y no un reentrenamiento, se heredan los riesgos del modelo base, no cuantificados en la información disponible.
- La cuantización a 4 bits introduce pérdida de calidad medible: acuerdo top-1 del 89,25%-91,76% frente a BF16 según el conjunto de evaluación, con divergencia KL de aproximadamente 0,04.
- Pérdida de capacidades: sin torre de visión ni capa MTP, el modelo no puede procesar imágenes ni aprovechar la predicción multi-token del original.
- Contexto limitado por hardware: 121K tokens con 36 GB de memoria unificada, frente a los 256K que alcanza con 64 GB o más.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equilibrado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que ha modificado los pesos y que debe consultarse el archivo NOTICE; conviene verificar las obligaciones de atribución.
- Solo funciona con mlx-lm en Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros backends.
- Modelo con muy poca tracción (285 descargas, 0 likes) y publicado recientemente; no hay validación independiente de su calidad ni de su comportamiento.
- La model card contiene referencias internas a la cuenta hletrd en lugar de Xylolabs, lo que puede generar confusión sobre la autoría y la procedencia de los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia (referenciada en la model card): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
