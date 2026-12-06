# rehanmk/era-agent-v3-gguf

## Resumen

era-agent-v3-gguf es una distribucion en formato GGUF de un ajuste fino sobre Qwen2.5-Coder-7B-Instruct, publicada por el usuario rehanmk. El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de aproximadamente 7.600 millones de parametros desarrollado por Alibaba Qwen, especializado en generacion de codigo y tareas de instruccion. Este repositorio empaqueta una version cuantizada en Q3_K_M (unos 11,4 GB en total en el repositorio) lista para ejecutarse con llama.cpp y Ollama.

El ajuste fino se realizo con Unsloth, segun declara el autor en la model card, y el resultado se convirtio a GGUF para su uso directo en inferencia local. El nombre "era-agent" sugiere un entrenamiento orientado a comportamiento agentico, aunque la model card no documenta el dataset, el procedimiento de entrenamiento ni los hiperparametros utilizados.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: el repositorio no declara licencia, idiomas soportados ni resultados de evaluacion, y no cuenta con descargas ni interacciones en el momento de la consulta. Se trata, por tanto, de un artefacto de uso experimental mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens nativos (hasta 131.072 con RoPE scaling, segun la documentacion de Qwen) |
| Tipos de cuantizacion | Q3_K_M (unico archivo publicado: `Qwen2.5-Coder-7B-Instruct.Q3_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama-cpp); se incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con atencion por grupos de consultas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings RoPE. El modelo base fue preentrenado por Alibaba Qwen sobre un corpus de codigo y texto de gran escala (la familia Qwen2.5-Coder se entreno sobre 5,5 billones de tokens de codigo segun la documentacion oficial del modelo base) y posteriormente alineado con instrucciones.

Sobre esa base, el autor declara un ajuste fino realizado con Unsloth y una conversion posterior a GGUF. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni si se modifico la longitud de contexto. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). El unico artefacto de pesos publicado es la cuantizacion Q3_K_M, lo que implica una perdida de precision notable respecto a los pesos originales en BF16.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Qwen2.5-Coder-7B-Instruct, orientado a completado y explicacion de codigo en multiples lenguajes de programacion.
- Razonamiento e instrucciones: al ser un ajuste sobre la variante Instruct, mantiene el seguimiento de instrucciones conversacionales.
- Soporte de plantillas de chat: la model card recomienda el flag `--jinja` en `llama-cli`, lo que indica que el GGUF incluye una plantilla de chat compatible con el formato de Qwen2.5.
- Tool calling / function calling: no documentado explicitamente en la model card; el modelo base Qwen2.5-Coder-Instruct si soporta function calling, pero no hay confirmacion de que el ajuste lo preserve.
- Comportamiento agentico: el nombre del modelo sugiere entrenamiento para tareas de agente, pero no hay documentacion que lo respalde.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicacion de fragmentos de codigo, aprovechando su herencia de Qwen2.5-Coder y su formato GGUF ligero (Q3_K_M).
- Prototipado de agentes en entornos con recursos limitados: al ser un GGUF de ~11,4 GB, puede desplegarse en estaciones de trabajo sin GPU de datacenter para experimentar con flujos multi-paso, aunque la calidad agentica no esta documentada.
- Despliegue en Ollama: el repositorio incluye un Modelfile, lo que permite `ollama run` directo para pruebas de conversacion y generacion de codigo en local.
- Sustitucion de API en pruebas offline: util para entornos con requisitos de privacidad donde no se puede llamar a servicios en la nube, al ejecutarse integramente en hardware propio.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio de como una cuantizacion Q3_K_M afecta al rendimiento de un modelo de 7B en tareas de codigo frente a los pesos originales.
- Educacion y experimentacion: adecuado para talleres o cursos sobre ajuste fino con Unsloth y conversion a GGUF, dado el flujo documentado en la model card.
- Base para nuevos ajustes: al ser un GGUF, no es directamente reentrenable; su uso como base requeriria los pesos originales del ajuste, no publicados en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q3_K_M, el archivo de pesos ronda los 3,5-4 GB; la VRAM total necesaria depende de la ventana de contexto y del backend, pero se estima en 5-7 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo con contexto limitado; para contextos largos se recomienda 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o superiores (A100, H100) si se busca throughput alto.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060, RTX 4060 Ti 16 GB, RTX 4070, etc.), y tambien en CPU con suficiente RAM (unos 8-12 GB).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), y cualquier frontend compatible con GGUF (LM Studio, text-generation-webui, koboldcpp). No se documenta soporte para vLLM o TGI, que requieren formatos distintos.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| era-agent-v3-gguf (este) | 7,6 B | no disponible (base: 32.768) | GGUF Q3_K_M | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32.768 (131.072 con RoPE scaling) | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos, MoE) | 128.000 | safetensors, GGUF | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 | safetensors, GGUF | Llama 2 Community License | Hugging Face |

La comparativa se limita a datos publicos de los modelos alternativos; no hay resultados de evaluacion del modelo de este repositorio que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del ajuste ni del modelo base en la model card, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-Coder-7B-Instruct es Apache 2.0, pero el ajuste podria introducir restricciones adicionales no documentadas.
- Ausencia de evaluacion: no hay benchmarks, ni datos de entrenamiento, ni descripcion del dataset, lo que hace imposible validar la calidad del ajuste frente al modelo base.
- Cuantizacion agresiva: la unica version publicada es Q3_K_M, que degrada notablemente la precision respecto a BF16, especialmente en tareas de codigo y razonamiento matematico.
- Riesgo de alucinacion: como cualquier LLM, puede generar codigo o afirmaciones plausibles pero incorrectas; sin evaluacion no se puede acotar este riesgo.
- Idiomas no documentados: no se declara que idiomas soporta el ajuste; el modelo base tiene cobertura multilingue, pero el ajuste podria haberla reducido.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-06, lo que sugiere un posible error de metadatos o un artefacto de pruebas.
- Sin garantias de soporte: no hay issues, discusiones ni mantenimiento documentado por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rehanmk/era-agent-v3-gguf
- Modelo base (Qwen2.5-Coder-7B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Unsloth (herramienta de ajuste fino y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
