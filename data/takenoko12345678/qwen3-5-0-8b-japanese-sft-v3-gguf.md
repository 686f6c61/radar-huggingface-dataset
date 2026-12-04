# Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3-GGUF

## Resumen

Qwen3.5-0.8B-Japanese-SFT-v3-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3, un ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-0.8B orientado a conversacion en japones. Lo publica el usuario independiente Takenoko12345678 y esta pensado para ejecucion local en hardware modesto: CPU, moviles, navegador o GPUs de consumo.

El modelo base tiene 772.845.888 parametros reales en safetensors y 24 capas, segun la model card. La relevancia de esta publicacion esta en el proceso de cuantizacion: las variantes Q4_K_M y Q5_K_M se generaron con una importance matrix (imatrix) construida especificamente a partir de un corpus de conversacion y razonamiento en japones (v2.5-Data Stage 2), lo que busca preservar mejor la calidad en japones que una imatrix generica.

La model card documenta una correccion relevante: la primera publicacion carecia de los tensores de la capa MTP (multi-token prediction) pese a declarar nextn_predict_layers = 1, lo que rompia la decodificacion especulativa con --spec-type draft-mtp. Los archivos actuales incluyen la capa MTP sin entrenamiento adicional del modelo base, y los tensores cuantizados del cuerpo principal son identicos byte a byte a la primera version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), 24 capas, con capa MTP para decodificacion especulativa |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix japonesa), Q5_K_M (imatrix japonesa), Q8_0, F16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con 772,8 millones de parametros, derivado de Qwen/Qwen3.5-0.8B. Sobre esa base se aplico un ajuste fino supervisado (SFT) orientado a japones, publicado como Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; solo menciona un corpus denominado v2.5-Data Stage 2 usado tanto para el SFT como para construir la imatrix.

La innovacion tecnica destacable de esta publicacion es doble. Por un lado, la cuantizacion con imatrix especifica de japones para Q4_K_M y Q5_K_M, que pondera los tensores segun su importancia en textos japoneses de conversacion y razonamiento. Por otro, la inclusion de la capa MTP del modelo base, que habilita decodificacion especulativa en llama.cpp mediante --spec-type draft-mtp; esta capa no recibio entrenamiento adicional, por lo que su funcion es la del modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con modo de razonamiento (thinking) segun la model card, que recomienda ajustes de muestreo concretos para ese modo.
- Razonamiento multi-paso mediante etiquetas think, activable en llama.cpp con los parametros de muestreo sugeridos (temp 0.7, top-p 0.95, top-k 20, presence-penalty 1.5).
- Decodificacion especulativa mediante la capa MTP incluida (--spec-type draft-mtp), que acelera la generacion.
- Ejecucion en entornos muy limitados: CPU, moviles y navegador via wllama, gracias a los 522 MiB de la variante Q4_K_M.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en japones en local: la variante Q4_K_M (522 MiB) permite desplegar un chatbot japones en un movil o en un navegador con wllama, sin depender de la nube; la imatrix japonesa busca mantener la calidad del idioma tras la cuantizacion.
- Prototipado rapido en CPU: con llama-cli y el flag -ngl 99 sobre CPU, un equipo sin GPU puede validar prompts y flujos conversacionales japoneses antes de escalar a un modelo mayor.
- Filtrado y clasificacion de texto japones en pipelines ligeros: su tamano reducido permite procesar lotes de documentos en paralelo en un solo servidor sin GPU dedicada.
- Generacion de respuestas en aplicaciones de escritorio: integrable via llama.cpp en herramientas de escritorio que necesiten un modelo japones embebido con huella de memoria minima (menos de 1 GB en Q4_K_M).
- Educacion y práctica de japones: el modo thinking y los ajustes de muestreo recomendados permiten generar explicaciones paso a paso en japones para estudiantes, ejecutandose en portatiles de gama baja.
- Base para re-cuantizacion y experimentacion: la variante F16 (1485,5 MiB) sirve como maestro para generar nuevas cuantizaciones o para verificaciones de calidad con imatrix propias.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio de imatrix especifica de dominio frente a imatrix generica, dado que el autor publica comparativas con test de McNemar en el repositorio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla comparativa del repositorio principal (Qwen/Qwen3.5-0.8B, v2.5 y v3 sobre la misma GPU L4, con test de McNemar), pero esos numeros no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 522,0 MiB; Q5_K_M 567,8 MiB; Q8_0 795,0 MiB; F16 1485,5 MiB. En CPU, la RAM necesaria es del orden del tamano del archivo mas el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta claramente orientado a CPU y a GPUs de consumo por su tamano inferior a 1 GB en cuantizaciones K.
- Cabe en cualquier GPU de consumo actual y en muchos moviles; el autor menciona explicitamente movil, CPU y navegador (wllama) como destinos de la variante Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), wllama en navegador; otros runners compatibles con GGUF no se mencionan en la model card.
- Latencia y throughput: no disponibles; el autor califica Q4_K_M como la opcion mas rapida ("爆速") en CPU y navegador, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Japanese-SFT-v3-GGUF (este) | 772,8 M | no disponible | ja, en | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-0.8B (base) | 772,8 M | no disponible | no disponible | no disponible en la informacion | safetensors |
| Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3 (sin cuantizar) | 772,8 M | no disponible | ja, en | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparado con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino y la imatrix estan orientados a japones; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de modelos multilingues mas grandes.
- Riesgo de alucinacion inherente a un modelo de 0,8 mil millones de parametros: la capacidad de razonamiento y de conocimiento factual es limitada frente a modelos de mayor tamano.
- La model card no documenta sesgos especificos, composicion del dataset de SFT ni procesos de alineacion (RLHF/DPO); no hay garantias sobre el filtrado de contenido del corpus de entrenamiento.
- La capa MTP incluida no fue entrenada adicionalmente; su utilidad para decodificacion especulativa depende de la calidad del modelo base.
- La primera version publicada fallaba con MTP activado; conviene verificar la fecha de descarga (los archivos corregidos se publicaron el 29 de noviembre de 2026) para no usar los archivos antiguos.
- No hay informacion publica sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar por su cuenta las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-0.8B.
- Repositorio con 0 likes y autor independiente: menor garantia de mantenimiento y soporte a largo plazo frente a publicaciones oficiales.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3-GGUF
- Modelo SFT sin cuantizar: https://huggingface.co/Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama
