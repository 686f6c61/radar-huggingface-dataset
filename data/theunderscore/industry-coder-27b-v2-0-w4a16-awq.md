# TheUnderscore/Industry-Coder-27B-v2.0-W4A16-AWQ

## Resumen

Industry-Coder-27B-v2.0-W4A16-AWQ es una cuantizacion de 4 bits (W4A16, activaciones en BF16) del modelo kataguru/Industry-Coder-27B-v2.0, un fine-tune orientado a agentes de programacion sobre una base de la familia Qwen. La publica el usuario TheUnderscore mediante llmcompressor con el modificador AWQ, reduciendo el peso de 55,6 GB a 19,6 GB, lo que permite servir el modelo en una sola GPU o en dos GPU de gama alta con vLLM.

El modelo base cuenta con 27.781.427.952 parametros (unos 27,8 mil millones) y una arquitectura hibrida de atencion (etiquetas qwen3_5 y qwen3_8, con modulos de atencion lineal in_proj_qkv/z y proyecciones in_proj_a/b), lo que explica que la cuantizacion haya requerido mapeos especificos de atencion hibrida y el descarte de ciertas reglas de atencion lineal. El pipeline declarado es image-text-to-text, de modo que el modelo conserva capacidad multimodal de entrada de imagen, aunque la model card no detalla el alcance de vision.

Es relevante ahora porque combina tres factores poco frecuentes en un mismo artefacto: tamano de 27B, licencia Apache-2.0 y pesos ya cuantizados en formato compressed-tensors listos para vLLM, con soporte declarado de tool calling y flujos agenticos de codigo. La model card es escueta y remite al modelo base para instrucciones de prompting, por lo que buena parte de las capacidades y del entrenamiento deben inferirse de la informacion disponible o marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (familia Qwen, etiquetas qwen3_5 / qwen3_8); incluye modulo visual y MTP |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_model_len=8192 en vLLM) |
| Tipos de cuantizacion | W4A16 ASYM int4 con grupo 128 en MLP y atencion (q/k/v/o, in_proj_qkv/z, out_proj); BF16 en in_proj_a/b, lm_head, embed_tokens, visual, mtp y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (AWQ, int4 W4A16), shards -of-N |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de la familia Qwen con 27,8B parametros, que combina capas de atencion estandar con mecanismos de atencion lineal (los tensores in_proj_qkv/z y out_proj cuantizados apuntan a este diseno). Incorpora ademas un modulo visual, coherente con el pipeline image-text-to-text, y un modulo MTP (multi-token prediction), que en la familia Qwen se usa habitualmente para decodificacion especulativa y aceleracion de inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

El fine-tune kataguru/Industry-Coder-27B-v2.0 esta orientado a codigo y uso agentico segun las etiquetas del repositorio (coding-agent, agentic, finetune). La cuantizacion se genero con llmcompressor en modo oneshot con offloading a CPU y AWQModifier, usando mapeos especificos para atencion hibrida y descartando reglas de atencion lineal, y se valido con 1Cat-vLLM sobre kernels SM70. Se mantienen en BF16 las capas sensibles (embeddings, lm_head, proyecciones de atencion lineal in_proj_a/b, vision, MTP y normas) para preservar calidad.

## Capacidades

- Generacion de texto conversacional multi-turno, con parametros de muestreo recomendados temperature 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 0 y repetition_penalty 1.0.
- Generacion y asistencia de codigo, dado el fine-tune orientado a programacion y las etiquetas coding-agent y agentic.
- Tool calling y function calling, segun las etiquetas del repositorio; la model card no documenta el formato exacto de las llamadas.
- Flujos agenticos y razonamiento multi-paso, con soporte declarado para integracion en pipelines de agentes.
- Entrada multimodal de imagen (pipeline image-text-to-text), aunque no se detalla la resolucion soportada ni tareas concretas de vision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion en IDE o CLI: el modelo puede recibir contexto de repositorio y emitir parches o llamadas a herramientas gracias a su soporte de tool calling; los 27,8B parametros ofrecen margen para razonamiento sobre codigo sin el coste de un modelo de 70B.
- Revision automatizada de pull requests: integrado en CI/CD mediante vLLM, puede analizar diffs y generar comentarios tecnicos; la cuantizacion W4A16 reduce el coste por token en comparacion con el modelo en BF16.
- Generacion de tests y documentacion: a partir de firmas de funciones y contexto de proyecto, el modelo produce casos de prueba y docstrings, tarea adecuada para un fine-tune de codigo con contexto amplio.
- Asistente tecnico interno: conversaciones multi-turno sobre APIs y bases de codigo, con despliegue en dos GPU y max_model_len configurable segun la VRAM disponible.
- Automatizacion de tareas con herramientas: agentes que consultan APIs, ejecutan comandos o leen ficheros mediante function calling, aprovechando el formato compressed-tensors para servir con vLLM.
- Procesamiento de capturas y diagramas tecnicos: al conservar el modulo visual en BF16, puede recibir imagenes junto con texto, por ejemplo capturas de errores o diagramas de arquitectura, para explicarlos o generar codigo asociado.
- Despliegue en infraestructura con VRAM limitada: al ocupar 19,6 GB en disco, cabe en configuraciones de una o dos GPU de 24 GB con cuantizacion int4, lo que facilita entornos de desarrollo y staging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-24 GB para los pesos en int4, mas cache KV y overhead de runtime; con max_model_len=8192 el consumo adicional de cache es moderado, pero depende del numero de secuencias concurrentes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090/3090 de 24 GB en tensor_parallel_size=2, configuracion usada en el ejemplo de la model card.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 de 24 GB en solitario con contexto reducido, o en dos unidades para mayor contexto y concurrencia.
- Opciones de despliegue: vLLM (probado con 1Cat-vLLM y kernels SM70, formato compressed-tensors); llama.cpp, Ollama o TGI no estan documentados para este artefacto y requeririan conversion adicional.
- Latencia y throughput: no disponibles; dependen del hardware, del tensor parallelism y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Industry-Coder-27B-v2.0-W4A16-AWQ | 27,8B | no disponible | W4A16 AWQ int4 | Apache-2.0 | Hugging Face, vLLM |
| kataguru/Industry-Coder-27B-v2.0 (base) | 27,8B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (referencia citada en la model card) | 27B | no disponible | BF16 y variantes | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es muy breve y remite al modelo base para prompting; no documenta formato de chat, plantillas ni comportamiento esperado en tool calling.
- La cuantizacion int4 puede degradar ligeramente la calidad frente al modelo en BF16, especialmente en tareas de razonamiento matematico o generacion de codigo larga; no se aportan evaluaciones comparativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- Idiomas soportados no declarados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no declarada; el ejemplo de uso limita max_model_len a 8192, por lo que contextos mayores requieren verificacion empirica.
- El soporte de vision no esta detallado: se conserva el modulo visual en BF16, pero no se especifican resoluciones, tareas ni calidad.
- Dependencia de tooling especifico: el autor probo el modelo con 1Cat-vLLM y kernels SM70; otros backends o GPUs pueden requerir ajustes.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial en produccion.
- Modelo con pocas descargas y sin likes en el momento de la consulta: comunidad pequena, menor probabilidad de soporte o correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Industry-Coder-27B-v2.0-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Industry-Coder-27B-v2.0
- Referencia Qwen citada en la model card: https://huggingface.co/Qwen/Qwen3.8-27B
- llmcompressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
