# Tsotchke-Corporation/Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF

## Resumen

Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF es una cuantizacion GGUF experimental y mixta de un modelo de codigo derivado de Qwen/Qwen3-Coder-30B-A3B-Instruct, pasando antes por la variante abliterated de huihui-ai. Lo publica Tsotchke-Corporation como parte de su archivo GeoRefine, con la etiqueta explicita de "Archive · Uncertified". El artefacto ocupa 17,31 GiB (18.587.950.144 bytes) en formato GGUF v3 con 579 tensores y 47 entradas de metadatos.

Se trata de un modelo MoE (mezcla de expertos) de 30.532.122.624 parametros totales, orientado a generacion de codigo, tareas agenticas y conversacion, con soporte para llama.cpp, LM Studio y Ollama. Su relevancia es limitada pero concreta: permite ejecutar localmente un modelo de codigo de clase 30B en GPU de consumo de 24 GB gracias a la cuantizacion mixta, aunque el propio autor advierte de que no existe certificacion de capacidad, seguridad ni equivalencia con el modelo padre.

La ficha debe leerse con cautela: los datos de arquitectura y entrenamiento disponibles proceden de los metadatos del Hub y de la model card del artefacto GGUF, no de documentacion tecnica completa del modelo original. Todo lo que no aparece explicitamente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_moe`); detalles internos no disponibles |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible en la informacion proporcionada (la nomenclatura A3B del modelo padre sugiere ~3B activos, dato no verificado aqui) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q4_K (85,42% de elementos logicos), Q6_K (11,57%), Q8_0 (2,97%), F32 (0,042%); etiquetada como Q4_K en el nombre del fichero |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (18.587.950.144 bytes, 579 tensores, 47 metadatos, alineacion 32 bytes) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion GGUF de tipo mixto sobre un modelo de arquitectura `qwen3_moe`. La distribucion de tipos de tensor, segun el enum oficial de GGML, es: 241 tensores F32, 192 Q8_0, 129 Q4_K y 17 Q6_K. Por numero de elementos logicos, Q4_K domina con 26.080.968.704 elementos (85,4214%), seguido de Q6_K con 3.532.390.400 (11,5694%), Q8_0 con 905.969.664 (2,9673%) y F32 con 12.793.856 (0,0419%). El nombre del fichero usa Q4_K por ser el tipo cuantizado con mayor cantidad de elementos logicos, aunque Q8_0 es el mas frecuente por numero de tensores.

No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base Qwen3-Coder-30B-A3B-Instruct. La model card del artefacto no describe el entrenamiento del modelo, solo la identidad del artefacto y los limites de evidencia. Consta que el modelo padre inmediato es huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated (revision b84c58d52ac44041774fe9542e1943e4d971b5f4), que a su vez deriva de Qwen/Qwen3-Coder-30B-A3B-Instruct; la variante abliterated implica una modificacion orientada a reducir los rechazos del modelo, pero no se detalla la metodologia aplicada. La cuantizacion se genero con imatrix segun los tags del repositorio.

## Capacidades

- Generacion de codigo y asistencia a la programacion, segun los tags `code`, `coding` y `qwen3-coder`.
- Tareas agenticas y conversacionales, segun los tags `agentic`, `text-generation` y `conversational`.
- Multilingue: el Hub declara en, zh y multilingual.
- Al ser una variante abliterated, el comportamiento esperado es una tasa reducida de rechazos; no existe certificacion que lo cuantifique en este artefacto.
- No se documentan capacidades especificas de tool calling, function calling, modo thinking, vision o audio en la informacion disponible.
- No hay evaluaciones de capacidad publicadas para este artefacto: la model card indica explicitamente que el estado de certificacion es "uncertified" y que las pruebas de comportamiento, SAE y de runtime estan "UNTESTED".

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de 24 GB, lo que permite integrarlo en un IDE o pipeline personal sin depender de APIs externas; la cuantizacion Q4_K reduce el peso a 17,31 GiB.
- Prototipado de agentes de codigo con requisitos bajos de censura: la variante abliterated reduce rechazos en tareas de generacion de codigo de seguridad, pentesting o analisis de vulnerabilidades, aunque su comportamiento no esta certificado.
- Refactorizacion y explicacion de codigo en repositorios locales: puede usarse como asistente conversacional en LM Studio para revisar fragmentos por lotes, siempre que el desarrollador valide las salidas por el riesgo de alucinacion.
- Evaluacion comparativa de cuantizaciones: al ser un GGUF mixto con desglose exacto de tipos de tensor, sirve como referencia para medir el impacto de Q4_K frente a Q6_K en tareas de codigo, dado que el propio autor no ha publicado resultados numericos.
- Generacion de scripts y snippets en entornos sin conectividad: al empaquetarse en un unico fichero GGUF de 17,31 GiB, puede desplegarse en estaciones de trabajo aisladas y verificarse localmente con `verify_artifact.py`.
- Traduccion y asistencia bilingue en/zh en tareas tecnicas: el Hub declara soporte para ingles y chino, adecuado para generar documentacion tecnica en ambos idiomas en equipos con GPU de consumo.
- Investigacion sobre ablacion y alineacion: util como pretexto experimental para comparar el comportamiento de un modelo de codigo abliterated frente al original, aunque el artefacto no aporta certificacion SAE ni de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del artefacto indica que no existe evaluacion de capacidad completa, que no hay certificacion SAE y que los resultados numericos historicos de proxy no constituyen pruebas de capacidad PASS.

| Benchmark | Este modelo | Referencia |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 17,31 GiB, por lo que se necesita al menos ~18-20 GB de VRAM para cargarlo completamente en GPU; con offload parcial a CPU seria viable en tarjetas de 16 GB o inferiores, con latencia mayor.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090/3090 Ti (24 GB), A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB); estas ultimas sobran para esta cuantizacion.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090); no se documenta en la informacion disponible si cabe en GPUs de 16 GB sin offload.
- Opciones de despliegue soportadas segun los tags del Hub: llama.cpp, LM Studio, Ollama y, en general, runtimes GGUF compatibles.
- Latencia y throughput estimados: no disponible; la model card indica que la cualificacion de runtime esta sin probar.
- Herramienta de verificacion: `python3 verify_artifact.py --artifact <ruta>` con buffer de streaming de 8 MiB para comprobar el SHA-256 y el tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF | 30,53B (MoE) | no disponible | GGUF v3 (17,31 GiB) | apache-2.0 | Experimental, no certificado |
| Qwen3-Coder-30B-A3B-Instruct | 30,53B (MoE) | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base oficial |
| Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated | 30,53B (MoE) | no disponible | safetensors | Apache 2.0 | Variante abliterated no oficial |
| Selenite-Qwen3.8-27B-Facet | 27B (no MoE) | no disponible | .glcu (BW16), 20,94 GB | no disponible | Certificado sin perdidas (SAE >= 0,975) |

Los datos de contexto y benchmark de los modelos comparables no aparecen en la informacion proporcionada. La diferencia clave frente a sus padres es el formato: los originales estan en safetensors en precision completa, mientras que este artefacto es una cuantizacion GGUF para ejecucion local, con perdida de precision y sin garantia de equivalencia con el modelo padre.

## Limitaciones y advertencias

- El artefacto se publica como "experimental y uncertified": no hay pruebas de comportamiento, SAE ni de runtime. No se garantiza equivalencia con el modelo padre ni se transfieren notas de capacitacion.
- La cuantizacion es con perdida (Q4_K en el 85% de los elementos); puede degradar el rendimiento en tareas de codigo y razonamiento respecto al modelo en BF16, aunque no hay mediciones publicadas.
- La variante abliterated reduce los rechazos, con riesgos de sesgo y de contenido inapropiado; no hay evaluaciones de seguridad publicadas.
- El modelo siendo de codigo tiene un riesgo importante de alucinacion de APIs, funciones o dependencias; no se recomienda uso en produccion sin validacion humana.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir un valor concreto sin consultar la documentacion del modelo base Qwen3-Coder-30B-A3B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero el autor del artefacto no emite garantia alguna y declara el estado "Archive". Procede revisar tambien la licencia del modelo base en el Hub.
- El nombre del fichero se refiere a Q4_K por mayor cantidad de elementos, pero incluye Q6_K (11,57%), Q8_0 (2,97%) y F32 (0,042%) distribuidos por tensores; el comportamiento real es mixto y puede ser mas cercano a una Q4_K_M que a una Q4_K estandar.
- La model card no detalla la composicion de datos ni los idiomas exactos cubiertos por el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF
- Modelo base inmediato: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Linea Selenite (Clear): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Linea Selenite (Abliterated-Clear): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Linea Selenite (Facet): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Linea Selenite (Abliterated-Facet): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Repositorio de codigo y paper: no disponible en la informacion proporcionada.
