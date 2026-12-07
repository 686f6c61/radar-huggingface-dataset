# ricdomolm/mochi-sft-lora

## Resumen

Mochi SFT LoRA es un conjunto de adaptadores LoRA de ajuste supervisado (SFT) sobre el modelo base Marin-Mochi-535B-A23B, un transformer de mezcla de expertos (MoE) desarrollado por Open Athena. Los adaptadores han sido entrenados por el usuario ricdomolm sobre el checkpoint `step-393491` del modelo base, y se distribuyen junto con una cabeza de predicción multi-token (MTP) que acelera la inferencia. El paquete incluye dos variantes de adaptadores: una entrenada con 6B tokens y otra con 2B tokens adicionales sobre datos distintos (8B en total).

El modelo base es un MoE de 535B parametros totales con 23B parametros activos, orientado a generacion de texto, razonamiento y uso de agentes. Los adaptadores afinan el comportamiento del modelo para tareas de razonamiento y tool calling, e incluyen una plantilla de chat propia, parsers de razonamiento y de llamadas a herramientas para vLLM, y escalas para cache KV en FP8. La relevancia de esta ficha radica en que documenta un flujo de despliegue completo para un modelo MoE de gran tamano con cuantizacion de expertos y decodificacion especulativa, algo poco habitual en el ecosistema abierto.

El repositorio tiene un tamano de 0.8 GB porque en el momento de la consulta solo la cabeza MTP y los ficheros auxiliares estaban subidos; los adaptadores completos (48 GB y 92 GB respectivamente) estaban en proceso de subida. La licencia es OpenMDW 1.1 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (grug_moe) sobre Marin-Mochi |
| Parametros totales | 535B (modelo base) |
| Parametros activos | 23B (modelo base) |
| Longitud de contexto | 132.000 tokens (segun configuracion de servicio `--max-model-len 132000`) |
| Tipos de cuantizacion | NVFP4 (expertos, opcion rapida), MXFP8 (expertos, mas fiel), FP8 (cache KV), BF16 (pesos base y adaptadores) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (adaptadores BF16); checkpoint fusionado en BF16 con nombres y shards del base |

## Arquitectura y entrenamiento

El modelo base Marin-Mochi-535B-A23B es un transformer de mezcla de expertos con 535B parametros totales y 23B activos, identificado en las etiquetas del repositorio como `grug_moe`. La configuracion de servicio de vLLM revela detalles de la arquitectura: atencion unificada con soporte MLA (`unified_mla_attention_with_output`), mezcladores tipo Mamba (`mamba_mixer2`, `mamba_mixer`), convoluciones cortas (`short_conv`) y atencion lineal (`linear_attention`), lo que sugiere una arquitectura hibrida que combina atencion con componentes de estado recurrente. Tambien se observa un mecanismo de atencion denominado `match_xsa_v` y un modulo `grug_moe_short_conv`, propios de esta implementacion.

El entrenamiento de los adaptadores consiste en SFT sobre el dataset `ricdomolm/deepseek-synthetic`. La variante `6b/` se entrena con 6B tokens en BF16 (48 GB de adaptadores) y la variante `6b-plus-2b/` anade 2B tokens sobre datos distintos, totalizando 8B tokens (92 GB). No se especifica en la informacion disponible si hubo RLHF o DPO adicionales. La innovacion tecnica destacable es la cabeza MTP (multi-token prediction), entrenada sobre el modelo de 6B, que actua como modelo borrador para decodificacion especulativa con 3 tokens especulativos y muestreo greedy, sin alterar la distribucion de muestreo final. Los adaptadores incluyen factores por experto y un reescalado que preserva la norma, por lo que no pueden cargarse como LoRA convencional en vLLM o PEFT: deben fusionarse primero con `merge.py` (proceso solo CPU, aproximadamente 40 minutos con 32 CPUs y 240 GB de RAM).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento explicito gestionado por el parser `snowball`.
- Tool calling y function calling nativos, con parser dedicado (`snowball`) y soporte de `--enable-auto-tool-choice` en vLLM.
- Uso como agente en flujos multi-turno, con soporte de cache de prefijos y fijacion de sesion por GPU mediante la cabecera `X-data-parallel-rank`.
- Razonamiento matematico y logico (la prueba de ejemplo del autor es un problema de numeros primos).
- Capacidades multilingues limitadas al ingles, segun el campo `language` de la model card.
- Decodificacion especulativa mediante cabeza MTP opcional, que acelera la generacion sin cambiar la distribucion muestreada.
- Cuantizacion de expertos en linea (NVFP4 o MXFP8) y cache KV en FP8 con escalas precalculadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 132.000 tokens, suficiente para historiales largos o documentacion de producto adjunta. La fijacion de sesion por GPU evita perder la cache de prefijos entre turnos.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `snowball` permiten integrar el modelo en pipelines que invocan herramientas externas (ejecutores de tests, linters, APIs de CI/CD) dentro de un bucle agente.
- Agentes autonomos de investigacion: la combinacion de razonamiento explicito, tool calling y contexto largo permite descomponer tareas complejas en pasos, consultar fuentes externas y sintetizar resultados en una sola sesion.
- Asistencia matematica y analisis cuantitativo: el modelo responde a problemas de razonamiento numerico con traza de razonamiento separada, util para entornos educativos o de validacion donde se requiere auditar el proceso.
- Procesamiento de documentos extensos: con 132.000 tokens de contexto, puede resumir, extraer entidades o responder preguntas sobre contratos, informes tecnicos o bases de codigo de gran tamano.
- Despliegue de alto rendimiento en cluster: con 4x B200, cuantizacion NVFP4 de expertos y decodificacion especulativa MTP, el modelo es adecuado para servicios de inferencia con requisitos de throughput alto y baja latencia, como asistentes integrados en IDE o plataformas de analisis en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para los adaptadores ni para el modelo base.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 ocupa 1.07 TB en disco; el despliegue de referencia usa 4x B200 con paralelismo de datos 4 y paralelismo de expertos, con `--gpu-memory-utilization 0.93` y 160 GiB de memoria host por GPU para el tier de cache KV en CPU.
- GPU recomendadas: 4x NVIDIA B200 como configuracion minima documentada. No se mencionan alternativas con A100, H100 o RTX 4090; el modelo no cabe en GPUs de consumo.
- Cabe en consumer GPU: no. El modelo base requiere 1.07 TB de pesos y el despliegue minimo documentado son 4 aceleradores B200.
- Opciones de despliegue: vLLM con el fork de Marin (PR #146, que incluye #144), con soporte de cuantizacion de expertos, `grugmoe`, MTP y parsers propios. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP con 3 tokens especulativos y muestreo greedy esta disenada para acelerar la generacion, pero no se publican cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de mas de 500B parametros con adaptadores SFT para agentes y razonamiento) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los adaptadores no pueden cargarse como LoRA en vLLM o PEFT: incluyen factores por experto y un reescalado que preserva la norma, y el fork de Marin no soporta LoRA para esta arquitectura. Es obligatorio fusionarlos con `merge.py` antes de servir.
- En el momento de la consulta, los pesos de los adaptadores (`layer-*` en `6b/` y `6b-plus-2b/`) seguian subiendose; el repositorio de 0.8 GB solo contiene la cabeza MTP y los ficheros auxiliares.
- El unico idioma declarado es el ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error en tareas abiertas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales mas alla del fichero LICENSE.
- El despliegue exige hardware muy especifico (4x B200) y un fork de vLLM no estandar, lo que incrementa el coste operativo y el riesgo de incompatibilidades.
- El uso de cuantizacion NVFP4 en expertos es la opcion rapida pero se aleja de los pesos entrenados; MXFP8 es mas fiel pero deja menos espacio para cache KV y reduce el numero de secuencias concurrentes (de 64 a 16).
- En agentes multi-turno, si no se fija la sesion a una GPU con la cabecera `X-data-parallel-rank`, se pierde la cache de prefijos entre turnos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ricdomolm/mochi-sft-lora
- Modelo base: https://huggingface.co/open-athena/Marin-Mochi-535B-A23B
- Dataset de entrenamiento: https://huggingface.co/datasets/ricdomolm/deepseek-synthetic
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Pull request #146 (cabeza MTP): https://github.com/marin-community/vllm/pull/146
- Pull request #144 (cuantizacion de expertos y opciones grugmoe): https://github.com/marin-community/vllm/pull/144
- Pull request #145 (fijacion de sesion en servidor): https://github.com/marin-community/vllm/pull/145
