# superbird-labs/l-42-galaxy-guide

## Resumen

L-42 Galaxy Guide es un modelo de lenguaje de 0,8 mil millones de parametros publicado por superbird-labs, un fine-tune del modelo base unsloth/Qwen3.5-0.8B. Su proposito no es la generacion de texto generica, sino una tarea muy acotada: producir explicaciones divulgativas siguiendo una estructura fija de cinco apartados (que es, por que importa, como funciona, ejemplo simple y conclusion clave). Esta disenado para funcionar de forma totalmente local y sin conexion, en hardware de consumo como un MacBook con Apple Silicon, un iPhone mediante Ollama o una Raspberry Pi.

El modelo emplea la arquitectura del Qwen3.5-0.8B, que combina 18 capas gated DeltaNet con 6 capas de atencion completa en una proporcion 3:1, un diseno hibrido orientado a la eficiencia en contextos largos y en inferencia en el borde. El fine-tune se realizo con LoRA sobre el modelo base, utilizando el dataset cetusian/atlas-pages, y se distribuye en formatos MLX, safetensors (BF16) y GGUF en varias cuantizaciones, lo que facilita su despliegue en entornos sin GPU dedicada.

Su relevancia actual radica en el nicho de la IA en el borde (edge AI): un modelo pequeno, con licencia Apache-2.0, receta de entrenamiento publica y un prompt de sistema reproducible, pensado para incrustarse en aplicaciones, dispositivos o entornos educativos donde no hay acceso a la nube ni presupuesto para inferencia remota. No obstante, su alcance es deliberadamente limitado: solo soporta ingles y esta especializado en explicaciones, no en razonamiento general ni en codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas gated DeltaNet + 6 capas de atencion completa (proporcion 3:1), derivada de Qwen3.5-0.8B |
| Parametros totales | 873.438.784 (aproximadamente 0,87B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (GGUF); BF16 (safetensors/MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0, F16), MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida del Qwen3.5-0.8B, que intercala capas gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de atencion completa en una proporcion de 3 a 1. Este diseno reduce el coste computacional y de memoria en secuencias largas frente a un transformer de atencion completa puro, lo que explica su viabilidad en dispositivos de bajos recursos. El fine-tune se realizo mediante LoRA sobre el modelo base, segun indican las etiquetas del repositorio, empleando el dataset cetusian/atlas-pages. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del modelo no es arquitectonica sino de comportamiento: el prompt de sistema impone una plantilla de respuesta de cinco partes que el modelo aprende a reproducir de forma consistente. La model card documenta una comparacion cualitativa antes y despues del entrenamiento con el mismo prompt y decodificacion greedy, en la que el modelo base divagaba y L-42 produce una explicacion estructurada. El modelo se distribuye con pesos en BF16, GGUF y MLX, y la receta de entrenamiento completa es publica segun el autor.

## Capacidades

- Generacion de explicaciones divulgativas estructuradas en cinco apartados fijos (que es, por que importa, como funciona, ejemplo simple, conclusion clave).
- Adaptacion del registro segun la peticion: modo "explicamelo como si tuviera 5 anos", "que se suele malinterpretar sobre...", "solo una analogia".
- Conversacion multi-turno en ingles con plantilla de chat.
- Inferencia totalmente local y sin conexion en CPU, Apple Silicon y dispositivos de bajos recursos.
- Ejecucion en formatos MLX (Apple Silicon), transformers y GGUF mediante Ollama u otros runners compatibles.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente o razonamiento multi-paso documentadas.
- No dispone de vision, audio ni modo de razonamiento explicito; la plantilla admite desactivar el modo thinking del modelo base.

## Casos de uso

- Tutor sin conexion en portatil o movil: el modelo genera explicaciones de cinco apartados sobre conceptos cientificos o tecnicos sin necesidad de cuenta ni internet, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Companero de estudio: responde a peticiones como "explicamelo como si tuviera 5 anos" o "solo una analogia", lo que permite adaptar la profundidad de la explicacion al nivel del usuario.
- Explicador embebido en aplicaciones: con 493 MB en GGUF Q4_K_M, puede distribuirse junto al contenido de una app o web para que el lector consulte terminos sin salir de la pagina.
- Dispositivos de borde: su tamano permite ejecutarlo en una Raspberry Pi o en un iPhone mediante Ollama, habilitando asistentes educativos en hardware de bajo coste.
- Prototipado rapido de asistentes divulgativos: la licencia Apache-2.0 y la receta publica permiten reentrenar o adaptar el modelo a dominios concretos (por ejemplo, documentacion interna o material didactico) sin coste de licencia.
- Demostraciones y talleres de IA local: sirve como ejemplo reproducible de fine-tune con LoRA y despliegue en MLX/GGUF para formacion de desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una comparacion cualitativa antes y despues del fine-tune con un ejemplo de prompt (paradoja de Fermi), sin metricas numericas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,8 GB en Q8_0, 1,5 GB en F16 y 1,7 GB en BF16 (safetensors).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En Apple Silicon se recomienda MLX. Cualquier GPU consumer con al menos 2 GB de memoria libre puede ejecutar las variantes GGUF.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 y superiores) y en iGPU con RAM suficiente.
- Opciones de despliegue: mlx-lm (Apple Silicon), transformers, llama.cpp y Ollama mediante los ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| L-42 Galaxy Guide | 0,87B | No disponible | Ingles | Apache-2.0 | Fine-tune especializado en explicaciones estructuradas |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Multilingue | No disponible | Modelo base; proposito general |
| No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado en la informacion alternativas comparables |

## Limitaciones y advertencias

- Puede equivocarse con seguridad: la propia model card documenta que, preguntado por errores comunes sobre la evolucion, describio la evolucion como "purposeful" (con proposito), lo que es incorrecto. No debe usarse como oraculo.
- Riesgo de alucinacion en contenidos factuales; conviene verificar cualquier dato que se vaya a utilizar en produccion.
- Solo soporta ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas largas.
- Especializado en explicaciones: su rendimiento en codigo, matematicas o razonamiento general no esta documentado y probablemente sea limitado por su tamano.
- Sin soporte documentado de tool calling, agentes o vision.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se recomienda conservar los avisos de licencia y verificar las condiciones del modelo base Qwen3.5-0.8B.
- El resultado de la busqueda web proporcionado (sobre crypto bridging) no guarda relacion con el modelo y no aporta informacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-42-galaxy-guide
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cetusian/pocket-atlas
- Documentacion y receta: https://docs.superbirdlabs.com/models/l-42/
- Guia de ejecucion offline: https://docs.superbirdlabs.com/models/l-42/#run-it
- Catalogo de modelos de superbird labs: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/cetusian/atlas-pages
