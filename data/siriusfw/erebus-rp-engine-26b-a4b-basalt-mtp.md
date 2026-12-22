# SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP

## Resumen

Erebus-RP-Engine-26B-A4B-Basalt-MTP es un modelo de lenguaje especializado en escritura creativa y roleplay, publicado por el usuario SiriusFW en Hugging Face. Se trata de un merge derivado de Naphula/Erebus-RP-Engine-26B-A4B, al que se le ha incorporado el modulo MTP (multi-token prediction) de google/gemma-4-26B-A4B-it-assistant, una arquitectura de tipo Gemma 4 con mezcla de expertos (MoE) de 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token.

El modelo esta orientado a generacion de ficcion, narrativa interactiva, romance, terror, ciencia ficcion y roleplay sin censura, con etiquetas que destacan escritura vivida, generacion de tramas y sub-tramas, y continuacion de escenas. Su relevancia practica reside en que ofrece una variante cuantizada en formato Basalt (pesos densos en 8 bits y expertos en NVFP4/MXFP8) que permite ejecutar un MoE de 26B en GPUs de consumo como una RTX 5060 Ti de 16 GB con contexto de 64k, segun el autor.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay informacion sobre resultados de benchmarks, datos de entrenamiento ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), con modulo MTP |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | 4B (A4B, segun el nombre del modelo) |
| Longitud de contexto | 64k (reportado por el autor en su prueba de inferencia) |
| Tipos de cuantizacion | Dense 8 bits; expertos 4 bits (NVFP4) y 8 bits (MXFP8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (libreria `basalt`); tamano del repo 45.9 GB |

## Arquitectura y entrenamiento

El modelo es un merge experimental realizado con mergekit y mergekit-exp, segun las etiquetas de la model card. Combina dos modelos base: Naphula/Erebus-RP-Engine-26B-A4B (un modelo de roleplay de la familia Gemma 4 con arquitectura MoE) y google/gemma-4-26B-A4B-it-assistant, del que toma el modulo MTP (multi-token prediction), una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion.

La arquitectura subyacente es un transformer con mezcla de expertos de 26B parametros totales y 4B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Las etiquetas indican que el modelo es "uncensored" y que procede de un linaje de merges orientados a escritura creativa, pero no se detallan los datos concretos de ajuste.

## Capacidades

- Generacion de texto creativo en ingles: ficcion, narrativa, romance, terror, suspense, ciencia ficcion y escritura oscura.
- Roleplay conversacional multi-turno y continuacion de escenas.
- Generacion de tramas y sub-tramas argumentales.
- Escritura vivida y descriptiva ("vivid prosing", "vivid writing").
- Estilo sin censura, con lenguaje sobradero permitido ("uncensored", "swearing").
- Decodificacion especulativa mediante el modulo MTP heredado de Gemma 4 Assistant.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun el campo `language`.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Plataformas de roleplay interactivo: el modelo puede mantener conversaciones multi-turno con personajes persistentes gracias a su ventana de contexto de 64k, lo que permite conservar el historial extenso de una sesion sin truncar la memoria del personaje.
- Generacion de novelas y relatos por capitulos: su especializacion en "story generation" y "scene continue" lo hace adecuado para asistir a autores en la escritura de ficcion larga, manteniendo coherencia argumental a lo largo de miles de tokens.
- Motores de ficcion interactiva y juegos de texto: puede generar tramas y sub-tramas dinamicas en funcion de las decisiones del jugador, aprovechando las etiquetas de "plot generation" y "sub-plot generation".
- Escritura de contenido de terror y suspense: el modelo esta etiquetado para "horror", "dark writing" y "suspense", por lo que encaja en proyectos de ficcion oscura o narrativa de genero.
- Prototipado de personajes y dialogos para guiones: sirve para generar conversaciones verosimiles entre personajes en fase de preproduccion, con estilo vivido y sin restricciones de contenido.
- Despliegue local en GPU de consumo: al estar cuantizado en Basalt (dense 8 bits, expertos NVFP4/MXFP8), permite ejecutar un MoE de 26B en una RTX 5060 Ti de 16 GB con contexto de 64k y unos 60 tokens por segundo, segun el autor, lo que facilita entornos de escritura privados sin depender de la nube.
- Fine-tuning o merges derivados: al publicarse bajo Apache 2.0 y en formato Basalt, puede servir como base para nuevos merges o ajustes orientados a generos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento reportada por el autor es una prueba de inferencia en una RTX 5060 Ti de 16 GB con cuantizacion MXFP8 y contexto de 64k, que alcanza aproximadamente 60 tokens por segundo. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad creativa.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45.9 GB en su conjunto, pero la variante cuantizada en Basalt (dense 8 bits, expertos NVFP4/MXFP8) esta pensada para caber en 16 GB de VRAM, segun la prueba del autor.
- GPU recomendadas: RTX 5060 Ti de 16 GB (verificada por el autor); no se dispone de datos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, al menos en una RTX 5060 Ti de 16 GB con cuantizacion MXFP8 y contexto de 64k.
- Opciones de despliegue: libreria `basalt` (indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 60 tokens por segundo en RTX 5060 Ti de 16 GB con MXFP8 y 64k de contexto, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP | 26B totales / 4B activos (MoE) | 64k (reportado) | Apache 2.0 | Merge con MTP de Gemma 4 Assistant, cuantizado en Basalt |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B totales / 4B activos (MoE) | no disponible | no disponible | Modelo base del merge, orientado a roleplay |
| google/gemma-4-26B-A4B-it-assistant | 26B totales / 4B activos (MoE) | no disponible | no disponible | Modelo base del que se toma el modulo MTP |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modelo esta etiquetado como "uncensored" y permite lenguaje sobradero, lo que puede producir contenido inapropiado en entornos no controlados.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion en tareas factuales; al estar orientado a ficcion, su fiabilidad en tareas de conocimiento es incierta.
- Es un merge experimental (mergekit-exp) sin datos de entrenamiento ni evaluaciones independientes; el rendimiento real puede variar respecto a los modelos base.
- La licencia Apache 2.0 permite uso comercial, pero el linaje de merges y los modelos base pueden tener condiciones adicionales no detalladas en la model card.
- El formato Basalt y la cuantizacion NVFP4/MXFP8 requieren hardware y librerias especificas; la compatibilidad con otros runners no esta documentada.
- El contexto de 64k es una cifra reportada por el autor en una prueba concreta, no una especificacion oficial verificada.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP
- Modelo base (Erebus RP Engine): https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Modelo base (Gemma 4 Assistant): https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
