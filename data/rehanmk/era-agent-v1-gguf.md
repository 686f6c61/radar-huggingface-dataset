# rehanmk/era-agent-v1-gguf

## Resumen

era-agent-v1-gguf es un modelo de lenguaje conversacional distribuido en formato GGUF por el usuario rehanmk. Segun la model card, se trata de un fine-tuning de Qwen2.5-Coder-7B-Instruct convertido a GGUF mediante Unsloth, y el unico fichero de pesos disponible se denomina `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`, lo que indica que la base es el modelo Qwen2.5-Coder-7B-Instruct cuantizado en Q4_K_M. El recuento de parametros reportado en los metadatos (7.615.616.512) es coherente con un transformer denso de aproximadamente 7.600 millones de parametros.

El modelo esta pensado para uso conversacional y despliegue local con llama.cpp y Ollama, segun los tags y las instrucciones de la model card (`llama-cli -hf rehanmk/era-agent-v1-gguf --jinja`). No se documentan en la informacion disponible ni la composicion del dataset de fine-tuning, ni el proceso de entrenamiento, ni resultados de evaluacion.

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni likes, no declara licencia ni idiomas, y la model card es una plantilla generica de Unsloth. Cualquier evaluacion en produccion deberia partir de la trazabilidad del modelo base Qwen2.5-Coder-7B-Instruct y de una validacion propia del fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2, segun tags; derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo parte de Qwen2.5-Coder-7B-Instruct y que fue sometido a un fine-tuning y posterior conversion a GGUF con Unsloth. Los tags del repositorio incluyen `qwen2`, lo que es consistente con la familia Qwen2. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Tampoco se documenta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, modo de razonamiento explicito). El unico detalle operativo relevante es el uso de plantillas Jinja (`--jinja`) en llama.cpp, lo que sugiere que el fine-tuning conserva el formato de chat del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Generacion y asistencia en codigo, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Uso de plantilla de chat compatible con llama.cpp mediante `--jinja`.
- Despliegue local con llama.cpp y con Ollama (se incluye un Modelfile).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado, pese al nombre "agent" del modelo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede usarse como autocompletado y generacion de funciones en un IDE mediante llama.cpp u Ollama, aprovechando su base Qwen2.5-Coder y su tamano de 7,6 B, que cabe en GPU de consumo con cuantizacion Q4_K_M.
- Chat conversacional offline: con el fichero Q4_K_M y `llama-cli --jinja` se puede montar un asistente de escritorio sin conexion, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes: aunque no se documenta soporte formal de tool calling, el modelo puede integrarse en bucles de agente basicos para pruebas internas, validando previamente el formato de plantilla.
- Evaluacion comparativa de fine-tunings: sirve como punto de partida para medir, con un conjunto de validacion propio, si el fine-tuning de rehanmk mejora al Qwen2.5-Coder-7B-Instruct original en tareas de codigo.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar en GGUF Q4_K_M, puede ejecutarse en CPU con llama.cpp para tareas de baja concurrencia.
- Integracion en pipelines de CI para revision de codigo: mediante llamadas al servidor de llama.cpp o a Ollama, se puede automatizar la generacion de sugerencias en pull requests, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 4,7 GB, por lo que se necesitan en torno a 5-6 GB de VRAM para cargarlo completo en GPU con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando Q4_K_M; en CPU funciona con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido) y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| era-agent-v1-gguf | 7,6 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | safetensors, GGUF | Ampliamente disponible |
| Mistral-7B-Instruct | 7,2 B | 32.000 tokens (segun documentacion publica de Mistral) | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |

La comparativa se limita a datos publicos de los modelos de referencia; para era-agent-v1-gguf no se dispone de contexto, licencia ni evaluacion declarados en el repositorio.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial es posible; debe verificarse contra la licencia del modelo base Qwen2.5-Coder-7B-Instruct.
- No se documenta el dataset de fine-tuning, por lo que no se puede evaluar el riesgo de sesgos introducidos ni de sobreajuste a dominios concretos.
- Riesgo de alucinacion inherente a los modelos de 7 B; sin evaluacion publicada no hay evidencia de mitigacion.
- Solo se publica una cuantizacion (Q4_K_M), lo que limita el ajuste de calidad frente a velocidad; no hay versiones en FP16 ni en otras cuantizaciones.
- El nombre "agent" no va acompanado de documentacion sobre tool calling, planificacion o uso de agentes; no debe asumirse esa capacidad sin pruebas.
- El repositorio no tiene descargas ni likes y la model card es generica, lo que reduce la trazabilidad y el soporte de la comunidad.
- No se especifican idiomas soportados; el comportamiento multilingue debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/rehanmk/era-agent-v1-gguf
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
