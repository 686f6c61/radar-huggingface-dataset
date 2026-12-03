# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Inkling 2 Mini de Thinking Machines, con el adaptador LoRA de Harness Hub ya fusionado en los pesos. El adaptador se entrenó mediante aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programación pi en esfuerzo de razonamiento alto, y consigue resolver más tareas de coding agéntico consumiendo aproximadamente un 40% menos de tokens de salida y un tercio menos de llamadas a herramientas que el modelo base.

El modelo es un transformer MoE multimodal (image-text-to-text) con 26.388 millones de parámetros totales, codificador de visión y borrador de decodificación especulativa DSpark (mtp.safetensors) incluido. Esta build concreta aplica la receta LayerFit de NetProjects: cada tensor es idéntico byte a byte a la build LayerFit 4-bit estándar salvo las 96 proyecciones de atención que modifica el adaptador, requantizadas desde los pesos bf16 fusionados exactos. Ocupa 16,5 GB más 0,64 GB del borrador, y conserva el 99,2% de los mismos siguientes tokens que la build de referencia 4/8-bit con un KL de 0,0013.

Su relevancia es práctica: permite ejecutar localmente en Apple Silicon (Mac de 32 GB en adelante) un agente de coding con tool calling, visión y decodificación especulativa, sin cargar adaptadores y con licencia Apache 2.0. El objetivo del ecosistema es ofrecer alternativas locales a los agentes de programación servidos en la nube, manteniendo la fidelidad respecto al modelo sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con codificador de visión y borrador de decodificación especulativa DSpark (mtp.safetensors) |
| Parámetros totales | 26.388.641.280 (26,4 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (esta build); la familia incluye 4/8-bit, 3-bit, 2.5-bit y 2-bit |
| Idiomas soportados | no disponible (la evaluación de fidelidad incluye textos en inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más mtp.safetensors para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) y capacidad de visión que procesa entradas de imagen y texto. Sobre él, Harness Hub entrenó un adaptador LoRA con aprendizaje por refuerzo usando AsyncGRPO de TRL, orientado a manejar el agente de programación pi con esfuerzo de razonamiento `high`. El adaptador se entrenó y evaluó con la API `openai-completions` y no fue entrenado para esfuerzo `none`.

Esta build de NetProjects fusiona el adaptador en los pesos bf16 y convierte el resultado a MLX. La innovación técnica principal es LayerFit: un procedimiento que mide cada parte de cada capa por separado y busca, a tamaño fijo, la receta de cuantización más cercana al original, asignando más bits donde importan. Solo las 96 proyecciones de atención afectadas por el adaptador se requantizaron desde los pesos fusionados exactos, con los mismos bits que eligió LayerFit para ellas; el resto de tensores se copia sin cambios. La build incluye además el borrador de decodificación especulativa DSpark, que acelera la generación en MLX-VLM.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking), devuelto por separado en el servidor compatible con OpenAI.
- Agente de coding: resolución de tareas de ingeniería de software multi-paso con edición de ficheros y ejecución de comandos.
- Tool calling / function calling: el servidor devuelve `tool_calls` en formato OpenAI mediante inkling2-mlx, que añade el parser de llamadas a herramientas de Inkling.
- Visión: pipeline image-text-to-text con codificador de visión incluido.
- Decodificación especulativa mediante el borrador DSpark (`mtp.safetensors`).
- Capacidades multilingües: la evaluación de fidelidad de la cuantización cubre inglés, griego y alemán; el conjunto completo de idiomas no está disponible.
- Integración con LM Studio y MLX-VLM; compatible con el agente pi vía API chat-completions.

## Casos de uso

- Agente de coding local en Mac: ejecutar pi contra el servidor local en el puerto 8000 con esfuerzo `high` para resolver tareas de terminal y parches de repositorio, aprovechando que el adaptador reduce un 38-40% los tokens de salida en tareas resueltas.
- Automatización de tareas de terminal: Terminal-Bench 2.1 mide sesiones de shell de hasta una hora; el modelo encadena comandos y verifica resultados con menos llamadas a herramientas (33% menos en SWE-bench Pro).
- Asistente de refactorización en producción: con tool calling compatible con OpenAI, se puede integrar en pipelines de CI/CD que invocan el servidor local para generar y aplicar parches sobre el código.
- Procesamiento de capturas y diagramas: al ser image-text-to-text, puede recibir imágenes junto al texto, por ejemplo capturas de errores o diagramas de arquitectura, en flujos de depuración asistida.
- Desarrollo sin conexión ni coste por token: al caber en un Mac de 32 GB con 16,5 GB de pesos más 0,64 GB de borrador, permite trabajar con datos de código sensibles sin enviarlos a la nube.
- Prototipado de agentes con API OpenAI: usar `mlx_vlm.server` como backend local para probar harnesses de agentes que esperan chat-completions, sin modificar el código del cliente.
- Evaluación de cuantizaciones: comparar esta build con las variantes 3-bit, 2.5-bit y 2-bit de la misma familia para elegir el compromiso entre memoria y fidelidad (KL de 0,0013 frente a 0,0298).

## Benchmarks y rendimiento

Resultados publicados por Harness Hub, medidos con el modelo bf16 y el adaptador servido con vLLM (pi 1.7.0, razonamiento `high`, comparación emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantización (12 textos de código, sesiones de shell, tool calls y prosa en inglés, griego y alemán; 256 tokens, teacher-forced, KL sobre los 64 tokens más probables de la referencia):

| Comparación | Mismos siguientes tokens | KL |
|---|---|---|
| Esta build frente a la 4/8-bit pi-adapted | 99,2% | 0,0013 |
| LayerFit 4-bit frente a la 4/8-bit estándar | 99,3% | 0,0014 |

El autor advierte que los intervalos de confianza de los benchmarks de tareas son amplios y que las ganancias de eficiencia son la parte más consistente.

## Requisitos de hardware

- Memoria: 16,5 GB de pesos más 0,64 GB del borrador DSpark; el autor indica Mac de 32 GB en adelante para esta build.
- Variantes de menor tamaño de la misma familia: 3-bit (14,1 GB + 0,64 GB, Mac de 32 GB), 2,5-bit (10,8 GB + 0,64 GB, Mac de 24 GB) y 2-bit (9,5 GB + 0,64 GB, Mac de 24 GB).
- Plataforma: exclusivamente Apple Silicon; requiere MLX y MLX-VLM (desde main).
- Despliegue: `mlx_vlm.server` para servidor compatible con OpenAI, con inkling2-mlx (`v0.2.8`) para devolver `tool_calls`; también integrable en LM Studio.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable a este formato MLX; para esos entornos habría que usar los pesos originales o el adaptador con vLLM, no esta build.
- Latencia y throughput: no disponibles; la decodificación especulativa con DSpark está pensada para acelerar la generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit) | 26,4 mil millones | no disponible | Agente de coding multimodal en MLX | Apache 2.0 | Hugging Face, 253 descargas |
| netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit | 26,4 mil millones | no disponible | Misma tarea, cuantización 4/8-bit de referencia (19,5 GB + 0,64 GB) | Apache 2.0 | Hugging Face |
| netprojects/Inkling-2-Mini-LayerFit-MLX-4bit | 26,4 mil millones | no disponible | Base sin adaptador, misma receta LayerFit | Apache 2.0 | Hugging Face |
| harness-hub/Inkling-2-Mini-pi-adapted | 26,4 mil millones | no disponible | Adaptador LoRA sin fusionar, para vLLM en bf16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo Apple Silicon: los pesos están en formato MLX y no son utilizables directamente en CUDA ni en llama.cpp/Ollama.
- El adaptador se entrenó y evaluó con esfuerzo de razonamiento `high` y la API `openai-completions`; no fue entrenado para esfuerzo `none` ni para la Responses API.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro con 51 tareas); las mejoras de precisión deben tomarse con cautela.
- La cuantización introduce desviaciones: el 0,8% de tokens siguientes distintos y un KL de 0,0013 frente a la referencia 4/8-bit; en las variantes de 2-2,5 bits la desviación crece hasta KL 0,02-0,03.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; aplican los del modelo base Inkling 2 Mini, no detallados aquí.
- Idiomas: el conjunto completo de idiomas soportados no está disponible; la evaluación solo cubre inglés, griego y alemán.
- Longitud de contexto no documentada: conviene verificarla en la configuración del modelo antes de diseñar flujos con ventanas largas.
- Requiere MLX-VLM desde main e inkling2-mlx para tool calls; versiones antiguas pueden no cargar el modelo o no parsear las llamadas a herramientas.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del adaptador originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 4-bit sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8-bit de referencia: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Servidor MLX-VLM con parser de tool calls: https://github.com/internet-projects/inkling2-mlx
- Agente pi: https://github.com/earendil-works/pi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
