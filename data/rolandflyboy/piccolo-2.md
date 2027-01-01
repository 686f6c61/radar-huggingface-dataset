# RolandFlyBoy/Piccolo-2

## Resumen

Piccolo-2 es un modelo de lenguaje de 251,7 millones de parámetros desarrollado por Roland Selmer (usuario de Hugging Face RolandFlyBoy), entrenado desde cero con arquitectura Qwen3 de tipo decoder-only denso. Su propósito es la conversación en inglés y el uso de herramientas (tool calling), con una ventana de contexto de 4.096 tokens y tokenizer de SmolLM2 (49.152 tokens). Se publica bajo licencia Apache 2.0 con pesos en safetensors y GGUF.

El entrenamiento combina preentrenamiento sobre 25.000 millones de tokens (con annealing de la tasa de aprendizaje en los últimos 5.000 millones sobre una mezcla de mayor calidad), ajuste supervisado sobre 551 millones de tokens de respuesta destilados de SmolLM2-1.7B-Instruct, destilación on-policy de 100 pasos con el mismo profesor y 200 pasos de refuerzo con GRPO sobre 24 tipos de tarea verificables automáticamente (aritmética, conversión de unidades, listas, límites de palabras, salida JSON, restricciones de escritura combinadas y uso de herramientas).

Es relevante porque demuestra que un modelo de 252M entrenado con aproximadamente 65 horas de GPU H100 puede pasar de un 57,0 % a un 90,6 % de acierto en los tipos de tarea practicados durante la fase de RL, y de un 22,2 % a un 27,7 % en IFEval (prompt-level strict) sobre prompts no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 251,7 M (251.694.080 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | F16 (precisión completa) y Q8_0 (recomendada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y GGUF (`piccolo-2-F16.gguf`, `piccolo-2-Q8_0.gguf`) |

Capas: 16. Tamaño oculto: 1.024. Cabezas de atención: 16 (8 de clave-valor). Vocabulario: 49.152 tokens (tokenizer de SmolLM2). Cómputo de entrenamiento: aproximadamente 65 horas de GPU H100, incluyendo generación de datos, evaluación y ejecuciones repetidas.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante densa de 16 capas, con dimensión oculta de 1.024 y 16 cabezas de atención agrupadas en 8 cabezas de clave-valor. Utiliza el tokenizer de SmolLM2 con 49.152 entradas de vocabulario. No hay componentes MoE ni mecanismos de atención lineal documentados en la información disponible.

El pipeline de entrenamiento tiene cuatro etapas: preentrenamiento next-token prediction sobre 25.000 millones de tokens, con annealing de la tasa de aprendizaje durante los últimos 5.000 millones sobre una mezcla de mayor calidad; SFT durante 2 épocas sobre 551 millones de tokens de respuesta destilados de SmolLM2-1.7B-Instruct; destilación on-policy de 100 pasos usando SmolLM2-1.7B-Instruct como profesor; y RL con GRPO durante 200 pasos sobre 24 tipos de tarea con comprobación automática (aritmética, conversión de unidades, listas con viñetas, límites de palabras, salida JSON, restricciones de escritura combinadas y uso de herramientas). Como resultado, el checkpoint final eleva el acierto en tipos de tarea practicados del 57,0 % al 90,6 % respecto al checkpoint SFT.

## Capacidades

- Generación de texto en inglés con temperatura recomendada de 0,7 y top-p de 0,9.
- Conversación multiturno con plantilla de chat incluida en el tokenizer y en cada archivo GGUF (compatible con la plantilla de chat de Ollama).
- Tool calling en el formato de Qwen3: las llamadas se emiten como JSON entre etiquetas tool_call y el resultado se devuelve como mensaje de rol `tool`. Los runners que interpretan el formato de Qwen3 (por ejemplo, el servidor de llama.cpp con `--jinja`) devuelven llamadas estructuradas.
- Herramientas entrenadas explícitamente: `web_search` (parámetro `query`) y `calculate` (parámetro `expression`). El autor recomienda ofrecerlas con exactamente los mismos nombres, descripciones y parámetros documentados.
- Ejecución de tareas verificables practicadas en RL: aritmética, conversión de unidades, generación de listas con viñetas, cumplimiento de límites de palabras, salida en JSON y restricciones de escritura combinadas.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni multilingüismo fuera del inglés.

## Casos de uso

- Asistente conversacional en inglés embebido: con 252M parámetros y pesos Q8_0 de 269 MB, puede ejecutarse en dispositivos con recursos limitados para diálogos multiturno dentro de la ventana de 4.096 tokens, incluyendo el prompt de sistema y las definiciones de herramientas en el cómputo del contexto.
- Cálculo exacto asistido por herramienta: el modelo está entrenado para invocar `calculate` con expresiones del tipo `(1250 * 0.175) + 40`, de modo que sumas, porcentajes y conversiones se resuelven con precisión en lugar de depender de la memoria del modelo.
- Búsqueda web aumentada: la herramienta `web_search` permite devolver resultados con título, dirección y extracto, adecuada para consultas que requieren información actual que el modelo no puede conocer por entrenamiento.
- Enrutamiento y extracción de salida estructurada: su entrenamiento en JSON y restricciones de escritura combinadas lo hace útil para pipelines que necesitan respuestas parseables a partir de instrucciones naturales.
- Prototipado y evaluación de agentes de bajo coste: al emitir llamadas en formato Qwen3, se integra en el servidor de llama.cpp con `--jinja` para probar flujos con llamadas a herramientas antes de escalar a modelos mayores con la misma interfaz.
- Despliegue local en silicio Apple: el repositorio incluye los pesos para `mlx-lm`, con la orden `mlx_lm.generate --model RolandFlyBoy/Piccolo-2`, lo que permite pruebas en Mac sin infraestructura GPU.
- Filtrado o clasificación de texto en inglés en producción: su tamaño y su licencia Apache 2.0 permiten incorporarlo a servicios de TGI o transformers con coste de inferencia bajo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor respecto al checkpoint SFT:

| Metrica | SFT | Piccolo-2 final |
|---|---:|---:|
| Acierto en tipos de tarea practicados | 57,0 % | 90,6 % |
| IFEval, prompt-level strict (prompts no vistos) | 22,2 % | 27,7 % |

| Archivo | Precisión | Tamano | Perplejidad relativa a precisión completa |
|---|---|---:|---:|
| `piccolo-2-F16.gguf` | precisión completa | 505 MB | referencia |
| `piccolo-2-Q8_0.gguf` (recomendada) | 8 bits | 269 MB | +0,21 % ± 0,08 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 269 MB y los F16 505 MB; el tamaño total del repositorio es de 1,3 GB. Con KV cache para 4.096 tokens (8 cabezas de clave-valor, 16 capas, dimensión de cabeza implícita en 1.024/16), el consumo adicional es muy reducido.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor reporta aproximadamente 65 horas de GPU H100 para el entrenamiento completo, no para inferencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, GPU integradas y Apple Silicon; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf RolandFlyBoy/Piccolo-2:Q8_0 -c 4096 -cnv --temp 0.7 --top-p 0.9`), Ollama (`ollama run hf.co/RolandFlyBoy/Piccolo-2:Q8_0`), transformers, mlx-lm, LM Studio, Jan, y text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---:|---:|---|---|---|
| Piccolo-2 | 251,7 M | 4.096 | inglés | Apache 2.0 | 90,6 % en tareas practicadas; 27,7 % IFEval strict |
| SmolLM2-135M | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| SmolLM2-1.7B-Instruct (profesor) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Qwen3 (variante densa de referencia) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables se citan únicamente porque aparecen en la model card como profesor y como origen de la arquitectura; en estas búsquedas no se dispone de sus cifras concretas para una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo se ha entrenado solo en inglés y con mezclas derivadas de SmolLM2, por lo que hereda los sesgos de dichos datos.
- Riesgo de alucinación: el propio autor advierte de que los hechos importantes deben obtenerse a través de una herramienta y no de la memoria del modelo.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: la ventana es de 4.096 tokens y el prompt de sistema y las definiciones de herramientas cuentan dentro de ella; cargar el modelo con una longitud distinta a la entrenada puede degradar resultados.
- Tool calling: solo está entrenado para `web_search` y `calculate` con nombre, descripción y parámetros exactos; desviarse de esas definiciones puede reducir la fiabilidad de las llamadas. Las llamadas se evaluaron a temperatura 0, que es la configuración recomendada para esa tarea.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de mantenimiento de avisos de licencia.
- Producción: el modelo es muy pequeño (252M) y solo se reporta rendimiento en tareas practicadas y en IFEval (27,7 % strict), por lo que no se recomienda para tareas complejas de razonamiento o programación sin validación previa.
- Adopción: el repositorio registra 304 descargas y 1 like en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; la comunidad de usuarios todavía es muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/RolandFlyBoy/Piccolo-2
- GGUF Q8_0 (recomendado): https://huggingface.co/RolandFlyBoy/Piccolo-2/tree/main/piccolo-2-Q8_0.gguf
- GGUF F16: https://huggingface.co/RolandFlyBoy/Piccolo-2/tree/main/piccolo-2-F16.gguf
- Pesos safetensors: https://huggingface.co/RolandFlyBoy/Piccolo-2/tree/main/model.safetensors
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
