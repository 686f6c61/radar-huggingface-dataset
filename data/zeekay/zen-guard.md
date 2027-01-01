# zeekay/zen-guard

## Resumen

zen-guard es un modelo de generacion de texto de pesos abiertos orientado a moderacion de contenido y cumplimiento de politicas (guardrails), distribuido como fork de investigacion personal (`zeekay-edition`) del modelo canonico `zenlm/zen-guard`. Forma parte de la suite de seguridad de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, y se publica bajo licencia Apache-2.0.

El modelo se presenta con pipeline `text-generation`, arquitectura de tipo Qwen3 (segun los tags del repositorio) y un total de 4.411.424.256 parametros en los pesos completos segun los metadatos del Hub. El repositorio ocupa 8,8 GB en formato safetensors y esta etiquetado como finetune del modelo base `zenlm/zen-guard`.

Su relevancia radica en su orientacion concreta a tareas de seguridad: deteccion de contenido no permitido, clasificacion de politicas y generacion de respuestas de rechazo o moderacion, un nicho en el que la mayoria de los modelos generalistas de ~4B parametros no estan especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), causal LM para generacion de texto |
| Parametros totales | 4.411.424.256 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en safetensors, cuantificable a otros formatos con herramientas estandar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | zenlm/zen-guard (finetune) |
| Tamano del repo | 8,8 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Los tags del Hub indican un transformer de la familia Qwen3 con atencion causal estandar para generacion de texto, seguido de un finetune sobre el checkpoint canonico `zenlm/zen-guard` (`base_model_relation: finetune`).

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o RLAIF, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta ninguna capacidad de modo de razonamiento extendido ni etiquetas think. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante `AutoModelForCausalLM`.
- Moderacion de contenido y aplicacion de politicas de seguridad (tags `safety` y `guardrail`), orientada a clasificar o filtrar entradas y salidas de otros sistemas.
- Conversacion multi-turno segun el tag `conversational`.
- Integracion con el ecosistema transformers y con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Moderacion previa de entradas de usuario en un chatbot: el modelo puede evaluar el prompt recibido y decidir si vulnera la politica de contenido antes de pasarlo al modelo generador principal, actuando como filtro de entrada en una arquitectura de dos etapas.
- Filtrado de salidas en produccion: colocado despues del modelo generativo, revisa la respuesta candidata y la bloquea o reescribe si detecta contenido no permitido, util en plataformas con requisitos regulatorios de seguridad.
- Clasificacion de politicas en pipelines de contenido generado por usuarios: revision de comentarios, publicaciones o mensajes para asignar etiquetas de riesgo y enrutar a revision humana los casos dudosos.
- Guardrail en agentes autonomos: validar las acciones o argumentos propuestos por un agente antes de ejecutar tool calls, reduciendo el riesgo de acciones no deseadas en flujos automatizados.
- Cumplimiento en entornos corporativos: servir como capa de moderacion local, sin enviar datos a APIs externas, gracias a su licencia Apache-2.0 y a la disponibilidad de pesos safetensors desplegables en infraestructura propia.
- Evaluacion y anotacion asistida de datasets: generar etiquetas de seguridad o explicaciones de rechazo sobre conjuntos de texto para construir o auditar corpus de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda reservar entre 10 y 12 GB para inferencia con contextos moderados.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, lo que permite ejecucion en GPUs consumer de gama alta.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con alto throughput y contextos largos; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 sin problemas; GPUs de 8-12 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (referencia de la model card), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), y teoricamente llama.cpp, Ollama o vLLM previa conversion a GGUF o formatos soportados, aunque no se documenta ninguno de estos ultimos en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Enfoque |
|---|---|---|---|---|---|
| zeekay/zen-guard | 4,41B | No disponible | Apache-2.0 | Ingles | Guardrail / moderacion |
| zenlm/zen-guard (base) | No disponible | No disponible | Apache-2.0 | Ingles | Guardrail / moderacion |
| Llama Guard (familia Meta) | ~8B en versiones habituales | No disponible en esta ficha | Licencia comunitaria de Llama | Ingles y otros | Guardrail / moderacion |
| Qwen3 (modelo base de la familia) | ~4B en variantes pequenas | No disponible en esta ficha | Apache-2.0 en variantes abiertas | Multilingue | Generacion general |

Los datos de Llama Guard y Qwen3 se incluyen como referencia de categoria; no se han verificado en la informacion proporcionada para esta ficha y deben contrastarse con sus respectivas model cards.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas queda fuera de su alcance declarado.
- No se documenta la longitud de contexto, por lo que el comportamiento con entradas largas es desconocido.
- No hay benchmarks publicados que permitan estimar la tasa de falsos positivos o falsos negativos en moderacion, un aspecto critico para sistemas de guardrail en produccion.
- Al ser un modelo generativo de moderacion, puede producir explicaciones o clasificaciones incorrectas (alucinacion) y no debe usarse como unica capa de seguridad en entornos regulados.
- Es un fork personal de investigacion (`zeekay-edition`) de otro repositorio; conviene evaluar si recibira mantenimiento y actualizaciones frente al modelo canonico.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; revisar `LICENSE` y `NOTICE` del repositorio.
- Los sesgos de genero, raza, religion u orientacion en la moderacion no estan documentados y deben auditarse con datos propios antes de desplegar.
- El modelo no esta orientado a generacion general de alta calidad, sino a tareas de seguridad; su uso fuera de ese ambito puede dar resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-guard
- Modelo base canonico: https://huggingface.co/zenlm/zen-guard
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
