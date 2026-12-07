# shambhuraje/gemma-3-1b-it-human-like-GGUF

## Resumen

`shambhuraje/gemma-3-1b-it-human-like-GGUF` es un ajuste fino (fine-tune) del modelo `google/gemma-3-1b-it` de Google, orientado a producir conversaciones con un tono mas natural, cercano y coloquial que el asistente base. Lo desarrolla Shambhuraje Jagadale, autor independiente, y se distribuye unicamente en formato GGUF cuantizado Q4_K_M (806 MB) para su uso en llama.cpp, Ollama y LM Studio.

El modelo resuelve un problema concreto: los modelos pequenos de instrucciones suelen responder con un registro rigido y corporativo ("como modelo de lenguaje de IA..."). Este fine-tune se entrena sobre las respuestas marcadas como humanas del dataset `HumanLLMs/Human-Like-DPO-Dataset` para adoptar un estilo mas conversacional. El resultado es un modelo de 1B parametros (999.885.952 exactamente) pensado para chat informal, no para tareas de razonamiento o codigo.

Su relevancia practica esta en el despliegue: al ser un GGUF Q4_K_M de 806 MB, cabe en GPUs de 4 GB de VRAM o incluso en CPU, y el propio autor lo entreno en una RTX 2050 Mobile de 4 GB. Es un modelo de nicho, con 3540 descargas y 3 likes en el momento de la consulta, util para prototipos de asistentes conversacionales locales y como ejemplo didactico de fine-tuning con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 999.885.952 (aproximadamente 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; el modelo base Gemma 3 1B soporta contextos mayores, pero no se especifica el valor final en la model card |
| Tipos de cuantizacion | Solo Q4_K_M disponible en el repositorio |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (un unico fichero: `gemma-3-1b-it.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1B parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con QLoRA en 4 bits, usando Unsloth como framework de entrenamiento y exportacion a GGUF. El dataset empleado es `HumanLLMs/Human-Like-DPO-Dataset`, pero solo se utilizo la columna `chosen` (respuestas de estilo humano); la columna `rejected` se descarto, por lo que no es un entrenamiento DPO pese al nombre del dataset.

Los hiperparametros documentados son: 100 pasos de entrenamiento, batch size efectivo de 8 (2 x 4 de acumulacion de gradientes), contexto de 1.024 tokens, learning rate de 1e-4 y hardware de una NVIDIA GeForce RTX 2050 Mobile con 4 GB de VRAM. Es un entrenamiento corto y de bajo coste, centrado exclusivamente en transferir estilo, no capacidades. No se documentan innovaciones tecnicas adicionales (ni decodificacion especulativa, ni atencion lineal, ni RLHF posterior).

## Capacidades

- Generacion de texto conversacional con tono calido, informal y con uso frecuente de emojis.
- Chat multi-turno de caracter casual y estilo acompanante (companion-style assistant).
- Respuestas breves y naturales para prompts cotidianos; el autor muestra ejemplos de conversacion sobre memes y temas triviales.
- Capacidades heredadas del modelo base Gemma 3 1B (generacion de texto general), aunque el autor advierte que pueden haberse debilitado tras el fine-tune.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking mode).
- Multilingue: no; la model card declara solo ingles.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede gestionar conversaciones informales multi-turno en un portatil o en una GPU de 4 GB, gracias a su tamano de 806 MB en Q4_K_M y su contexto de 1.024 tokens.
- Prototipado de chatbots con personalidad: sirve para experimentar rapidamente con tonos de voz y estilos de respuesta antes de invertir en modelos mayores, ya que el fine-tune transfiere estilo de forma directa.
- Companeros conversacionales y entretenimiento: adecuado para demos de chat casual, juegos de rol ligero o interfaces de voz donde prima la naturalidad sobre la precision factual.
- Educacion y aprendizaje de fine-tuning: el propio autor lo presenta como ejemplo de como entrenar y publicar un GGUF en una GPU de 4 GB con Unsloth, util en talleres y cursos.
- Pruebas de integracion con llama.cpp, Ollama y LM Studio: al distribuirse como GGUF unico, es un banco de pruebas comodo para validar pipelines de inferencia local y compatibilidad de endpoints.
- Respuestas con formato controlado: mediante un system prompt ("Keep replies short and don't use emojis") se puede forzar un registro mas sobrio para prototipos de interfaz que requieran texto plano.
- No recomendado para atencion al cliente con datos criticos, generacion de codigo en produccion ni tareas matematicas, dado que el autor advierte explicitamente que el fine-tune prioriza estilo sobre sustancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo "no ha sido evaluado en benchmarks" y que el entrenamiento fue corto (100 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos para el fichero Q4_K_M de 806 MB, mas overhead de contexto; el autor indica que funciona en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (el autor lo entreno en una RTX 2050 Mobile de 4 GB); tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 2050, RTX 3050 y superiores; tambien en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf shambhuraje/gemma-3-1b-it-human-like-GGUF --jinja`), Ollama (`ollama run hf.co/shambhuraje/gemma-3-1b-it-human-like-GGUF:Q4_K_M`), LM Studio y llama-cpp-python.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| `shambhuraje/gemma-3-1b-it-human-like-GGUF` | ~1B | 1.024 (entrenamiento) | GGUF Q4_K_M | Gemma Terms of Use | Chat conversacional con estilo humano |
| `google/gemma-3-1b-it` (base) | ~1B | Contexto nativo de Gemma 3 1B (no detallado aqui) | Safetensors, GGUF | Gemma Terms of Use | Asistente general de instrucciones |
| Modelos de 1B de la familia Llama o Qwen | ~1B | Variable | Safetensors, GGUF | Licencias respectivas | Asistente general |

La comparativa se limita a la familia Gemma 3 1B porque no se dispone de datos de benchmarks ni de mediciones que permitan contrastar rendimiento con alternativas. La diferencia principal frente al base es el estilo de respuesta, no la capacidad.

## Limitaciones y advertencias

- Con 1B parametros puede equivocarse, repetirse o ser inconsistente; no es fiable para datos factuales.
- El fine-tune prioriza estilo sobre sustancia: matematicas, codigo y razonamiento pueden rendir peor que en el modelo base.
- Uso intensivo de emojis por defecto; requiere system prompt para respuestas sobrias.
- Entrenamiento muy corto (100 pasos) y sin evaluacion en benchmarks, por lo que el comportamiento en produccion es impredecible.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Contexto de entrenamiento de 1.024 tokens, adecuado solo para conversaciones cortas.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y las obligaciones de atribucion antes de desplegar.
- Riesgo de sesgos heredados del modelo base y del dataset de estilo; no se documenta ninguna mitigacion.
- No dispone de tool calling ni capacidades de agente, lo que limita su integracion en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shambhuraje/gemma-3-1b-it-human-like-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Organizacion del dataset: https://huggingface.co/HumanLLMs
- Unsloth (framework de entrenamiento y exportacion): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Perfil del autor: https://www.linkedin.com/in/shambhuraje-jagadale-939410244
