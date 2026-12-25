# V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF es una cuantizacion en formato GGUF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario V3sr el 22 de diciembre de 2026. Se trata de un modelo hibrido Mamba 2 con arquitectura MoE (Mixture of Experts) de 31,6 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, lo que permite inferencia eficiente en GPUs de consumo y profesionales.

El repositorio ofrece tres variantes cuantizadas (Q5_1-F16p, Q5_1-Q8_0-F16p y Q8_0) disenadas especificamente para encajar en GPUs de 24 GB y 16 GB con cache de expertos. La cuantizacion se ha calibrado con un archivo imatrix derivado de 128 fragmentos de WikiText 2 (65.536 tokens) y se ha validado frente al modelo BF16 original de NVIDIA usando divergencia KL como metrica principal.

La relevancia actual de esta publicacion radica en que proporciona una via practica para ejecutar un modelo MoE hibrido de 31,6B en hardware de consumo mediante llama.cpp o chonk.cpp, con metricas de fidelidad reproducibles (KLD, PPL y acuerdo top-1) y checksums SHA-256 verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba 2 hibrido MoE (nemotron_h_moe) |
| Parametros totales | 31.577.940.288 (aprox. 31,6B) |
| Parametros activos | Aprox. 3B (denominacion A3B) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | Q5_1, Q8_0; proyecciones down en Q8_0 en la variante mixta; Mamba, atencion, expertos compartidos, embeddings y output en F16; routers en FP32 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba 2 (espacios de estado) con mecanismos de atencion y una estructura MoE con 31,6B parametros totales y unos 3B activos por token. Esta combinacion permite mantener una ventana de contexto larga con un coste computacional reducido por token, algo relevante para despliegues en hardware limitado. Los routers permanecen en FP32 para preservar la precision en la seleccion de expertos, mientras que Mamba, modulos de atencion, expertos compartidos, embeddings y capa de salida se mantienen en F16 en las variantes cuantizadas.

La model card de esta cuantizacion no documenta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La parte documentada corresponde al proceso de cuantizacion: se ha usado un archivo imatrix denominado `cascade.im.gguf` generado a partir de 128 fragmentos de WikiText 2 (65.536 tokens), y se ha evaluado frente a NVIDIA BF16 (revision `69f8b672dd1512d2c3025183798d2276ef400c52`) con 8 pruebas de 512 tokens. Las columnas anchas del modelo (2.688 y 1.856) no encajan en bloques Q4_K de 256 elementos, motivo por el que se excluyeron cuantizaciones como Q8_0-MXFP4 (18,66 GiB, KLD 0,113518), que superaban el umbral medio de KLD <= 0,050.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo, segun la nomenclatura MoE del modelo base; no se detallan capacidades especificas en la model card de la cuantizacion.
- Soporte de chat mediante plantilla Jinja (`--jinja` en el lanzamiento de llama-server).
- Capacidad multimodal: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card de la cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card de la cuantizacion.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo de pensamiento (thinking): no documentado.
- Eficiencia derivada de la arquitectura MoE con cache de expertos (`-cmoe`, `--moe-cache-mib`).

## Casos de uso

- Asistente conversacional de contexto largo: con 16.384 tokens de ventana y arquitectura hibrida Mamba/MoE, el modelo puede mantener conversaciones multi-turno extensas con un coste por token reducido, adecuado para atencion al cliente automatizada.
- Generacion de codigo en local para desarrolladores con GPUs de 24 GB: la variante Q5_1-F16p (24,65 GiB) permite ejecutar llama-server con `-ngl 99` y cache de expertos, integrable en flujos de autocompletado o revision de codigo.
- Despliegue en estaciones de trabajo con GPU de 16 GB mediante cache de expertos configurable (`--moe-cache-mib 12288` en una GPU de 24 GB; la configuracion para 16 GB requiere reducir la cache o el contexto).
- Analisis y resumen de documentos tecnicos extensos dentro de la ventana de 16K tokens, usando la variante Q8_0 para mayor fidelidad (KLD 0,017355) cuando el hardware lo permita.
- Investigacion sobre cuantizacion y reproducibilidad: el repositorio incluye checksums SHA-256, metricas KLD/PPL y un archivo `cascade3_receipt.json`, lo que lo hace util para estudios comparativos de cuantizacion de modelos MoE hibridos.
- Evaluacion de modelos MoE hibridos en pipelines de investigacion con llama.cpp o chonk.cpp: permite comparar el comportamiento del modelo cuantizado frente al BF16 de NVIDIA con una metodologia publicada.
- Prototipado de agentes conversacionales en local con soporte de plantilla Jinja, antes de migrar a infraestructura de produccion.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente al BF16 de NVIDIA, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Archivo | Tamano | KLD medio vs BF16 | PPL (base 9,4040) | Acuerdo top-1 |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Q5_1-F16p.gguf | 24,65 GiB | 0,026284 +/- 0,001394 | 9,4568 | 93,48% |
| Nemotron-Labs-Cascade-3-30B-A3B-Q5_1-Q8_0-F16p.gguf | 28,92 GiB | 0,022101 +/- 0,001158 | 9,4694 | 93,63% |
| Nemotron-Labs-Cascade-3-30B-A3B-Q8_0.gguf | 33,20 GiB | 0,017355 +/- 0,001041 | 9,4993 | 94,66% |

Evaluacion: 8 pruebas de 512 tokens contra NVIDIA BF16 (revision `69f8b672dd1512d2c3025183798d2276ef400c52`); umbral medio de KLD <= 0,050. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q5_1-F16p ocupa 24,65 GiB; Q5_1-Q8_0-F16p ocupa 28,92 GiB; Q8_0 ocupa 33,20 GiB. El repositorio completo mide 93,2 GB.
- GPU recomendada: 24 GB para la variante Q5_1-F16p con cache de expertos (`-cmoe --moe-cache-mib 12288`).
- GPU de 16 GB: el tag `16gb-gpu` figura en la model card, pero no se detalla la configuracion concreta; sera necesario reducir el contexto o la cache de expertos respecto a la configuracion de 24 GB.
- GPU de gama profesional (A100, H100): no se documentan configuraciones especificas, pero Q8_0 (33,20 GiB) encajaria en GPUs de 40 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`), chonk.cpp (`chonk_launch.py`) y, presumiblemente, otros clients compatibles con GGUF.
- Configuracion recomendada de lanzamiento (24 GB): `-c 16384 -ngl 99 -cmoe --moe-cache-mib 12288 -fa on -ctk q8_0 -ctv q8_0 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas frente a otros modelos de la misma categoria; las unicas comparaciones son frente al modelo base BF16 de NVIDIA y frente a alternativas de cuantizacion descartadas (por ejemplo, Q8_0-MXFP4 con 18,66 GiB y KLD 0,113518).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no documentado; al ser una cuantizacion de un modelo de lenguaje generalista, persiste el riesgo habitual de generacion de contenido incorrecto.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: la licencia es OpenMDW 1.1 (`license_name: openmdw-1.1`), con enlace a https://openmdw.ai/license/1-1/; es necesario revisar sus terminos antes de uso comercial. La model card del repositorio usa `license: other`.
- Las variantes cuantizadas pierden fidelidad frente al BF16 (KLD entre 0,017 y 0,026); para tareas sensibles a la precision conviene usar la variante Q8_0.
- El modelo base es una publicacion de laboratorio de NVIDIA (Nemotron-Labs-Cascade), por lo que su soporte y mantenimiento a largo plazo no estan garantizados en la model card.
- La configuracion de 16 GB esta etiquetada pero no documentada; el despliegue en dicha VRAM requiere experimentacion propia.
- Faltan resultados de benchmarks de tareas estandar que permitan evaluar el rendimiento en codigo, matematicas o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusiones: https://github.com/V3sr/chonk.cpp/discussions/18
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Contacto del autor: andy@v3sr.ca
