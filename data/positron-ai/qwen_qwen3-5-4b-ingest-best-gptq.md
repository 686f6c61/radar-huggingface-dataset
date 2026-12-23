# positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq

## Resumen

`positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq` es una compilación cuantizada en GPTQ de 4 bits del modelo base `Qwen/Qwen3.5-4B`, publicada por Positron AI. El artefacto está orientado específicamente al runtime propietario `tron` de Positron y a su infraestructura de servicio sobre FPGA, priorizando la fidelidad de ejecución y el despliegue en ese hardware por encima de la portabilidad general en GPU.

La cuantización emplea pesos de 4 bits con precisión de activaciones sin cuantizar, tamaño de grupo 64, cuantización simétrica y reordenamiento consciente de grupo (`act_group_aware`), calibrada sobre 1861 muestras del conjunto `calib-qwen-reasoning-multiturn-2048` con longitud de secuencia 8192 y plantilla de chat aplicada. El repositorio ocupa 12,9 GB y se distribuye bajo licencia Apache 2.0, heredando las restricciones del modelo original.

Su relevancia es acotada pero clara: sirve como artefacto de despliegue para quien opere sobre el stack `tron`/FPGA de Positron AI. Para inferencia convencional en GPU, el propio autor recomienda comparar con el modelo original y con otros formatos cuantizados antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (etiqueta `qwen3_5`, pipeline `image-text-to-text`/`text-generation`) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la calibracion uso secuencias de 8192 tokens |
| Tipos de cuantizacion | GPTQ 4-bit (pesos 4 bits, activaciones sin cuantizar, grupo 64, simetrica, `desc_act=false`, `act_group_aware=true`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), libreria `transformers` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `Qwen/Qwen3.5-4B` en la informacion proporcionada: ni tipo de transformer, ni numero de capas, ni datos de entrenamiento, ni si hubo RLHF/DPO. La etiqueta `qwen3_5` y la pipeline `image-text-to-text` sugieren una familia Qwen 3.5 con posible capacidad multimodal, pero no se confirma en la model card.

Lo que si se documenta con precision es el proceso de cuantizacion: GPTQ de 4 bits con toolchain GPTQModel 7.12.2, transformers 5.12.1, torch 2.10.0 y CUDA 12.8. Se aplico cuantizacion simetrica con grupo 64, `damp_percent` 0.05, `desc_act=false` y reordenamiento consciente de grupo (`act_group_aware=true`, `static_groups=false`). La calibracion se realizo sobre 1861 muestras de `calib-qwen-reasoning-multiturn-2048` con plantilla de chat y longitud de secuencia 8192, lo que indica un ajuste orientado a conversaciones multiturno con razonamiento de contexto largo. No se reporta precision de origen (`source precision: n/a`).

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Posible procesamiento de imagen y texto segun la pipeline declarada `image-text-to-text`, aunque no se detalla en la model card.
- Razonamiento multiturno: el conjunto de calibracion (`calib-qwen-reasoning-multiturn-2048`) sugiere soporte de conversaciones con razonamiento, si bien no se documentan capacidades especificas.
- Compatibilidad con endpoints (`endpoints_compatible` en tags).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la etiqueta de pipeline `image-text-to-text` podria implicar vision, pero no se confirma.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron AI: el artefacto esta optimizado para el runtime `tron` sobre FPGA, por lo que su uso principal es servir Qwen 3.5 4B en ese entorno con fidelidad de ejecucion priorizada.
- Evaluacion comparativa de cuantizaciones: util como referencia de una cuantizacion GPTQ 4-bit con grupo 64 y `act_group_aware` frente a otros formatos (AWQ, GGUF, FP8) antes de decidir el despliegue en produccion.
- Conversaciones multiturno con contexto largo: la calibracion a 8192 tokens y sobre datos de razonamiento multiturno orienta su uso en dialogos extensos, aunque la ventana real del modelo base no se documenta.
- Integracion en endpoints compatibles: al declararse `endpoints_compatible`, puede exponerse mediante servidores de inferencia compatibles con la API de transformers/OpenAI, siempre que el backend soporte GPTQ.
- Prototipado de asistentes conversacionales: el tamano 4B y la cuantizacion 4-bit reducen los requisitos de memoria, permitiendo iterar sobre prompts y plantillas de chat en entornos de desarrollo.
- Investigacion sobre cuantizacion: el detalle exhaustivo de hiperparametros de GPTQ permite reproducir o comparar el efecto de grupo 64, cuantizacion simetrica y reordenamiento consciente de grupo en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no reporta metricas de rendimiento ni calidad (ni divergencia KL, ni precision, ni perplejidad) y que la validacion se gestiona internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 12,9 GB, cifra que incluye pesos GPTQ 4-bit y metadatos, pero no se desglosa el peso real en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. El destino principal es FPGA con runtime `tron`, no GPU.
- Compatibilidad con GPU de consumo: no confirmada; al ser GPTQ 4-bit con `desc_act=false` y grupo 64, es tecnicamente compatible con kernels GPTQ en GPU, pero el autor recomienda comparar con el modelo original y otros formatos antes de desplegar en GPU.
- Opciones de despliegue: runtime `tron` (Positron AI, FPGA) como destino principal; `transformers` con soporte GPTQ como alternativa; compatibilidad con endpoints declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq | no disponible (base 4B) | no disponible | GPTQ 4-bit, grupo 64 | Apache 2.0 | Hugging Face, optimizado para FPGA/tron |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | no disponible | FP original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B (AWQ, GGUF, FP8) | 4B | no disponible | 4-bit / 8-bit | Apache 2.0 | no verificado en la informacion disponible |

No se dispone de datos de rendimiento para comparar calidad entre el artefacto GPTQ de Positron y el modelo base u otras cuantizaciones; la model card no publica metricas.

## Limitaciones y advertencias

- Especificidad de hardware: el artefacto esta optimizado para el runtime `tron` sobre FPGA; su portabilidad a GPU u otros backends no esta garantizada y el autor recomienda comparar antes de usar en GPU.
- Ausencia de metricas de calidad: no se publican valores de perplejidad, precision ni divergencia KL, por lo que el impacto real de la cuantizacion 4-bit sobre la calidad no es verificable.
- Parametros sin verificar: el recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano del repo (12,9 GB).
- Idiomas no documentados: no se especifican los idiomas soportados.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados.
- Contexto: la ventana real del modelo base no se indica; la calibracion a 8192 tokens no implica que el modelo soporte esa longitud en produccion.
- Licencia: Apache 2.0, pero se heredan las restricciones de uso del modelo original Qwen/Qwen3.5-4B; revisar la licencia del modelo base antes de uso comercial.
- Fecha de publicacion futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
