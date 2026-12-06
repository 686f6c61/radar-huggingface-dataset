# vishvananda/mtg-oracle-qwen3-4b-checkpoints-20261007

## Resumen

mtg-oracle-qwen3-4b-checkpoints-20261007 es un adaptador QLoRA de investigación publicado por el usuario vishvananda sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador está especializado en la generación de descripciones de diseño de cartas de Magic: The Gathering (MTG Oracle), a partir del dataset vishvananda/mtg-oracle-design-descriptions-v2. No se trata de un modelo completo, sino de un checkpoint intermedio de entrenamiento (epoch 1.2500, step 24718) que requiere descargar el modelo base por separado y cargarlo con Transformers y PEFT.

El autor es explícito: es un checkpoint de revisión de segundo epoch, no una versión final, y no se reclama ninguna precisión sobre el conjunto de test final. Esto lo convierte en un artefacto de investigación útil para reproducir el proceso de ajuste fino, no en un modelo listo para producción. El modelo base Qwen3-4B-Instruct-2507 aporta la arquitectura transformer densa de 4 mil millones de parámetros y la ventana de contexto, mientras que el adaptador añade el conocimiento específico del dominio MTG.

La relevancia actual reside en su carácter de ejemplo reproducible de QLoRA sobre un modelo pequeño de la familia Qwen3, con identidades de datos y código fijadas por commit y una receta documentada en checkpoint.json. El repositorio ocupa 14,5 GB, un tamaño que sugiere la inclusión de múltiples checkpoints o artefactos auxiliares más allá del adaptador en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador QLoRA (PEFT) |
| Parametros totales | 4 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; formatos de inferencia no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros. La receta exacta, incluidas las identidades de datos y codigo, esta documentada en checkpoint.json. El dataset utilizado es vishvananda/mtg-oracle-design-descriptions-v2, fijado al commit 7c1bbca04b4259c15c397c5c6a00af5e143ef21e, y el modelo base se fija a la revision cdbee75f17c01a7cc42f958dc650907174af0554. El snapshot corresponde a la etiqueta epoch2-quarter-train-step-00024718, con un estado de epoch 1.2500.

El autor indica que se debe aplicar el fichero system-prompt.txt y desactivar el modo de razonamiento (thinking) durante la inferencia. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO. El dataset incorpora contenido de cartas de Magic: The Gathering de terceros, con atribucion a Wizards of the Coast, Scryfall y MTGJSON, y conserva su propio DATA_LICENSE.md. No se incluyen obras de arte, estado del optimizador, credenciales ni registros de trabajadores.

## Capacidades

- Generacion de texto especializada en descripciones de diseno de cartas de Magic: The Gathering.
- Ajuste fino mediante QLoRA sobre un modelo instructivo de la familia Qwen3, con capacidad general de instrucciones heredada del base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica desactivar el modo de razonamiento.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: el autor indica explicitamente desactivar las etiquetas think durante la inferencia; no se documentan modos de vision ni audio.

## Casos de uso

- Generacion de descripciones de diseno de cartas MTG: el adaptador se entrena especificamente para producir descripciones de diseno a partir del dataset mtg-oracle-design-descriptions-v2, por lo que es adecuado para prototipar textos de carta dentro de un flujo de diseno.
- Investigacion reproducible de QLoRA: al fijar commits de dataset y modelo base y documentar la receta en checkpoint.json, sirve para reproducir el proceso de ajuste fino y comparar variantes de hiperparametros.
- Evaluacion de checkpoints intermedios: al ser un checkpoint de epoch 1.2500, permite estudiar la evolucion del ajuste fino a lo largo del entrenamiento y detectar sobreajuste temprano.
- Creacion de asistentes de dominio para comunidades de MTG: con el system prompt adecuado y el modo de razonamiento desactivado, puede integrarse en herramientas de consulta sobre diseño de cartas.
- Base para experimentos de destilacion o adaptadores adicionales: el adaptador PEFT puede combinarse o sustituirse en pipelines de investigacion sobre modelos de 4B.
- Prototipado de pipelines de generacion con Transformers y PEFT: sirve como ejemplo funcional de carga de un adaptador QLoRA sobre un modelo instructivo, util para validar infraestructura de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ninguna precision sobre el conjunto de test final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-4B-Instruct-2507 y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el autor indica cargar con Transformers y PEFT, aplicar system-prompt.txt y desactivar el modo de razonamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mtg-oracle-qwen3-4b-checkpoints-20261007 | 4B (base) + adaptador QLoRA | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de dominio MTG | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (epoch 1.2500, step 24718), no un modelo final; el autor no reclama que el entrenamiento o la evaluacion esten completos.
- No se ha publicado ninguna metrica de precision sobre el conjunto de test final.
- El adaptador esta entrenado unicamente en ingles.
- El dataset incluye contenido de cartas de Magic: The Gathering de terceros; es obligatorio conservar DATA_LICENSE.md y la atribucion a Wizards of the Coast, Scryfall y MTGJSON.
- Riesgo de alucinacion en contenidos de dominio no cubiertos por el dataset de entrenamiento; no disponible una evaluacion especifica.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 para el adaptador y el modelo base, pero el contenido de terceros del dataset puede imponer condiciones adicionales para uso comercial.
- Para produccion es necesario descargar el modelo base por separado, fijar la etiqueta o commit correctos y aplicar el system prompt indicado; el modo de razonamiento debe desactivarse.
- El repositorio ocupa 14,5 GB, lo que puede incluir artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/vishvananda/mtg-oracle-qwen3-4b-checkpoints-20261007
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/vishvananda/mtg-oracle-design-descriptions-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
