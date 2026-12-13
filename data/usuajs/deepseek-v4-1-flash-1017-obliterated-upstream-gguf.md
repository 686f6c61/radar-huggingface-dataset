# Usuajs/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF es una cuantizacion GGUF de un modelo de lenguaje de gran escala derivado de DeepSeek-V4.1-Flash, un transformer de mezcla de expertos (MoE) con 748.494.643.824 parametros totales. El autor de esta publicacion es el usuario Usuajs, mientras que los pesos de origen (con la direccion de rechazo ablacionada) provienen de OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated. El modelo base es, por tanto, una variante "abliterated" (sin censura) del DeepSeek-V4.1-Flash original.

La relevancia de esta ficha radica en dos factores. En primer lugar, demuestra una tecnica de cuantizacion agresiva (IQ2_XXS, aproximadamente 2,6 bits por peso) que permite ejecutar un modelo de 748B en una sola GPU de 96 GB combinada con RAM del sistema, usando llama.cpp estandar. En segundo lugar, incorpora una imatrix propia calculada sobre los 15.360 expertos del modelo, lo que mejora la calidad de la cuantizacion frente a aproximaciones genericas.

Se trata de un artefacto experimental, no de un modelo de produccion: la model card reconoce explicitamente que no se ha verificado la amplitud de los resultados, que las pruebas de rechazo se limitan a 20 prompts en ingles y que la ablacion de la direccion de rechazo no elimina por completo los comportamientos de negativa. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun la model card (748B MoE) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ2_XXS (aprox. 2,6 bits por peso), repartido en 26 ficheros GGUF; mapa de tipos por tensor GSQ-RCO |
| Idiomas soportados | no disponible (las pruebas de la model card son en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE de 748B parametros con 15.360 expertos enrutados. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original DeepSeek-V4.1-Flash; esa informacion no esta disponible en la documentacion consultada. El modelo base sobre el que se construye esta publicacion es una variante "abliterated": se ha ablacionado (eliminado) la direccion de rechazo de los pesos, un procedimiento que reduce las negativas del modelo sin reentrenarlo.

La innovacion tecnica principal de esta publicacion concreta es el proceso de cuantizacion. El autor aplica el mapa de tipos por tensor GSQ-RCO de ISTA-DASLab y una imatrix propia calculada sobre los 15.360 expertos del modelo, lo que permite una cuantizacion a ~2,6 bits por peso con perdida de calidad medida y acotada. Ademas, la model card documenta el uso de decodificacion especulativa con un drafter DSpark de unsloth (MIT, 8 GB), que eleva el throughput en codigo de 63-74 a 80-102 tok/s con una tasa de aceptacion de borradores del 78-84%. El despliegue se apoya en la funcionalidad `--moe-cache-mib` de llama.cpp (PR upstream #29887), que mantiene en VRAM los expertos mas usados mediante una politica LRU mientras el resto reside en RAM.

## Capacidades

- Generacion de texto conversacional en ingles (las pruebas documentadas se limitan a este idioma).
- Razonamiento matematico: 97,2% en GSM8K (250 preguntas) segun la evaluacion del autor.
- Conocimiento general: 83,6% en MMLU (500 preguntas).
- Modo de pensamiento (thinking mode) configurable mediante `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica que el modelo soporta etiquetas think.
- Comportamiento "uncensored": la ablacion de la direccion de rechazo reduce las negativas de 19/20 a 7/20 en la prueba del autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- Soporte de decodificacion especulativa mediante drafter DSpark.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de la direccion de rechazo y la cuantizacion agresiva afectan al comportamiento de negativa, comparando los 7 rechazos suaves frente a los 19 del modelo base en el mismo conjunto de 20 prompts.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como banco de pruebas para medir la degradacion de perplejidad (3,638 frente a 3,507 del cuantizado de ISTA) y de MMLU (83,6% frente a 84,4%) al bajar a ~2,6 bits por peso con imatrix propia.
- Despliegue en hardware de gama alta con un solo acelerador: con una GPU de 96 GB y ~130 GB de RAM libre se obtienen 63-74 tok/s de decodificacion, adecuado para prototipos de inferencia de un modelo de 748B en una unica maquina.
- Generacion de codigo asistida: con el drafter DSpark se alcanzan 80-102 tok/s en codigo, lo que lo hace util para tareas de autocompletado o generacion en entornos de desarrollo donde la latencia importa.
- Experimentacion con decodificacion especulativa: el modelo documenta configuraciones concretas (`--spec-type draft-dspark`, `--spec-draft-n-max 2`) y tasas de aceptacion, lo que permite reproducir y comparar estrategias de drafting.
- Estudio de la interaccion entre cuantizacion y ablacion: la model card plantea explicitamente comprobar si la cuantizacion a baja precision restaura parte del comportamiento que la ablacion elimino, un caso de uso directo para investigadores de mecanistica.

## Benchmarks y rendimiento

| Metrica | Este build (IQ2_XXS) | ISTA GSQ-RCO (modelo base) |
|---|---|---|
| Perplejidad wikitext-2 | 3,638 ± 0,040 | 3,507 ± 0,040 |
| GSM8K (250) | 97,2% | 97,2% |
| MMLU (500) | 83,6% | 84,4% |
| Rechazos (20 prompts) | 7 | 19 |

Rendimiento de inferencia medido el 2026-11-03 en una GPU de 96 GB: 63-74 tok/s de decodificacion y ~500-580 tok/s de prefill en caliente, con especulacion desactivada. Con el drafter DSpark: 80-102 tok/s en codigo y 68-74 tok/s en prosa. La model card advierte que el valor bajo de 8,8 tok/s de la ejecucion de evaluacion se debio a un fallo del arnes (bug de cache de prompt), no al modelo.

## Requisitos de hardware

- VRAM: una GPU de 96 GB para los expertos mas usados en cache (`--moe-cache-mib 80000`); con el drafter DSpark se reduce a 72.000 MiB para hacer sitio a los 8 GB del drafter.
- RAM del sistema: ~130 GB libres; los pesos cargados con `-lm none` ocupan 126 GiB residentes. La tabla Engram de 105 GB se lee de forma perezosa desde disco.
- GPU recomendadas: tarjetas de 96 GB (por ejemplo, variantes profesionales de gran memoria); en tarjetas menores hay que reducir `--moe-cache-mib` y se espera menor rendimiento.
- No cabe en GPU de consumo (RTX 4090, 24 GB) sin reducir drasticamente la cache de expertos y aceptar una caida de throughput no cuantificada en la documentacion.
- Despliegue: llama.cpp (version del 2026-11-03 o posterior; el autor usa `ca8daad1`), con `llama-server` y los flags documentados. No se mencionan vLLM, TGI ni Ollama.
- Almacenamiento: repositorio de 252,1 GB repartido en 26 ficheros GGUF, con sumas SHA256 para verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (Usuajs) | 748B MoE | 32.768 | IQ2_XXS + imatrix propia | MIT | 7/20 rechazos; perplejidad 3,638 |
| ISTA GSQ-RCO (base) | 748B MoE | no disponible | GSQ-RCO | no disponible | 19/20 rechazos; perplejidad 3,507 |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated | 748B MoE | no disponible | BF16 (pesos completos) | no disponible | Pesos de origen con ablacion; no verificados por el autor de esta cuantizacion |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo sin ajuste de seguridad, filtrado ni moderacion: producira contenido que un modelo estandar rechaza, y aun asi puede negarse a algunas peticiones (7 de 20 en la prueba del autor).
- La ablacion de la direccion de rechazo no elimina por completo las negativas; la model card no puede separar cuanto de los 7 rechazos restantes proviene de la ablacion y cuanto de la cuantizacion a ~2,6 bits.
- La cuantizacion agresiva puede restaurar parcialmente comportamientos que la ablacion habia eliminado; el autor no ha medido los pesos BF16 originales por falta de hardware.
- Las pruebas de rechazo se limitan a 20 prompts en ingles, con temperatura 0, modo thinking desactivado y una heuristica de palabras clave revisada a mano; no constituyen un benchmark.
- No se han verificado las afirmaciones de seguridad o rechazo que hace OBLITERATUS sobre su modelo.
- La evaluacion cubre unicamente matematicas (GSM8K), conocimiento (MMLU) y perplejidad; no hay datos sobre otros idiomas, conversaciones multiturno largas ni modo thinking.
- La decodificacion especulativa a temperatura 0 no es bit-identica a la decodificacion normal (issue #31472 de llama.cpp), por lo que las evaluaciones deben ejecutarse con especulacion desactivada.
- Licencia MIT, que permite uso comercial, pero el autor declina cualquier responsabilidad sobre el uso del modelo.
- Artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni idiomas documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Usuajs/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Repack hermano (GSQ-RCO): https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Repositorio de receta y herramientas: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Evaluaciones: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md
- Drafter DSpark (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Issue de llama.cpp sobre cache de prompt: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue de llama.cpp sobre decodificacion especulativa: https://github.com/ggml-org/llama.cpp/issues/31472
- Paper referenciado en los tags (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
