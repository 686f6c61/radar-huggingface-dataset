# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-2bit es una cuantizacion de 2 bits del modelo Qwen/Qwen3.6-35B-A3B de Alibaba, publicada por el desarrollador independiente NetProjects (Paris Michalas) para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representacion propia de un modelo de 35B.

La innovacion principal de esta build es LayerFit, una tecnica de cuantizacion de precision mixta que asigna bits de forma no uniforme por capa: mide primero la degradacion de cada componente (expertos enrutados, experto compartido, bloques de atencion lineal y atencion, embeddings y cabeza de salida) y despues distribuye un presupuesto fijo de tamano donde mas ayuda. El resultado es un artefacto de 10,3 GB que, segun el autor, supera a una mezcla uniforme de 2 bits del mismo tamano en acuerdo top-1 con bf16 (75,0 % frente a 73,9 %) y reduce el error KL (0,4004 frente a 0,4515).

Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de 262K tokens en un Mac de 16 GB de memoria unificada, algo inalcanzable con cuantizaciones convencionales del mismo modelo. La build es solo texto (se elimina la torre de vision) y mantiene el enrutador y la compuerta del experto compartido en bf16 para preservar la calidad del enrutamiento. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), con atencion lineal y atencion estandar, cuantizado en precision mixta LayerFit |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2 bits con precision mixta por capa (expertos, experto compartido, atencion, embeddings y cabeza de salida con bits distintos); enrutador y compuerta del experto compartido en bf16 |
| Idiomas soportados | No disponible (la model card no detalla la lista; el modelo base Qwen3.6 es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |
| Tamano del repositorio | 10,3 GB |
| Modalidad | Solo texto (torre de vision eliminada) |
| Modo thinking | Activado por defecto; desactivable con `enable_thinking: false` |
| Descargas | 704 |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: combina bloques de atencion lineal con bloques de atencion completa, lo que reduce el coste de atencion en contextos largos y permite sostener una ventana de 262K tokens. Con 34,66B de parametros totales y unos 3B activos por token, el modelo sigue un esquema de enrutamiento disperso en el que solo una fraccion de los expertos se evalua en cada paso. La model card de esta build no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la card oficial del modelo base.

La innovacion tecnica de esta publicacion es LayerFit. En lugar de aplicar una cuantizacion uniforme, el autor mide la sensibilidad de cada subcomponente del modelo a la reduccion de bits y resuelve una asignacion de precision bajo un presupuesto fijo de 10,3 GB. La receta exacta se publica en `layerfit-recipe.json`. El enrutador y la compuerta del experto compartido se mantienen en bf16, decision critica porque un enrutamiento degradado afecta a todos los tokens. El harness de evaluacion del autor usa 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, llamadas a herramientas y matematicas, comparando contra una conversion bf16 propia del modelo base en MLX. No se documenta en la informacion disponible ningun proceso de entrenamiento adicional: es una cuantizacion post-entrenamiento, no un fine-tuning.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modo thinking activado por defecto.
- Razonamiento multi-paso mediante cadenas de pensamiento (etiquetas think gestionadas por la plantilla de chat).
- Generacion de codigo: el autor confirma en su prueba de humo que el modelo "responde y escribe codigo".
- Matematicas: el autor reporta 18/20 en GSM8K-20 con thinking desactivado.
- Soporte de llamadas a herramientas (tool calls), incluido en el conjunto de evaluacion del harness de LayerFit.
- Capacidades multilingues heredadas del modelo base (la build no documenta la lista concreta de idiomas).
- Contexto largo de hasta 262K tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Sin vision: la torre de vision se ha eliminado deliberadamente en esta build.
- Compatible con mlx-lm estandar y con LM Studio (segun los tags del repositorio).

## Casos de uso

- Asistente de codigo local en Mac: con 10,3 GB en disco y carga en mlx-lm, se puede integrar en editores o terminales de un MacBook de 16 GB para autocompletado, explicacion de codigo y generacion de tests, sin depender de la nube.
- Analisis de documentos largos: la ventana de 262K tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada, algo inviable en modelos de contexto corto que caben en la misma memoria.
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias al contexto de 262K y al modo thinking, que mejora la coherencia en consultas complejas.
- Agentes con tool calling en local: el soporte de llamadas a herramientas y el razonamiento multi-paso permiten construir agentes que consulten APIs, ejecuten comandos o consulten bases de datos desde un portatil Apple Silicon.
- Prototipado e investigacion sin GPU dedicada: investigadores que trabajan en Mac pueden evaluar un MoE de 35B con calidad cercana a bf16 (75 % de acuerdo top-1) sin acceso a A100 o H100.
- Procesamiento por lotes de texto en estaciones de trabajo Mac: clasificacion, resumen y extraccion de informacion sobre corpus grandes, aprovechando la eficiencia del enrutamiento disperso (3B activos) para mantener el throughput.
- Educacion y demostraciones offline: despliegue en entornos sin conectividad o con requisitos de privacidad, donde enviar datos a la nube no es aceptable.

## Benchmarks y rendimiento

Los unicos datos publicados son los del harness propio del autor, que compara esta build con una mezcla uniforme de 2 bits del mismo tamano. No son benchmarks estandar de la comunidad y no se comparan con el modelo base en tareas como MMLU o HumanEval.

| Metrica | Mezcla uniforme 2-bit | LayerFit 2-bit (esta build) |
|---|---|---|
| Pesos del modelo de lenguaje | 10,3 GB | 10,3 GB |
| Acuerdo top-1 con bf16 | 73,9 % | 75,0 % |
| Error KL frente a bf16 | 0,4515 | 0,4004 |
| GSM8K-20 (thinking off) | No disponible | 18/20 |

El harness emplea 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, contra una conversion bf16 propia del modelo base en MLX. Medicion realizada en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,3 GB de pesos; con overhead de MLX y cache KV para prompts largos, el autor indica que encaja en un Mac de 16 GB en modo "stretch".
- Memoria recomendada: 16 GB como minimo (ajustado), 24 GB o mas para margen comodo con contexto largo.
- GPU: Apple Silicon exclusivamente (M1, M2, M3, M4, M5 en sus variantes Pro, Max y Ultra). No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPUs discretas.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), LM Studio segun los tags del repositorio. No compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX de este artefacto.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=<75% de la RAM en MB>` para permitir que la GPU use mas memoria, con efecto hasta el reinicio.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica la maquina de medida (MacBook Pro M5 Max) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LayerFit-MLX-2bit (esta build) | 34,66B totales, ~3B activos | 262K | 2 bits precision mixta, 10,3 GB | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit | 34,66B totales, ~3B activos | 262K | 2,5 bits, 13,7 GB | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.6-35B-A3B-LayerFit-MLX-4bit | 34,66B totales, ~3B activos | 262K | 4 bits, 21,6 GB | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B totales, ~3B activos | 262K | bf16 (referencia) | Apache-2.0 | Multiples (incluye vision) |

Las builds de 2,5 y 4 bits del mismo autor ofrecen mayor fidelidad al modelo base a cambio de mas memoria; la de 2 bits es la unica que encaja en un Mac de 16 GB. El modelo base en bf16 requiere mucha mas memoria y conserva la torre de vision que esta build elimina. No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion agresiva de 2 bits: aunque LayerFit mejora sobre la mezcla uniforme, el acuerdo top-1 con bf16 es del 75 %, lo que implica una degradacion medible frente al modelo original en tareas sensibles.
- Solo texto: la torre de vision se ha eliminado, por lo que no puede procesar imagenes.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU con otros runtimes; el formato MLX no es portable a vLLM, llama.cpp u Ollama.
- Memoria muy ajustada en 16 GB: el propio autor lo califica de "stretch" y recomienda cerrar aplicaciones y ajustar el limite de memoria del GPU; los prompts largos pueden provocar presion de memoria.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion de baja precision.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.6, no evaluados en esta build.
- Idiomas: la model card no especifica la lista soportada; el harness de evaluacion incluye "otros idiomas" sin detallar cuales.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la receta esta publicada en `layerfit-recipe.json`, pero la tecnica puede estar sujeta a condiciones adicionales de uso.
- No hay benchmarks estandar de la comunidad (MMLU, HumanEval) para esta build; las cifras del autor provienen de un harness propio con 32 pasajes y no son directamente comparables con resultados publicados de otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
