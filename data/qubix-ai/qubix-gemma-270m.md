# qubix-ai/qubix-gemma-270m

## Resumen

Qubix Gemma 270M es un proyecto de adaptacion del modelo google/gemma-3-270m, desarrollado por qubix-ai y publicado en Hugging Face como repositorio de destino para futuros artefactos entrenados. En el momento de redactar esta ficha el repositorio no contiene pesos entrenados ni un archivo GGUF funcional: la model card indica explicitamente que el entrenamiento y la exportacion a Qubix no se han completado.

El modelo base, Gemma 3 270M, es un transformer de 270 millones de parametros disenado por Google para tareas de generacion de texto en entornos con recursos limitados. La propuesta de Qubix es un fine-tuning con PEFT/LoRA orientado a CPU y una exportacion posterior a GGUF con metadatos especificos de la organizacion (general.name, general.organization y tokenizer.chat_template).

Su relevancia actual es limitada: se trata de un repositorio en preparacion, con 0 descargas y 0 likes, sin resultados de evaluacion publicados. Resulta util como referencia del flujo de trabajo planificado, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-3-270m; detalles internos no disponibles) |
| Parametros totales | 270 millones (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (planificado en la model card; no se especifican niveles ni variantes) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (no Apache-2.0) |
| Formato de pesos | safetensors (checkpoint base) y GGUF (planificado para inferencia); PEFT/LoRA para adaptadores |

## Arquitectura y entrenamiento

El modelo parte del checkpoint safetensors de google/gemma-3-270m. El flujo planificado por qubix-ai consiste en descargar el checkpoint original, aplicar un fine-tuning local mediante PEFT/LoRA compatible con CPU sobre el dataset de Qubix, guardar adaptadores y checkpoints por separado del modelo base, evaluar el modelo antes de exportar y, finalmente, generar un GGUF para inferencia de usuario final.

La model card indica que la exportacion GGUF debe llevar metadatos especificos de Qubix: general.name como "Qubix Gemma 3 270M", general.organization como "Qubix" y la clave tokenizer.chat_template (con guion bajo antes de template, no tokenizer.chat.template), preservando la plantilla de chat compatible de Gemma 3 del tokenizer de origen. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales. El estado actual es de repositorio preparado, sin entrenamiento completado.

## Capacidades

- Generacion de texto basada en la arquitectura del modelo base Gemma 3 270M.
- Fine-tuning planificado con PEFT/LoRA orientado a CPU.
- Exportacion prevista a GGUF con metadatos personalizados de Qubix.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo think): no disponible en la informacion proporcionada.
- Estado de pesos entrenados: no disponibles; el repositorio no contiene artefactos Qubix finalizados.

## Casos de uso

- Inferencia en CPU: una vez exportado a GGUF, el modelo podria ejecutarse en equipos sin GPU, ya que la model card marca el proyecto como CPU-friendly y el tamano base es de 270 millones de parametros. Hoy no existe archivo GGUF descargable.
- Prototipado de fine-tuning LoRA: el flujo descrito sirve como plantilla reproducible para adaptar Gemma 3 270M con adaptadores PEFT, verificar la preservacion de la plantilla de chat y evaluar antes de exportar.
- Validacion de metadatos GGUF: la especificacion de general.name, general.organization y tokenizer.chat_template permite comprobar con llama.cpp o herramientas de inspeccion que el archivo exportado identifica correctamente el build de Qubix.
- Generacion de texto ligera en entornos embebidos: el tamano de 270 millones de parametros encaja en dispositivos de poca memoria una vez disponible el GGUF, aunque el rendimiento real no esta evaluado.
- Pruebas de plantilla de chat Gemma 3: la exigencia de preservar la plantilla exacta del tokenizer de origen convierte al proyecto en un caso de estudio para evitar errores de plantilla (como sustituirla por una de Qwen).
- Integracion en pipelines con llama.cpp u Ollama: el formato GGUF planificado es compatible con estos runners, si bien el repositorio no confirma todavia su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de MMLU, HumanEval, GSM8K ni de evaluaciones del proyecto Qubix, y el entrenamiento no ha finalizado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el tamano de 270 millones de parametros del modelo base la situa en un rango bajo, pero no hay cifras de cuantizacion publicadas.
- GPU recomendadas: no disponible; la model card describe el fine-tuning como compatible con CPU, sin especificar GPU.
- Consumer GPU: no disponible; no se confirma compatibilidad ni lista de modelos.
- Opciones de despliegue: GGUF planificado, compatible en teoria con llamacpp y Ollama; vLLM, TGI u otros runners no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qubix Gemma 270M | 270M (base) | no disponible | Gemma Terms of Use | Repositorio preparado, sin pesos entrenados |
| google/gemma-3-270m | 270M | no disponible | Gemma Terms of Use | Modelo base oficial disponible en Hugging Face |
| Modelos comparables de 270M | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante se reduce al modelo base, que si esta disponible, y al propio proyecto Qubix, que aun no ofrece artefactos descargables.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni un GGUF finalizado; no puede usarse hoy como modelo de inferencia.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad o seguridad.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones publicadas para el build Qubix.
- Licencia: Gemma Terms of Use, no Apache-2.0. Es obligatorio revisar los terminos antes de redistribuir pesos o derivados, y puede ser necesario aceptar los terminos de Google para acceder al checkpoint original.
- La model card advierte de que la especificacion de metadatos GGUF no prueba que un archivo haya sido modificado; el GGUF final debe inspeccionarse despues de la edicion.
- Se debe preservar la plantilla de chat exacta de Gemma 3 y usar la clave tokenizer.chat_template; sustituirla por una plantilla de otro modelo puede degradar el comportamiento.
- Repositorio con 0 descargas y 0 likes; sin soporte comunitario ni historial de versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qubix-ai/qubix-gemma-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Referencia a GGUF-METADATA.md citada en la model card: no se ha proporcionado el enlace directo.
- No se han proporcionado papers, blogs, repositorios adicionales ni demos.
