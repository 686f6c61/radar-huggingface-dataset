# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B es una derivación del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el ingeniero Jeremy "ShoeMoney" Schoemaker. Se trata de una edición de pesos que aplica ablación direccional mediante la herramienta Heretic para eliminar el circuito de rechazo del modelo base, dando lugar a una variante sin censura (abliterated/uncensored) orientada a contenido NSFW. El resultado se distribuye cuantizado en formato MLX (4 bits para el núcleo y 8 bits para la tabla n-gram), pensado específicamente para ejecución en Apple Silicon.

La arquitectura subyacente es un transformer MoE con aproximadamente 35B parámetros en el backbone lingüístico y unos 3B activos por token, distribuidos en 256 expertos enrutados a lo largo de 40 capas. Además, incorpora una tabla n-gram de unos 20B parámetros y una cabeza nativa de predicción multi-token (MTP) que se conserva intacta tras la edición de pesos. El repositorio ocupa 45,5 GB y declara 56.823.261.843 parámetros totales en safetensors.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de edición de modelos (ablación direccional con Heretic) aplicada a un MoE moderno; por otro, sirve de ejemplo de los riesgos y caveats asociados a distribuir modelos sin salvaguardas. La licencia declarada es Apache 2.0, heredada del modelo base, y el modelo está marcado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla n-gram y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B en el backbone lingüístico + ~20B en la tabla n-gram |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits (núcleo oQ4e) + tabla n-gram a 8 bits (grupo 32); también existen variantes MLX 3/6/8 bits, GGUF y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y BF16 en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa a lo largo de 40 capas, lo que da un total de aproximadamente 35B parámetros en el backbone con unos 3B activos por token. A ello se suma una tabla n-gram de unos 20B parámetros y una cabeza nativa de predicción multi-token (MTP), que actúa como draft head para decodificación especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO en el modelo base.

La edición de pesos consiste en una ablación direccional aplicada con un fork de Heretic (rama feat/qwen4-moe-official). Según el autor, se localiza la dirección interna que gobierna el rechazo y se elimina de todas las capas directamente en los pesos, con un ajuste posterior para preservar el resto del comportamiento. La cuantización se realizó con oMLX v0.8.5 (oQ4e) para el núcleo y 8 bits para la tabla n-gram, manteniendo la cabeza MTP. No se proporcionan métricas de entrenamiento, número de tokens ni detalles del dataset de calibración de la cuantización.

## Capacidades

- Generación de texto y conversación multi-turno en formato MLX.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta variante).
- Decodificación especulativa mediante la cabeza MTP nativa conservada.
- Tabla n-gram de ~20B parámetros que actúa como componente adicional del modelo.
- Comportamiento sin rechazo (zero refusals según el autor): no activa negativas reflexivas ante peticiones que el modelo base rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre edición de modelos: la variante permite estudiar el efecto de la ablación direccional sobre un MoE de ~35B, comparando comportamiento con el modelo base y midiendo la preservación de capacidades tras la eliminación del circuito de rechazo.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa para adultos en la que el modelo base activaría rechazos; el autor declara cero rechazos, lo que lo hace adecuado para este nicho concreto.
- Evaluación de robustez y seguridad: útil como modelo "sin salvaguardas" en pipelines de red teaming para probar clasificadores de contenido, filtros de salida y sistemas de moderación.
- Despliegue local en Apple Silicon: el formato MLX 4 bits con tabla n-gram a 8 bits está optimizado para Macs con memoria unificada, permitiendo inferencia local sin GPU dedicada.
- Experimentación con decodificación especulativa: la cabeza MTP conservada permite medir aceleraciones de decodificación en hardware Apple frente a variantes sin draft head.
- Prototipado de asistentes conversacionales en local: para desarrolladores que necesiten un modelo conversacional de gran tamaño ejecutándose íntegramente en un Mac, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona recuentos de rechazos y una puntuación KL medidas con el método de Heretic, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio MLX 4 bits ocupa 45,5 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible; en la práctica, un Mac con 64 GB o más es el mínimo razonable.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra) con memoria unificada suficiente. Para las variantes GGUF o BF16 se requeriría hardware NVIDIA (A100, H100) o configuraciones multi-GPU, aunque no se detallan en la información disponible.
- Cabe en GPU de consumo: en el caso de Apple Silicon, sí en configuraciones Max/Ultra; en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabría la variante de 4 bits tal cual, y habría que recurrir a cuantizaciones menores (existe una variante MLX 3 bits, pero está orientada a MLX, no a CUDA).
- Opciones de despliegue: MLX (librería mlx), con la variante GGUF para llama.cpp/Ollama y BF16 para frameworks estándar. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B (esta ficha) | 56,8B (35B backbone + 20B n-gram) | ~3B | no disponible | Apache 2.0 | MLX, GGUF, BF16 | Abliterated, sin rechazos, NSFW |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone + n-gram | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original con salvaguardas |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | variable | variable | No verificadas en la información disponible |

La comparación cuantitativa de rendimiento con el modelo base u otras variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: el autor declara cero rechazos y ausencia de red de seguridad; puede generar contenido dañino, ilegal o sexual explícito sin filtro.
- Marcado como not-for-all-audiences: no apto para menores ni para entornos públicos sin moderación.
- Riesgo de alucinación: al ser una variante editada de un modelo base, mantiene el riesgo de alucinación del original, agravado por la ausencia de rechazos que podrían frenar afirmaciones no verificadas.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base, que tampoco se detallan.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el contenido generado y su uso son responsabilidad del usuario; conviene revisar las obligaciones de atribución.
- La edición de pesos puede degradar capacidades no medidas: la model card no aporta benchmarks que confirmen la preservación del rendimiento del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- La model card incluye contenido sensible (notas sobre el fallecimiento del autor de Heretic y recursos de prevención del suicidio); se recomienda tratarlo con cuidado en contextos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 3 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Fork de Heretic usado: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
