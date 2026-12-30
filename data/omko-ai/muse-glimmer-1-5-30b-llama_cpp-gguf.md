# omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF

## Resumen

Muse-Glimmer-1.5-30B-llama_cpp-GGUF es la coleccion de builds cuantizados en formato GGUF que el usuario omko-ai publica para el modelo base meta-models/Muse-Glimmer-1.5-30B, un transformer denso de aproximadamente 30.000 millones de parametros disenado para trabajo agentico y generacion de codigo en local. El repositorio agrupa variantes de 2, 3, 5 y 8 bits (IQ2_XXS, IQ2_S, IQ3_XXS, Q5_K_M, Q6_K_L, Q8_0, entre otras) pensadas para ejecutarse con llama.cpp en GPU de 12, 16, 24, 32 y 48 GB de VRAM.

La relevancia de esta publicacion no esta solo en el modelo, sino en la metodologia de evaluacion que documenta el autor: cada build se compara con catorce checkpoints publicos equivalentes midiendo porcentaje de coincidencia del token mas probable (same top token) y divergencia KL media (mean KLD) frente al modelo original. Segun los datos de la model card de estos builds, Omko IQ2_XXS ocupa 8,25 GB y obtiene un 83,9 % de coincidencia y 0,2447 de KLD, mientras que Omko Q8_0 ocupa 26,19 GB con 98,7 % y 0,0016, lo que permite elegir el nivel de compresion en funcion de la VRAM disponible.

El modelo base esta orientado a tareas de codigo, terminal y flujos agenticos, y los builds estan preparados para convivir en memoria con una ventana de 32k tokens, un modelo draft para decodificacion especulativa y, a partir de 16 GB, un codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k tokens citados en las tablas de la model card |
| Tipos de cuantizacion | 2-bit (IQ2_XXS, IQ2_S, IQ2_M), 3-bit (IQ3_XXS, IQ3_S), 5-bit (Q5_K_M), 6-bit (Q6_K_L), 8-bit (Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | OOML (campo license: other, license_name: ooml) |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 27,85 mil millones de parametros (etiquetado comercialmente como 30B) orientado a uso local en tareas de codigo y agentes. La model card de los builds no detalla la arquitectura interna mas alla de describirlo como denso, ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. No hay informacion disponible sobre innovaciones como attention lineal o mecanismos hibridos SSM en la documentacion consultada.

Lo que si documenta el autor de los GGUF es el proceso de cuantizacion y su verificacion: cada build se evalua frente al checkpoint original mediante dos metricas, la tasa de coincidencia en el token mas probable y la divergencia KL media, comparando los resultados con builds de terceros (magnitudedev, AtomicChat, bartowski, unsloth, ggml-org, superbolt-labs). Las mediciones se realizan con un contexto de 32k tokens, un draft model para decodificacion especulativa y, en configuraciones de 16 GB en adelante, un codificador de vision, por lo que los tamanos reportados incluyen ese margen de memoria.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Programacion y trabajo en terminal: la model card presenta la variante de 16 GB con una evaluacion especifica de tareas de codigo y terminal resueltas al primer intento.
- Uso agentico y razonamiento en varios pasos, segun el posicionamiento del modelo base.
- Integracion con llama.cpp mediante endpoint compatible (etiqueta endpoints_compatible).
- Decodificacion especulativa con modelo draft, soportada por el runtime y considerada en las mediciones de memoria.
- Capacidad multimodal parcial: los builds de 16 GB o mas reservan espacio para un codificador de vision, aunque la model card lo marca como "text only" en algunas tablas.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no documentado de forma explicita en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con un build Q5_K_M de 18,19 GB cabe en una GPU de 24 GB y ofrece un 96,7 % de coincidencia con el modelo original, adecuado para autocompletado y refactorizacion sin subir codigo a la nube.
- Agente de terminal autonomo: el modelo esta orientado a tareas de terminal y agenticas; combinado con llama.cpp y decodificacion especulativa puede ejecutar bucles de varias iteraciones sobre comandos y ficheros locales.
- Despliegue en portatil con GPU de 12 GB: el build IQ2_XXS de 8,25 GB deja margen para 32k de contexto al coste de un 83,9 % de coincidencia con el original, util para prototipos y demostraciones sin infraestructura.
- Servidor interno con GPU de 32 GB o A100/H100: el build Q8_0 de 26,19 GB alcanza un 98,7 % de coincidencia y 0,0016 de KLD, practicamente indistinguible del modelo sin cuantizar, para analisis de codigo y revision de PRs.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia metodologica para medicion de degradacion (same top token y KLD) al elegir un nivel de compresion para un hardware concreto.
- Integracion en pipelines de CI/CD text-only: los builds IQ3_XXS de 12,09 y 13,08 GB permiten ejecutar revisiones de codigo o generacion de tests en runners de 16 GB sin codificador de vision.
- Tareas conversacionales con contexto largo: la ventana de 32k tokens soporta resumenes y conversaciones multi-turno sobre documentos extensos en local.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Lo que si publica son metricas de fidelidad de la cuantizacion frente al modelo original.

| GPU objetivo | Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|---|
| 12 GB | Omko IQ2_XXS | 8,25 | 83,9 % | 0,2447 |
| 12 GB | bartowski IQ2_XXS | 8,92 | 74,4 % | 0,5653 |
| 16 GB | Omko IQ2_S | 10,65 | 90,4 % | 0,0940 |
| 16 GB | bartowski IQ2_M | 10,66 | 82,7 % | 0,2692 |
| 16 GB | unsloth UD-IQ2_XXS | 10,74 | 88,4 % | 0,1294 |
| 24 GB | Omko Q5_K_M | 18,19 | 96,7 % | 0,0094 |
| 24 GB | bartowski Q4_K_L | 18,30 | 95,1 % | 0,0198 |
| 24 GB | ggml-org Q4_K_M | 19,25 | 94,3 % | 0,0262 |
| 32 GB | Omko Q8_0 | 26,19 | 98,7 % | 0,0016 |
| 32 GB | bartowski Q6_K_L | 24,07 | 98,2 % | 0,0028 |
| 48 GB | Omko Q8_0 | 34,96 | 99,2 % | 0,0008 |
| 48 GB | unsloth Q8_0 | 29,61 | 98,9 % | 0,0015 |

Las tablas del autor citan tambien comparativas de builds de magnitudedev, AtomicChat, unsloth y superbolt-labs, y una seccion de tareas de codigo y terminal en GPU de 16 GB cuyo desglose numerico no esta completo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun build: 8,25 GB (IQ2_XXS), 10,65 GB (IQ2_S), 12,09 y 13,08 GB (IQ3_XXS), 18,19 GB (Q5_K_M), 26,19 GB (Q8_0), hasta 34,96 GB en la variante Q8_0 mas grande.
- Los tamanos citados incluyen espacio para un contexto de 32k tokens, un draft model de decodificacion especulativa y, desde 16 GB, un codificador de vision.
- GPU recomendadas por tramo: 12 GB para IQ2_XXS (por ejemplo RTX 3060 de 12 GB o similares); 16 GB para IQ2_S o IQ3_XXS; 24 GB para Q5_K_M (RTX 4090 o A10G); 32 GB para Q8_0; 48 GB o mas para la variante Q8_0 de 35 GB (A40, A6000, L40).
- Cabe en GPUs consumer de 12, 16, 24 y 32 GB con los builds correspondientes; en configuraciones de 12 GB solo con cuantizacion de 2 bits.
- Opciones de despliegue: llama.cpp como runtime principal; la etiqueta endpoints_compatible sugiere compatibilidad con servidores de endpoint OpenAI-style montados sobre llama.cpp. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko Muse-Glimmer-1.5-30B GGUF | 27,85B (denso) | 32k | Same top token y KLD por build (ver tabla de benchmarks) | OOML | Hugging Face, llama.cpp |
| Matehminedev IQ2_XXS de Muse-Glimmer-1.5-30B | 27,85B (denso) | 32k | 81,8 % same top token, 0,3016 KLD (12 GB) | Segun su repo | Hugging Face |
| AtomicChat RCO IQ2_XXS_RM | 27,85B (denso) | 32k | 81,6 % same top token, 0,2992 KLD (12 GB) | Segun su repo | Hugging Face |
| Bartowski IQ2_XXS | 27,85B (denso) | 32k | 74,4 % same top token, 0,5653 KLD (12 GB) | Segun su repo | Hugging Face |
| Unsloth UD-IQ2_XXS | 27,85B (denso) | 32k | 88,4 % same top token, 0,1294 KLD (16 GB) | Segun su repo | Hugging Face |

Todos los comparables son cuantizaciones del mismo modelo base, por lo que la diferencia se limita a tamano, fidelidad y eficiencia de memoria. No hay datos en la informacion disponible sobre modelos de otros autores con arquitecturas o parametros comparables.

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits reducen el espacio en disco pero degradan la fidelidad: IQ2_XXS mantiene un 83,9 % de coincidencia con el modelo original y un KLD de 0,2447, lejos del 98,7 % del Q8_0; no son intercambiables en tareas sensibles.
- Los tamanos reportados asumen un setup concreto (32k de contexto, draft model y posible codificador de vision); sin esos componentes el margen de memoria disponible es mayor, pero la configuracion de referencia puede no caber en GPUs al limite si se anaden otras cargas.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; hay que asumir los riesgos habituales de un modelo de texto generativo.
- La licencia OOML es una licencia personalizada ("other" en el Hub): es necesario revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion.
- El modelo base es meta-models/Muse-Glimmer-1.5-30B, dependiente de sus propios terminos; los builds heredan las restricciones del original.
- La model card no documenta tool calling ni function calling de forma explicita, por lo que las integraciones agenticas deben validarse antes de pasar a produccion.
- No se dispone de datos de latencia o throughput; el rendimiento real dependera de la GPU, del backend y de si se activa decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en metadatos)
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OOML: fichero LICENSE dentro del repositorio
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
