# onemunanoyo/gemma4-E4B-it-Abliterated-GGUF

## Resumen

gemma4-E4B-it-Abliterated-GGUF es una publicacion de cuantizaciones GGUF realizada por el usuario onemunanoyo a partir de una version "abliterated" (con las direcciones de rechazo eliminadas mediante edicion de pesos) de google/gemma-4-E4B-it. El modelo base es un modelo multimodal de Google que acepta texto, imagen y audio como entrada (pipeline image-text-to-text), con 8.610 millones de parametros declarados en la model card (7.518.069.290 parametros en los metadatos del Hub) y 42 capas.

La relevancia de esta publicacion radica en que ofrece el modelo en formatos ejecutables con llama.cpp (BF16, Q8_0 y Q4_K_M, ademas de un proyector multimodal mmproj), lo que permite desplegarlo en hardware de consumo, y en que aplica una edicion de pesos orientada a reducir los comportamientos de rechazo. El autor indica que selecciono el checkpoint publicado de un frente de Pareto, descartando una seleccion por defecto que lograba 0/100 de rechazo pero con una divergencia KL de 10,69.

La publicacion tiene 802 descargas, 0 likes y un repositorio de 29,4 GB. La licencia declarada es Apache-2.0, los idiomas soportados son ingles y japones, y el unico runtime documentado como compatible es llama.cpp con soporte para la arquitectura gemma4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio), 42 capas, arquitectura gemma4 en llama.cpp |
| Parametros totales | 8,61 B segun la model card (7.518.069.290 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (los tensores de embedding por capa se mantienen en Q6_K en Q4_K_M) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas proyector multimodal mmproj en GGUF) |

## Arquitectura y entrenamiento

El modelo base es gemma-4-E4B-it de Google, un transformer de 42 capas con capacidad multimodal: procesa texto, imagenes y audio. La publicacion de onemunanoyo no reentrena el modelo: aplica una edicion de pesos ("abliteration") sobre el checkpoint instruct y lo convierte a GGUF tal cual, sin fine-tuning ni merge. La model card indica que las capas, tensores y pesos editados no estan registrados en la tarjeta de origen.

El autor senala que el checkpoint publicado se reselecciono de un frente de Pareto: la seleccion por defecto presentaba una tasa de rechazo de 0/100 pero una divergencia KL de 10,69, lo que sugiere que se priorizo un equilibrio entre supresion de rechazos y degradacion de la distribucion de salida. Todas las variantes GGUF derivan del mismo checkpoint abliterated en BF16. En Q4_K_M, llama.cpp mantiene los tensores de embedding por capa (token_embd y per_layer_token_embd) en Q6_K, lo que da un archivo de 5,34 GB a 5,66 bits por peso (BPW). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat embebida (requiere `--jinja` en llama.cpp).
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj opcional.
- Procesamiento de audio como entrada, segun la model card (proyector mmproj opcional).
- Modo de razonamiento ("thinking") configurable: puede desactivarse con `chat_template_kwargs.enable_thinking` a `false` en la API compatible con OpenAI.
- Soporte multilingue limitado a ingles y japones.
- Comportamiento "abliterated": edicion de pesos para reducir rechazos; el autor reporta una tasa de rechazo de 0/100 en el checkpoint por defecto del frente de Pareto.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con la variante Q4_K_M (5,34 GB) y llama.cpp, el modelo puede ejecutarse en GPU con 6-8 GB de VRAM para dialogos de texto sin necesidad del proyector multimodal.
- Analisis de imagenes en local: cargando el mmproj BF16 (0,99 GB) junto con el modelo, se pueden enviar imagenes como entrada para descripcion, transcripcion de contenido visual o preguntas sobre capturas, sin depender de APIs externas.
- Procesamiento de audio en local: el proyector mmproj habilita la entrada de audio, util para transcripcion o analisis de clips en entornos sin conexion.
- Evaluacion de tecnicas de abliteration: investigadores que estudian la relacion entre supresion de rechazos y divergencia KL pueden reproducir el modelo con las variantes publicadas y comparar con el modelo base de Google.
- Despliegue en entornos con restricciones de proveedor: al ser GGUF con licencia Apache-2.0 y runtime llama.cpp, se puede integrar en servicios internos compatibles con la API de OpenAI (con `enable_thinking: false` para respuestas directas).
- Prototipado de aplicaciones multimodal en japones e ingles: para equipos que necesitan un modelo instruct ligero con vision y audio en ambos idiomas y quieren iterar en local antes de pasar a modelos mayores.
- Fine-tuning posterior o destilacion: al estar en BF16 (15,05 GB), la variante de precision completa sirve como base para estudios de adaptacion, aunque el autor no documenta el procedimiento de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo EVALUATION.md con tablas completas de evaluacion, condiciones y registros, pero no se incluyen cifras en la informacion proporcionada. El unico dato numerico de evaluacion citado es la tasa de rechazo de 0/100 y la divergencia KL de 10,69 del checkpoint descartado del frente de Pareto.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 5,34 GB en disco (4,97 GiB), por lo que se necesita al menos 6 GB de VRAM o RAM para texto; Q8_0 (8,03 GB) requiere 8-10 GB; BF16 (15,05 GB) requiere 16 GB o mas.
- Si se usa entrada de imagen o audio, hay que sumar el proyector mmproj BF16 de 0,99 GB (0,92 GiB).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para las variantes Q8_0 y BF16; para Q4_K_M bastan GPU de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 en tarjetas de 8-10 GB; BF16 requiere tarjetas de 16 GB o mas.
- Opciones de despliegue: llama.cpp (unico runtime documentado, requiere compilacion con soporte gemma4 y `--jinja`); tambien se puede exponer mediante API compatible con OpenAI. No se documentan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Nota del autor: los tamanos de archivo en GB decimales no son requisitos de RAM o VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gemma4-E4B-it-Abliterated-GGUF (este) | 8,61 B | no disponible | en, ja | Apache-2.0 | GGUF (BF16, Q8_0, Q4_K_M) + mmproj | Abliterated, multimodal texto/imagen/audio |
| google/gemma-4-E4B-it (base) | 8,61 B | no disponible | no disponible en esta ficha | Apache-2.0 (segun este repo) | safetensors/GGUF | Modelo original sin edicion de pesos; comportamiento de rechazo estandar |
| Otros modelos de ~8 B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration modifica los pesos para reducir rechazos; esto puede aumentar la probabilidad de respuestas inapropiadas, inseguras o fuera de politica, por lo que no se recomienda en produccion sin filtros adicionales.
- El autor no documenta que tensores o capas se editaron, lo que dificulta auditar el alcance del cambio.
- La seleccion del checkpoint descarto una variante con 0/100 de rechazo y divergencia KL de 10,69; la variante publicada tiene un equilibrio distinto que no se detalla numericamente, por lo que puede haber degradacion de calidad no cuantificada.
- Riesgo de alucinacion: no se proporcionan datos de evaluacion que lo cuantifiquen.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que complica planificar casos de uso con ventanas largas.
- La licencia Apache-2.0 se declara en este repositorio; conviene verificar los terminos del modelo base google/gemma-4-E4B-it antes de uso comercial.
- Compatibilidad restringida a llama.cpp con soporte gemma4 y `--jinja`; otros runtimes no estan verificados.
- El proyector mmproj es necesario para imagen y audio; sin el, solo funciona texto.
- La model card advierte que la eleccion de BF16 en los ejemplos de USAGE.md es ilustrativa y no una recomendacion medida.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante BF16: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/gemma4-E4B-it-Abliterated-BF16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/gemma4-E4B-it-Abliterated-Q8_0.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/gemma4-E4B-it-Abliterated-Q4_K_M.gguf
- Proyector multimodal mmproj BF16: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/mmproj-gemma4-E4B-it-Abliterated-BF16.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto completo: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/MANIFEST.json
- Guia de uso: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/gemma4-E4B-it-Abliterated-GGUF/blob/main/EVALUATION.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://ko-fi.com/onemunanoyo
