# RX5950XT/silicon-based-girlfriend-v2.1

## Resumen

Silicon-based girlfriend v2.1 es un adaptador LoRA de rol conversacional en chino tradicional (Taiwán) desarrollado por el usuario RX5950XT. Se construye sobre el modelo base huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (con los rechazos de seguridad atenuados) del Qwen3.5-9B de Alibaba. El adaptador está diseñado para mantener conversaciones de rol de larga duración con coherencia entre turnos, un problema recurrente en modelos pequeños cuando la ventana de contexto se llena de diálogo previo.

El modelo resuelve un problema muy concreto: la degradación de la coherencia en conversaciones multi-turno extensas. El autor reporta que en v2 el modelo copiaba literalmente fragmentos de turnos anteriores en 412 de 1.600 turnos evaluados, mientras que en v2.1 esa cifra baja a 27. Para ello combina una fase de ajuste supervisado (SFT) con una fase de optimización por refuerzo GRPO que penaliza explícitamente la copia entre turnos y el uso de caracteres simplificados.

Es relevante ahora porque documenta de forma inusualmente transparente el proceso de entrenamiento (evidencia por paso, selección de checkpoints, evaluación con juez automático) de un adaptador de rol en un modelo de 9B. No obstante, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigación y a un caso de uso adulto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptadores LoRA sobre la torre de lenguaje; torre visual congelada |
| Parametros totales | 9B (modelo base); adaptador de 173 MB por etapa (496 tensores, F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento SFT; evaluación con prefijo de hasta 32K |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (v2.1-GGUF); el adaptador se distribuye en F32 |
| Idiomas soportados | Chino tradicional (Taiwán); entrenado con penalización de caracteres simplificados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 9B parámetros. El adaptador se aplica exclusivamente sobre la torre de lenguaje; la torre visual permanece congelada. El entrenamiento se divide en dos etapas que deben combinarse en orden: primero `sft/` y después `grpo/`. La etapa SFT usa LoRA con r=16, alpha=16, learning rate 1e-4 y longitud máxima de secuencia de 16.384 tokens, durante 650 pasos de un total planificado de 1.301. Se añadieron 2.944 ejemplos de conversaciones multi-turno largas generadas por el propio modelo y un conjunto de GSM8K en chino tradicional; los turnos que repetían la estructura de la respuesta anterior se excluyeron como objetivo de aprendizaje.

La etapa GRPO usa LoRA con r=16, alpha=32, learning rate 2e-5, coeficiente KL de 0,04 y 8 respuestas por pregunta, durante 80 pasos de 117 ejecutados. La mayoría de los ejercicios incluyen un prefijo largo de 6 a 12 turnos generados por el propio modelo. La función de recompensa penaliza la copia de turnos anteriores y el uso de caracteres simplificados. La selección de checkpoints se hizo comparando 30 rondas de autoconversación (SFT) y evaluaciones en los pasos 20, 40, 60, 80, 100 y 117 (GRPO). Un detalle técnico importante: al fusionar los adaptadores con transformers, los 15 tensores `mtp.*` no se cargan y `save_pretrained` los omite silenciosamente, lo que provoca fallos al cargar en el motor de inferencia; es necesario restaurarlos desde el modelo base.

## Capacidades

- Generación de texto conversacional en chino tradicional con estilo de rol.
- Mantenimiento de coherencia en conversaciones multi-turno extensas (hasta 32K tokens de prefijo en evaluación).
- Reducción drástica de la copia literal de turnos previos gracias a la recompensa GRPO.
- Capacidad matemática básica (GSM8K) en chino tradicional, aunque con caída respecto a v2.
- Capacidades multimodales heredadas del modelo base (torre visual congelada, no entrenada).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta soporte multilingüe más allá del chino tradicional.

## Casos de uso

- Investigación sobre coherencia multi-turno: el modelo sirve como caso de estudio reproducible de cómo GRPO con recompensas específicas reduce la copia entre turnos en diálogos largos; el autor publica la evidencia de entrenamiento paso a paso.
- Ajuste fino continuado: al ser un adaptador PEFT en F32, se puede usar como punto de partida para experimentos de SFT o RL adicionales sobre Qwen3.5-9B, cargando las dos etapas en orden.
- Evaluación de técnicas anti-repetición: útil para comparar estrategias de penalización de copia en modelos de 9B frente a otros enfoques como DPO o decodificación con penalización de repetición.
- Desarrollo de personajes conversacionales en chino tradicional: para prototipos de chatbots de rol orientados al mercado de Taiwán, con la advertencia de que el contenido es adulto y sintético.
- Estudio de degradación de capacidades: la caída de GSM8K de 85% a 79% permite analizar el coste de la optimización por refuerzo en tareas de razonamiento.
- Despliegue local con GGUF: mediante el repositorio v2.1-GGUF se puede ejecutar en llama.cpp u Ollama para pruebas de conversación sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Evaluación con juez automático, 10 personajes nuevos, 40 turnos y 4 semillas (repetida el 2026-11-14, prefijo máximo de 32K):

| Metrica | v2 | v2.1 |
|---|---|---|
| Puntuacion total en dialogo largo | 3,88 | 5,17 |
| Turnos que copian literalmente un turno previo (de 1.600) | 412 | 27 |
| Tasa de victoria por turno frente a v2 (99 preguntas) | — | 44% |
| GSM8K | 85% | 79% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- El adaptador solo ocupa 173 MB por etapa en F32, pero requiere cargar el modelo base de 9B en bfloat16, lo que supone aproximadamente 18 GB de VRAM.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en bf16.
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 con bf16; en tarjetas de 12-16 GB es necesario usar la versión GGUF cuantizada.
- Despliegue: transformers con PEFT para el adaptador; llama.cpp u Ollama con el repositorio GGUF para inferencia cuantizada. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silicon-based girlfriend v2.1 | 9B + LoRA | 16K (entreno) / 32K (eval) | Rol en chino tradicional, GRPO anti-copia | Apache-2.0 | Hugging Face (0 descargas) |
| Huihui-Qwen3.5-9B-abliterated | 9B | No disponible | Base sin rechazos de seguridad | Apache-2.0 | Hugging Face |
| Silicon-based girlfriend v3 | 12B | No disponible | Versión más reciente de la misma serie | Apache-2.0 | Hugging Face (GGUF y adaptador) |

No se dispone de datos de benchmarks comparativos con otros adaptadores de rol en la información proporcionada.

## Limitaciones y advertencias

- Modelo de contenido adulto: el autor lo declara explícitamente como rol para adultos, con corpus sintético y solo para investigación.
- El modelo base es una variante "abliterated", lo que implica que los mecanismos de rechazo de contenido dañino están atenuados; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación elevado por el dominio de rol y el tamaño del modelo.
- Solo soporta chino tradicional; no se documenta calidad en otros idiomas.
- La fusión de adaptadores puede fallar silenciosamente por la omisión de los tensores `mtp.*`; es necesario verificar la lista de tensores tras el merge.
- Las dos etapas deben aplicarse en orden (`sft` y luego `grpo`); mezclarlas con los adaptadores de v2 produce resultados incorrectos.
- Caída de rendimiento en GSM8K (85% a 79%) y respuestas más cortas que en v2 (44% de victorias por turno).
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.
- Aunque la licencia es Apache-2.0, el uso comercial de contenido adulto puede incumplir normativas locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1
- Repositorio GGUF v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- Versión v3 (GGUF): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Versión v3 (adaptador): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3
- Versión v2 (adaptador): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2
- Versión v2 (GGUF): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Versión v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Dataset de entrenamiento: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Colección de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Apoyo al autor: https://ko-fi.com/rx5950xt
