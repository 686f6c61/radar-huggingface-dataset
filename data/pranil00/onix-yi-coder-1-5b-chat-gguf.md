# pranil00/ONIX-Yi-Coder-1.5B-Chat-GGUF

## Resumen

ONIX-Yi-Coder-1.5B-Chat-GGUF es una cuantizacion en formato GGUF (concretamente Q5_K_M) del modelo 01-ai/Yi-Coder-1.5B-Chat, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de 01.AI a un formato optimizado para inferencia local con llama.cpp y Ollama, lo que permite ejecutarlo en hardware de consumo.

El modelo base, Yi-Coder-1.5B-Chat, es un transformer decoder-only de 1.476.495.360 parametros orientado a generacion de codigo y conversacion, desarrollado por 01.AI. Esta version cuantizada reduce el peso a aproximadamente 1,02 GB, lo que la hace viable en equipos con poca VRAM o incluso en CPU, manteniendo una perdida de precision moderada respecto a los pesos originales en bf16.

La relevancia de esta ficha es practica: ofrece un punto de entrada para desarrolladores que quieren desplegar un asistente de codigo ligero en local sin depender de APIs, con licencia Apache 2.0 y compatibilidad con el ecosistema de endpoints de Hugging Face. La informacion disponible sobre el proceso de cuantizacion y sobre el modelo base es limitada, por lo que varios apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Yi-Coder-1.5B-Chat) |
| Parametros totales | 1.476.495.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (unico publicado en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1,02 GB en Q5_K_M; repo de 1,1 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Yi-Coder-1.5B-Chat: un transformer decoder-only denso con 1.476.495.360 parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario. Tampoco se documenta el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Respecto a esta publicacion concreta, la model card indica que los pesos GGUF fueron cuantizados en Apple Silicon con Metal y verificados mediante conversion de tensores con llama.cpp. La cuantizacion Q5_K_M emplea cuantizacion de 5 bits con mezcla de precision (K-quants), lo que preserva los tensores mas sensibles en mayor precision. No se aportan datos sobre calibracion, dataset de calibracion ni evaluacion de la perdida de calidad frente al modelo original.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Yi-Coder-1.5B-Chat.
- Generacion y asistencia de codigo en multiples lenguajes de programacion, segun la orientacion del modelo base.
- Razonamiento basico y respuesta a preguntas tecnicas dentro de las limitaciones de un modelo de 1,5B parametros.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible) para despliegue como servicio.
- Ejecucion local mediante Ollama y llama.cpp, con soporte de inferencia en CPU y GPU.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede integrarse en plugins de VS Code o Neovim mediante llama.cpp u Ollama para sugerir lineas y fragmentos, con una huella de 1,02 GB que cabe en cualquier portatil moderno.
- Asistente de codigo en local sin conexion: al ejecutarse con Ollama, permite consultas de programacion en entornos air-gapped o con requisitos de privacidad, sin enviar codigo a APIs externas.
- Generacion de tests unitarios: dado un fragmento de funcion, el modelo puede producir casos de prueba en el mismo lenguaje, util en pipelines de CI para pregenerar esqueletos de tests.
- Explicacion de fragmentos de codigo heredado: el modelo puede resumir y comentar funciones antiguas en tareas de mantenimiento, con la ventaja de que el codigo no sale del equipo.
- Prototipado rapido de scripts: para tareas de scripting (bash, Python, SQL) en las que no se requiere un modelo grande, ofrece respuestas con latencia baja en CPU.
- Chatbot de soporte tecnico para documentacion de proyectos: desplegado con endpoints compatibles de Hugging Face, puede responder preguntas frecuentes sobre una base de codigo o API interna.
- Educacion y aprendizaje: como tutor de programacion en entornos con recursos limitados, gracias a su licencia Apache 2.0 y su bajo requisito de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de perdida de calidad tras la cuantizacion Q5_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q5_K_M, incluyendo overhead de contexto y cache KV (el peso del modelo es de 1,02 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en Apple Silicon con Metal y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos ocho anos, y en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run pranil00/ONIX-Yi-Coder-1.5B-Chat-GGUF), y endpoints compatibles de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un modelo de 1,5B en Q5_K_M suele generar decenas de tokens por segundo en CPU moderna y cientos en GPU consumer, pero no se aportan mediciones verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Yi-Coder-1.5B-Chat-GGUF (esta ficha) | 1,48B | No disponible | Apache 2.0 | GGUF Q5_K_M | Cuantizacion de Yi-Coder-1.5B-Chat |
| 01-ai/Yi-Coder-1.5B-Chat | 1,48B | No disponible | Apache 2.0 | safetensors | Modelo base original, pesos completos |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Alternativa de 01.AI/Alibaba para codigo |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16K (segun documentacion publica del modelo) | DeepSeek License | safetensors, GGUF | Alternativa centrada en codigo |

Los datos de contexto de los modelos comparados provienen de su documentacion publica general y no de la informacion proporcionada en esta busqueda; conviene verificarlos en sus respectivas model cards antes de tomar decisiones de produccion.

## Limitaciones y advertencias

- Al tratarse de una cuantizacion Q5_K_M, existe una perdida de precision respecto al modelo original en bf16; no se ha publicado una evaluacion de la degradacion en tareas de codigo.
- El modelo base tiene 1,48B parametros, por lo que su capacidad de razonamiento complejo, matemáticas avanzadas y contexto largo es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en APIs, librerias y funciones inexistentes, especialmente en lenguajes y frameworks poco representados en el entrenamiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y de cualquier dependencia (llama.cpp, Ollama).
- La publicacion procede de un usuario individual (pranil00) bajo la etiqueta ONIX Community, no del equipo de 01.AI; se recomienda validar la integridad de los pesos antes de usarlos en produccion.
- El repositorio tiene muy pocas descargas (188) y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria disponible.
- No se documenta la longitud de contexto efectiva del modelo cuantizado; si se requiere contexto largo, conviene contrastar con la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Yi-Coder-1.5B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-1.5B-Chat
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
