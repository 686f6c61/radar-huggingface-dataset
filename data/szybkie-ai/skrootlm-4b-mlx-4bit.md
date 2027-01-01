# szybkie-ai/SkrootLM-4B-MLX-4bit

## Resumen
SKROOT-LM-4B MLX 4-bit es una cuantización a 4 bits en formato MLX del modelo SKROOT-LM-4B, un fine-tune experimental de Qwen3.5-4B desarrollado por szybkie-ai. Se publica como conversor de pesos listo para ejecutarse en Apple Silicon mediante la librería MLX, con un tamaño de repositorio de 3,1 GB y licencia Apache 2.0. La propuesta principal del autor es un modelo que "piensa en notación compacta" antes de responder, es decir, un modo de razonamiento abreviado activado mediante parámetros de muestreo específicos.

La relevancia práctica del lanzamiento está en la cuantización 4 bits para Apple Silicon: permite ejecutar un modelo de la familia Qwen3.5 de 4B parámetros en portátiles y equipos Mac con memoria unificada moderada, sin renunciar al modo conversacional y al razonamiento previo. Según el autor, ocupa aproximadamente 3 GB y requiere mlx-lm 0.31 o superior.

Los datos de la model card son escasos: no se detallan composición del dataset, número de tokens de entrenamiento, idiomas soportados ni resultados de benchmarks, y el recuento de parámetros aparece sin verificar. Esta ficha recoge únicamente lo publicado y marca como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4B en el modelo base SKROOT-LM-4B (recuento no verificado; la cuantización 4-bit reduce el tamaño en disco, no el número lógico de parámetros) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible; la ejecución de ejemplo fija `--max-tokens 8192`, que es un límite de generación, no una ventana de contexto declarada |
| Tipos de cuantizacion | 4-bit en formato MLX (nominalmente 4 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace de licencia heredado de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors en formato MLX (`safetensors`, librería `mlx`) |
| Tamaño del repositorio | 3,1 GB |
| Modelo base | szybkie-ai/SKROOT-LM-4B (relación: `quantized`) |
| Librería / runtime | MLX (requiere mlx-lm 0.31 o superior) |
| Pipeline | text-generation |
| Etiquetas relevantes | 4-bit, text-generation, conversational |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento a 4 bits del fine-tune SKROOT-LM-4B, que a su vez parte de Qwen3.5-4B (etiqueta de arquitectura `qwen3_5`). No se ha publicado información sobre la arquitectura interna detallada (número de capas, cabezas, tipo de atención, ni si incorpora mecanismos híbridos), ni sobre el esquema de cuantización más allá del descriptor "4-bit". Tampoco se documenta si el proceso de cuantización utilizó grupos, escalas por canal o alguna variante tipo GPTQ/AWQ en su equívoco previo, ni se detalla el método de cuantización empleado por MLX.

Respecto al entrenamiento, el autor solo indica que SKROOT-LM-4B es un fine-tune experimental de Qwen3.5-4B que produce razonamiento en "notación compacta" antes de la respuesta final; la model card no documenta número de tokens, composición del dataset ni si hubo RLHF, DPO o alguna fase adicional de alineamiento. Las etiquetas de la model card mencionan etiquetas think, y el autor recomienda ejecutar con razonamiento activado, temperatura 1.0, top-p 0.95, top-k 20 y una penalización de presencia de 1,5 cuando el runner lo permita; estos valores corresponden a la configuración de muestreo recomendada, no a una fase de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento previo ("thinking") con notación compacta y etiquetas think, activado por defecto según la model card.
- Resolución de problemas que requieren cálculo o razonamiento secuencial; el ejemplo publicado pregunta explícitamente por el producto 17 × 23.
- Mezcla de razonamiento y respuesta final en un mismo turno, según la configuración recomendada.
- Compatibilidad con cuantización 4-bit en tiempo de ejecución vía MLX.
- Capacidades multilingües: no disponibles (no se declara la lista de idiomas).
- Tool calling y function calling: no disponible en la información.
- Soporte explícito de agentes y multi-step reasoning: no disponible en la información.
- Visión, audio y otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en portátiles Apple Silicon: con un tamaño de repositorio de 3,1 GB y una cuantización 4-bit, el modelo puede cargarse íntegramente en Mac con 16 GB o más de memoria unificada para prototipos en local sin GPU dedicada, con mlx-lm 0.31 o superior.
- Experimentación con el modo de razonamiento compacto del autor: el modelo está pensado para comparar respuestas con y sin razonamiento previo frente al modelo base; la demo web de szybkie.ai presentada en la model card sirve como punto de partida.
- Generación de texto con parámetros de muestreo reproducibles: la model card fija una combinación concreta (temperatura 1.0, top-p 0.95, top-k 20, penalización de presencia 1.5) que permite construir pipelines deterministas con `mlx_lm.generate` o la API de mlx-lm en Python.
- Educación y ejercicios guiados: el modelo combina razonamiento previo y respuesta, lo que lo hace adecuado para responder preguntas de cálculo elemental con traza de razonamiento, aunque, al no haber benchmarks, no se puede garantizar corrección más allá de la observación del autor.
- Evaluación comparativa de cuantizaciones: sirve como caso de estudio para medir pérdida de calidad al pasar de un checkpoint de 4B en precisión superior a esta versión 4-bit MLX, comparando respuestas frente al modelo base.
- Aplicaciones offline con privacidad en macOS: al ejecutarse completamente en local con MLX y no requerir conexión, es utilizable en entornos donde el texto no puede salir del equipo, siempre que la ventana de contexto declarada (no disponible) sea suficiente.
- Integración en prototipos de agentes conversacionales: aunque no se documenta tool calling, el pipeline `conversational` permite envolver el modelo en un bucle de chat propio; la ausencia de documentación de herramientas obliga a una implementación manual del bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica. Tampoco hay datos sobre latencia o velocidad de generación (tokens por segundo) en Apple Silicon.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 3 GB de pesos, según la model card ("For Apple silicon, about 3 GB"). Hay que sumar espacio para la caché KV y el estado de generación; sin contexto declarado no puede estimarse con precisión.
- Plataforma objetivo: Apple Silicon (ejecución mediante MLX). No se indica soporte para CUDA.
- GPU recomendadas: no aplica en el sentido de GPU independiente; el modelo está orientado a Mac con chips Apple de la serie M. No se documenta rendimiento concreto por chip.
- Idoneidad para GPU de consumo: no disponible para NVIDIA/AMD; fuera de Apple Silicon no se ha documentado ejecución.
- Opciones de despliegue: `mlx-lm` (versión 0.31 o superior), en particular `mlx_lm.generate`; vLLM, llama.cpp, Ollama y TGI no se documentan para este formato.
- Latencia y throughput: no disponible.
- Límite práctico de generación en el ejemplo publicado: `--max-tokens 8192` (controla la longitud generada, no la ventana de contexto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| SkrootLM-4B-MLX-4bit (este) | 4B (recuento no verificado) | no disponible | Apache 2.0 | Hugging Face, formato MLX 4-bit | Fine-tune experimental de Qwen3.5-4B con razonamiento compacto, para Apple Silicon; 24 descargas |
| SKROOT-LM-4B (modelo base) | 4B (declarado en el nombre) | no disponible | Apache 2.0 (heredada) | Hugging Face | Mismo fine-tune en precisión superior; permite comparar degradación por cuantización |
| Qwen3.5-4B (modelo original) | 4B (declarado en el nombre) | no disponible | Apache 2.0 (enlace en la model card) | Hugging Face | Modelo de partida sin el ajuste fino ni el modo de razonamiento compacto del autor |

No se dispone de datos públicos de rendimiento ni de tests comparativos entre estos tres modelos en la información proporcionada. Las alternativas de la misma categoría (modelos de ~4B cuantizados para ejecución local) no han sido evaluadas en esta ficha por falta de datos.

## Limitaciones y advertencias

- Es una cuantización 4-bit: es esperable cierta degradación de calidad frente a SKROOT-LM-4B en precisión superior, aunque no se publican mediciones que cuantifiquen la pérdida.
- Modelo experimental: la model card lo describe como "experimental fine-tune"; no hay publicación de benchmarks, evaluación humana ni validación en producción.
- Riesgo de alucinación: sin datos de entrenamiento, dataset ni evaluación, no puede acotarse la fiabilidad factual.
- Idiomas soportados no declarados: no se puede asegurar calidad en castellano ni en otros idiomas más allá de lo que herede de Qwen3.5-4B.
- Ventana de contexto no disponible: cualquier planificación que asuma contexto largo debe verificarse empíricamente.
- Parámetros de muestreo restringidos: el autor recomienda una combinación específica (temperatura 1.0, top-p 0.95, top-k 20, penalización de presencia 1.5); desviarse puede alterar el comportamiento del modo de razonamiento.
- Dependencia de plataforma: orientado a MLX y Apple Silicon; no hay soporte documentado para CUDA ni formatos GGUF, lo que limita el despliegue en infraestructura Linux/NVIDIA.
- Dependencia de versiones: requiere `mlx-lm` 0.31 o superior; versiones anteriores pueden no cargar correctamente el checkpoint.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y redistribución; el enlace de licencia apunta al fichero de Qwen/Qwen3.5-4B, por lo que conviene conservar los avisos del modelo base.
- Falta de mantenimiento demostrable: 24 descargas y publicación reciente (diciembre de 2026) indican poca validación comunitaria; auditar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B-MLX-4bit
- Modelo base SKROOT-LM-4B: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia heredada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo web del autor: https://www.szybkie.ai/en/skroot-lm/
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper o blog técnico: no disponible
