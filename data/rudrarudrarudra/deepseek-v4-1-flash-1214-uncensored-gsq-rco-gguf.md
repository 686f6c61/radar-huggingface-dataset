# rudrarudrarudra/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantificacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) realizada por AtomicChat, en la que se ha integrado un ajuste de tipo "abliteration" mediante un adaptador de rango uno con el objetivo de eliminar direcciones de rechazo y producir una variante sin censura. El repositorio publica seis configuraciones de cuantizacion en siete ficheros GGUF cada una, junto con un proyector de vision opcional y un modelo borrador DSpark para decodificacion especulativa.

El modelo hereda la arquitectura del modelo base, un transformer de tipo Mixture-of-Experts con 40 bloques segun los datos de la model card, e incluye proyecciones `engram_kv` y tensores de expertos enrutados. El tamano total del repositorio es de 902,1 GB y las cuantizaciones individuales oscilan entre 222,88 GB y 303,70 GB, lo que lo situa en la categoria de modelos de gran escala destinados a despliegues multinodo o a GPU de centro de datos con offload a CPU.

Su relevancia ahora radica en que ofrece una alternativa de inferencia local con llama.cpp o Atomic Chat para un modelo de ultima generacion de DeepSeek, con seis equilibrios distintos entre calidad de cuantizacion y huella en disco, y con pesos verificados mediante sumas SHA-256. La licencia MIT es igual a la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts, 40 bloques, con proyecciones `engram_kv` y tensores de expertos enrutados (según la model card; no se detalla más) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K; tablas Engram en IQ4_NL, Q2_K o Q3_K según build |
| Idiomas soportados | no disponible (etiqueta `languages` no informada) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build), LoRA GGUF, proyector de vision opcional, modelo borrador DSpark |

## Arquitectura y entrenamiento

El modelo deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y conserva su arquitectura: 40 bloques con proyecciones de atencion (`attn_output_b`), capas de alimentacion hacia delante de expertos compartidos (`ffn_down_shexp`), 40 tensores de expertos enrutados y dos proyecciones `engram_kv`. No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion como RLHF o DPO.

La edicion "uncensored" se realizo fusionando un adaptador de rango uno (LoRA) en los pesos GSQ-RCO de AtomicChat con escala 2,0. Se aplicaron 82 de los 122 pares de tensores del adaptador, cubriendo 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se llevo a cabo en FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados mantienen sus bytes cuantizados originales. Los shards 1 a 3 son identicos al modelo base y los shards 4 a 7 contienen las ediciones. Se proporcionan sumas SHA-256 y un detalle de build con revisiones de origen y checksums de tensores.

## Capacidades

- Generacion de texto en formato GGUF, compatible con llama.cpp y Atomic Chat.
- Capacidades multimodales parciales: la model card menciona un proyector de vision opcional y el lema "text and images", aunque no se detalla la tarea exacta.
- Decodificacion especulativa mediante un modelo borrador DSpark opcional.
- Inferencia con plantilla Jinja (`--jinja`) y ajuste de capas descargadas (`-ngl`).
- Edicion de pesos orientada a suprimir direcciones de rechazo (abliteration), segun la documentacion.
- Seis builds con distintos compromisos memoria/calidad, incluidas variantes con tabla Engram de menor precision.
- No hay datos disponibles sobre tool calling, function calling, soporte de agentes, capacidades multilingues o modo de razonamiento.

## Casos de uso

- Investigacion sobre alineacion y supresion de direcciones de rechazo: los datos de la model card documentan la fusion de un adaptador de rango uno, lo que permite comparar el comportamiento del modelo editado frente al base y analizar que proyecciones (`attn_output_b`, `ffn_down_shexp`, `engram_kv`) concentran el cambio.
- Estudio de cuantizacion de modelos MoE: las seis builds publicadas (desde IQ1_M de 231,47 GB hasta Q2_K-Fast de 303,70 GB) permiten medir la degradacion de calidad al reducir precision, especialmente comparando variantes con tablas Engram IQ4_NL frente a Q2_K o Q3_K.
- Inferencia offline con llama.cpp en entornos de centro de datos: la documentacion muestra un lanzamiento directo con `llama-server` y `-ngl 99`, lo que permite levantar el modelo en un host con GPU de 80 GB y offload parcial a CPU.
- Pruebas de decodificacion especulativa con el borrador DSpark: util para evaluar ganancias de throughput en generacion autoregresiva cuando el modelo principal tiene costes de memoria altos.
- Evaluacion de requisitos de memoria en MoE de gran escala: los 40 tensores de expertos enrutados cuantizados ofrecen un caso practico para estudiar trade-offs de VRAM frente a throughput.
- Integracion en workflows de investigacion via API HTTP compatible con servidores llama.cpp: util para experimentos automatizados de generacion de texto con plantillas Jinja.
- Verificacion de integridad de artefactos: los ficheros `SHA256SUMS` y el `merge.json` con checksums de tensores permiten construir pipelines de validacion de modelos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe una comprobacion cualitativa con la build IQ2_XXS en una A100 80 GB con offload a CPU: el modelo respondio "Paris" correctamente a una pregunta de capitales, pero respondio en ingles a una primera peticion en ruso y sufrio repeticiones. Las otras cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- Tamano de pesos: entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast); el total del repositorio es de 902,1 GB.
- Los tamanos indicados excluyen el proyector de vision opcional y el modelo borrador DSpark.
- La unica configuracion de ejecucion documentada es una A100 80 GB con offload a CPU, bibliotecas de compatibilidad NVIDIA CUDA 13 y Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16).
- No cabe en GPU de consumo (RTX 4090 y similares) por el volumen de pesos; requeriria offload masivo a CPU o almacenamiento rapido.
- Opciones de despliegue citadas: llama.cpp (`llama-server` con `-ngl 99 --jinja`) y Atomic Chat. Maya DS4 en la version indicada solo soporta tablas Engram IQ4_NL; para las builds con tablas Q2_K o Q3_K debe usarse llama.cpp.
- Latencia y throughput: no disponibles.
- Nota de uso critica: cargar el LoRA standalone sobre el modelo ya editado vuelve a aplicar el adaptador y altera los expertos; no debe hacerse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | no disponible (40 bloques MoE en model card) | no disponible | MIT | Repositorio GGUF en HF | Version sin censura con adaptador rango-uno fusionado |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT | Repositorio GSQ-RCO en HF | Mismo cuantizador, sin edicion de censura |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | Repositorio GGUF en HF | Version anterior (1017) de la variante sin censura |

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no predispone datos de parametros ni contexto en la informacion disponible, y no se han identificado otras alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion y degradacion tras cuantizacion extrema: las builds IQ2 y IQ1_M comprimen significativamente el modelo, y la unica prueba cualitativa reportada mostro confusion de idioma (respuesta en ingles a prompt en ruso) y bucles de repeticion.
- Riesgo de sesgo elevado derivado del ajuste "abliteration": la supresion de direcciones de rechazo puede aumentar la probabilidad de contenido inapropiado, danino o no deseado, y afecta a 40 capas de atencion y 40 capas de FFN ademas de dos proyecciones `engram_kv`.
- La edicion no se aplica a los 40 tensores de expertos enrutados, que conservan su cuantizacion original; el comportamiento resultante puede ser inconsistente entre capas.
- Las otras cinco builds (incluidas las que usan tabla Engram Q2_K o Q3_K) no han sido probadas para generacion en esta revision; solo IQ2_XXS-Verificado con Maya DS4 y Atomic Engine.
- Compatibilidad de servidores: Maya DS4 atomic-v0.1.66-r7 solo soporta tablas Engram IQ4_NL; para Q2_K y Q3_K es necesario llama.cpp.
- No se dispone de informacion sobre idiomas soportados, longitudes de contexto efectivas, tool calling, agentes o rendimiento medido.
- El repositorio ocupa 902,1 GB, lo que exige almacenamiento sustancial y, con offload a CPU, memoria de sistema generosa y discos NVMe.
- La licencia MIT se hereda del modelo base; el autor indica explicitamente que la edicion se distribuye bajo MIT, pero conviene revisar las condiciones originales del modelo base antes de uso comercial.
- No cargar el LoRA standalone sobre los pesos ya editados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rudrarudrarudra/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Repositorio GSQ-RCO de AtomicChat (base del merge): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior sin censura: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Acceso via API (AIMLAPI): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums y detalles de merge (en el propio repositorio): https://huggingface.co/rudrarudrarudra/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS y https://huggingface.co/rudrarudrarudra/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
