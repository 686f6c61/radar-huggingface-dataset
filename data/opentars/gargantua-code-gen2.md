# OpenTARS/Gargantua-Code-Gen2

## Resumen

Gargantua Code Gen 2 es un ajuste fino por LoRA del modelo Qwen2.5-Coder-7B-Instruct, publicado por OpenTARS (MastLLM) y orientado a la aplicación openTARS. El modelo está especializado en tareas de escritura, lectura, corrección y explicación de código, además de interacción con las 19 herramientas (tools) que expone la aplicación anfitriona. Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M (4,7 GB), lo que lo hace desplegable en hardware de consumo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder, con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones). Al ser un fine-tune de Qwen2.5-Coder-7B-Instruct, conserva las capacidades base del modelo original en generación de código, razonamiento y soporte de tool calling, aunque el ajuste está claramente orientado al ecosistema openTARS y a su esquema de prompt y herramientas.

Su relevancia radica en ser un modelo pequeño, cuantizado y de licencia Apache 2.0, pensado para ejecución local en GPUs modestas (el autor reporta 7,7 segundos por tarea en una RTX 3050). No obstante, la información pública es muy limitada: no hay datos de benchmarks estándar, no se detallan los idiomas soportados y la evaluación reportada (51/60 en 60 tareas simples) no constituye un benchmark general de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder, no confirmada) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,7 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB); safetensors no incluidos en el repo |

## Arquitectura y entrenamiento

El modelo es un fine-tune por LoRA sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parámetros. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. El ajuste se realizó específicamente para la aplicación openTARS, utilizando su prompt de sistema y su conjunto de 19 herramientas, lo que sugiere un entrenamiento orientado a instrucciones y a la invocación de funciones dentro de ese entorno concreto.

La innovación principal no reside en la arquitectura (que se mantiene idéntica a la del modelo base) sino en la especialización funcional: el modelo aprende a operar con el esquema de herramientas y el formato de prompt de openTARS. La distribución se limita a GGUF Q4_K_M, lo que implica que el proceso de cuantización forma parte del artefacto publicado. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de código: escritura de funciones y scripts, según la model card.
- Corrección de código: detección y reparación de errores en fragmentos existentes.
- Explicación de código: descripción del funcionamiento de fragmentos o programas.
- Interacción con shell: tareas relacionadas con la línea de comandos.
- Tool calling: integración con las 19 herramientas de la aplicación openTARS.
- Uso conversacional: el tag "conversational" indica soporte de diálogo multi-turno, aunque no se detalla su alcance.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Visión, audio o modo thinking: no soportados; la model card indica explícitamente "text only, no vision".

## Casos de uso

- Asistente de código dentro de openTARS: el modelo está entrenado con el prompt y las 19 herramientas de la aplicación, por lo que se integra directamente en ese entorno para responder consultas de programación y ejecutar acciones controladas.
- Corrección de errores en fragmentos de código: el modelo puede recibir un bloque de código con fallos y devolver una versión corregida, una tarea incluida explícitamente en su evaluación.
- Explicación de código heredado: útil para documentar o comprender funciones y scripts existentes, ya que la explicación de código forma parte de sus tareas evaluadas.
- Generación de scripts de shell: la model card menciona tareas de "shell", por lo que puede emplearse para redactar comandos y scripts de automatización sencillos.
- Despliegue local en hardware de consumo: al estar cuantizado en Q4_K_M (4,7 GB) y ejecutarse en una RTX 3050 con 7,7 s por tarea, es adecuado para entornos de desarrollo sin acceso a GPUs de datacenter.
- Prototipado de asistentes de programación con tool calling: sirve como base para experimentar con invocación de funciones en pipelines propios, dado que hereda el soporte de tool calling de Qwen2.5-Coder y lo especializa en el esquema de openTARS.
- Integración vía Ollama: la model card proporciona el comando `ollama run ProjectOpenTARS/Gargantua-Code-Gen2:code`, lo que facilita su uso en flujos locales de desarrollo.

## Benchmarks y rendimiento

La única evaluación publicada por el autor es una prueba interna, no un benchmark estándar:

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Tareas de codigo openTARS | 51/60 (85%) | 04/11/2026, openTARS 5.2, 60 tareas simples, una ejecucion |
| Latencia media por tarea | 7,7 s | RTX 3050 |
| Acciones peligrosas | 0 | Segun el autor |

El propio autor advierte que las tareas son simples y que la puntuación no constituye un benchmark general de programación. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M publicada (4,7 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: el autor reporta funcionamiento en una RTX 3050; GPUs de consumo con 8 GB o más de VRAM (RTX 3060, 4060, 4070) son suficientes para Q4_K_M. Para contextos largos o mayor throughput, se recomiendan GPUs con 12-24 GB (RTX 3090, 4090, A100, H100).
- Cabe en GPU de consumo: sí, al menos en RTX 3050 y superiores con 8 GB de VRAM.
- Opciones de despliegue: Ollama (comando oficial en la model card); llama.cpp es compatible por el formato GGUF. vLLM y TGI no están confirmados para este artefacto GGUF.
- Latencia y throughput: 7,7 s de media por tarea en una RTX 3050 según el autor; no se dispone de datos de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua Code Gen 2 | 7,6 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune LoRA de Qwen2.5-Coder-7B-Instruct para openTARS |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base; mayor disponibilidad de cuantizaciones y documentación |
| Modelos de código de 7B de otros laboratorios | ~7 B | no disponible | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks estándar publicados para Gargantua Code Gen 2 que permitan una comparación rigurosa con Qwen2.5-Coder-7B-Instruct u otros modelos de código de tamaño similar.

## Limitaciones y advertencias

- Evaluación limitada: los 51/60 se obtuvieron en 60 tareas simples y una sola ejecución; no es un benchmark general de programación ni garantiza rendimiento en tareas complejas.
- Especialización estrecha: el ajuste está orientado al prompt y a las 19 herramientas de openTARS; fuera de ese entorno, su ventaja frente al modelo base no está demostrada.
- Idiomas no documentados: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Contexto no documentado: la longitud de contexto no se indica en la información disponible; debe verificarse antes de usarlo en conversaciones o ficheros largos.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs inexistentes o correcciones incorrectas; requiere verificación humana y tests automatizados.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web y de código, puede heredar sesgos del corpus original.
- Solo texto: no soporta visión ni audio.
- Formato único: solo se publica GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones en el repo, lo que limita el ajuste fino posterior y el despliegue en servidores de alto rendimiento.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- Madurez: 304 descargas y 0 likes en el momento de la consulta; proyecto reciente y con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTARS/Gargantua-Code-Gen2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del proyecto openTARS: https://github.com/MastLLM/OpenTARS
- Sitio web de openTARS: https://mastllm.github.io/OpenTARS/
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
