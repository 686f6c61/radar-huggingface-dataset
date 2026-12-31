# Xylolabs/INTELLECT-4-MLX-4bit

## Resumen

INTELLECT-4-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo INTELLECT-4 de Prime Intellect, publicada por Xylolabs para su ejecución en Apple silicon mediante la librería `mlx-vlm`. El modelo base es un Mixture-of-Experts de 284 000 millones de parámetros totales y 13 000 millones activos, derivado de DeepSeek-V4-Flash-Base y post-entrenado para trabajo agéntico de largo horizonte. Esta variante reduce el peso en disco de 296,30 GB en MXFP8 a 164,07 GB en 4 bits.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 284B en hardware Apple con memoria unificada, algo inviable con los pesos originales. La cuantización va acompañada de una evaluación de fidelidad frente al modelo MXFP8 de referencia (divergencia KL media de 0,0309 y coincidencia top-1 media del 94,1 % en WikiText-2, chat y texto reservado). El repositorio incluye una plantilla de chat propia (`chat_template.jinja`) imprescindible, ya que el modelo usa un formato de prompt distinto al de DeepSeek-V4.

Se distribuye bajo licencia MIT, con etiquetas `mlx`, `safetensors`, `deepseek_v4` y `quantized`, y está orientado a generación de texto conversacional. No se han publicado datos de idiomas soportados ni de benchmarks de tareas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), etiqueta `deepseek_v4` |
| Parametros totales | 284B (modelo base INTELLECT-4) |
| Parametros activos | 13B (MoE) |
| Longitud de contexto | No disponible (el modelo base soporta compactación propia de contexto) |
| Tipos de cuantizacion | 4-bit MLX (también disponibles GGUF y NVFP4 del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 164,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 284B parámetros totales con 13B activos por token, construido sobre DeepSeek-V4-Flash-Base y post-entrenado por Prime Intellect con su stack `prime-rl` y `verifiers`. Está entrenado de forma nativa como recursive language model (RLM): opera escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas a sub-agentes. El harness de referencia es Prime Agent.

La variante MLX-4bit es una cuantización de pesos realizada por Xylolabs (trabajo de cuantización y evaluación atribuido a Jiyong Youn / hletrd y Xylolabs Inc.). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización se evalúa por fidelidad frente a los pesos MXFP8 originales mediante divergencia KL y coincidencia top-1, no por rendimiento en tareas.

Fidelidad de la cuantización frente a MXFP8 (según la model card):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 164,07 GB | 0,0606 | 0,0136 | 0,0183 | 0,0309 | 94,1 % |

## Capacidades

- Generación de texto y conversación multi-turno en formato propio con etiquetas `content`.
- Modo de razonamiento configurable mediante `--reasoning-effort` con valores `low`, `high` y `max` (por defecto `max`), controlando la longitud del razonamiento previo a la respuesta.
- Trabajo agéntico nativo: escritura de Python en kernel persistente, invocación de herramientas desde código y delegación a sub-agentes.
- Compactación de contexto propia para operar más allá de la ventana nominal.
- Uso como modelo de razonamiento recursivo (RLM) dentro de harnesses agénticos como Prime Agent.
- Generación con plantilla de chat propia; el renderizado debe tomarse de `chat_template.jinja`, con coincidencia de tokens frente al renderer oficial de Prime Intellect en 117 de 120 conversaciones de prueba.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Agentes de programación de largo horizonte: el modelo escribe Python en un kernel persistente y llama a herramientas desde código, lo que permite tareas de varios pasos con estado que sobrevive entre turnos; encaja en harnesses como Prime Agent.
- Automatización de tareas de conocimiento con contexto extenso: la compactación de contexto propia permite procesar documentos o sesiones que superan la ventana nominal sin intervención externa.
- Orquestación de sub-agentes: la delegación nativa a sub-agentes permite dividir tareas grandes en subtareas ejecutadas por instancias secundarias del modelo.
- Ejecución local en estaciones Apple silicon: con al menos 256 GB de memoria unificada, permite trabajar con un MoE de 284B en 164,07 GB sin GPU dedicada, útil para investigación y prototipado confidencial.
- Control de coste de razonamiento: el parámetro `--reasoning-effort` permite degradar a `low` en tareas simples y subir a `max` en tareas complejas, ajustando la latencia y el consumo de tokens.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas sirven como referencia para comparar otras cuantizaciones (GGUF, NVFP4) del mismo modelo base.
- Pipelines de generación de texto en producción con licencia permisiva: la licencia MIT facilita la integración comercial sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente a MXFP8 (ver tabla en la sección de arquitectura y entrenamiento). El modelo base INTELLECT-4 reporta, según la model card citada, una puntuación media global del 54,3 %, 43,2 % en programación y 62,0 % en trabajo de conocimiento, sin desglose de benchmarks concretos en la información proporcionada.

## Requisitos de hardware

- Memoria: la model card recomienda al menos 256 GB de memoria unificada en Apple silicon; el repo ocupa 164,1 GB.
- GPU dedicadas (CUDA): no aplica a esta variante MLX; para CUDA existen las variantes GGUF y NVFP4 del mismo autor.
- Compatibilidad con GPU de consumo: no cabe en GPU de consumo con 24 GB ni 48 GB; requiere hardware con al menos 256 GB de memoria unificada.
- Despliegue: `mlx-vlm` 0.8.6 o superior; comando de referencia `mlx_vlm.generate --model Xylolabs/INTELLECT-4-MLX-4bit`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.
- Requisito de ficheros: `chat_template.jinja` debe estar junto a los pesos, o `mlx-vlm` aplicará el prompt de DeepSeek-V4, incorrecto para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Activados | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/INTELLECT-4-MLX-4bit | 284B | 13B | No disponible | MIT | MLX 4-bit safetensors (164,07 GB) | Variante para Apple silicon |
| Xylolabs/INTELLECT-4-GGUF | 284B | 13B | No disponible | MIT | GGUF | Variante del mismo autor, no disponible su tamano |
| Xylolabs/INTELLECT-4-NVFP4 | 284B | 13B | No disponible | MIT | NVFP4 | Variante del mismo autor, no disponible su tamano |
| PrimeIntellect/INTELLECT-4 (MXFP8) | 284B | 13B | No disponible | MIT | MXFP8 (296,30 GB) | Referencia de fidelidad de la cuantización |
| DeepSeek-V4-Flash-Base | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo base del que parte INTELLECT-4 |

## Limitaciones y advertencias

- Requiere hardware Apple silicon con al menos 256 GB de memoria unificada; no es ejecutable en GPU de consumo ni en servidores x86 estándar sin convertir a otro formato.
- El formato de prompt es propio: sin `chat_template.jinja` junto a los pesos, `mlx-vlm` genera prompts de DeepSeek-V4 y los resultados son incorrectos.
- La salida es el turno completo del modelo: primero el razonamiento y después la respuesta entre la etiqueta de contenido de apertura y la de cierre; los consumidores deben parsear ese formato.
- El razonamiento se emite por defecto con esfuerzo `max`, lo que incrementa latencia y consumo de tokens si no se ajusta.
- Riesgo de alucinación en tareas de conocimiento: el 62,0 % reportado en trabajo de conocimiento del modelo base indica un margen amplio de error.
- Fidelidad imperfecta respecto a MXFP8: coincidencia top-1 media del 94,1 % y divergencia KL media de 0,0309; las diferencias se acumulan en generaciones largas.
- La compactación de contexto y la delegación a sub-agentes son funcionalidades del harness; su comportamiento fuera de Prime Agent no está documentado.
- Licencia MIT: permisiva para uso comercial, sin restricciones declaradas en la información disponible.
- Sin datos publicados de idiomas soportados, sesgos conocidos, contexto máximo ni rendimiento en benchmarks de tareas.
- El tamaño del repo (164,1 GB) implica descargas largas y almacenamiento considerable.

## Enlaces

- [Hugging Face: Xylolabs/INTELLECT-4-MLX-4bit](https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit)
- [Modelo base: PrimeIntellect/INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)
- [Variante GGUF](https://huggingface.co/Xylolabs/INTELLECT-4-GGUF)
- [Variante NVFP4](https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/intellect-4-mlx-4bit/)
- [Neywa-Labs/mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Prime Intellect renderers](https://github.com/PrimeIntellect-ai/renderers)
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent)
- [Repositorio tensix-bfp-gptq (Xylolabs)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Informe técnico de INTELLECT-4 (PDF)](https://www.primeintellect.ai/papers/intellect-4.pdf)
- [Blog de INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4)
- [Prime-rl](https://github.com/PrimeIntellect-ai/prime-rl)
- [Verifiers](https://github.com/PrimeIntellect-ai/verifiers)
- [DeepSeek-V4-Flash-Base](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base)
- [INTELLECT-4 BF16](https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit/blob/main/BENCHMARKS.md)
- [Rendimiento del modelo base](https://huggingface.co/PrimeIntellect/INTELLECT-4/resolve/main/pareto-frontier.png)
- [Gráfica de KL media](https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png)
- [Gráfica de top-1](https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit/resolve/main/accuracy-top1-dark.png)
