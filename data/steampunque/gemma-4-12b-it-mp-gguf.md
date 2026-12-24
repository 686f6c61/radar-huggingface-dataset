# steampunque/gemma-4-12B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-12B-it-MP-GGUF` es una cuantizacion GGUF de precision mixta del modelo `google/gemma-4-12B-it`, publicada por el usuario steampunque. El modelo base es un modelo denso de 12B parametros de Google, con entrenamiento mediante RL, capacidad de vision y un esquema de atencion hibrido con sliding window attention (SWA) combinado con capas de atencion completa decimadas. La cuantizacion emplea niveles distintos de bits por capa (mayoritariamente Q4_K y Q5_K, con Q6_K en las ultimas capas y en los tensores de embedding y salida) para equilibrar rendimiento y tamano de archivo.

El artefacto principal ocupa 7.8 GB en el repositorio e incluye un proyector multimodal (mmproj) para procesar imagenes, audio y texto. El autor reporta que el modelo y una cabeza MTP (multi-token prediction) pueden ejecutarse completamente en una GPU con 12 GB de VRAM, y que el esquema de atencion SWA permite manejar contextos de mas de 100k tokens con velocidad de preprocesamiento alta. La licencia declarada es Apache 2.0.

Es relevante para desarrolladores que quieran ejecutar un modelo de 12B con capacidades multimodales y de razonamiento en hardware consumer, con la posibilidad de acelerar la generacion mediante decodificacion especulativa basada en MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida SWA + atencion completa decimada (1 de 6 capas es atencion completa); capas SSM mencionadas en la configuracion de cuantizacion |
| Parametros totales | 12B (segun el nombre del modelo; alcance del recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto muy grande habilitado por SWA; el autor reporta pruebas con prompts de 100k+ tokens (106k en una prueba); no se especifica la longitud maxima oficial |
| Tipos de cuantizacion | GGUF precision mixta por capa: Q4_K (variantes 544, 554, 555, 644, 654, 655, 665, 666), Q5_K (665, 666, 668), Q6_K (886); embedding y output en Q6_K; tensores F16/F32 para capas normales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7.8 GB) + archivo mmproj para proyector multimodal |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parametros entrenado con RL (refuerzo) por Google, segun la model card. La arquitectura de atencion es hibrida: combina sliding window attention con capas de atencion completa decimadas (solo 1 de 6 capas es de atencion completa), lo que reduce el coste de memoria y computo para contextos largos. La configuracion de cuantizacion menciona tambien capas SSM (`"S","ssm"`), lo que sugiere componentes de state space model en la arquitectura. El modelo dispone de una cabeza MTP (multi-token prediction) embebida para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La cuantizacion se realizo con quantizacion GGUF por capa (layer types), usando exclusivamente quants de tipo K para evitar el procesamiento lento de IQ quants en CPU y GPUs antiguas. Las capas se optimizaron para un conjunto curado de prompts de razonamiento y se dimensionaron ligeramente por encima de la eficiencia de bits de Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento en modo RL; el modelo puede omitir el bloque de razonamiento (etiquetas think) y aun asi resolver tareas de razonamiento con eficacia, segun el autor.
- Capacidad multimodal: procesa imagenes, audio y texto mediante el proyector mmproj incluido en el repo, y genera texto.
- Modo thinking opcional: por defecto el modelo emite un bloque de pensamiento vacio; para activar el razonamiento RL se debe incluir el token especial de think al inicio del system prompt.
- Razonamiento multi-paso y correccion propia en prompts largos (el autor muestra una prueba de autocorreccion sobre un prompt de 106k tokens).
- Decodificacion especulativa mediante cabeza MTP embebida, con bloques de borrador fijos (ND) para acelerar la generacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de razonamiento en local: para equipos que necesitan un modelo de 12B con modo thinking opcional en una GPU de 12 GB, usando llama.cpp y activando el token think solo cuando se requiere razonamiento profundo.
- Procesamiento de imagenes y audio en aplicaciones de escritorio: el proyector mmproj permite integrar entrada multimodal en herramientas locales sin depender de APIs externas.
- Analisis de documentos largos: con contextos de 100k+ tokens y atencion SWA, el modelo puede procesar contratos, informes o bases de codigo extensas con velocidad de preprocesamiento alta (~1400 tokens/s en pp a batch 128 en un 4070).
- Generacion de codigo acelerada con MTP: en tareas de baja entropia (codigo), el autor reporta ~3x de aceleracion en generacion con ND=8 y ~153 tokens/s en un 4070, adecuado para autocompletado o generacion en pipelines locales.
- Investigacion sobre cuantizacion de precision mixta: el repositorio documenta la configuracion de capas y los resultados de PPL (13.6 frente a 14.4 de Q4_K_M), util como referencia para reproducir el metodo.
- Evaluacion de decodificacion especulativa MTP: permite comparar el rendimiento de MTP frente a draft convencional en llama.cpp, con datos de precision de borrador y throughput.
- Prototipado de agentes multimodales locales: combinando entrada de imagen/audio y generacion de texto en un solo modelo que cabe en VRAM consumer.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento reportados son de cuantizacion y de inferencia:

| Metrica | Q4_K_M | Q4_E_H (este repo) | Comentario |
|---|---|---|---|
| Tamano (parametros equivalentes) | 7.38e9 | 7.43e9 | Q4_E_H es 0.05B mayor |
| PPL (modificada) | 14.4 | 13.6 | PPL modificada, ver discusion en la model card |

Rendimiento en un 9900K + RTX 4070 (Q4_E_H, sin torre multimodal, con especulador llama.cpp):

| Configuracion | QKV | NKV | SPEC | ND | Precision borrador | gen tps | pp tps (batch 128) |
|---|---|---|---|---|---|---|---|
| goldcoin | F16 | ~204k | NONE | 0 | - | 54 | ~1400 |
| goldcoin | Q8_0 | 256k | - | - | - | 47 | ~1100 |
| goldcoin | F16 | ~204k | MTP | 1 | 0.9 | 84 | - |
| goldcoin | F16 | ~204k | MTP | 2 | 0.8 | 106 | - |
| goldcoin | F16 | ~204k | MTP | 3 | 0.8 | 124 | - |
| goldcoin | F16 | ~204k | MTP | 4 | 0.66 | 124 | - |
| humaneval | - | - | MTP | 8 | 0.6 | 153 | - |

## Requisitos de hardware

- VRAM estimada: el repo pesa 7.8 GB; el autor indica que el modelo y la cabeza MTP pueden ejecutarse completamente descargados en una GPU de 12 GB de VRAM.
- GPU recomendadas: el autor probo en una RTX 4070 (12 GB) junto a un Intel 9900K; no se mencionan A100, H100 ni otras GPUs de datacenter.
- Compatibilidad consumer: si cabe en GPU consumer de 12 GB o mas; no se reportan pruebas en GPUs de 8 GB o 10 GB.
- Opciones de despliegue: llama.cpp (servidor custom con soporte de cabeza MTP); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados (9900K + 4070, Q4_E_H, sin torre multimodal): generacion de 54 tokens/s sin especulacion (F16 KV) y hasta 153 tokens/s con MTP ND=8 en codigo; preprocesamiento de ~1400 tokens/s a batch 128 con KV en F16 y ~1100 tokens/s con KV en Q8_0.
- Contexto KV: NKV de ~204k con F16 y 256k con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steampunque/gemma-4-12B-it-MP-GGUF (Q4_E_H) | 12B (denso) | 100k+ tokens (SWA) | PPL 13.6; 124-153 tps con MTP en 4070 | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base, sin cuantizar) | 12B (denso) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Cuantizacion Q4_K_M del mismo base | 12B (denso) | Igual que el base | PPL 14.4; tamano 7.38e9 | Apache 2.0 | No disponible como repo separado en esta informacion |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parametros no esta verificado; el tamano de 12B procede del nombre del modelo y no debe inferirse de los pesos del repo.
- No hay datos publicados de sesgos, alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La lista de idiomas soportados no esta disponible.
- La cuantizacion de precision mixta es una modificacion del autor; el rendimiento puede diferir del modelo original de Google y no esta avalado oficialmente.
- El modelo depende de un servidor lama.cpp downstream con soporte de cabeza MTP y de un token especial de think para activar el razonamiento RL; sin esas piezas, el comportamiento cambia.
- Las pruebas de rendimiento se hicieron en un unico sistema (9900K + RTX 4070); los numeros de tps pueden variar en otro hardware.
- La licencia Apache 2.0 se declara en el repo de la cuantizacion; debe verificarse la licencia del modelo base `google/gemma-4-12B-it` antes de uso comercial.
- El uso de la decodificacion especulativa MTP con bloques fijos puede degradar la precision del borrador en prompts de alta entropia (precision 0.6-0.66 en ND 4-8).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/gemma-4-12B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Prompt de benchmark de razonamiento (goldcoin): https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de benchmark de codigo (humaneval): https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
- Prompt de prueba de contexto largo: https://thireus.com/REDDIT/Qwen3_Runescape_Massive_Prompt.txt
