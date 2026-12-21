# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit es una cuantización en 3 bits del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, convertida y empaquetada por Xylolabs en formato MLX para su ejecución en silicio de Apple (chips M1/M2/M3/M4). El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas, atención GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. La variante Thinking-2507 está entrenada exclusivamente en modo de razonamiento, con cadenas de pensamiento más largas y mejoras notables en matemáticas, lógica, código y uso de herramientas.

La relevancia de esta ficha radica en que ofrece una versión extremadamente compacta (2,06 GB de pesos) de un modelo de razonamiento de 4B, pensada para entornos con memoria muy limitada en Apple Silicon. El compromiso es claro: se reduce drásticamente la huella de memoria a costa de una pérdida medible de fidelidad respecto al modelo BF16 de referencia (KL de 0,10 en WikiText-2, top-1 del 87,28 %). Es una opción práctica para prototipado local, inferencia en portátiles y despliegues donde el presupuesto de memoria es la restricción dominante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica también versiones 4-bit y 8-bit |
| Idiomas soportados | No disponible en la ficha del cuantizador; el modelo base Qwen3 es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 2,1 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atención de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave-valor, y 4.000 millones de parámetros totales (3.600 millones excluyendo embeddings). La variante 2507 se entrenó en dos fases (pretraining y post-training) con el objetivo de escalar la capacidad de razonamiento del Qwen3-4B original, mejorando la profundidad y calidad de las cadenas de pensamiento. Según la model card del modelo base, incorpora mejoras en razonamiento lógico, matemáticas, ciencia, código y alineación con preferencias humanas, además de una comprensión de contexto largo de 256K tokens.

Una particularidad importante es que esta versión solo admite modo thinking: no requiere especificar `enable_thinking=True` y la plantilla de chat incluye por defecto la etiqueta think de apertura, por lo que es normal que la salida contenga solo la etiqueta de cierre sin la de apertura. El cuantizador Xylolabs no detalla la composición del dataset ni si hubo RLHF o DPO específicos; esa información no está disponible en la documentación proporcionada. La cuantización se realizó con la librería MLX de Apple, orientada a inferencia eficiente en chips Apple Silicon.

## Capacidades

- Generación de texto y razonamiento complejo con cadenas de pensamiento largas (modo thinking obligatorio).
- Razonamiento matemático y científico avanzado, con mejoras sustanciales frente a la versión Qwen3-4B Thinking original (AIME25: 81,3; GPQA: 65,8).
- Generación de código y resolución de problemas de programación (LiveCodeBench v6: 55,2; CFEval: 1852).
- Soporte de tool calling y function calling, con buen rendimiento en BFCL-v3 (71,2) y tareas de agentes TAU.
- Capacidades de agente multi-paso, con mejoras marcadas en TAU2-Retail (53,5) y TAU2-Airline (58,0).
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües (MultiIF: 77,3; MMLU-ProX: 64,2; INCLUDE: 64,4), aunque el detalle de idiomas no está disponible en la ficha del cuantizador.
- Instrucciones y alineación mejoradas (IFEval: 87,4; Arena-Hard v2: 34,9).
- Escritura creativa y generación de texto de calidad (WritingBench: 83,3).

## Casos de uso

- Razonamiento matemático asistido en local: el modelo puede resolver problemas de competición (AIME25: 81,3) ejecutándose en un Mac con 8-16 GB de RAM unificada, útil para investigadores que necesitan un asistente de matemáticas sin depender de la nube.
- Agentes autónomos de atención al cliente: con 262K tokens de contexto y tool calling (BFCL-v3: 71,2), puede gestionar conversaciones multi-turno largas e invocar APIs de pedidos, reservas o consultas, integrándose en flujos TAU-like.
- Generación y revisión de código en pipelines de CI/CD: su rendimiento en LiveCodeBench v6 (55,2) y CFEval (1852) permite usarlo como revisor de pull requests o generador de tests en entornos con recursos limitados.
- Prototipado de asistentes de razonamiento en portátiles Apple: al ocupar solo 2,06 GB, cabe en MacBooks con 8 GB de memoria unificada, ideal para demos y desarrollo iterativo sin GPU dedicada.
- Análisis de documentos largos: la ventana de 262K tokens permite procesar informes, contratos o artículos científicos completos en una sola pasada, con razonamiento explícito sobre el contenido.
- Educación y tutoría técnica: el modo thinking obligatorio produce explicaciones paso a paso, adecuado para tutores de matemáticas, física o programación que necesitan mostrar el razonamiento.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta versión 3-bit junto a las variantes 4-bit y 8-bit del mismo autor para medir el impacto de la cuantización en tareas de razonamiento.

## Benchmarks y rendimiento

La model card del cuantizador proporciona métricas de fidelidad frente al modelo BF16 de referencia, no benchmarks de tareas. Se muestran a continuación:

| Metrica | 3-bit (este modelo) | 4-bit | 8-bit |
|---|---:|---:|---:|
| Tamano | 2,06 GB | 2,32 GB | 4,27 GB |
| WikiText-2 KL | 0,101756 | 0,055407 | 0,001442 |
| WikiText-2 top-1 | 87,28 % | 88,86 % | 98,27 % |
| Chat KL | 0,104437 | 0,061059 | 0,002618 |
| Chat top-1 | 87,78 % | 89,20 % | 98,65 % |
| Held-out KL | 0,087469 | 0,067007 | 0,001809 |
| Held-out top-1 | 86,24 % | 87,63 % | 97,86 % |
| Answer check | 7/7 | no disponible | no disponible |

El autor advierte que esta versión está por debajo de 4,5 bits por peso y está pensada para uso con memoria limitada. Los benchmarks del modelo base Qwen3-4B-Thinking-2507 (no del cuantizado) publicados por Qwen incluyen: MMLU-Pro 74,0; MMLU-Redux 86,1; GPQA 65,8; AIME25 81,3; HMMT25 55,5; LiveBench 71,8; LiveCodeBench v6 55,2; CFEval 1852; IFEval 87,4; Arena-Hard v2 34,9; BFCL-v3 71,2; TAU2-Retail 53,5; MultiIF 77,3. No se han publicado resultados de benchmarks de tareas específicos para la versión cuantizada a 3 bits.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización 3-bit (pesos de 2,06 GB más overhead de contexto y activaciones). Con contexto largo (262K) el consumo de KV cache crece de forma significativa.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada. No está pensado para GPUs NVIDIA/AMD, ya que el formato MLX es específico de Apple.
- Cabe en consumer GPU: sí, en cualquier Mac con 8 GB o más de memoria unificada; en GPUs NVIDIA no aplica directamente por el formato.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit --prompt "Hello"`), y el resto del ecosistema MLX-LM. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit | 4,0B | 262.144 | MLX 3-bit (2,06 GB) | Apache 2.0 | Este modelo; fidelidad top-1 ~87 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | MLX 4-bit (2,32 GB) | Apache 2.0 | Mayor fidelidad (top-1 ~89 %), +0,26 GB |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | MLX 8-bit (4,27 GB) | Apache 2.0 | Fidelidad casi BF16 (top-1 ~98 %), +2,2 GB |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia original; requiere ~8 GB |

La comparativa natural es con las otras cuantizaciones del mismo autor y con el modelo base BF16. Frente a la versión 4-bit, la 3-bit ahorra solo 0,26 GB pero pierde aproximadamente 1,6 puntos de top-1 en WikiText-2 y duplica el KL; la ganancia de memoria es modesta. Frente a la 8-bit, el ahorro es de 2,2 GB a costa de una pérdida notable de fidelidad. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: KL de 0,10 en WikiText-2 y top-1 del 87,28 %, frente al 98,27 % de la versión 8-bit. No es recomendable para tareas donde la precisión exacta sea crítica.
- El modelo solo funciona en modo thinking, lo que implica cadenas de razonamiento más largas y mayor consumo de tokens y latencia; no es adecuado para respuestas rápidas y directas.
- El formato MLX es exclusivo de Apple Silicon; no se puede desplegar en GPUs NVIDIA, AMD ni en servidores Linux estándar sin conversión previa.
- La ventana de 262K tokens consume una cantidad considerable de KV cache; en equipos con 8 GB de memoria unificada el contexto efectivo será mucho menor.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en conocimiento factual y tareas de dominio especializado.
- Sesgos conocidos del modelo base Qwen3 no detallados en la información proporcionada; se recomienda evaluar en el dominio de aplicación.
- La licencia Apache 2.0 permite uso comercial, pero el cuantizador no ofrece garantías sobre el rendimiento en producción.
- El recuento de descargas (255) y likes (0) indica un modelo poco validado por la comunidad; conviene realizar pruebas propias antes de adoptarlo.
- La fecha de creación (2026-12-07) y actualización (2026-12-20) son posteriores a la información de benchmarks del modelo base; verificar que la versión cuantizada corresponde a la revisión esperada del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-3bit/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
