# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B en cuantizacion GGUF es una version cuantizada del modelo base de NVIDIA Corporation, publicada por Xylolabs para su uso con llama.cpp. El modelo es un MoE hibrido que combina Mamba-2, mezclas de expertos y atencion, con 30.000 millones de parametros totales y 3.000 millones activos por token, lo que permite una inferencia muy eficiente pese al tamano del modelo completo.

El modelo esta disenado para generacion de texto conversacional, razonamiento y tareas de codigo, con modo de razonamiento configurable a traves de la plantilla de chat (enable_thinking). Su ventana de contexto declarada llega hasta 1M de tokens en despliegues de centro de datos con H100 en tensor-parallel, aunque en configuracion de una sola GPU H100 de 80 GB se valida hasta 256K tokens.

Esta ficha se centra en la build Q4_K_M GGUF de Xylolabs, de 25,27 GB, que reporta una divergencia KL de 0,0068 y un 96,6 % de acuerdo Top-1 frente al BF16 original en WikiText-2. Es relevante porque permite ejecutar un MoE de 30B en GPUs de 24-32 GB con llama.cpp, algo inviable en precision BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: Mamba-2 + expertos + atencion |
| Parametros totales | 30B (32.913.266.240 en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (256K en un solo H100 80 GB); 8192 en el ejemplo quickstart |
| Tipos de cuantizacion | Q4_K_M (build publicada); BF16 en el modelo base |
| Idiomas soportados | Ingles (y lenguajes de programacion), espanol, frances, aleman, italiano y japones segun la model card; los metadatos del Hub listan solo en y ko |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido que integra capas Mamba-2, mezclas de expertos con enrutamiento disperso y mecanismos de atencion convencional. Con 30B de parametros totales y 3B activos, el coste de computo por token es comparable al de un modelo denso de 3B, aunque el estado completo ocupa el peso de 30B. El modelo base se distribuye en BF16 como referencia de precision completa, pensado para post-entrenamiento (SFT, RL, destilacion), adaptacion a dominio y generacion de variantes cuantizadas.

Los datos de pre-entrenamiento tienen fecha de corte en septiembre de 2025 y los de post-entrenamiento en mayo de 2026. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo incorpora decodificacion especulativa DSpark orientada a despliegues de centro de datos con baja concurrencia, y un modo de razonamiento configurable mediante la variable enable_thinking de la plantilla de chat, que se apoya en etiquetas think.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento configurable: modo de razonamiento activable o desactivable con enable_thinking, con etiquetas think en la respuesta.
- Generacion y asistencia de codigo en los lenguajes de programacion habituales.
- Inferencia con muestreo recomendado de temperatura 1,0 y top_p 0,95.
- Soporte de plantillas de chat compatibles con Jinja (flag --jinja de llama-cli).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible en el Hub).
- Ejecucion local en llama.cpp con cuantizacion Q4_K_M de 25,27 GB.
- No se documenta soporte de vision, audio, tool calling explicito ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: con 25,27 GB de peso Q4_K_M, cabe en una GPU de 32 GB o en una de 24 GB con offload a CPU, permitiendo autocompletado y explicacion de codigo sin enviar codigo a servicios externos.
- Despliegue de chat multilingue en Europa: la model card declara soporte de espanol, frances, aleman e italiano, lo que lo hace adecuado para atencion al usuario en cinco lenguas con una sola instancia.
- Razonamiento de largo contexto en centro de datos: en H100 80 GB o B200 se valida hasta 1M tokens, util para analisis de repositorios completos o documentos extensos en una sola pasada.
- Prototipado de investigacion en precision completa: el modelo base BF16 permite SFT, RL y destilacion antes de decidir una cuantizacion para produccion.
- Evaluacion comparativa de cuantizaciones: el repo GGUF publica metricas de KL y acuerdo Top-1 frente al BF16, por lo que es una referencia para medir el impacto de la cuantizacion en tareas propias.
- Atencion a tareas de generacion en ingles como caso principal: la model card y los metadatos del Hub coinciden en soportar ingles como idioma de referencia, lo que lo hace adecuado para generacion de documentacion tecnica en ese idioma.
- Despliegue en estaciones de trabajo individuales: el quickstart con llama-cli -ngl 99 permite tener el modelo operativo con un solo comando en una maquina con GPU consumer de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repo si publica metricas de fidelidad frente al BF16:

| GGUF | Tamano | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 25,27 GB | 0,0068 | 96,6 % | 0,0116 | 95,6 % |

## Requisitos de hardware

- VRAM estimada: el repo pesa 25,3 GB en Q4_K_M, por lo que la inferencia requiere al menos 25 GB de VRAM mas overhead de contexto y KV cache.
- Segun la nota del autor, con 32K de contexto las GPU de 24 GB necesitan offload a CPU y las de 32 GB encajan el modelo completo.
- El modelo base BF16 esta pensado para despliegue en 1x H100 80 GB o 1x A100 80 GB, con 256K de contexto validado.
- Hardware validado segun la model card: Blackwell GB200 y B200, Hopper H100 y H200, y Ampere A100. No se menciona validacion en RTX 4090 ni otras GPU consumer, aunque el quickstart con -ngl 99 sugiere offload completo a la GPU cuando la memoria lo permite.
- Opciones de despliegue: llama.cpp (obligatorio en esta cuantizacion, con el commit cd959ba o posterior); para el BF16 el fabricante propone vLLM y SGLang, y existe una variante NVFP4 para inferencia optimizada.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron 3.5 Lightning 30B-A3B (esta ficha, GGUF Q4_K_M) | 30B totales / 3B activos | 256K en 1x H100, 1M en TP8 | OpenMDW-1.1 | GGUF en Hugging Face y endpoints compatibles |
| Nemotron 3.5 Lightning 30B-A3B BF16 | 30B totales / 3B activos | 1M en Blackwell, 256K en 1x H100 | OpenMDW-1.1 | Pesos BF16 en Hugging Face |
| Nemotron 3.5 Lightning 30B-A3B NVFP4 | 30B totales / 3B activos | no disponible | OpenMDW-1.1 | Pesos NVFP4 en Hugging Face |

No se dispone de referencias comparativas con modelos de otro fabricante en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documenta analisis de sesgos en la model card; al ser un modelo entrenado principalmente en ingles, puede presentar sesgo linguistico y cultural.
- Alucinacion: como todo modelo generativo, no se descartan alucinaciones; el modo de razonamiento no garantiza verificabilidad factual.
- Idiomas: la model card lista seis idiomas, pero los metadatos del Hub solo declaran en y ko; la calidad fuera de ingles no esta cuantificada.
- Contexto: la ventana de 1M no es una ventana de 1M por defecto; en un solo H100 se valida 256K y el quickstart usa 8192.
- Licencia: OpenMDW-1.1 obliga a incluir el archivo NOTICE de atribucion y a respetar los terminos del acuerdo; cualquier uso comercial debe revisarse contra ese texto.
- Cuantizacion: la build Q4_K_M supone una perdida medible de precision (KL 0,0068 y 96,6 % de acuerdo Top-1 en WikiText-2); para tareas sensibles conviene validar con el BF16 o con una cuantizacion mayor.
- Versiones: el repo indica que requiere llama.cpp en el commit cd959ba o posterior; versiones anteriores pueden faltar o tener errores con el formato GGUF generado.
- Producion: no se publican metricas de latencia, throughput ni de robustez frente a prompts adversariales; no se documenta tool calling ni agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repo GGUF (esta ficha): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Llama.cpp (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina para desarrolladores de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Benchmarks del repo: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF/blob/main/BENCHMARKS.md
