# SolsticeAI/Qwen4-35B-A3B-EXL3-3.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.0bpw es una cuantizacion EXL3 de 3.0 bits por peso del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI con exllamav3 v1.7.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), pensado para su despliegue en GPUs de consumo o de gama media mediante el motor de inferencia ExLlamaV3.

El problema que resuelve es el de hacer viable un modelo de gran tamano en hardware modesto: la cuantizacion a 3.0 bpw reduce el repositorio a 37,2 GB, lo que permite cargar el modelo en GPUs con 24-48 GB de VRAM (por ejemplo, una RTX 4090 o dos RTX 3090) manteniendo una perplejidad en wikitext-2 de 7,5280 ± 0,0530. El bitrate final es de 3,08 bits por peso excluyendo la cabeza, o 3,14 bpw incluyendo la cabeza de 6 bits.

Es relevante porque combina tres factores poco habituales: licencia Apache-2.0 (uso comercial sin restricciones), soporte multimodal y una cuantizacion agresiva optimizada con la opcion `-hq` de exllamav3. El modelo base tiene 8.163.221.120 parametros reales almacenados en safetensors, aunque la nomenclatura "35B-A3B" sugiere un total nominal de 35 mil millones con aproximadamente 3 mil millones de parametros activos por token, segun el patron habitual de la familia Qwen MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 8.163.221.120 (segun safetensors del repo cuantizado); nomenclatura del modelo base: 35B |
| Parametros activos | aproximadamente 3B (inferido del sufijo "A3B" del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw (bitrate final 3,08 excl. cabeza, 3,14 incl. cabeza de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con atencion de tipo transformer y capacidad multimodal (procesa imagen y texto como entrada). La cuantizacion EXL3 se genero con exllamav3 v1.7.0 mediante el comando `convert.py -b 3.0 -hq -ngb 8`, que aplica cuantizacion de 3.0 bits por peso con la opcion de alta calidad (`-hq`) y 8 grupos de bits para la tabla de embeddings n-gram. El repositorio incluye la tabla de embeddings n-gram (`ngram_embedding.safetensors`) ademas de las capas cuantizadas y los ficheros de tokenizer y processor de Qwen4 (requiere `trust_remote_code`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del repositorio cuantizado no detalla estos aspectos. La innovacion tecnica destacable de esta publicacion es la propia cuantizacion EXL3 a 3.0 bpw con verificacion de completitud e integridad sha256 respecto al repositorio multi-quant original, ademas de la inclusion de la tabla de embeddings n-gram que permite el modo de decodificacion con n-gramas de exllamav3.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento y generacion de codigo (heredado del modelo base Qwen4, aunque no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: gracias a sus 37,2 GB en EXL3 3.0 bpw, el modelo puede cargarse en una RTX 4090 (24 GB) con offloading parcial o en dos RTX 3090/4090 (48 GB combinados), permitiendo inferencia multimodal sin depender de la nube.
- Servidor compatible con OpenAI: mediante TabbyAPI se puede exponer el modelo como endpoint OpenAI-compatible, integrandolo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Asistente multimodal de escritorio: al aceptar image-text-to-text, puede emplearse para tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados en local.
- Prototipado e investigacion: la licencia Apache-2.0 y el formato EXL3 permiten experimentar con un MoE multimodal de forma libre en entornos academicos y comerciales.
- Chat conversacional de bajo coste: el pipeline `conversational` y el soporte de exllamav3 con embeddings n-gram facilitan conversaciones multi-turno con latencia reducida en hardware modesto.
- Evaluacion comparativa de cuantizaciones: al existir repositorios hermanos (EXL3 multi-quant y GGUF), sirve para comparar calidad y rendimiento entre EXL3 3.0 bpw y otras anchuras o formatos en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad wikitext-2 | 7,5280 ± 0,0530 |
| Bitrate final | 3,08 bpw (excl. cabeza) / 3,14 bpw (incl. cabeza de 6 bits) |
| Verificacion de completitud | OK |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 37-40 GB para cargar el modelo completo en EXL3 3.0 bpw (tamano del repo 37,2 GB), mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o configuraciones multi-GPU consumer (2x RTX 3090/4090).
- Cabe en consumer GPU: si, en una RTX 4090 (24 GB) solo con offloading parcial a RAM; en 2x RTX 3090 o 2x RTX 4090 (48 GB) de forma holgada.
- Opciones de despliegue: exllamav3 (ejemplo `examples/chat.py -mode qwen4`) y TabbyAPI como servidor OpenAI-compatible. No compatible con llama.cpp/Ollama (para ello existe el repo GGUF del mismo autor) ni con vLLM/TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.0bpw (este) | 8,16B reales / 35B nominales, ~3B activos | no disponible | EXL3 safetensors | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 35B nominales, ~3B activos | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3 (multi-quant, SolsticeAI) | 35B nominales, ~3B activos | no disponible | EXL3 safetensors (varias anchuras) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere exllamav3 v1.7.0 o superior con soporte para Qwen4; no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Necesita `trust_remote_code` para cargar el tokenizer y processor de Qwen4.
- La cuantizacion a 3.0 bpw introduce perdida de calidad respecto al modelo base; la perplejidad en wikitext-2 es de 7,5280, pero no se aportan comparativas con el modelo sin cuantizar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la model card.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, igual que el modelo base.
- Para produccion, conviene validar la calidad en la tarea concreta antes de desplegar, dado el nivel agresivo de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Repositorio GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3: https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
