# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B MLX 6-bit es una versión modificada del modelo base Qwen/Qwen4-35B-A3B, publicada por el ingeniero Jeremy "ShoeMoney" Schoemaker. La modificación consiste en una ablación direccional (abliteration) mediante la herramienta Heretic, que elimina la dirección interna responsable de las negativas reflexivas del modelo, dando como resultado un modelo sin mecanismos de rechazo. Se distribuye cuantizado a 6 bits en formato MLX, optimizado para Apple Silicon, conservando la cabeza de predicción multi-token (MTP) nativa del modelo original.

El modelo base es una arquitectura MoE (mezcla de expertos) con aproximadamente 35B parámetros en el backbone lingüístico y unos 3B activos por token, distribuidos en 256 expertos enrutados a lo largo de 40 capas, más una tabla de n-gramas de unos 20B parámetros y una cabeza MTP. El repositorio real contiene 56.823.261.843 parámetros en safetensors y ocupa 48,7 GB.

La relevancia de esta ficha es doble: por un lado documenta una técnica de edición de pesos (abliteration) aplicada a un MoE de gran tamaño con cuantización MLX; por otro, es un modelo explícitamente marcado como no apto para todas las audiencias (NSFW, uncensored), lo que exige advertencias claras sobre su uso responsable y su idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 256 expertos enrutados por capa en 40 capas, más tabla de n-gramas y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B en el backbone lingüístico y ~20B en la tabla de n-gramas |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit, 4-bit, 6-bit (oQ6e, oQe enhanced con calibración imatrix), 8-bit, 4-bit con tabla n-gram a 8-bit; también GGUF y BF16 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); también GGUF y BF16 en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados en cada una de las 40 capas, activando aproximadamente 3B parámetros por token sobre un total de ~35B en el backbone. Incorpora además una tabla de n-gramas de unos 20B parámetros y una cabeza de predicción multi-token (MTP) nativa, que permite decodificación especulativa integrada. Sobre esta base, el autor aplica una ablación direccional mediante un fork de Heretic: se identifica la dirección interna que gobierna las negativas reflexivas y se elimina de cada capa directamente en los pesos, ajustando después para preservar el resto del comportamiento del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantización se realizó con oMLX v0.8.5 en formato oQ6e (oQe enhanced, calibrado con imatrix), conservando la cabeza MTP. El autor indica que el método es abierto y reproducible mediante su fork de Heretic, y publica hashes SHA-256 para verificar la integridad de las copias. No se detalla la composición del dataset de calibración de la cuantización ni el proceso exacto de ajuste tras la ablación.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: capacidades propias del backbone de ~35B parámetros, aunque no se documentan resultados concretos.
- Generación de código: presumiblemente presente en el modelo base, sin datos específicos en la información disponible.
- Sin mecanismos de rechazo: la ablación elimina la dirección de negativa reflexiva en todas las capas, por lo que el modelo no declina peticiones por contenido.
- Cabeza MTP nativa conservada, lo que habilita decodificación especulativa y potencialmente mayor velocidad de generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y edición de pesos: el modelo sirve como caso de estudio reproducible para analizar cómo la ablación direccional afecta al comportamiento de un MoE de gran tamaño, comparando con el modelo base y con las variantes de 3, 4 y 8 bits publicadas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa adulta donde el modelo base rechazaría contenido; el autor lo orienta explícitamente a contenido NSFW.
- Evaluación de seguridad y red teaming: útil para probar la eficacia de filtros externos y sistemas de moderación, ya que el modelo no incorpora rechazo interno y permite medir el rendimiento de capas de seguridad añadidas.
- Desarrollo local en Apple Silicon: la cuantización MLX 6-bit permite ejecutar un MoE de ~35B en equipos Mac con memoria unificada suficiente, sin depender de GPUs NVIDIA.
- Experimentación con decodificación especulativa: la cabeza MTP conservada permite investigar y medir aceleraciones de inferencia en MLX frente a la decodificación autoregresiva estándar.
- Prototipado de asistentes conversacionales de dominio abierto: para entornos controlados donde se requiere un modelo sin negativas y se dispone de moderación externa.
- Comparación de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits, lo que facilita estudiar el compromiso entre calidad y tamaño en un MoE con tabla de n-gramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona recuentos de negativas y una puntuación KL medidas con el método de Heretic, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio de 6 bits ocupa 48,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y superiores); no es un formato para GPUs NVIDIA. Para las variantes GGUF o BF16 podrían usarse GPUs con suficiente VRAM, pero no se especifican modelos concretos.
- Cabe en consumer GPU: en el ecosistema Apple, requiere equipos con memoria unificada de 64 GB o superior para el formato de 6 bits; las variantes de 3 y 4 bits reducen el requisito. En GPUs de consumo NVIDIA, el formato MLX no es aplicable directamente.
- Opciones de despliegue: MLX (librería mlx), con las variantes GGUF para llama.cpp u Ollama y BF16 para otros runners; no se documentan opciones como vLLM o TGI para este repositorio concreto.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 6-bit | ~56,8B totales, ~3B activos | no disponible | Apache 2.0 | MLX | Abliterado, sin rechazo, NSFW |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con rechazo y alineación |
| ShoeMoney Qwen4-35B-A3B MLX 3-bit | ~56,8B totales, ~3B activos | no disponible | Apache 2.0 | MLX | Misma edición, cuantización más agresiva |
| ShoeMoney Qwen4-35B-A3B GGUF | ~56,8B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Misma edición, para llama.cpp/Ollama |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de mecanismos de rechazo: la ablación elimina la dirección de negativa en todas las capas, por lo que el modelo no declina peticiones dañinas, ilegales o sexuales; el autor advierte explícitamente que no queda red de seguridad.
- Contenido NSFW y marcado not-for-all-anatages: el repositorio está etiquetado como no apto para todas las audiencias; no debe desplegarse en entornos accesibles a menores ni sin moderación externa.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; como todo modelo generativo, puede producir información falsa con aparente seguridad.
- Sesgos: no se documentan análisis de sesgo del modelo base ni del proceso de ablación; la eliminación de la dirección de rechazo puede alterar otros comportamientos de forma no medida.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el uso en producción son responsabilidad del usuario; el autor no ofrece garantías.
- Verificación de integridad: el autor publica hashes SHA-256 y recomienda verificarlos antes de ejecutar copias no descargadas de la página oficial.
- Formato MLX: no es portable a GPUs NVIDIA sin reconvertir a GGUF u otro formato; el rendimiento en hardware no Apple no está documentado.
- Fecha de creación futura (2026-12-06): el repositorio tiene pocas descargas (62) y ningún like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de Heretic del autor: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- Libros del autor: https://shoemoneybooks.com
- GitHub del autor: https://github.com/shoemoney
- LinkedIn del autor: https://www.linkedin.com/in/shoemoney
- X del autor: https://x.com/shoemoney
- YouTube del autor: https://youtube.com/shoemoney
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante MLX 4-bit + n-gram 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Noticia sobre el fallecimiento de p-e-w (heise): https://www.heise.de/en/news/Heretic-developer-Philipp-Emanuel-Weidmann-has-died-11547929.html
- Noticia sobre el fallecimiento de p-e-w (Indian Express): https://indianexpress.com/article/india/german-ai-researcher-philipp-emanuel-weidmann-heretic-founder-found-dead-github-post-10986683/
