# positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq

## Resumen

`positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq` es una cuantizacion GPTQ de 4 bits del modelo base Qwen/Qwen3.5-9B, publicada por Positron AI. El artefacto esta orientado a la ruta de "ingest-serving" de Positron, que prioriza la fidelidad en tiempo de ejecucion y el despliegue sobre FPGA (runtime `tron`) por encima de la portabilidad general en GPU. El modelo base es un modelo de 9B de parametros de la familia Qwen3.5, con pipeline declarado `text-generation` y tambien etiquetado como `image-text-to-text`.

La relevancia de esta ficha es acotada: no se trata de una cuantizacion generica para GPU de consumo, sino de un build especifico para la infraestructura de serving de Positron. La model card advierte explicitamente de que, para inferencia general en GPU, conviene comparar con el modelo original y con otros formatos cuantizados antes de desplegar. No se publican metricas de calidad (KL-divergence, accuracy ni perplexity).

El repositorio ocupa 25,7 GB y registra 162 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; familia Qwen3.5) |
| Parametros totales | no disponible (el identificador indica 9B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit, group size 64, simetrica, `desc_act` false, `act_group_aware` true, damp 0,05 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Precisión de activaciones | no cuantizada |
| Runtime objetivo | tron (Positron AI) |
| Hardware objetivo | FPGA |
| Herramientas de cuantizacion | GPTQModel 7.12.2, transformers 5.12.1, torch 2.10.0, CUDA 12.8 |
| Dataset de calibracion | calib-qwen-reasoning-multiturn-2048 (1.861 muestras, longitud 8.192, plantilla de chat aplicada) |
| Fecha de publicacion | 2026-12-20 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.5-9B en la documentacion proporcionada (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo unico documentado es el proceso de cuantizacion aplicado por Positron AI.

La cuantizacion se realizo con GPTQModel 7.12.2 sobre el modelo base, en precision de pesos de 4 bits con activaciones sin cuantizar, group size de 64, cuantizacion simetrica y `desc_act` desactivado. Se activa `act_group_aware` y se emplea un dataset de calibracion especifico (`calib-qwen-reasoning-multiturn-2048`) con 1.861 muestras y secuencias de 8.192 tokens, renderizadas con la plantilla de chat del modelo. El damp percent es de 0,05. La model card no documenta innovaciones tecnicas adicionales del modelo base ni del proceso de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal de entrada: el repositorio esta etiquetado como `image-text-to-text`, lo que sugiere soporte de imagenes junto con texto, aunque la model card no detalla el alcance de esta capacidad.
- Razonamiento: el dataset de calibracion se denomina `reasoning-multiturn`, lo que indica que el modelo base esta orientado a tareas de razonamiento, aunque no se documentan capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el artefacto es compatible con endpoints de Hugging Face.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: el caso de uso principal y documentado es servir el modelo a traves del runtime `tron` en hardware FPGA, donde este build prioriza la fidelidad de ejecucion y la capacidad de despliegue sobre la portabilidad en GPU.
- Evaluacion comparativa de cuantizaciones: usar este artefacto como referencia frente al modelo original Qwen/Qwen3.5-9B y a otras cuantizaciones (GGUF, AWQ) para medir el impacto de GPTQ 4-bit en la calidad de salida.
- Prototipado de pipelines de generacion de texto con transformers: al estar en formato safetensors y libreria transformers, puede cargarse en entornos Python para pruebas de generacion conversacional.
- Investigacion sobre calibracion de cuantizacion: el dataset de calibracion documentado (1.861 muestras de razonamiento multi-turno con secuencias de 8.192 tokens) sirve como referencia reproducible para estudiar el efecto de la calibracion en modelos de 9B.
- Integracion en endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructura de endpoints de Hugging Face para pruebas de inferencia gestionada.
- Escenarios de entrada multimodal: dado el etiquetado `image-text-to-text`, puede emplearse en pruebas exploratorias de tareas imagen-texto, siempre que el runtime destino soporte dicha modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta metricas de rendimiento ni de calidad (ni KL-divergence, ni accuracy, ni perplexity) y que la validacion se gestiona internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la model card no ofrece cifras de memoria; no debe inferirse a partir del tamano del repositorio (25,7 GB).
- GPU recomendadas: no disponible para este build. La model card advierte de que el artefacto esta optimizado para FPGA con el runtime `tron`, no para GPU de proposito general.
- Compatibilidad con GPU de consumo: no disponible; se recomienda comparar con el modelo original y otras cuantizaciones antes de desplegar en GPU.
- Opciones de despliegue: runtime `tron` de Positron AI sobre FPGA (objetivo documentado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq | no disponible (9B segun identificador, no verificado) | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face, 162 descargas |
| Qwen/Qwen3.5-9B (modelo base) | no disponible (9B segun identificador) | no disponible | Sin cuantizar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-9B (GGUF, AWQ) | no disponible | no disponible | GGUF / AWQ | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a formatos de cuantizacion alternativos; no se dispone de datos de rendimiento ni de especificaciones detalladas de los mismos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no publica ninguna metrica de calidad; no hay evidencia documentada del impacto de la cuantizacion GPTQ 4-bit en la precision del modelo.
- El artefacto esta optimizado para FPGA y el runtime `tron`; su comportamiento en GPU de proposito general no esta garantizado y el propio autor recomienda comparar antes de desplegar.
- La cuantizacion es de 4 bits con activaciones sin cuantizar y `desc_act` desactivado, lo que puede afectar a la fidelidad en tareas sensibles a la precision numerica.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se mantienen las restricciones de uso del modelo base Qwen/Qwen3.5-9B, segun indica la seccion de procedencia.
- El recuento de parametros no esta verificado; no deben extraerse conclusiones de tamano de pesos ni de VRAM a partir del identificador ni del tamano del repositorio.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
