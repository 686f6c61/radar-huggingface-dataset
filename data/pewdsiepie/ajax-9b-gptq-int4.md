# pewdsiepie/Ajax-9B-GPTQ-Int4

## Resumen

Ajax-9B-GPTQ-Int4 es una version cuantizada a 4 bits de Ajax-9B, un modelo multimodal (image-text-to-text) de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B y publicado por el usuario pewdsiepie. El modelo esta orientado a flujos agenticos y uso de herramientas (tool calling), con soporte de contexto largo y capacidad de razonamiento en multiples pasos. La cuantizacion se realiza con GPTQ W4A16 (grupo de 128) y mantiene 74 capas sensibles en 16 bits, lo que permite reducir el tamano del repositorio de 19,3 GB a 11,9 GB con una perdida modesta en benchmarks.

La relevancia del modelo reside en que ocupa un hueco entre los modelos agenticos de ~9B y los despliegues con GPUs de gama alta: con 11,9 GB de pesos y un adaptador LoRA de 0,35 GB que es imprescindible para su funcionamiento, el modelo cabe en una GPU de 24 GB con ventana de contexto reducida a 131.072 tokens, segun las instrucciones del autor. Ademas, el autor lo marca como la version recomendada para hardware NVIDIA y proporciona una receta completa de servicio con vLLM 0.36.0, incluyendo decodificacion especulativa (metodo MTP con 2 tokens) y cache KV en fp8.

Se trata de un modelo muy reciente (creado el 29 de diciembre de 2026) y con traccion practicamente nula en el repositorio (2 descargas y 0 likes), por lo que su madurez y validacion independiente son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas Gated DeltaNet (Gdn), derivado de Qwen3.5; cuantizacion GPTQ W4A16 con 74 capas sensibles en 16 bits |
| Parametros totales | 9 mil millones (indica el nombre); recuento de parametros sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens con configuracion del autor en vLLM; 131.072 tokens para tarjetas de 24 GB |
| Tipos de cuantizacion | GPTQ Int4 (W4A16, group size 128) con 74 capas sensibles en 16-bit; existe version completa de 19,3 GB sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), library transformers; adaptador LoRA separado en formato transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.5-9B, tal como indica el campo base_model_relation "quantized". Los comandos de servicio del autor mencionan un backend de prefill Gdn (Gated DeltaNet) y attention TRITON_ATTN, ademas de una configuracion especulativa con metodo "mtp" y 2 tokens especulativos, lo que sugiere decodificacion especulativa nativa en el modelo base. El modelo tambien declara pipeline image-text-to-text, por lo que soporta entradas multimodales de imagen y texto.

La cuantizacion se realizo con GPTQ en modo W4A16 con group size 128, preservando 74 capas sensibles en precision 16-bit. El adaptador LoRA de 0,35 GB incluido es obligatorio segun el autor y se carga mediante --enable-lora con rango maximo 32. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se empleo RLHF o DPO. Tampoco hay detalles del adaptador LoRA ni de la naturaleza de su entrenamiento.

## Capacidades

- Generacion de texto y conversacion multiturno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Tool calling y function calling mediante parser qwen3_coder, con --enable-auto-tool-choice en vLLM.
- Uso en modo agente: el autor etiqueta el modelo con "agent" y "tool-use", y publica benchmarks de tareas agenticas como GAIA, BrowseComp y WideSearch.
- Razonamiento en multiples pasos (multi-step).
- Capacidades multilingues: no declaradas explicitamente.
- Modo thinking o etiquetas think: no consta en la model card.
- Integracion con el ecosistema Odysseus, incluido el Ajax Router del mismo autor.

## Casos de uso

- Asistentes de navegacion y busqueda web agentica: el modelo esta evaluado en BrowseComp (35,3 puntos) y WideSearch (49,3 F1), dos benchmarks especificos de busqueda y recuperacion de informacion, por lo que es adecuado para pipelines que encadenan queries, extraen contenido y sintetizan respuestas.
- Automatizacion de tareas agenticas de largo horizonte: GAIA (52,2 puntos) cubre tareas complejas con acceso a herramientas y multiples pasos; el modelo puede ejecutar agentes que requieren planificacion, uso de herramientas y verificacion intermedia.
- Atencion al cliente automatizada: la ventana de 262.144 tokens (o 131.072 en tarjetas de 24 GB) permite mantener historiales extensos y contexto documental en conversaciones multiturno.
- Generacion de codigo y funcion calling en produccion: el parser qwen3_coder y --enable-auto-tool-choice en vLLM facilitan la integracion en APIs que requieren llamadas a funciones estructuradas y pipelines de CI/CD con agentes de codigo.
- Despliegue con recursos limitados: el formato GPTQ Int4 de 11,9 GB permite servir el modelo en una GPU de 24 GB, lo que lo hace apto para prototipos y entornos de desarrollo con hardware consumer (RTX 4090, profesional A6000).
- Analisis de documentos con imagenes: al declarar pipeline image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o paginas escaneadas combinados con texto largo.
- Enrutado y orquestacion multi-modelo: el autor publica Ajax Router, lo que sugiere su uso como modelo de enrutado o clasificacion de tareas dentro de una arquitectura mayor.

## Benchmarks y rendimiento

| Benchmark | Ajax-9B-GPTQ-Int4 (11,9 GB) | Ajax-9B completo (19,3 GB) |
|---|---|---|
| GAIA | 52,2 | 54,7 |
| BrowseComp | 35,3 | 31,0 |
| WideSearch (item F1) | 49,3 | 51,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se han publicado cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 11,9 GB de pesos mas el adaptador LoRA obligatorio de 0,35 GB, mas cache KV en fp8. Con la configuracion del autor para contexto de 262.144 tokens se recomienda --gpu-memory-utilization 0,80, lo que implica GPUs de 40-48 GB o superiores (A100 40/80 GB, H100, L40S) con --max-num-seqs 8.
- En tarjetas de 24 GB el autor propone reducir a --max-model-len 131072 y subir --gpu-memory-utilization 0,90, aunque aclara que no lo ha probado en una GPU real de 24 GB.
- GPUs recomendadas: NVIDIA A100 40/80 GB, H100 y L40S para la configuracion larga; RTX 4090 o A6000 (24/48 GB) para la configuracion reducida.
- Despliegue: vLLM 0.36.0 con --enable-lora, --max-lora-rank 32, --max-loras 1, --lora-modules Ajax=ajax-adapter, backend de prefill Gdn en Triton y attention TRITON_ATTN, mas --enable-prefix-caching y --kv-cache-dtype fp8. La version 0.36.0 es requisito: versiones anteriores pueden perder el prompt segun el autor.
- Decodificacion especulativa: --speculative-config '{"method":"mtp","num_speculative_tokens":2}'.
- La cuantizacion GPTQ Int4 esta orientada a NVIDIA; no se declara soporte para llama.cpp, GGUF, Ollama ni TGI.
- Integracion programatica: Odysseus Cookbook automatiza el arranque con vLLM y el Ajax Router.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-GPTQ-Int4 | 9B (recuento sin verificar) | Hasta 262.144 tokens | GAIA 52,2 / BrowseComp 35,3 / WideSearch F1 49,3 | Apache 2.0 | Hugging Face |
| Ajax-9B (completo) | 9B (recuento sin verificar) | no disponible | GAIA 54,7 / BrowseComp 31,0 / WideSearch F1 51,3 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (recuento sin verificar) | no disponible | no disponible en esta informacion | Apache 2.0 segun la ficha del derivado | Hugging Face |
| Otros modelos ~9B cuantizados Int4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a alternativas de terceros en la informacion proporcionada. La unica comparacion disponible es frente a la version completa del propio modelo.

## Limitaciones y advertencias

- Modelo con traccion practicamente nula (2 descargas, 0 likes) y de creacion muy reciente; no hay validacion independiente ni comunidad que reporte incidencias.
- El adaptador LoRA de 0,35 GB es obligatorio; el modelo no funciona correctamente sin el, lo que complica la distribucion y aumenta el riesgo de errores de despliegue.
- La configuracion solo se documenta para NVIDIA y vLLM 0.36.0; la version del servidor es critica (versiones anteriores pueden perder el prompt segun el autor).
- La configuracion para GPUs de 24 GB no ha sido probada en hardware real por el autor.
- El recuento de parametros esta sin verificar; no debe inferirse VRAM a partir del nombre "9B" sin validacion.
- La cuantizacion GPTQ Int4 introduce penalizacion en algunas tareas: GAIA cae de 54,7 a 52,2 y WideSearch F1 de 51,3 a 49,3, aunque BrowseComp mejora de 31,0 a 35,3 segun la tabla del autor.
- Licencia Apache 2.0: permite uso comercial sin restricciones declaradas, pero se desconoce si el modelo base Qwen/Qwen3.5-9B o el adaptador imponen condiciones adicionales no documentadas.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Sin datos sobre sesgos, riesgo de alucinacion o evaluaciones de seguridad.
- No se documenta el dataset de entrenamiento ni el proceso de alineacion, lo que impide auditar su procedencia.
- Recomendaciones de benchmarking tomadas de un README promocional del autor, sin verificar de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4
- Version completa Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Adaptador LoRA referenciado: https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4/tree/main/ajax-adapter
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Repositorio Odysseus: https://github.com/odysseus-dev/odysseus
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
