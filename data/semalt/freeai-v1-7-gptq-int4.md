# semalt/FreeAI-v1.7-GPTQ-Int4

## Resumen

FreeAI v1.7 GPTQ Int4 es un checkpoint cuantizado a 4 bits mediante GPTQ de FreeAI v1.7, un modelo multimodal de tipo Mixture-of-Experts (MoE) construido sobre la arquitectura `Qwen3_5MoeForConditionalGeneration` (`model_type: qwen3_5_moe`). Lo publica el usuario `semalt` en Hugging Face y la model card lo describe como una build interna de uso privado, asociada al servicio NoTrack AI. El modelo acepta entradas de texto, imagen y vídeo, y esta pensado para generacion de texto conversacional y multimodal.

El backbone de texto tiene 40 capas, tamano oculto 2048 y atencion GQA con 16 cabezas de atencion y 2 cabezas KV. La capa MoE emplea 256 expertos con 8 activos por token y un tamano intermedio de experto de 512, lo que la model card clasifica como clase A3B en parametros activos. La longitud de contexto declarada alcanza 262 144 tokens (256k) y el vocabulario es de 248 320 tokens.

Su relevancia practica reside en dos decisiones tecnicas: la cuantizacion GPTQ Int4 con `group_size` 128 y `desc_act: false` reduce el peso en disco a unos 20 GB repartidos en 6 shards de safetensors, y la cabeza Multi-Token-Prediction (MTP) se excluye de la cuantizacion para preservar la tasa de aceptacion de la decodificacion especulativa. La licencia y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen3_5_moe`, `Qwen3_5MoeForConditionalGeneration`), 40 capas, hidden size 2048, GQA 16 cabezas / 2 KV |
| Parametros totales | no disponible (la model card solo indica clase A3B en parametros activos) |
| Parametros activos | 8 de 256 expertos por token, tamano intermedio de experto 512 (clase A3B) |
| Longitud de contexto | 262 144 tokens (256k) |
| Tipos de cuantizacion | GPTQ 4-bit, `group_size` 128, `desc_act: false` (generado con `gptqmodel` 7.12.0); cabeza MTP sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards, ~20 GB en disco; repo de 22.4 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con capas MoE dispersas: 40 capas con tamano oculto 2048, atencion con query grouping (16 cabezas de atencion y 2 cabezas KV) y una capa de mezcla de expertos con 256 expertos, de los cuales 8 se activan por token, con tamano intermedio de 512. El vocabulario es de 248 320 tokens y el contexto maximo declarado es de 262 144 tokens. La variante multimodal acepta imagen y video como entradas, con preprocesadores de vision y video incluidos en el repositorio.

La innovacion destacable es la cabeza Multi-Token-Prediction (MTP), un unico modulo que permite decodificacion especulativa. En este checkpoint la MTP se mantiene en precision original mediante la exclusion `dynamic: {"-:.*mtp.*": {}}` durante la cuantizacion, de modo que la aceptacion de tokens especulativos no se degrada por el redondeo a 4 bits. La cuantizacion se realizo con GPTQ a 4 bits, `group_size` 128 y `desc_act: false`, usando `gptqmodel` 7.12.0. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262 144 tokens.
- Procesamiento multimodal de imagen y video (pipeline `image-text-to-text`), con preprocesadores de vision y video incluidos.
- Razonamiento y generacion de codigo, al tratarse de un backbone de la familia Qwen3.5 MoE; no hay datos especificos de rendimiento en la informacion disponible.
- Decodificacion especulativa mediante cabeza MTP, con `num_speculative_tokens` configurable (el ejemplo de la model card usa 2).
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Plantilla de chat y tokenizer incluidos; tokens EOS con ids `[248046, 248044]`.
- Valores de muestreo recomendados: `temperature 1.0`, `top_p 0.95`, `top_k 20`.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con adjuntos de imagen o video gracias al contexto de 262 144 tokens y a los preprocesadores de vision incluidos, lo que permite mantener el historial completo de una incidencia sin truncar.
- Analisis de video para revision de contenido: al aceptar entradas de video, es adecuado para tareas de descripcion, etiquetado o moderacion de clips en pipelines internos, siempre que se respete la restriccion de uso privado que declara la model card.
- Asistente de codigo en IDE: el backbone Qwen3.5 MoE con 256k de contexto permite incluir varios ficheros y el historial de la sesion en la ventana, y la decodificacion especulativa con MTP reduce la latencia percibida en generacion interactiva.
- Despliegue en produccion con vLLM: la configuracion documentada (`--enable-prefix-caching` y `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`) permite servir el modelo con cache de prefijos y decodificacion especulativa, util para cargas con prompts repetidos como sistemas de preguntas frecuentes.
- Procesamiento de documentos largos: con 262 144 tokens de contexto se pueden resumir o extraer informacion de contratos, informes o expedientes completos en una sola pasada, evitando estrategias de chunking y recuperacion.
- Evaluacion interna de modelos cuantizados: el checkpoint sirve como referencia para medir el impacto de GPTQ Int4 frente al modelo en precision completa, ya que la MTP se mantiene sin cuantizar y actua como control de la calidad de la decodificacion especulativa.
- Prototipado de agentes multimodales: aunque no se documenta tool calling, la combinacion de contexto largo y entrada de imagen/video permite construir prototipos de agentes que razonan sobre capturas de pantalla o grabaciones dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22.4 GB y los pesos cuantizados unos 20 GB en 6 shards; con overhead de cache KV para contexto largo, se recomienda al menos 24 GB de VRAM para contextos moderados y bastante mas para acercarse a los 262 144 tokens.
- GPU recomendadas: la model card indica que los kernels Marlin para GPTQ Int4 requieren Ampere o superior (compute capability >= 8.0), por lo que son validas A100, H100, L40S y RTX 3090/4090.
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 de 24 GB para contextos reducidos; para el contexto completo de 256k sera necesario ajustar `--max-model-len`, `--max-num-seqs` y `--gpu-memory-utilization` o usar GPUs con mas memoria.
- Opciones de despliegue: vLLM con kernels Marlin es la via documentada; la model card no menciona llama.cpp, Ollama ni TGI, y el formato GPTQ Int4 limita las alternativas a motores con soporte GPTQ.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP (`num_speculative_tokens: 2`) y la cache de prefijos estan pensadas para mejorar ambos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeAI v1.7 GPTQ Int4 | no disponible (clase A3B activos, 8/256 expertos) | 262 144 | Texto, imagen, video | no disponible | Hugging Face, build interna |
| Qwen3.5 MoE (base declarada) | no disponible en la informacion | no disponible en la informacion | Texto y multimodal segun variante | no disponible en la informacion | Referenciado como arquitectura base |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card declara que se trata de pesos privados para uso interno; no se especifica licencia, por lo que no puede asumirse permiso de uso comercial.
- No se documentan los idiomas soportados ni el comportamiento multilingue del checkpoint.
- No hay datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que impide evaluar sesgos conocidos.
- El riesgo de alucinacion es el habitual en modelos generativos de este tipo y no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantizacion GPTQ Int4 con `desc_act: false` puede degradar la calidad frente al modelo en precision completa; la MTP se excluye de la cuantizacion, pero el resto de pesos no.
- Los kernels Marlin exigen Ampere o superior (compute capability >= 8.0); GPUs anteriores no son compatibles con esta ruta de inferencia.
- El contexto maximo de 262 144 tokens requiere memoria considerable y no se garantiza su uso practico en GPUs de 24 GB sin reducir `--max-model-len`.
- La model card incluye enlaces promocionales a servicios de terceros; no constituyen documentacion tecnica del modelo.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/semalt/FreeAI-v1.7-GPTQ-Int4
- NoTrack AI: https://notrack.ai
- NoTrack AI API: https://notrack.ai/api
- Semalt: https://semalt.com
- Free AI API: https://apisfreellm.com/
- gptqmodel: https://github.com/modelcloud/gptqmodel
