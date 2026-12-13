# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un modelo de lenguaje de arquitectura MoE dispersa: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, mediante 256 expertos enrutados con routing top-8 mas un experto compartido denso. Su diseno prioriza el razonamiento, la generacion de codigo agentico y la ejecucion local eficiente.

La arquitectura combina 40 capas hibridas (atencion lineal Gated DeltaNet y atencion completa dispersa QSA en proporcion 3:1) sobre una autopista de hiper-conexion de 4 flujos, lo que reduce el coste computacional frente a un transformer denso equivalente. El modelo integra de forma nativa soporte de tool calling sobre el protocolo MCP de Hanzo (19 herramientas canonicas), identidad sin system prompt y un ajuste de rechazo calibrado (`zen7_align`).

Esta ficha documenta la variante GGUF multi-cuantizacion, publicada con licencia Apache 2.0 y orientada a despliegue local en llama.cpp y en el motor nativo hanzo-engine. El repositorio incluye seis cuantizaciones desde Q2_K hasta Q8_0, ademas de un shard compartido PLE en Q8_0 necesario para la ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con 40 capas hibridas: Gated DeltaNet (atencion lineal) + QSA (atencion completa dispersa) en proporcion 3:1, sobre hiper-conexion de 4 flujos |
| Parametros totales | 35B (dato de safetensors: 20.480.458.752) |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, PLE-Q8_0 (shard compartido), Q4_K_M, Q6_K, Q8_0; tambien MLX 4-bit en repo separado |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors para pesos originales; MLX 4-bit en repo aparte |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa de 35B parametros totales con unos 3B activos por token. Consta de 40 capas hibridas que alternan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en proporcion 3:1, montadas sobre una autopista de hiper-conexion de 4 flujos. El enrutamiento usa 256 expertos con seleccion top-8 mas un experto compartido denso, lo que concentra el coste computacional en una fraccion pequena de los pesos por token.

El modelo incorpora varias innovaciones tecnicas: decodificacion especulativa por difusion de bloques DFlash 2, atencion dispersa latente (LSA) y un mecanismo de bucle recurrente opcional que reejecuta el tramo central (capas 12-27) hasta 3 veces por token, con mezcladores entre pasadas y sesgo de enrutador por pasada. El bucle es experimental: en primeras mediciones (NVFP4, 16 muestras de intervalos de merge y 20 tareas HumanEval+, una semilla) las pasadas 2 y 3 no mostraron diferencias frente a la pasada 1 mas alla del ruido de muestreo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card solo menciona un ajuste de rechazo calibrado (`zen7_align`).

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino y otros idiomas (multilingual).
- Codigo agentico: soporte nativo de tool calling sobre las 19 herramientas MCP canonicas de Hanzo (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecucion con harness minimo Freehand: prompt de runtime de ~165 palabras, timeouts fijados por el modelo, contexto autogestionado y medidor por turno.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineacion de rechazo calibrada que reduce falsos rechazos en tareas tecnicas o de seguridad benignas manteniendo la seguridad ante peticiones daninas.
- Bucle recurrente opcional (passes 1-3) para reejecutar el tramo central del modelo.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede ejecutar tareas multi-paso usando las herramientas MCP nativas (fs, code, exec, git) sin adaptadores externos, lo que simplifica su integracion en entornos de desarrollo y pipelines de CI/CD.
- Automatizacion de tareas de sistema y terminal: con las herramientas exec y workspace, Zen 7 puede orquestar comandos, gestionar ficheros y encadenar acciones dentro de un harness minimo tipo Freehand.
- Agente de investigacion y navegacion: las herramientas fetch, browser y research permiten construir flujos de busqueda y extraccion de informacion con contexto autogestionado por el modelo.
- Despliegue en portatiles y estaciones de trabajo: la cuantizacion Q4_K_M (21,98 GB) y Q2_K (13,46 GB) permiten ejecutar el modelo en hardware de consumo con llama.cpp, adecuado para prototipado y uso personal.
- Servicio de inferencia en GPU con hanzo-engine: el motor nativo con kernels Metal/CUDA/ROCm y decodificacion especulativa DFlash 2 esta pensado para servir el modelo con baja latencia en produccion.
- Atencion al cliente y asistentes conversacionales multilingues: el soporte de en, zh y multilingual lo hace util para conversaciones multi-turno en entornos bilingues, aunque la longitud de contexto no esta documentada.
- Evaluacion de investigacion en arquitecturas hibridas: el modelo sirve como banco de pruebas para estudiar atencion lineal Gated DeltaNet, atencion dispersa QSA y bucles recurrentes frente a transformers densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la medicion interna del bucle recurrente (NVFP4, 16 muestras de intervalos de merge y 20 tareas HumanEval+, una semilla), que no mostro diferencias entre passes 1, 2 y 3 mas alla del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el shard PLE compartido. Q2_K ~13,46 GB; Q3_K_M ~17,39 GB; Q4_K_M ~21,98 GB; Q6_K ~29,53 GB; Q8_0 ~38,22 GB; PLE-Q8_0 ~21,76 GB.
- GPU recomendadas: H100 o A100 para servicio en produccion con hanzo-engine; RTX 4090 (24 GB) para Q4_K_M o Q3_K_M con el shard PLE; GPUs de 16 GB o menos para Q2_K.
- Cabe en GPU de consumo: si, con las cuantizaciones bajas (Q2_K, Q3_K_M, Q4_K_M) en tarjetas de 16-24 GB, teniendo en cuenta el shard PLE adicional.
- Opciones de despliegue: llama.cpp (llama-cli con `--ple`), hanzo-engine (Metal/CUDA/ROCm, MLX 4-bit), y compatibilidad con endpoints segun los tags del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors, MLX 4-bit |
| Modelos MoE de ~30-40B con ~3B activos de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo entrenado principalmente en en y zh, puede tener menor cobertura en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad.
- Longitud de contexto no documentada, lo que dificulta planificar cargas con ventanas largas.
- El bucle recurrente es experimental: no hay estudio de igual computo publicado y las primeras mediciones no muestran mejora; ademas desactiva las graficas de decodificacion CUDA y rechaza la captura de estados ocultos de borrador.
- La ejecucion GGUF requiere el shard PLE compartido ademas del fichero principal, lo que incrementa el requisito de memoria.
- El soporte de herramientas esta orientado al protocolo MCP de Hanzo; su uso fuera de ese ecosistema puede requerir adaptacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes del ecosistema Hanzo referenciados.
- El modelo se presenta como insignia de pesos abiertos, pero no se publican resultados de benchmarks que respalden las afirmaciones de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Pesos originales: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Hanzo Engine: https://github.com/hanzoai/engine
- Repositorio zen7-coder: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPS: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
