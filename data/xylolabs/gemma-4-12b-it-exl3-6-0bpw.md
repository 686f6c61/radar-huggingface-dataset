# Xylolabs/gemma-4-12B-it-EXL3-6.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-6.0bpw` es una cuantizacion en formato EXL3 (6 bits por peso) del modelo `google/gemma-4-12B-it`, publicada por Xylolabs para su uso con ExLlamaV3 y servidores compatibles como TabbyAPI. Su proposito es reducir el peso en disco y en memoria del modelo base de 12B (el repositorio ocupa 11,0 GB) manteniendo una fidelidad alta respecto a los pesos BF16 originales.

La cuantizacion emplea de forma uniforme 6 bpw en las capas elegibles, incluidas las de vision; la evaluacion publicada cubre exclusivamente texto. Es relevante para inferencia en produccion con GPU de gama alta o media que quieran ejecutar el modelo original sin necesitar su huella completa en BF16.

La ficha se apoya en la informacion de la model card y de los metadatos del Hub; no se han encontrado datos de arquitectura detallados, condiciones de entrenamiento del modelo base ni resultados de benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según `gemma4_unified`; detalles de capas y atencion no disponibles) |
| Parametros totales | 5.503.328.048 (recuento en los metadatos del Hub; el nombre del modelo indica 12B, discrepancia no explicada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 6 bits por peso (6.0 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, dos ficheros `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`, 11,006866 GB) |
| Texto | tabla |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `google/gemma-4-12B-it` (revision `43c9d014b2`) en formato EXL3 de ExLlamaV3. Las capas elegibles, incluidas las vision, usan 6 bits por peso. La model card no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; todos esos datos figuran como no disponibles.

La innovacion tecnica de esta publicacion es la cuantizacion a 6 bpw evaluada frente al modelo BF16 con ExLlamaV3 1.7.5 sobre 160 ventanas (80 de WikiText-2, 40 de chat y 40 held-out). El resultado agregado es una divergencia KL media de 0,208101768 y una tasa de acuerdo top-1 media del 85,6803%. No se han publicado resultados de descodificacion especulativa ni de optimizaciones de atencion para esta variante.

## Capacidades

- Generacion de texto conversacional, segun los metadatos (`text-generation`, `conversational`).
- Capacidades de vision implicitamente presentes en el modelo base (se cuantizan capas de vision), aunque la evaluacion publicada cubre solo texto.
- Razonamiento, codigo y matematicas: no se documenta explicitamente en la model card; no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo de pensamiento, vision o audio: no documentados en la model card.

## Casos de uso

- Servidor local de inferencia de texto: desplegando el checkpoint en TabbyAPI (comando `./start.sh --model-name ...`) o directamente con ExLlamaV3, permitiendo servir un modelo de 12B en formato cuantizado sin cargar los pesos BF16 completos.
- Prototipado de aplicaciones conversacionales: el checkpoint se integra en el pipeline `text-generation` y acepta prompts de chat por la etiqueta `conversational`; la ausencia de evaluacion en chat de produccion obliga a validar la calidad con el propio trafico.
- Reduccion de huella en disco y memoria: el repo de 11,0 GB frente al peso completo del modelo base permite almacenar y cargar el modelo en equipos con espacio limitado, lo que facilita entornos de investigacion con varias variantes en disco.
- Pipelines de evaluacion de cuantizaciones: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` proporcionan una referencia reproducible (KL, top-1) para comparar EXL3 6.0 bpw con otras cuantizaciones del mismo modelo base.
- Despliegue en entornos con GPU unica: al ser un formato de 6 bpw, se ajusta a configuraciones de una sola GPU que no soportarian el modelo en BF16; el requisito exacto de VRAM no esta publicado.
- Generacion de texto a granel (clasificacion, resumen, reescritura): el rendimiento en WikiText-2 (KL 0,219939803, top-1 no detallado) sirve como indicador de fidelidad para tareas de modelado de lenguaje, siempre que no se requiera tool calling ni agentes, no documentados.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16 con ExLlamaV3 1.7.5 sobre NVIDIA H200; no hay resultados de tareas como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---:|
| Tamaño de ficheros | 11,006866 GB |
| KL WikiText-2 (80 ventanas) | 0,219939803 |
| KL chat (40 ventanas) | 0,188261231 |
| KL held-out (40 ventanas) | 0,216104268 |
| KL media | 0,208101768 |
| Acuerdo top-1 medio | 85,6803% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada. Con 5.503.328.048 parametros a 6,0 bpw, el peso de los tensores es de unos 4,1 GB; el repo ocupa 11,0 GB (incluye metadatos y posiblemente componentes no cuantizados). La model card no detalla el reparto por arquitectura ni el KV cache.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200 con ExLlamaV3 1.7.5; no se ofrecen recomendaciones oficiales.
- Cabida en GPU de consumo: no se indica explicitamente; no disponible.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (instrucciones en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, formatos que no usan EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-12B-it` (base) | no disponible (nombre indica 12B) | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face |
| `Xylolabs/gemma-4-12B-it-EXL3-6.0bpw` | 5.503.328.048 (metadatos Hub) | no disponible | EXL3 safetensors 6,0 bpw | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Otras cuantizaciones del mismo base | no dado | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo base puede heredar sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; solo hay metricas de fidelidad frente a BF16.
- Limitaciones de contexto e idioma: tanto la longitud de contexto como los idiomas soportados figuran como no disponibles.
- Evaluacion parcial: la model card indica que la evaluacion cubre solo texto, aunque se cuantizan capas de vision; el comportamiento multimodal no esta validado.
- Dependencia de software: el formato EXL3 requiere ExLlamaV3/TabbyAPI; no es portable a otros motores sin reconversion.
- Discrepancia de tamano: el nombre indica 12B pero los metadatos del Hub registran 5.503.328.048 parametros; conviene verificar el espacio real en memoria antes de planificar despliegue.
- Popularidad: el repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion.
- Licencia: Apache-2.0 declarada para esta cuantizacion; no se verifica en la informacion disponible la licencia del modelo base, que puede imponer restricciones adicionales de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-6.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: `BENCHMARKS.md` y CSV `accuracy-by-size.csv` en el propio repositorio
- Licencia: `LICENSE` y `NOTICE` en el propio repositorio
