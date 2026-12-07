# SolsticeAI/Qwen4-35B-A3B-EXL3-6.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-6.0bpw es una cuantizacion EXL3 de 6.0 bits por peso del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. El modelo base es un Mixture of Experts (MoE) con capacidad de entrada imagen-texto y salida de texto, orientado a tareas conversacionales, razonamiento y comprension visual. Esta version concreta empaqueta los pesos en formato EXL3 para su uso con el motor de inferencia exllamav3, lo que reduce el peso en disco y en VRAM respecto al modelo original en precision completa.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un MoE multimodal de gran tamano en GPUs de consumo o de gama profesional, manteniendo una perplejidad controlada (wikitext-2 PPL 7,5039 ± 0,0528 segun la model card). El repo standalone ocupa 49,8 GB e incluye la tabla de embeddings n-gram, las capas cuantizadas y los ficheros de tokenizer/procesador de Qwen4.

Es importante senalar una discrepancia documental: el nombre del modelo sugiere 35B de parametros totales con 3B activos, pero el recuento real de safetensors reportado por Hugging Face es de 14.468.931.200 parametros. Esta ficha recoge ambos datos y advierte de la inconsistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, tag `qwen4_moe` |
| Parametros totales | 14.468.931.200 segun safetensors; el nombre del modelo indica 35B (dato no confirmado) |
| Parametros activos | 3B segun el nombre del modelo (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6.0 bpw (bitrate final 6,08 excl. head; 6,14 bpw incl. head de 6 bits); existe variante GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con capacidad multimodal de entrada (pipeline `image-text-to-text`), segun los tags y el pipeline declarados. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion EXL3 realizada con exllamav3 v1.7.0 mediante el comando `convert.py -b 6.0 -hq -ngb 8`. El flag `-hq` aplica cuantizacion de alta calidad y `-ngb 8` fija el tamano de grupo de n-gramas. El repo incluye la tabla de embeddings n-gram (`ngram_embedding.safetensors`), lo que sugiere el uso de decodificacion asistida por n-gramas propia de exllamav3. Se realizo una comprobacion de completitud (OK) y se registro la perplejidad en wikitext-2.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagenes (image-text-to-text) y generacion de texto a partir de ellas.
- Razonamiento y respuesta a instrucciones, segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking, vision o audio adicional: solo se confirma vision de entrada; no se confirman otros modos.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imagenes junto con texto y mantener conversaciones multi-turno, adecuado para interfaces de atencion al cliente que reciben capturas o fotos de productos.
- Descripcion y analisis de imagenes en pipelines de documentacion: generar descripciones textuales de capturas de pantalla o diagramas para alimentar bases de conocimiento.
- Despliegue en GPU de consumo: al ser una cuantizacion EXL3 de 6.0 bpw con 49,8 GB en disco, permite servir un MoE multimodal en hardware mas asequible que el modelo en precision completa mediante exllamav3 o TabbyAPI.
- Servidor compatible con OpenAI: TabbyAPI expone una API compatible con OpenAI, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Prototipado e investigacion: la carpeta `reproduce/` incluye scripts, versiones de paquetes y logs de perplejidad, util para reproducir la cuantizacion y comparar variantes.
- Evaluacion comparativa de cuantizaciones: al existir variantes GGUF y EXL3 en repos separados, se puede comparar calidad y rendimiento entre motores (llama.cpp frente a exllamav3) para el mismo modelo base.
- Extraccion de informacion de imagenes en flujos internos: por ejemplo, lectura de formularios o tickets en formato imagen y volcado a texto estructurado, aprovechando la entrada multimodal.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad wikitext-2 (EXL3 6.0 bpw) | 7,5039 ± 0,0528 |
| Bitrate final | 6,08 excl. head; 6,14 bpw incl. head de 6 bits |
| Comprobacion de completitud | OK |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 49,8 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos completos, mas overhead de contexto y cache KV.
- GPU recomendadas: no especificadas en la model card; por el volumen de pesos, se requieren GPUs profesionales (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no de forma directa con 49,8 GB; seria necesario repartir entre varias GPUs o usar la variante GGUF con cuantizacion menor.
- Opciones de despliegue: exllamav3 (v1.7.0 o superior con soporte Qwen4) mediante `examples/chat.py`, y TabbyAPI como servidor compatible con OpenAI. La variante GGUF permite llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-6.0bpw | 14,47B segun safetensors (nombre indica 35B) | no disponible | Apache-2.0 | EXL3 safetensors | Cuantizacion 6.0 bpw, PPL 7,5039 |
| Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | mismo base | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp |
| Qwen4-35B-A3B-EXL3 (multi-quant) | mismo base | no disponible | Apache-2.0 | EXL3 safetensors | Repo con todos los anchos EXL3 |

## Limitaciones y advertencias

- Discrepancia entre el nombre del modelo (35B) y el recuento real de safetensors (14,47B); conviene verificar la configuracion antes de dimensionar hardware.
- La model card no declara idiomas soportados, contexto maximo ni composicion del entrenamiento; estos datos deben consultarse en el modelo base.
- Al ser una cuantizacion con perdida, puede degradar ligeramente la calidad frente al modelo en precision completa; la perplejidad reportada (7,5039) es la unica referencia objetiva disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Requiere exllamav3 v1.7.0 o superior con soporte Qwen4 y `trust_remote_code` para el tokenizer/procesador; no funciona con versiones anteriores.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del build.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3: https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
