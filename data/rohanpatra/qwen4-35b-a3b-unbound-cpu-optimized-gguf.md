# rohanpatra/Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF es una coleccion de cuantizaciones GGUF de terceros, publicada por el usuario rohanpatra, sobre el checkpoint Unbound v1.4 de nokeepai, que a su vez deriva del modelo base Qwen4-35B-A3B de Qwen. El modelo es un Mixture-of-Experts de 35B parametros totales y 3B parametros activos por token, con soporte de tool calling y capacidad multimodal opcional mediante un proyector de vision separado. Su relevancia radica en que ofrece formatos optimizados para inferencia en CPU con llama.cpp, con una cuantizacion IQ4_XS que el autor reporta como aproximadamente un 33% mas rapida en decodificacion que la publicada por el upstream, sin aumento medible de perplejidad.

La ficha se centra en esta coleccion GGUF, no en el modelo original: todos los artefactos provienen del mismo checkpoint Unbound v1.4 y difieren unicamente en la precision de almacenamiento, no en el entrenamiento. El repositorio ocupa 536,8 GB en total y el modelo completo tiene 56.376.690.560 parametros segun los metadatos del Hub. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XS, IQ3_S, IQ3_S-Hybrid, IQ3_S-Selective, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj-BF16.gguf opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token. La coleccion GGUF no modifica el entrenamiento: todas las variantes proceden del checkpoint Unbound v1.4 de nokeepai, que a su vez es un ajuste sobre Qwen4-35B-A3B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion esta en la cuantizacion. El autor indica que las variantes pequenas son cuantizaciones de precision mixta con reconocimiento de importancia (importance-aware) generadas desde los pesos de alta precision de Unbound, no re-cuantizaciones ni fine-tunes adicionales, y que no emplean GSQ ni RCO. En IQ4_XS se cambian 204 de 912 tipos de tensor respecto al IQ4_XS publicado: Q4_K para las proyecciones down de expertos, IQ4_XS para gate y up de expertos, Q5_K para los embeddings de token y Q6_K para la proyeccion de salida. El autor reporta perplejidad retenida de 4,0738 para IQ4_XS frente a 4,0774 de Q4_K_M, 4,0262 de Q5_K_M, 4,0504 de Q6_K, 4,0486 de Q8_0 y 4,0516 de BF16, medidas sobre las mismas 24 porciones retenidas. Las variantes experimentales empeoran de forma progresiva: IQ3_S 4,2291, IQ3_S-Hybrid 4,1507, IQ3_S-Selective 4,1437, IQ2_XS 4,3863 e IQ1_S 5,2000.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat incluida en el GGUF y sin necesidad de adaptador.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Razonamiento y codigo, dado el perfil del modelo base y la recomendacion de IQ4_XS para "general use, coding and tools".
- Capacidad multimodal opcional: entrada de imagen mediante el proyector de vision BF16 de 0,90 GB, cargado con la opcion `--mmproj`.
- Ejecucion en CPU con llama.cpp, con builds recientes que soporten el tipo de tensor `qwen4exp`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estaciones de trabajo sin GPU: con IQ4_XS (32,04 GB) el modelo cabe en memoria RAM de un servidor o workstation y se ejecuta con llama.cpp, lo que permite autocompletado, explicacion de codigo y refactorizacion local sin depender de la nube.
- Agentes con tool calling en entornos aislados: las etiquetas del repositorio y la recomendacion de IQ4_XS para herramientas lo hacen adecuado para pipelines de agentes que invocan funciones locales o APIs internas en redes sin acceso a servicios externos.
- Analisis de imagenes en CPU: cargando el proyector mmproj-BF16.gguf se habilita la entrada de imagen, util para extraccion de texto de capturas, clasificacion de documentos escaneados o descripcion de diagramas en flujos por lotes.
- Despliegue en servidores con RAM abundante y sin acelerador: las variantes Q4_K_M (36,08 GB, 2 shards) y Q5_K_M (39,74 GB, 2 shards) permiten servir el modelo en maquinas de CPU con memoria suficiente, reduciendo el coste frente a GPUs de datacenter.
- Prototipado y evaluacion de cuantizaciones: la tabla de perplejidad retenida y las variantes IQ3_S, IQ3_S-Hybrid, IQ3_S-Selective, IQ2_XS e IQ1_S permiten medir el compromiso entre tamano y calidad antes de fijar una precision en produccion.
- Chat multi-turno con contexto conversacional: la plantilla de chat incluida y el tag `conversational` permiten usar `llama-cli -cnv` directamente para asistencia conversacional local.
- Integracion en pipelines de CI/CD para revision de codigo: al ejecutarse con llama.cpp y soportar tool calling, puede invocarse desde scripts para generar resumenes de cambios o sugerencias de parche en entornos con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato cuantitativo es la perplejidad retenida sobre 24 porciones:

| Precision | Tamano total | Shards | Perplejidad retenida |
|---|---:|---:|---:|
| IQ4_XS | 32,04 GB | 1 | 4,0738 |
| Q4_K_M | 36,08 GB | 2 | 4,0774 |
| Q5_K_M | 39,74 GB | 2 | 4,0262 |
| Q6_K | 51,31 GB | 4 | 4,0504 |
| Q8_0 | 59,99 GB | 4 | 4,0486 |
| BF16 | 112,81 GB | 6 | 4,0516 |
| IQ3_S | 28,43 GB | 1 | 4,2291 |
| IQ3_S-Hybrid | 29,90 GB | 1 | 4,1507 |
| IQ3_S-Selective | 30,95 GB | 1 | 4,1437 |
| IQ2_XS | 25,87 GB | 1 | 4,3863 |
| IQ1_S | 22,21 GB | 1 | 5,2000 |

El autor advierte que las diferencias pequenas de perplejidad no deben tratarse como un ranking de calidad. Tambien reporta que IQ4_XS decodifica aproximadamente un 33% mas rapido que el IQ4_XS publicado de Unbound v1.4 en una comparacion pequena.

## Requisitos de hardware

- VRAM/RAM estimada: IQ1_S 22,21 GB; IQ2_XS 25,87 GB; IQ3_S 28,43 GB; IQ3_S-Hybrid 29,90 GB; IQ3_S-Selective 30,95 GB; IQ4_XS 32,04 GB; Q4_K_M 36,08 GB; Q5_K_M 39,74 GB; Q6_K 51,31 GB; Q8_0 59,99 GB; BF16 112,81 GB. El autor aclara que el tamano de fichero no es el requisito de RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; el repositorio esta orientado a CPU.
- Encaje en GPU de consumo: no disponible. Por tamano, incluso IQ1_S (22,21 GB) supera la VRAM de tarjetas de consumo habituales de 16-24 GB si se carga completo, aunque el caracter MoE con 3B activos podria permitir esquemas de offload no documentados aqui.
- Opciones de despliegue: llama.cpp (requiere una version reciente con soporte de `qwen4exp`), con `llama-cli` para uso interactivo y `--mmproj` para vision. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la mejora relativa del 33% en decodificacion de IQ4_XS frente al IQ4_XS upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF (esta ficha) | 35B-A3B (56,4B en metadatos Hub) | no disponible | Apache 2.0 | GGUF | Optimizado para CPU, IQ4_XS recomendado |
| Qwen4-35B-A3B-Unbound-GGUF (nokeepai, v1.4) | 35B-A3B | no disponible | Apache 2.0 | GGUF | Upstream directo; IQ4_XS ~33% mas lento segun el autor |
| Qwen4-35B-A3B-Unbound (nokeepai, safetensors) | 35B-A3B | no disponible | Apache 2.0 | Safetensors | Pesos originales de alta precision |
| Qwen4-35B-A3B (Qwen) | 35B-A3B | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- Las variantes IQ2_XS e IQ1_S degradan la calidad de forma apreciable: perplejidad 4,3863 y 5,2000 frente a 4,0738 de IQ4_XS; el autor marca IQ1_S como "experimental only: noticeable quality loss".
- Las variantes IQ3_S, IQ3_S-Hybrid e IQ3_S-Selective son experimentales y no estan verificadas en telefonos.
- El autor advierte que las diferencias pequenas de perplejidad entre precisiones no constituyen un ranking de calidad.
- La cuantizacion no es una re-cuantizacion ni un fine-tune adicional, pero si una modificacion de precision mixta sobre el checkpoint Unbound v1.4; los resultados pueden diferir de los del modelo original en safetensors.
- El modelo base es un ajuste de terceros (Unbound de nokeepai) sobre Qwen4-35B-A3B; los sesgos y riesgos de alucinacion del ajuste no estan documentados en la informacion disponible.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del ajuste Unbound antes de uso comercial.
- El repositorio ocupa 536,8 GB y exige descargar todos los shards de una misma carpeta manteniendo los nombres; abrir el shard `00001` en llama.cpp.
- Se requiere una version reciente de llama.cpp con soporte de `qwen4exp`; versiones antiguas no cargaran los tensores.
- La longitud de contexto, los idiomas soportados y el pipeline no estan disponibles, lo que impide evaluar su idoneidad para tareas de contexto largo o multilingues.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se documenta en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rohanpatra/Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF
- Modelo base (Unbound v1.4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pesos originales en safetensors: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- GGUF upstream de Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Proyector de vision BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/resolve/v1.4/mmproj-BF16.gguf
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio de nokeep: https://nokeep.ai
