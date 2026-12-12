# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Gemma 4 31B IT GGUF es la versión cuantizada en formato GGUF del modelo multimodal `google/gemma-4-31B-it`, publicada por Xylolabs bajo licencia Apache 2.0. El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por Google, con 30.697.345.596 parámetros totales (aproximadamente 30,7 mil millones), pensado para generar texto e interpretar imágenes en tareas conversacionales. Esta versión GGUF permite ejecutar el modelo con llama.cpp sobre CUDA, Metal o CPU, lo que facilita su despliegue en hardware de consumo y estaciones de trabajo sin necesidad de infraestructura de centro de datos.

El repositorio incluye un conjunto amplio de cuantizaciones que van desde Q8_0 (32,6 GB) hasta IQ1_S (7,2 GB), además de los proyectores multimodales `mmproj` en F16 y Q8_0 necesarios para el procesamiento de imágenes. La model card documenta métricas de fidelidad respecto al pase BF16 de referencia (divergencia KL media y acuerdo top-1), lo que permite elegir el nivel de cuantización en función del equilibrio entre tamaño, precisión y memoria disponible.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de 31B en GPUs de consumo como la RTX 4090 o la RTX 5090, con contextos documentados de hasta 256K tokens en GPUs de centro de datos. El modelo declara soporte para inglés y coreano, y su licencia Apache 2.0 elimina las restricciones de uso comercial que suelen acompañar a otros modelos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 30.697.345.596 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens segun la tabla de hardware de la model card; 32K en GPUs de 24-32 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, IQ2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text. Se trata de un transformer de aproximadamente 30,7 mil millones de parametros que procesa entradas de imagen y texto para producir respuestas conversacionales. El repositorio incluye proyectores multimodales separados (`mmproj-gemma-4-31B-it-F16.gguf` de 1,199 GB y `mmproj-gemma-4-31B-it-Q8_0.gguf` de 0,810 GB), lo que confirma la presencia de un codificador visual acoplado al modelo de lenguaje.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta version GGUF se centra en el proceso de cuantizacion: se emplea una matriz de importancia (`gemma-4-31B-it.imatrix`, 27,52 MB) para las variantes IQ, y se documentan las metricas de fidelidad frente al pase BF16 en Transformers sobre conversacion en ingles y coreano. Algunas cuantizaciones (Q4_K_M, Q4_K_S, IQ4_NL, IQ2_XXS, IQ1_S, IQ1_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS) aparecen marcadas como "pending", con tipos de tensor ajustados al tamano de una cuantizacion publica equivalente.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con proyectores multimodales dedicados.
- Modo de razonamiento configurable: la model card indica que se puede desactivar el modo thinking mediante `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas directas.
- Compatibilidad con plantillas de chat Jinja (`--jinja`) en llama.cpp.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- Soporte de endpoints compatibles segun los tags del repositorio (`endpoints_compatible`).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener conversaciones multi-turno combinando texto e imagenes, adecuado para prototipos de asistencia visual en entornos sin conexion gracias a su despliegue con llama.cpp en GPUs de consumo.
- Analisis de documentos con imagenes: con la cuantizacion Q5_K_M o Q8_0 y contextos de 32K a 256K tokens, puede procesar capturas, diagramas o paginas escaneadas junto a instrucciones textuales en tareas de extraccion y resumen.
- Despliegue en estaciones de trabajo con una sola GPU: la tabla de hardware de la model card indica que una RTX 4090 o RTX 3090 (24 GB) ejecuta Q3_K_M con contexto de 32K, lo que permite integrar el modelo en flujos de trabajo de desarrollo sin infraestructura adicional.
- Servicio de inferencia con `llama-server`: al aceptar las mismas flags que `llama-cli`, se puede levantar un endpoint HTTP local para aplicaciones que necesiten generacion de texto e interpretacion de imagenes.
- Evaluacion de cuantizaciones en pipelines de investigacion: las metricas de divergencia KL y acuerdo top-1 documentadas permiten seleccionar la cuantizacion adecuada segun el presupuesto de memoria y la tolerancia a perdida de precision.
- Procesamiento de contenido en coreano e ingles: el soporte declarado para ambos idiomas lo hace util para aplicaciones bilingues de atencion al cliente o generacion de contenido en esos mercados.
- Experimentacion con modo thinking desactivado: para aplicaciones de baja latencia donde se prefiere una respuesta directa, la flag `enable_thinking:false` evita la fase de razonamiento extendido.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). En su lugar, documenta metricas de fidelidad de las cuantizaciones respecto al pase BF16 de referencia en Transformers, sobre conversacion en ingles y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K | 11,916 GB | 0,4023 | 71,12% |
| IQ3_M | 14,424 GB | 0,1230 | 83,13% |
| Q3_K_M | 15,287 GB | 0,1086 | 83,72% |
| IQ4_XS-imat | 16,736 GB | 0,0493 | 88,24% |
| Q5_K_M | 21,846 GB | 0,0116 | 94,02% |
| Q6_K | 25,201 GB | 0,0048 | 95,78% |
| Q8_0 | 32,636 GB | 0,0015 | 97,36% |

No se han publicado resultados de benchmarks de capacidades (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,2 GB (IQ1_S) y 32,6 GB (Q8_0) para los pesos, mas el proyector multimodal (0,81 GB en Q8_0 o 1,2 GB en F16) y el espacio para el contexto KV.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q3_K_M (15,3 GB) con contexto de 32K.
  - RTX 5090 (32 GB): Q5_K_M (21,8 GB) con contexto de 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 (32,6 GB) con contexto de 64K.
  - H100 (80 GB): Q8_0 con contexto de 256K.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0 con contexto de 256K.
  - DGX Spark (128 GB unificada): Q8_0 con contexto de 256K.
  - Mac Studio M5 Max (128 GB unificada): Q8_0 con contexto de 256K.
  - GPU de centro de datos con 141 GB: Q8_0 con contexto de 256K.
  - B200 (192 GB): la model card queda truncada en este punto.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q3_K_M, y en RTX 5090 con Q5_K_M.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de modelos comparables. Se ofrece una comparacion estructural con alternativas de tamano similar, marcando los datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Gemma 4 31B IT GGUF (Xylolabs) | 30,7B | hasta 256K | Apache 2.0 | GGUF | Multimodal; cuantizaciones de 7,2 a 32,6 GB |
| Modelo base google/gemma-4-31B-it | 30,7B | no disponible | Apache 2.0 | safetensors | Referencia BF16 |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado y podria ser inferior.
- Las cuantizaciones de baja precision (IQ2, IQ1, Q2_K) muestran una fidelidad reducida: Q2_K alcanza solo un 71,12% de acuerdo top-1 con BF16, lo que puede degradar tareas sensibles a la precision.
- Varias cuantizaciones (Q4_K_M, Q4_K_S, IQ4_NL, IQ2_XXS, IQ1_S, IQ1_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS) estan marcadas como "pending", con tipos de tensor ajustados al tamano de una cuantizacion publica equivalente; su calidad no esta verificada con las mismas metricas.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base de Google.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no soportar el formato.
- El contexto maximo depende del hardware: 32K en GPUs de 24-32 GB y 256K solo en GPUs de 80 GB o mas.
- El repositorio ocupa 272,5 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio de almacenamiento considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/LICENSE
- Benchmarks de cuantizaciones: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
