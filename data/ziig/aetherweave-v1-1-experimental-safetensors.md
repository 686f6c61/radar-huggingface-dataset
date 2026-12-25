# ziig/aetherweave-v1.1-experimental-safetensors

## Resumen
aetherweave-v1.1-experimental-safetensors es un modelo derivado de Qwen3.5 de 9B publicado por el usuario ziig, entregado en safetensors y orientado a rol/roleplay (RP) con ajuste experimental. No es un entrenamiento desde cero: es un finetune/merge sobre `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP`, que a su vez procede de la linea Qwen3.5 de 9B. El repo pesa 19,3 GB y los metadatos del Hub reportan 9.653.104.368 parametros (aprox. 9,65B).

Su interes practico es limitado pero concreto: es un checkpoint recien subido (creado el 24 de diciembre de 2026) con 0 descargas y 0 likes, sin model card tecnica detallada, sin benchmarks y sin pipeline declarado. El autor recomienda usar la version GGUF publicada en paralelo porque el safetensors puede presentar problemas de carga; solo indica que en fp16 le carga en su entorno. Ademas, el propio autor advierte de que `adapter_merge.json` no es necesario pero documenta parte del contexto de los problemas encontrados.

La relevancia ahora es baja salvo para quienes ya trabajen con la familia Qwen3.5-9B y quieran evaluar variantes de RP/uncensored. La licencia declarada es Apache-2.0, lo que en principio permite uso comercial, aunque conviene verificar la procedencia de los pesos base antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (herencia de `Qwen3.5-9B`); detalles especificos no disponibles |
| Parametros totales | 9.653.104.368 (9,65B, segun metadatos del Hub) |
| Parametros activos | no disponible (el modelo no se declara como MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | safetensors en fp16 (repo); existe version GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16); GGUF disponible en `ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525` |

## Arquitectura y entrenamiento
El modelo se apoya en la arquitectura Qwen3.5, un transformer de ~9,65B parametros. No se publican datos sobre numero de capas, dimension oculta, mecanismo de atencion concreto ni longitud de contexto; la model card no incluye configuracion de arquitectura. La etiqueta de libreria del Hub (`qwen3_5`) y el nombre del base (`Qwen3.5-9B`) son los unicos indicios sobre la familia arquitectonica.

El entrenamiento declarado consiste en un finetune/merge sobre `DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP`. No se especifican tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas de alineacion. El sufijo "Experimental" y la advertencia del autor sobre problemas de carga con safetensors indican un proceso de merge poco validado; el autor recomienda la version GGUF como alternativa mas robusta. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, thinking mode explicito, etc.).

## Capacidades
- Generacion de texto autoregresiva en un modelo de ~9,65B parametros.
- Orientacion declarada a roleplay/conversacion creativa (RP), por su linaje de finetunes uncensored.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles ni mencionadas.
- No se declara modo de pensamiento ni etiquetas think en la informacion proporcionada.

## Casos de uso
- Roleplay conversacional en local: el modelo procede de una linea de finetunes de RP y ~9,65B parametros caben en una GPU consumer en cuantizacion, por lo que puede ejecutarse con llama.cpp o Ollama para sesiones de escritura creativa.
- Prototipos de personajes y narrativa interactiva: util para experimentar con respuestas menos filtradas que un Qwen3.5 base, siempre que el equipo asuma la falta de benchmarks y valide el comportamiento manualmente.
- Evaluacion comparativa de merges: sirve como checkpoint adicional en un banco de pruebas de variantes sobre Qwen3.5-9B para medir degradacion por merge.
- Generacion de texto largo en GPU unica: con 9,65B en fp16 (~19,3 GB) puede cargar en una A100 40/80 GB o H100, y en cuantizacion GGUF en GPUs de 12-16 GB, para tareas de redaccion libre.
- Fine-tuning posterior (LoRA/QLoRA): al estar en safetensors fp16 con licencia Apache-2.0, es candidato a ajuste ligero para dominios verticales de contenido creativo.
- Investigacion sobre alineacion y censura: como caso de estudio de finetunes "uncensored/heretic" derivados de modelos base comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en fp16: ~19,3 GB de pesos mas overhead de activaciones; estimacion minima realista ~22-24 GB.
- VRAM en cuantizaciones: no documentadas por el autor; en GGUF, un modelo de 9,65B suele requerir ~6-7 GB en Q4_K_M y ~10-11 GB en Q8_0 (estimacion orientativa, no publicada por el modelo).
- GPU recomendadas en fp16: A100 40 GB, A100 80 GB, H100, L40S.
- GPU consumer: en fp16 no cabe en RTX 4090 (24 GB) con margen; en GGUF Q4/Q5 si cabe en RTX 4090, RTX 3090 y, en Q4, en tarjetas de 8-12 GB (RTX 4070, RTX 3060 12 GB).
- Opciones de despliegue: llama.cpp / Ollama / LM Studio con la version GGUF recomendada por el autor; vLLM y TGI posibles con safetensors si la arquitectura Qwen3.5 esta soportada por la version de la libreria.
- Latencia y throughput: no disponibles. El autor advierte de posibles problemas de carga del safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ziig/aetherweave-v1.1-experimental-safetensors | 9,65B | no disponible | Apache-2.0 | Finetune/merge experimental de Qwen3.5-9B para RP; 0 descargas, sin benchmarks |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | ~9B | no disponible | no disponible en la informacion | Modelo base directo del anterior; finetune uncensored de Qwen3.5-9B |
| Qwen3.5-9B (oficial) | ~9B | no disponible en la informacion | no disponible en la informacion | Modelo base original de la familia; referencia de comparacion |
| ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525 (GGUF) | ~9B | no disponible | Apache-2.0 | Misma variante en GGUF, recomendada por el autor |

## Limitaciones y advertencias
- Modelo experimental: el autor advierte de problemas de carga con safetensors y recomienda el GGUF; no hay validacion publicada.
- 0 descargas y 0 likes: sin evidencia de uso comunitario ni de estabilidad.
- Sin benchmarks: imposible comparar rendimiento con el modelo base o con alternativas.
- Linaje "uncensored/heretic": puede presentar alucinaciones, contenido inapropiado y menor adherencia a reglas de seguridad que un Qwen3.5 alineado; requiere filtros externos en produccion.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue amplio ni ventanas largas.
- `adapter_merge.json` presente pero innecesario segun el autor; sugiere un proceso de merge no del todo limpio.
- Licencia Apache-2.0 declarada en el repo, pero la cadena de herencia incluye finetunes intermedios cuyos terminos no se detallan; conviene revisar antes de uso comercial.
- Riesgo de sesgos heredados del base y de los datos de RP sin documentar.
- No hay garantia de soporte en vLLM/TGI con la configuracion entregada.

## Enlaces
- Hugging Face (safetensors): https://huggingface.co/ziig/aetherweave-v1.1-experimental-safetensors
- Version GGUF: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
