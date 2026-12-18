# staccs/gpt-oss-120b-Qwencoin

## Resumen

`staccs/gpt-oss-120b-Qwencoin` es una revision experimental (denominada "open bake" por su autor) del modelo `openai/gpt-oss-120b`, publicada por el usuario `staccs` bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado en MXFP4 (121,5 GiB distribuidos en 22 ficheros safetensors) que, segun la model card, pretende incorporar "circuitos" ejecutables de tipo SHA-256, QWork/1 y Leanify/1 en los pesos del modelo base.

El propio autor reconoce de forma explicita en la model card que el estado del proyecto es "pending bake" y que la mayoria de las comprobaciones de la puerta de calidad (gate) estan pendientes o fallidas: no existe manifiesto de circuitos, no se ha ejecutado una carga completa con `from_pretrained`, no hay ficheros de conformidad SHA-256/Leanify/node y la fila `forward-reads-circuit` figura como "fail". En la practica, el repositorio contiene pesos cuantizados del modelo base `openai/gpt-oss-120b` sin evidencia verificable de que los circuitos declarados esten realmente operativos.

Su relevancia es limitada: se trata de un experimento de investigacion abierto con 928 descargas y 0 likes, sin benchmarks publicados ni resultados de conformidad. Para uso en produccion conviene remitirse al modelo base original `openai/gpt-oss-120b`, que si cuenta con documentacion y evaluaciones oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`model_type: gpt_oss`), familia transformer con mezcla de expertos segun la model card del modelo base; detalles exactos no disponibles en esta ficha |
| Parametros totales | No disponible de forma verificada; el nombre del repositorio indica 120B, pero el recuento de parametros de Hugging Face figura sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (8 bits, segun tags) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mxfp4), 121,5 GiB en 22 ficheros; sin GGUF en el repositorio |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-120b`, de la familia `GptOssForCausalLM`, con `model_type: gpt_oss`. La model card de esta revision no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni sobre innovaciones tecnicas concretas; toda esa informacion deberia consultarse en la ficha oficial de `openai/gpt-oss-120b`.

La contribucion declarada de esta revision es la incorporacion de "circuitos" ejecutables (SHA-256, QWork/1 y Leanify/1) en los pesos, con la intencion de que el modelo emita llamadas `sha256(hex)` y `leanify(fragment)` en el slot nativo de herramientas. Sin embargo, la propia model card indica que la construccion de esos tensores no ha producido ningun tensor ("a construction that produced no tensors is not a bake"), que la fila `forward-reads-circuit` del gate figura como `fail` y que no existe manifiesto `qwencoin-circuits.json`. El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. No consta abliteracion (el estado indicado es "stock base").

## Capacidades

- Generacion de texto en el formato `text-generation` (pipeline declarado).
- Compatibilidad con `transformers` y `vllm` mediante safetensors; no se distribuye GGUF cuantizado en este repositorio.
- Conversacional, segun los tags (`conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling declarado como objetivo del proyecto (slot `openai_tools_jinja`), pero sin evidencia de conformidad en este commit.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada para esta revision.
- Capacidades multilingues: no disponibles.
- Modo "thinking" u otras capacidades especiales: no disponibles.

## Casos de uso

- Evaluacion experimental de tecnicas de "bake" de circuitos en pesos: el repositorio sirve como banco de pruebas para investigadores interesados en insertar computacion verificable (hash, reglas) dentro de modelos transformer, siempre que se complete la puerta de conformidad pendiente.
- Reproduccion de experimentos de cuantizacion MXFP4 sobre `openai/gpt-oss-120b`: util para medir el impacto de MXFP4 en un modelo de ~120B y comparar con el checkpoint original.
- Pruebas de carga con `transformers` y `vllm`: el repositorio declara compatibilidad con ambos, aunque la carga completa con `from_pretrained` no consta ejecutada (`STOCK-LOAD.json` ausente), por lo que el caso de uso realista es precisamente validar esa carga.
- Integracion en pipelines de evaluacion de conformidad: los ficheros de conformidad SHA-256, Leanify y node que el autor tiene pendientes permitirian construir un arnes de pruebas reproducible para verificar integridad de circuitos.
- Estudio de seguridad y trazabilidad de checkpoints comunitarios: el caso documenta como una model card puede declarar propiedades no verificadas; util como ejemplo de auditoria de repositorios de Hugging Face.
- Base para propuestas de PR en el proyecto TensorFold (ROCm, MLX, MPS): la model card menciona PRs abiertos (#4, #5, #6) para cargadores alternativos, aunque ningun token se ha generado aun desde esos checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos MXFP4 ocupan 121,5 GiB (121,8 GiB totales segun la tabla de la model card), por lo que no caben en GPU de 24 GB ni de 36 GB; la propia model card indica "no" para 24 GB, 36 GB y 128 GB Strix Halo.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano de pesos, se requeririan configuraciones multi-GPU de gama alta (por ejemplo, varios aceleradores de 80 GB), aunque no consta confirmacion del autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 36 GB segun la tabla del repositorio.
- Opciones de despliegue: `transformers` y `vllm` con safetensors (declarados). No hay GGUF en el repositorio, por lo que `llama.cpp` u `Ollama` no son aplicables sin conversion previa. TensorFold (ROCm, MLX, MPS) esta "coming" con PRs abiertos y sin generacion de tokens verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/gpt-oss-120b-Qwencoin` | ~120B (sin verificar) | No disponible | Sin benchmarks; gate pendiente/fallido | Apache 2.0 | Hugging Face (928 descargas) |
| `openai/gpt-oss-120b` (modelo base) | ~120B | No disponible en esta ficha | Evaluaciones oficiales del modelo base (consultar ficha) | Apache 2.0 | Hugging Face (oficial) |
| Otras revisiones comunitarias de `gpt-oss-120b` | ~120B | No disponible | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base oficial, que es la referencia natural; no se dispone de datos de benchmarks de esta revision para comparar rendimiento.

## Limitaciones y advertencias

- Estado experimental: la model card declara explicitamente "Bake status: OPEN" y multiples filas del gate en estado `pending` o `fail`; no hay evidencia de que los circuitos declarados esten operativos.
- Sin ficheros de conformidad: `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json` no estan presentes, por lo que las afirmaciones sobre SHA-256, QWork/1 y Leanify/1 no estan verificadas.
- Carga completa no verificada: no existe `STOCK-LOAD.json`; la carga con `from_pretrained` no consta ejecutada.
- Fichero de circuitos sin manifiesto: `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto `qwencoin-circuits.json`.
- Plantilla de chat: la model card indica "none upstream"; la compatibilidad conversacional y de tool calling no esta garantizada.
- Cuantizacion MXFP4: la propia model card advierte que cuantizar tensores de circuitos (potencias de dos, enteros) en formatos de baja precision rompe la exactitud bit a bit; no consta que se haya resuelto.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta revision.
- Sesgos y alucinacion: no documentados en la informacion disponible; al ser una revision del modelo base, heredaria los del modelo original, pero no hay analisis especifico.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la falta de conformidad desaconsejan su uso en produccion.
- El contenido de la model card incluye enlaces promocionales a un sitio externo (`fullstacc.fun`) y referencias a un juego de cartas homonimo en los resultados de busqueda; no son relevantes tecnicamente y no deben considerarse documentacion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/gpt-oss-120b-Qwencoin
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no tecnico): https://fullstacc.fun
- Resultados de busqueda web sobre "STACCS": corresponden a un juego de cartas (BoardGameGeek, STICCY, Amazon) y no guardan relacion con el modelo.
