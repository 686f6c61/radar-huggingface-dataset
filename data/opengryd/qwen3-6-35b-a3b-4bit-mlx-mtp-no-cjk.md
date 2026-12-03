# OpenGryd/Qwen3.6-35B-A3B-4BIT-MLX-MTP-NO-CJK

## Resumen

OpenGryd/Qwen3.6-35B-A3B-4BIT-MLX-MTP-NO-CJK es un checkpoint derivado del modelo Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen3.5, publicado por el usuario OpenGryd sobre el checkpoint cuantizado de Jundot (Jundot/Qwen3.6-35B-A3B-oQ4e-mtp). El modelo conserva los pesos, el tokenizer, la plantilla de chat y la licencia del origen de forma byte a byte; la intervencion de OpenGryd se limita a anadir el fichero `generation_config.json` con los valores de muestreo curados y una lista de `suppress_tokens` que impide que el modelo emita caracteres chinos, japoneses o coreanos (CJK).

El interes practico del checkpoint es que garantiza, a nivel de muestreo, que la salida no contendra ningun caracter CJK: la supresion se aplica en el paso de sampling, de modo que ningun prompt puede forzar al modelo a escribir en chino, japones o coreano, aunque si puede leer y procesar entradas en esos idiomas. Esto lo hace util para despliegues en los que se quiere asegurar que la respuesta final y el razonamiento intermedio se mantengan en alfabetos latino, griego u otros, evitando fugas de caracteres CJK en produccion.

El modelo tiene 35.951.822.704 parametros totales (segun los safetensors del repositorio), un tamano de repositorio de 22,1 GB y esta empaquetado en formato MLX con cuantizacion afin de 4 bits en los expertos MoE y 8 bits en 360 tensores de mayor precision. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe` (transformer con mezcla de expertos), segun tag de Hugging Face |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit (group 64) en expertos MoE; 8-bit en 360 tensores (embeddings, proyecciones de atencion y linear-attention, expertos compartidos) |
| Idiomas soportados | no disponible (la model card no lista idiomas; se garantiza que la salida no contendra CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 20,6 GiB de pesos; repositorio de 22,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts (`qwen3_5_moe`), derivado de la familia Qwen3.6-35B-A3B. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce en este checkpoint. Si se sabe que el checkpoint incluye una cabeza MTP (Multi-Token Prediction), lo que permite decodificacion especulativa cuando el motor de inferencia la habilita.

La innovacion tecnica del checkpoint es la lista de `suppress_tokens`: 66.553 ids del tokenizer (26,8 % del vocabulario) correspondientes a cualquier token que pueda emitir un caracter chino, japones o coreano. Estos ids se suprimen en el paso de muestreo, de modo que la restriccion es absoluta a nivel de generacion y no depende del prompt. Los tokens de fin de secuencia, pad y especiales anadidos nunca se suprimen. La cuantizacion es la del origen (Jundot), sin recuantizar: 4 bits en los expertos MoE y 8 bits en embeddings, proyecciones de atencion y expertos compartidos.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo thinking (la model card menciona rutas de sampling `thinking` en el motor oMLX).
- Garantia de salida sin caracteres CJK: la supresion se aplica en respuesta, razonamiento y a cualquier temperatura; ante una peticion en chino, el modelo responde en pinyin o en el idioma de la pregunta.
- Lectura de entradas en chino: puede traducir o explicar documentos chinos, parafraseando o traduciendo la salida, nunca citando en chino.
- Preservacion de otros alfabetos: griego, latin y demas escrituras no se ven afectados.
- Cabeza MTP para decodificacion especulativa (draft), activable o desactivable por el motor (`mtp_enabled`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en macOS con MLX: el checkpoint esta pensado para el motor oMLX 0.8.4 o superior, que lee `suppress_tokens` una vez por carga y lo aplica en todas las rutas de sampling (batch, text-MTP, vlm-mtp, thinking, greedy). Se sirve con `omlx serve OpenGryd/Qwen3.6-35B-A3B-4BIT-MLX-MTP-NO-CJK --port 8000` exponiendo una API compatible con OpenAI.
- Generacion de contenido en espanol o ingles con garantia de alfabeto: en aplicaciones donde una fuga de caracteres CJK en la respuesta seria un defecto critico (por ejemplo, interfaces de usuario o documentacion tecnica), la supresion a nivel de sampling elimina esa clase de error sin necesidad de post-procesado.
- Traduccion y resumen de documentos chinos: el modelo lee la entrada en chino y produce la salida en el idioma de la pregunta o en pinyin, lo que permite usarlo como traductor unidireccional sin riesgo de citar el original en chino.
- Razonamiento con modo thinking en local: al soportar la ruta de sampling `thinking`, puede emplearse para tareas que requieren cadena de razonamiento, con la ventaja de que el razonamiento intermedio tampoco contendra CJK.
- Procesamiento de imagenes con salida textual: al declarar el pipeline `image-text-to-text`, puede emplearse para describir o extraer informacion de imagenes generando la respuesta en alfabetos no CJK.
- Decodificacion especulativa para reducir latencia: la cabeza MTP incluida en el repositorio permite activar drafting en el motor para acelerar la generacion, con la salvedad de que la linea base validada por OpenGryd corre con MTP desactivado.
- Verificacion de procedencia en pipelines de MLOps: el fichero `opengryd-checkpoint.json` registra el repositorio y la revision de origen, el SHA-256 del tokenizer y los recuentos de vocabulario, lo que facilita auditorias de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 22,1 GB y los pesos 20,6 GiB en cuantizacion MLX 4/8 bits; se necesita al menos esa cantidad de memoria unificada o VRAM para cargar el modelo, mas overhead de contexto y KV cache.
- El formato es MLX, por lo que el hardware objetivo son equipos Apple Silicon con memoria unificada; no se indica compatibilidad con CUDA en la informacion proporcionada.
- GPU recomendadas: no disponible para CUDA (A100, H100, RTX 4090 no se mencionan); en Apple Silicon se requiere un equipo con memoria unificada suficiente para alojar los ~20,6 GiB de pesos mas el contexto.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (depende de la memoria unificada del equipo Apple).
- Opciones de despliegue: motor oMLX 0.8.4 o superior (lectura de `suppress_tokens`, API compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que la cabeza MTP permite drafting si el motor lo habilita, pero la linea base validada corre con `mtp_enabled` desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenGryd/Qwen3.6-35B-A3B-4BIT-MLX-MTP-NO-CJK | 35,95 B totales | no disponible | Apache 2.0 | MLX safetensors 4/8-bit | Salida sin CJK garantizada por sampling |
| Jundot/Qwen3.6-35B-A3B-oQ4e-mtp (origen) | 35,95 B totales (mismo modelo) | no disponible | Apache 2.0 | MLX safetensors 4/8-bit | Sin supresion de CJK; misma cuantizacion |
| Qwen3.6-35B-A3B (familia base) | 35,95 B totales | no disponible | Apache 2.0 (segun licencia del derivado) | no disponible | Modelo original de la familia Qwen3.5 MoE |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La supresion de CJK es una restriccion de sampling, no un reentrenamiento: el modelo conserva los sesgos y el conocimiento del modelo original, incluida su capacidad de leer chino aunque no pueda escribirlo.
- Ante peticiones en chino, la respuesta puede aparecer en pinyin o en el idioma de la pregunta, lo que puede resultar incomodo para usuarios que esperaban una respuesta en caracteres chinos.
- No se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible; el rendimiento real debe validarse en el caso de uso concreto.
- La informacion sobre tool calling, soporte de agentes, longitud de contexto e idiomas soportados no esta disponible en la model card.
- El checkpoint esta empaquetado exclusivamente para MLX y el motor oMLX; no se indica soporte para otros runtimes (vLLM, llama.cpp, TGI).
- La cabeza MTP se autoactiva en una descarga nueva del motor; si se depende de la linea base validada por OpenGryd, hay que desactivar `mtp_enabled` explicitamente.
- La ley de republicacion del autor establece que una nueva revision upstream bajo la misma base debe publicarse como un nuevo repositorio (`-R2`), nunca como re-push bajo el mismo nombre, para no bifurcar a las maquinas que resuelven `main`.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribucion correspondientes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a los modelos de lenguaje y debe mitigarse con verificacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGryd/Qwen3.6-35B-A3B-4BIT-MLX-MTP-NO-CJK
- Modelo base (checkpoint cuantizado de origen): https://huggingface.co/Jundot/Qwen3.6-35B-A3B-oQ4e-mtp
- Revision de origen referenciada: `1238597fa6806fa0d9e957d716104fea8b5808c9`
