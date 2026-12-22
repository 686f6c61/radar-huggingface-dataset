# quantilimited/rune-2

## Resumen

Rune 2 es un modelo de generacion de texto de tipo deep-coding publicado por Quanti AI (Quantico-code) bajo licencia Apache 2.0. Se trata de un fine-tune del modelo Qwen4-35B-A3B de Alibaba Cloud, una arquitectura de mezcla de expertos (MoE) dispersa con 35.000 millones de parametros totales y 3.200 millones activos por token. Rune 2 no parte de cero: continua el linaje de Rune 1, un fine-tune previo del mismo modelo base, aplicando un segundo pase de LoRA sobre la fusion BF16 de Rune 1.

El modelo se distribuye en precision completa de 16 bits (BF16) en tres shards de safetensors que suman aproximadamente 112 GB en el repositorio. Su propuesta de valor es un modelo de codigo de alto rendimiento que puede ejecutarse completamente en local sin conexion, con la opcion de desplegarse en aceleradores de clase 80 GB o cuantizado a 4 bits en una GPU de 24 GB. La arquitectura y el codigo de inferencia son los de Qwen4 (Qwen4MoeForConditionalGeneration), sin cambios en el codigo del modelo.

Es relevante porque combina un backbone MoE eficiente en coste de inferencia (solo 3,2B parametros activos) con un ajuste especifico orientado a programacion profunda y uso offline, lo que lo hace atractivo para entornos con requisitos de privacidad o sin acceso a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, clase Qwen4MoeForConditionalGeneration |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.200 millones (3,2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; 4 bits mencionado como opcion de despliegue |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, ~112 GB) |

## Arquitectura y entrenamiento

Rune 2 hereda integramente la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos dispersa con 35B parametros totales y 3,2B activos. El codigo de inferencia y la configuracion de arquitectura son los del modelo base, sin modificaciones en el codigo del modelo. Todos los pesos difieren del base: primero se fusiono el LoRA de Rune 1 en Qwen4-35B-A3B, y despues se fusiono el LoRA de Rune 2 sobre esa fusion, reescribiendo los tres shards de safetensors.

El entrenamiento de Rune 2 consistio en un adaptador LoRA entrenado en BF16 sobre la fusion BF16 de Rune 1, ejecutado en una configuracion de 2 x A100-80GB, y posteriormente fusionado en los pesos BF16 en CPU. El autor destaca que todo el proceso se realizo en precision de 16 bits, nunca sobre pesos cuantizados. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Programacion y codigo profundo (tags coding y deep-coding), orientado a tareas de desarrollo.
- Razonamiento de varios pasos y resolucion de problemas de codigo.
- Capacidad multimodal de entrada imagen-texto: el tag image-text-to-text y el pipeline del modelo base (Qwen4MoeForConditionalGeneration, con procesador de imagenes en el repo upstream) sugieren soporte de vision, aunque el repo de Rune 2 no incluye los archivos de preprocesado del base.
- Operacion completamente offline: el modelo puede ejecutarse sin conexion a red, segun la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en un IDE o CLI de desarrollo para autocompletado y generacion de codigo sin enviar codigo propietario a la nube, gracias a su ejecucion offline y a su ajuste especifico en deep-coding.
- Revision y refactorizacion de codigo en pipelines internos: con 3,2B parametros activos, el coste de inferencia por token es bajo, lo que permite ejecutar analisis de codigo a gran escala en entornos con requisitos de privacidad.
- Generacion de codigo en produccion con contexto conversacional: el tag conversational y el pipeline text-generation permiten construir asistentes multi-turno que mantienen el hilo de una tarea de desarrollo.
- Entornos air-gapped o con cumplimiento estricto: al ser un modelo de pesos abiertos Apache 2.0 ejecutable sin red, encaja en organizaciones que no pueden usar APIs externas.
- Despliegue en GPU de consumo: cuantizado a 4 bits cabe en una GPU de 24 GB, lo que habilita prototipado y desarrollo en estaciones de trabajo con RTX 4090 o similares.
- Servicio de inferencia self-hosted: con 35B totales y 3,2B activos, puede servirse en aceleradores de clase 80 GB (A100/H100) para cargas de generacion de codigo concurrentes.
- Procesamiento de documentos con imagenes: si se recuperan los archivos de preprocesado del modelo base Qwen4, el modelo puede abordar tareas image-text-to-text, como extraccion de codigo desde capturas o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB de pesos, por lo que requiere aceleradores de clase 80 GB (varios o con offload) para ejecucion completa en 16 bits.
- VRAM estimada en 4 bits: alrededor de 24 GB, segun la model card, lo que permite ejecucion en una GPU de 24 GB.
- GPU recomendadas: A100-80GB o H100 para BF16; RTX 4090 (24 GB) para cuantizacion a 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o equivalentes de 24 GB con cuantizacion a 4 bits.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en 2 x A100-80GB, dato que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Rune 2 | 35B | 3,2B | no disponible | Apache 2.0 | Fine-tune de Qwen4-35B-A3B, deep-coding, offline |
| Qwen4-35B-A3B | 35B | 3,2B | no disponible | Apache 2.0 | Modelo base; misma arquitectura y codigo |
| Rune 1 | 35B | 3,2B | no disponible | Apache 2.0 | Fine-tune previo del mismo base; disponible en quantilimited/rune-1-bf16 |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el backbone de Qwen4, los sesgos del modelo base pueden persistir.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como todo modelo generativo de codigo, puede producir APIs o fragmentos inexistentes.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la ficha del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; el modelo base es (c) 2026 Alibaba Cloud y las modificaciones (c) 2026 Quanti AI. Rune 2 es una release independiente no afiliada ni respaldada por Alibaba Cloud ni por el equipo Qwen.
- Caveats para produccion: el repo no incluye archivos del base necesarios para el pipeline multimodal (preprocessor_config.json, processing_qwen4.py, encoding_qwen4.py, tiktoken.model, tokenization_qwen4.py), por lo que el uso image-text-to-text puede requerir recuperarlos del repositorio upstream. El repo pesa 111,9 GB, lo que exige planificacion de almacenamiento y descarga.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantilimited/rune-2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rune 1 (BF16): https://huggingface.co/quantilimited/rune-1-bf16
