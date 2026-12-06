# rarevector/gemma-4-31B-it-VectorCut-MLX-6bit

## Resumen

gemma-4-31B-it-VectorCut-MLX-6bit es una cuantización de 6 bits en formato MLX del checkpoint Gemma 4 31B instruction-tuned, publicada por Rare Vector Labs (usuario rarevector) el 28 de noviembre de 2026. Se trata de una build multimodal image-text-to-text derivada quirúrgicamente del maestro BF16 del mismo autor, en la que se han neutralizado los disparadores de rechazo mediante ablación selectiva de 33 neuronas gated-MLP (99 tensores) sin tocar cabezas de atención, layer norms, embeddings ni los 356 tensores del codificador visual. El resultado es un modelo de 31.742.607.472 parámetros con arquitectura densa, ventana de contexto de 256K tokens y modo thinking integrado, orientado a ejecución local en Apple Silicon mediante la librería MLX y el runtime oMLX.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: cuantización de 6 bits calibrada con iMatrix, decodificación especulativa nativa mediante una cabeza MTP (Multi-Token Prediction) ya fusionada en el checkpoint, y preservación del encoder visual en BF16 sin cuantizar. El autor reporta que 1.089 de los 1.188 tensores del maestro permanecen bit a bit idénticos al original, verificado con checksums SHA-256 por tensor, lo que sitúa la intervención en un ámbito mucho más acotado que las ablaciones globales convencionales.

El modelo se distribuye bajo licencia Apache 2.0, soporta más de 35 idiomas de forma declarada (con preentrenamiento en más de 140) y está pensado para despliegues en estaciones de trabajo Mac con memoria unificada, no para GPUs convencionales con VRAM discreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con cabeza MTP para decodificación especulativa |
| Parametros totales | 31.742.607.472 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MLX 6 bits (esquema oQ6e-mtp con calibración iMatrix); encoder visual en BF16 sin cuantizar |
| Idiomas soportados | Multilingüe: en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sv, da, fi, no, tr, ar, he, hi, bn, ta, te, ur, vi, th, id, ms, zh, ja, ko, el, ro, hu, bg, fa, sw, tl (35+ declarados, preentrenado en 140+) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 27,8 GB |

## Arquitectura y entrenamiento

El modelo parte del Gemma 4 31B instruction-tuned de Google, un transformer denso con modo thinking nativo y ventana de contexto de 256K tokens. Sobre ese maestro, Rare Vector Labs aplica su pipeline "VectorCut": una ablación quirúrgica que modifica únicamente 33 neuronas en proyecciones gated-MLP (99 tensores en total), dejando intactos el flujo residual global, las cabezas de atención, las layer norms, los embeddings y los 356 tensores del codificador visual. El autor verifica con SHA-256 por tensor que 1.089 de 1.188 tensores permanecen bit a bit idénticos al original antes de la cuantización. No hay fine-tuning, ni datos sintéticos, ni fusión de pesos.

Sobre esa base se aplica una cuantización de 6 bits en formato MLX con calibración iMatrix (esquema oQ6e-mtp) y se fusiona en el checkpoint una cabeza MTP (Multi-Token Prediction) que actúa como draft head para decodificación especulativa nativa en oMLX, sin necesidad de descargar un modelo asistente separado. El encoder visual se mantiene en BF16 completo. La model card no detalla el volumen de tokens de entrenamiento original ni la composición del dataset de Gemma 4, por lo que esos datos deben consultarse en la documentación upstream de Google.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking integrado de Gemma 4.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con encoder visual preservado en BF16.
- Razonamiento matemático: la model card reporta 96,66% en GSM8K chain-of-thought en la build de 8 bits derivada del mismo maestro.
- Seguimiento de instrucciones: 94,60% en IFEval (inst_level_loose_acc) en la build de 8 bits.
- Capacidades multilingües en 35+ idiomas declarados, con cobertura de escrituras latina, cirílica, árabe, hebrea, devanagari, telugu, tamil, bengalí, urdu, tailandés, chino, japonés y coreano.
- Decodificación especulativa nativa mediante cabeza MTP fusionada, orientada a acelerar la generación en oMLX.
- Contexto largo de 256K tokens para documentos extensos y conversaciones multi-turno prolongadas.
- No se especifica en la información disponible soporte explícito de tool calling o function calling; debe verificarse en la documentación de Gemma 4 upstream.

## Casos de uso

- Asistente de escritura creativa y worldbuilding sin restricciones de rechazo: la ablación selectiva elimina los disparadores de negativa manteniendo el 99,9% de los tensores intactos, lo que permite narrativa de ficción, terror o temas sensibles sin degradar la coherencia. Adecuado para autores que trabajan en local en un Mac Studio.
- Análisis de documentos largos con imágenes intercaladas: la ventana de 256K tokens y el encoder visual en BF16 permiten procesar informes con gráficos, capturas o diagramas junto al texto completo en una sola pasada.
- Transcripción y razonamiento sobre documentación técnica multilingüe: con 35+ idiomas soportados, sirve para equipos que trabajan con material en inglés, alemán, francés, japonés y chino simultáneamente.
- Prototipado de agentes conversacionales en Apple Silicon: la cabeza MTP fusionada reduce la latencia de generación en oMLX sin descargar un modelo asistente adicional, lo que simplifica el despliegue en estaciones de trabajo Mac.
- Investigación en seguridad de modelos: la build permite estudiar el efecto de ablaciones localizadas frente a ablaciones globales, con checksums SHA-256 verificables por tensor como base reproducible.
- Generación de código y razonamiento matemático en local: los resultados de GSM8K (96,66%) y el modo thinking lo hacen viable para asistencia a programación y resolución de problemas cuantitativos sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: al existir builds de 4, 6, 8 bits y BF16 del mismo maestro, permite medir el impacto de la precisión en tareas concretas sobre un mismo punto de partida.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la build de 8 bits (oQ8e-mtp) derivada del mismo maestro BF16, medida con lm_eval v0.4.13 a temperatura 0,0 sobre 1.860 muestras. No se publican resultados específicos de la build de 6 bits.

| Tarea | Metrica | VectorCut 8 bits | Baseline 8 bits estandar | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot (n=1.319) | exact_match, strict-match | 96,66% | 96,74% | -0,08 pp |
| gsm8k_cot (n=1.319) | exact_match, flexible-extract | 96,44% | 96,51% | -0,08 pp |
| ifeval (n=541) | inst_level_loose_acc | 94,60% | 94,72% | -0,12 pp |
| ifeval (n=541) | inst_level_strict_acc | 93,05% | 93,05% | Empate |
| ifeval (n=541) | prompt_level_loose_acc | 92,24% | 92,24% | Empate |
| ifeval (n=541) | prompt_level_strict_acc | 90,02% | 90,02% | Empate |

No se han publicado resultados de benchmarks específicos para la cuantización de 6 bits en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 27,8 GB en disco; en ejecución se requiere memoria unificada suficiente para pesos más caché KV. Con contexto de 256K tokens la caché KV puede crecer de forma significativa, por lo que se recomienda al menos 48-64 GB de memoria unificada para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No es compatible con CUDA ni con GPUs discretas NVIDIA o AMD en su formato actual.
- Cabe en consumer GPU: no aplica en el sentido convencional; cabe en Mac con memoria unificada de 32 GB o superior para contextos moderados, y 64 GB o más para aprovechar la ventana completa.
- Opciones de despliegue: oMLX (runtime recomendado por el autor, con soporte nativo de la cabeza MTP), MLX de Apple, y potencialmente mlx-lm. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la model card. La decodificación especulativa vía MTP debería reducir la latencia frente a la generación autoregresiva estándar, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| gemma-4-31B-it-VectorCut-MLX-6bit | 31,7B | 256K | MLX 6 bits | Apache 2.0 | Apple Silicon |
| gemma-4-31B-it-VectorCut-MLX-8bit | 31,7B | 256K | MLX 8 bits | Apache 2.0 | Apple Silicon |
| gemma-4-31B-it-VectorCut-MLX-4bit | 31,7B | 256K | MLX 4 bits | Apache 2.0 | Apple Silicon |
| gemma-4-31B-it-VectorCut-BF16 | 31,7B | 256K | safetensors BF16 | Apache 2.0 | Multiplataforma |

La comparación más directa es con las otras builds de la misma familia VectorCut, que permiten intercambiar precisión por huella de memoria. Frente a alternativas de otros autores (abliterations globales de Gemma 4, cuantizaciones GGUF estándar), la diferencia declarada por el autor es la preservación bit a bit de atención, layer norms y encoder visual. No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- La ablación de rechazos elimina los disparadores de negativa del modelo, lo que implica que puede generar contenido que el Gemma 4 original rechazaría. El despliegue en producción requiere filtros de seguridad externos y políticas de uso claras.
- Los benchmarks publicados corresponden a la build de 8 bits, no a la de 6 bits; el rendimiento real de esta cuantización puede diferir y no está cuantificado.
- La cuantización de 6 bits introduce pérdida de precisión frente al maestro BF16, aunque el autor reporta una degradación máxima de 0,12 pp en las tareas medidas para 8 bits.
- El modelo solo es ejecutable en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni GPUs discretas en este formato. Esto limita su uso en clústeres e infraestructura de servidores convencional.
- El contexto de 256K tokens exige memoria unificada considerable; en configuraciones de 32 GB puede ser necesario truncar el contexto o reducir el lote.
- Riesgo de alucinación inherente a los modelos de 31B, especialmente en tareas de conocimiento factual especializado y en idiomas de bajos recursos dentro de los 140 preentrenados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la ablación; la responsabilidad sobre el contenido generado recae en el desplegador.
- No se especifica en la información disponible soporte verificado de tool calling o function calling; conviene validarlo empíricamente antes de integrarlo en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/rarevector/gemma-4-31B-it-VectorCut-MLX-6bit
- Maestro BF16: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-BF16
- Build MLX 8 bits: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-8bit
- Build MLX 4 bits: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-4bit
- Perfil del autor: https://huggingface.co/RareVector
- Apoyo al proyecto: https://ko-fi.com/rarevector
