# Sajjadur/Qwen3-4B-Memento

## Resumen

Qwen3-4B-Memento es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el autor independiente Sajjadur para la competición White Circle Halo (pista de post-entrenamiento ft-hf). El modelo está diseñado específicamente para gestionar memoria a largo plazo entre múltiples conversaciones mediante cinco herramientas de memoria: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`. Resuelve el problema de que un asistente conversacional recuerde hechos del usuario a lo largo del tiempo, actualice valores cuando cambian, olvide cuando se le pide y aplique restricciones permanentes (como una alergia) sin que se le indiquen explícitamente.

Arquitectura transformer densa de 4.022 millones de parámetros (4B), contexto de 32.768 tokens según la configuración de despliegue recomendada, licencia Apache-2.0 y únicamente inglés. Es relevante porque demuestra que un modelo de 4B, post-entrenado con SFT y GRPO multi-turno, puede competir con modelos mucho mayores en tareas de memoria conversacional: obtiene 72,4 de MemScore juzgado frente a 39,6 del modelo base, y se sitúa segundo en la clasificación completa por detrás de GLM 5.4 (76,6), ejecutándose en un portátil.

El modelo se distribuye como pesos fusionados de dos etapas (SFT con LoRA fusionado y GRPO de 75 pasos) y requiere el arnés de memoria específico con el que fue entrenado para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros, y se post-entrena en dos etapas con el toolkit Halo de White Circle. La primera etapa es un SFT con LoRA fusionado sobre 12.860 filas del dataset `Sajjadur/memento-train` (configuración `sft-v3`), compuesto por trayectorias de profesor generadas con gpt-oss-120b y Mistral Large 3, más un 14% de filas generales auto-destiladas para preservar las capacidades del modelo base. Esta etapa por sí sola se publica como `Sajjadur/Qwen3-4B-Memento-SFT`.

La segunda etapa es un GRPO multi-turno de 75 pasos en un entorno Halo, sobre 400 episodios de entrenamiento (configuración `rl-v2`), 100 de cada una de las cuatro áreas más débiles: restricciones proactivas, fechas relativas, borrados y memoria de conversación. La recompensa es por categoría y combina comprobaciones de código con un juez LLM. El resultado son pesos fusionados que aprenden a invocar las cinco herramientas de memoria de forma consistente dentro del arnés específico de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Gestión de memoria a largo plazo mediante cinco herramientas: guardar (`memory_save`), actualizar (`memory_update`), olvidar (`memory_forget`), buscar (`memory_search`) y fijar hechos permanentes (`profile_write`).
- Recuperación de hechos contados en conversaciones anteriores.
- Uso del valor más reciente tras una actualización.
- Borrado de información a petición del usuario.
- Aplicación proactiva de restricciones permanentes (por ejemplo, una alergia) sin que se le indiquen en cada turno.
- Reconocimiento de desconocimiento: responde "I don't know" cuando nunca se le ha dicho un dato.
- Soporte de tool calling / function calling (parser `hermes` en vLLM, con `--enable-auto-tool-choice`).
- Capacidad de agentes con razonamiento multi-paso dentro del bucle de memoria.
- Conservación de habilidades generales del modelo base: IFEval, GSM8K, MMLU y BFCL se mantienen dentro del intervalo de confianza del 95% respecto al base.

## Casos de uso

- Asistente personal con memoria persistente: el modelo recuerda preferencias, datos y contexto del usuario entre sesiones gracias a `memory_save` y `memory_search`, lo que permite conversaciones coherentes a lo largo del tiempo sin repetir información.
- Atención al cliente con historial: puede recuperar incidencias previas y datos del cliente almacenados en memoria, actualizar el estado cuando cambia y aplicar políticas permanentes (por ejemplo, un plan contratado) sin que el agente tenga que repetirlas.
- Gestión de restricciones críticas del usuario: aplica de forma proactiva hechos fijados con `profile_write`, como alergias o preferencias médicas declaradas, en cada respuesta posterior sin necesidad de recordatorio explícito.
- Cumplimiento de derecho al olvido: `memory_forget` permite eliminar datos a petición del usuario, lo que encaja en flujos de privacidad y borrado bajo demanda dentro de asistentes desplegados.
- Agentes conversacionales de larga duración: integrado en un bucle de agente con tool calling, mantiene un perfil actualizado del usuario y consulta la memoria antes de responder, útil en asistentes de productividad o domóticos.
- Evaluación e investigación en memoria conversacional: sirve como referencia reproducible para comparar estrategias de memoria (MemScore, LongMemEval, LoCoMo) sobre un modelo pequeño que cabe en hardware de consumo.
- Prototipado en local: al ser un 4B con licencia Apache-2.0, permite experimentar con memoria de agente en un portátil sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados en el split de test de `Sajjadur/convomem-memops` (300 episodios, temperatura 0, media ± desviación estándar sobre 3 semillas, mismo arnés para todos):

| Modelo | MemScore juzgado | MemScore solo código | Corrección de acciones |
|---|---:|---:|---:|
| Qwen3-4B-Memento | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

Comparación de habilidades generales frente al modelo base (bootstrap pareado, IC del 95%, mismos ítems):

| Benchmark | Cambio |
|---|---|
| IFEval | −1,1 [−3,3; +1,1] |
| GSM8K | +1,6 [+0,0; +3,4] |
| MMLU | +0,2 [−0,6; +1,0] |
| BFCL | +0,7 [−0,3; +1,8] |

Evaluaciones externas (conjuntos no vistos en entrenamiento):

| Conjunto | Qwen3-4B-Memento | Base |
|---|---:|---:|
| LongMemEval-100 | 38,0 | 22,0 |
| LoCoMo (preguntas respondibles) | 29,9 | 21,0 |

En la clasificación completa de la competición, Qwen3-4B-Memento es segundo en MemScore juzgado (72,4) por detrás de GLM 5.4 (76,6), por delante de gpt-5-mini, GPT-6 Luna, gpt-oss-120b/20b, Ministral 3 8B y Muse Spark 1.3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; para un modelo de 4B en FP16 se requieren aproximadamente 8 GB de pesos, y menos con cuantización (no se detallan los tipos soportados).
- GPU recomendadas: el autor indica que "se ejecuta en un portátil", lo que sugiere viabilidad en GPUs de consumo; para servir con vLLM a 32.768 tokens de contexto se recomienda una GPU con suficiente VRAM para KV cache (A100, H100 o RTX 4090, sin cifras confirmadas por el autor).
- Cabe en GPU de consumo: sí, según la afirmación del autor sobre ejecución en portátil; no se especifican modelos concretos.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`; compatible con text-generation-inference y endpoints según los tags del repo. El arnés de memoria (`memory-agent/`) es obligatorio para el comportamiento esperado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MemScore juzgado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Memento | 4B | 32.768 | 72,4 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 39,6 | Apache-2.0 | Hugging Face |
| GLM 5.4 | No disponible | No disponible | 76,6 | No disponible | No disponible |
| Ministral 3 8B | 8B | No disponible | No disponible | No disponible | No disponible |
| gpt-oss-20b | 20B (MoE, activos no disponibles) | No disponible | No disponible | No disponible | No disponible |

El modelo base es la referencia directa: Memento mejora el MemScore juzgado en 32,8 puntos y la corrección de acciones en 24 puntos. Frente a GLM 5.4, Memento queda 4,2 puntos por debajo en MemScore pero con un modelo 4B ejecutable en local. No se dispone de cifras de MemScore para Ministral 3 8B ni gpt-oss-20b en la información proporcionada.

## Limitaciones y advertencias

- El arnés importa: fue entrenado y evaluado con una única búsqueda de memoria y un único system prompt, ambos en `memory-agent/`; otras herramientas o prompts no están probados.
- Las actualizaciones y los borrados son sus acciones más débiles: el 60% de las actualizaciones dejan un único valor vigente (el resto conserva el valor antiguo en una segunda nota) y el 75% de los borrados eliminan el valor de todas las notas. Un modelo que responde correctamente puede mantener un valor obsoleto o borrado en su almacén.
- Los datos de test son basados en plantillas: los episodios son conversaciones ConvoMem con turnos de plantilla insertados, y frases como "next Friday" pueden ser ambiguas entre fechas de sesión.
- En conjuntos externos las ganancias son menores (LongMemEval-100: 38,0 frente a 22,0 del base).
- Solo inglés.
- Es un modelo de 4B y comete errores; no debe usarse para memoria en contextos médicos, legales o de seguridad crítica.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento se publican aparte bajo CC-BY-NC-4.0 por derivar de ConvoMem, lo que restringe su uso comercial.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Etapa SFT: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Episodios de test y dev (MemScore): https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Competición White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Demo en vivo: https://memento-agent.lovable.app/
- Paper ConvoMem: https://arxiv.org/abs/2511.10523
- Nebius Token Factory: https://nebius.com/token-factory
