# paulccg/Neutrino-2-GGUF

## Resumen

Neutrino-2-GGUF es la conversión independiente a formato GGUF del modelo Neutrino-2 de Fermion Research, publicada por el usuario paulccg. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE) y 26.065.933.824 parámetros totales en sus pesos completos, pensado para ejecutarse con llama.cpp en CPU o con reparto parcial de capas a GPU. La conversión usa cuantización Q5_0 para los expertos, Q8_0 para las matrices de atención y vocabulario, y F32 para los tensores más pequeños.

El modelo base, Neutrino-2, está construido por Fermion Research a partir de Inkling-2-Mini de Thinking Machines Lab. Su arquitectura destaca por almacenar 24 bloques y reutilizar los 12 intermedios tres veces, lo que da lugar a 48 pasadas por la red; este detalle condiciona el reparto de capas entre CPU y GPU. La release ocupa 18,65 GB (17,37 GiB en disco), muy por encima del archivo original de 4,80 GB que Fermion Research distribuye con su propia compresión.

La relevancia de esta conversión reside en que permite ejecutar Neutrino-2 con una versión estándar de llama.cpp (b13638) sin el runtime propietario de Fermion ni su esquema Fermion-KV. No obstante, la licencia Fermion Community License 1.1 impone condiciones comerciales, de registro y de restricción sobre el uso de las salidas para entrenar otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 24 bloques con reutilización de los 12 bloques intermedios tres veces (48 pasadas); sistema emitter/metamistado Inkling2-loop |
| Parametros totales | 26.065.933.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los planes de ajuste del autor cubren de 2K a 128K posiciones |
| Tipos de cuantizacion | Q5_0 (expertos), Q8_0 (atención y vocabulario), F32 (tensores pequeños) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (17,37 GiB en disco; 18,65 GB de archivo) |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo de mezcla de expertos con una variante de bucle que Fermion Research denomina Inkling2-loop. En lugar de apilar 48 bloques independientes, el modelo almacena 24 bloques y reutiliza los 12 intermedios tres veces, ejecutando 48 pasadas. El autor de la conversión lo describe como un sistema emitter/metamistado (emitter swimming in a metastate). Esta reutilización explica por qué `-ngl 24` y `-ngl 25` en un plan para Apple M3 solo colocan 467 MiB de pesos en Metal, mientras que `-ngl 26` eleva esa cifra a 1.164 MiB.

La contribución de paulccg es exclusivamente de conversión: empleó el decodificador de Daniel Oliveira (`convert_neutrino2_to_gguf.py`) y los pesos de servidor de Fermion Research, conservando el tokenizador y la plantilla de chat originales. Los expertos se convirtieron a Q5_0, las matrices de atención y vocabulario a Q8_0 y los tensores menores a F32. No se incluye cabeza especulativa, runtime de Fermion ni Fermion-KV. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en un solo turno; el autor probó `--single-turn` con la plantilla de chat del repositorio original.
- Razonamiento aritmético básico verificable: el ejemplo documentado responde "42" a "What is 17 + 25?" con temperatura 0 y semilla 42.
- Modo de razonamiento (thinking) controlable mediante el indicador `--reasoning off` de llama.cpp; la model card menciona etiquetas think del modelo base.
- Ejecución con llama.cpp estándar (b13638) en CPU Linux y con offload parcial a GPU mediante `llama-fit-params`.
- Servidor compatible con la API de llama.cpp en `127.0.0.1:8080` mediante el script `run.sh --server`.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Ejecución local en CPU Linux: el modelo puede desplegarse con `llama-cli` en un equipo sin GPU usando `-ngl 0 --device none`, con 18.239 MiB estimados por `llama-fit-params` a 2.048 posiciones de contexto. Es adecuado para entornos donde no se dispone de acelerador.
- Reparto CPU/GPU en un servidor con GPU discreta: el planificador `neutrino-fit.pyz` calcula hasta 25 colocaciones de capas con `--n-cpu-moe` y genera un comando listo para copiar. Sirve para equilibrar RAM y VRAM sin sobrepasar la memoria disponible.
- Servicio HTTP local para prototipos: `run.sh --server` expone la API de llama.cpp en 127.0.0.1:8080, lo que permite integrar el modelo en pruebas de aplicaciones conversacionales sin el runtime de Fermion.
- Validación de integridad de una conversión propia: el repositorio incluye `SHA256SUMS`, 704 registros de tensores en `conversion.json` y un `audit.json` de bloques, útiles para auditar conversiones GGUF de modelos MoE con reutilización de capas.
- Evaluación de cuantización Q5_0 frente a pesos originales: la model card advierte de que la recuantización puede afectar a las respuestas, por lo que esta release sirve como referencia para medir la degradación de una cuantización GGUF frente al original comprimido de Fermion.
- Pruebas de parser y chat template en llama.cpp: los archivos `parser.txt`, `direct.json` y `smoke.json` documentan un fallo de respuestas vacías con `--reasoning off` y su resolución añadiendo `--chat-template-kwargs '{"add_generation_prompt":false}'`. Es un caso útil para depurar plantillas de chat en integraciones con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de Fermion corresponden a la release original, no a esta conversión, y que el autor solo realizó comprobaciones de conversión e interfaz de chat: ocho coincidencias exactas en respuestas cortas con `--reasoning off` y `--chat-template-kwargs '{"add_generation_prompt":false}'`, frente a siete respuestas afectadas por un `<|end_message|>` literal con solo `--reasoning off`.

## Requisitos de hardware

- VRAM/RAM: 18.239 MiB estimados por `llama-fit-params` para el modelo, el contexto y los buffers a 2.048 posiciones en modo CPU; el archivo ocupa 17,37 GiB en disco.
- Planes documentados para CPU: `cpu-fit.csv` contiene 63 planes que cubren de 2K a 128K posiciones.
- GPU: no se han probado CUDA ni la calidad a contexto largo, según la model card; no se indican GPU concretas recomendadas.
- Apple Silicon: en un plan probado sobre Apple M3 con b13368, 24 y 25 capas en Metal colocaron 467 MiB de pesos, mientras que 26 capas colocaron 1.164 MiB.
- Traslad a consumer GPU: no se documenta; el autor recomienda para un Mac con 16 GB el archivo de Fermion de 4,84 GB o, alternativamente, el GGUF de 5,2 GB de Daniel Oliveira, que requiere su build parcheada de Vulkan.
- Despliegue: llama.cpp b13638 con `llama-cli` y `llama-server`, más `run.sh --verify` y `run.sh --server`; no se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| paulccg/Neutrino-2-GGUF (Q5_0) | 26.065.933.824 totales | no disponible (planes de 2K a 128K) | GGUF, 18,65 GB | Fermion Community License 1.1 | Requiere llama.cpp b13638; sin cabeza especulativa ni Fermion-KV |
| FermionResearch/Neutrino-2 (archivo de servidor) | Pesos completos de Neutrino-2 | no disponible | Archivo comprimido de Fermion, 4,80 GB | Fermion Community License 1.1 | Usa compresión propietaria y runtime de Fermion |
| FermionResearch/Neutrino-2 (archivo para Mac) | Pesos completos de Neutrino-2 | no disponible | Archivo de Fermion, 4,84 GB | Fermion Community License 1.1 | Recomendado por el autor para Mac con 16 GB |
| GGUF de Daniel Oliveira | Pesos completos de Neutrino-2 | no disponible | GGUF, 5,2 GB | no disponible | Requiere build parcheada de llama.cpp con Vulkan |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 (licencia original del modelo base) | Base sobre la que Fermion Research construyó Neutrino-2 |

## Limitaciones y advertencias

- La cuantización Q5_0/Q8_0 puede degradar la calidad de las respuestas frente a los pesos originales; la model card lo advierte expresamente.
- Con `--reasoning off` en llama.cpp b13638, siete respuestas incluyeron un `<|end_message|>` literal y el streaming quedó vacío; es necesario añadir `--chat-template-kwargs '{"add_generation_prompt":false}'`.
- No se ha probado la calidad a contexto largo ni la ejecución con CUDA; los resultados de Fermion pertenecen a la release original.
- La licencia Fermion Community License 1.1 exige revisar la elegibilidad comercial, el registro y las restricciones sobre usar el modelo o sus salidas para mejorar otros modelos de lenguaje.
- No se documentan idiomas soportados ni número de parámetros activos.
- El memory mapping puede ser muy lento cuando los pesos se expulsan de memoria de forma repetida.
- No hay cabeza especulativa en esta conversión, a diferencia de la versión con runtime de Fermion.

## Enlaces

- https://huggingface.co/paulccg/Neutrino-2-GGUF
- https://huggingface.co/paulccg/Neutrino-2-GGUF/resolve/main/Neutrino-2-Q5_0.gguf
- https://paul-cch.github.io/which-gguf/neutrino-2/
- https://paul-cch.github.io/which-gguf/neutrino-2/#local
- https://github.com/paul-cch/which-gguf/tree/neutrino-fit-v1.0.0/tools/neutrino
- https://github.com/paul-cch/which-gguf/tree/neutrino-fit-v1.0.0/data/neutrino-2
- https://github.com/paul-cch/which-gguf/releases/download/neutrino-fit-v1.0.0/neutrino-fit.pyz
- https://github.com/paul-cch/which-gguf/releases/download/neutrino-fit-v1.0.0/SHA256SUMS
- https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- https://github.com/danslo/neutrino2-vulkan/blob/b2f73316b31148bb974b6c102c0ff1600ea58b9e/convert_neutrino2_to_gguf.py
- https://huggingface.co/FermionResearch/Neutrino-2
- https://huggingface.co/FermionResearch/Neutrino-2#files
- https://huggingface.co/FermionResearch/Neutrino-2/tree/8b242b071c7ff77d34a57c42deb4450d36ce7c27
- https://huggingface.co/thinkingmachines/Inkling-2-Mini
