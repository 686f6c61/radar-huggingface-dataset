# RXieT/Muse-Glimmer-1.5-30B-Amuse-Glummer-v1-NInfer

## Resumen

Muse-Glimmer-1.5-30B-Amuse-Glummer-v1-NInfer es un artefacto empaquetado en un unico fichero para el motor de inferencia NInfer (`iamwavecut/ninfer-all`), publicado por el usuario RXieT. No se trata de un entrenamiento nuevo, sino de un ensamblaje reproducible que combina tres piezas existentes: los pesos cuantizados GGUF de `bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF` (variante `Q4_K_M`, sin recuantizar byte a byte), un drafter especulativo DFlash2 en NVFP4 de `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` con 15 tokenos de borrador y el fine-tune original `TheDrummer/Amuse-Glummer-30B-v1`.

El objetivo es ejecutar un modelo de 30B orientado a roleplay y texto "uncensored" en GPU de consumo con 24 GB de VRAM (por ejemplo, una L4 o una RTX 4090), usando decodificacion especulativa para reducir la latencia y una ventana de contexto configurada de hasta 262.144 tokenos con KV cache en int8. El repositorio ocupa 19,2 GB.

La relevancia actual es practica: muestra el patron de empaquetado "single-file artifact" en formato `.ninfer` para despliegues de un solo fichero, con flags de servidor afinados para memoria ajustada. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto recien publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (no se detalla en la informacion disponible; heredada del fine-tune base) |
| Parametros totales | 30B (segun el nombre del modelo y del fine-tune base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokenos segun el flag `--max-context 262144` recomendado en la model card |
| Tipos de cuantizacion | Q4_K_M (imatrix) para los pesos base, con cabezal de salida, Q/V de atencion y down de MLP en Q6_K; drafter DFlash2 en NVFP4; KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | NInfer single-file (`.ninfer`) construido sobre GGUF; tambien existen los GGUF originales en el repo base de bartowski |
| Libreria de inferencia | NInfer (`iamwavecut/ninfer-all`) |
| Tamano del repositorio | 19,2 GB |
| Decodificacion especulativa | DFlash2, 15 tokenos de borrador, `--draft-min-joint-p 0.2` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al fine-tune `TheDrummer/Amuse-Glummer-30B-v1`, un modelo de 30 mil millones de parametros orientado a generacion de texto y roleplay. La model card no documenta detalles de la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni del proceso de entrenamiento del fine-tune: no se indica numero de tokenos de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La informacion disponible tampoco detalla el origen de los pesos preentrenados sobre los que se hizo el ajuste.

La innovacion tecnica del paquete reside en la capa de inferencia, no en el modelo. El fichero `.ninfer` integra pesos cuantizados con esquemas de escala compartida para GGUF (`--gguf-shared-scales`), kernel de prefill rapido (`--fast-prefill-kernel`), decodificacion MLP en a8 durante decode (`--mlp-a8-decode`) y capturas CUDA graph. El drafter especulativo DFlash2 genera 15 tokenos candidatos por paso con un umbral de probabilidad conjunta de 0,2, combinado con una tabla de lookup n-gram de 8-gramas que propone hasta 31 tokenos de borrador adicionales y muestreo Gumbel. Se desactivan las sondas de draft (`--no-draft-probes`) y se fija `--reasoning-loop conclude` con esfuerzo de razonamiento por defecto en `none`.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, aunque los idiomas no estan declarados en la model card.
- Orientacion especifica a roleplay y conversacion creativa, segun los tags `roleplay` y `uncensored`.
- Modo de razonamiento configurable mediante el parametro `--default-reasoning-effort` (valor recomendado: `none`), con bucle de conclusion (`--reasoning-loop conclude`); menciona etiquetas think en la configuracion del motor.
- Inferencia de contexto largo gracias a la ventana configurada de hasta 262.144 tokenos, con KV cache en int8 para controlar el consumo de VRAM.
- Decodificacion especulativa con drafter DFlash2 y aceleracion por lookup n-gram para reducir latencia en generacion larga.
- Servidor HTTP/compatible con peticiones concurrentes mediante `ninfer-serve`; la configuracion recomendada limita la concurrencia a 1 (`--max-concurrency 1`).
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Servidores de roleplay autoalojados: el modelo puede mantener conversaciones multi-turno muy largas gracias a la ventana de 262.144 tokenos, lo que permite conservar historial extenso y ajustes de personaje sin truncar el contexto.
- Despliegue en una GPU de 24 GB: la combinacion Q4_K_M + KV int8 + residency de embeddings en host esta pensada para caber en una L4 o una RTX 4090, de modo que un particular puede servir el modelo sin cluster.
- Generacion creativa de ficcion y guiones: la orientacion "uncensored" del fine-tune reduce las negativas de contenido en tareas narrativas, util en talleres de escritura y prototipos de juegos de texto.
- Evaluacion de motores de inferencia: el artefacto sirve como banco de pruebas reproducible de NInfer, decodificacion especulativa DFlash2 y lookup n-gram, comparando latencia y throughput frente a llama.cpp o vLLM.
- Investigacion sobre cuantizacion imatrix Q4_K_M con cabezal Q6_K: permite medir la perdida de calidad frente a BF16 en un modelo de 30B sin tener que recuantizar.
- Demostraciones locales de chat sin API externa: con concurrencia 1 y un unico fichero `.ninfer`, resulta adecuado para demos offline en portatiles con GPU o en estaciones de trabajo.
- Chatbot de nicho para comunidades: al ser un modelo pequeno para su categoria y de descarga unica, puede servir como backend de bots de Discord o Telegram con poca infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de roleplay, ni tampoco mediciones de latencia o tokens por segundo del servidor NInfer.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19,2 GB, coherente con un peso Q4_K_M de un modelo de 30B; con KV cache int8 y contexto de 262.144 tokenos el consumo crecera por encima de los 19,2 GB base, por lo que el margen real en 24 GB es ajustado.
- GPU recomendadas: L4 de 24 GB segun los flags explicitos de la model card; por capacidad equivalente, RTX 4090 de 24 GB, RTX 5090 y GPUs de datacenter A100 40/80 GB o H100 80 GB ofrecen margen adicional.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, siempre que se apliquen los flags de residencia de embeddings en host (`--embedding-residency host`), KV int8 y concurrencia 1.
- Opciones de despliegue: motor NInfer (`ninfer-serve`, paquete `iamwavecut/ninfer-all`) con el fichero `.ninfer`; alternativamente, los GGUF originales de `bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF` pueden cargarse en llama.cpp, Ollama o vLLM con soporte GGUF, aunque sin el drafter DFlash2.
- Latencia y throughput estimados: no disponibles; no se publican numeros de velocidad. Se espera mejora respecto a decode autoregresivo puro por el drafter DFlash2 de 15 tokenos y el lookup n-gram de 31 tokenos, pero no hay mediciones verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Amuse-Glummer-v1-NInfer | 30B | 262.144 (configurado) | Q4_K_M imatrix + KV int8 | No disponible | Hugging Face, motor NInfer |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | No disponible | BF16/FP16 original | No disponible | Hugging Face |
| bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF | 30B | Igual al base | GGUF Q4_K_M y similares | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | Asistente/drafter | No disponible | NVFP4 (DFlash2) | No disponible | Hugging Face |

El paquete NInfer se diferencia de los GGUF de bartowski por integrar el drafter especulativo DFlash2 y una configuracion de servidor lista para GPU de 24 GB, a costa de atarse al motor `ninfer-all` y a su formato de fichero propietario. No se conocen en la informacion proporcionada modelos comparables de la misma familia fuera de los repositorios base.

## Limitaciones y advertencias

- Estado de validacion minimo: el repositorio tiene 0 descargas y 0 likes, publicado y actualizado el mismo dia de la consulta, sin pruebas de terceros.
- Licencia no declarada: no es posible verificar si se permite uso comercial, modificacion o redistribucion del modelo ni de los pesos base; hay que consultar las licencias de `TheDrummer/Amuse-Glummer-30B-v1` y de los repositorios derivados antes de usar en produccion.
- Idiomas no declarados: se desconoce la calidad real del modelo fuera del ingles y del idioma principal de su fine-tune.
- Modelo etiquetado como "uncensored": los filtros de seguridad habituales estan relajados o ausentes, lo que implica riesgo de generar contenido problematico en despliegues publicos; requiere moderacion externa.
- Riesgo de alucinacion: como cualquier modelo decoder-only de 30B, no hay documentos que midan tasas de alucinacion en este fine-tune.
- Dependencia del motor NInfer: el fichero `.ninfer` no es portable a vLLM, TGI o llama.cpp; los flags recomendados estan afiliados a una version concreta de `ninfer-all`.
- Compresion agresiva: la cuantizacion Q4_K_M en un modelo de 30B puede degradar el razonamiento y la precision en tareas de codigo o matematicas respecto a BF16; no hay benchmarks que lo cuantifiquen.
- Contexto declarado por configuracion: los 262.144 tokenos provienen del flag `--max-context`, no de un entrenamiento documentado a esa longitud; la calidad en contextos muy largos no esta verificada.
- Concurrencia 1 en la configuracion recomendada: para servir a varios usuarios simultaneos en 24 GB habria que reducir el contexto o usar GPUs de mayor memoria.

## Enlaces

- Repositorio principal: https://huggingface.co/RXieT/Muse-Glimmer-1.5-30B-Amuse-Glummer-v1-NInfer
- Fine-tune original: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- GGUF de base (bartowski): https://huggingface.co/bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF
- Drafter especulativo DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor NInfer: paquete `iamwavecut/ninfer-all` (referenciado en la model card; no se aporta URL directa en la informacion disponible)
