# ScarletKc/ScarletKc-3.0-Flash-GGUF

## Resumen

ScarletKc-3.0-Flash es un modelo conversacional de tipo sparse MoE (mezcla de expertos dispersa) afinado para compania emocional y roleplay, desarrollado por el usuario ScarletKc. Se presenta como una cuantizacion GGUF del modelo base ScarletKc/ScarletKc-3.0-Flash, que a su vez deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored mediante un ajuste fino que, segun la model card, modifica solo el 0,0290 % de los parametros. La arquitectura subyacente es la familia Qwen4 MoE, con 55.518.065.792 parametros totales y un subconjunto activo por token (el sufijo A3B sugiere unos 3.000 millones de parametros activos, aunque el dato exacto no se detalla).

El modelo conserva intactos el codificador de vision, la tabla de embeddings por capa (PLE), el cabezal de prediccion multi-token (MTP) y los 256 expertos enrutados, lo que permite entrada multimodal de imagen y texto. Esta pensado para despliegue local mediante llama.cpp, con variantes cuantizadas calibradas con imatrix y un tamano de repositorio de 543,8 GB que incluye desde Q4_K_S hasta BF16.

Su relevancia actual radica en que ofrece un modelo conversacional multimodal de gran contexto con licencia Apache 2.0, cuantizaciones listas para consumir en GPUs de consumo y soporte de razonamiento configurable en cuatro niveles. La ficha se centra en la version GGUF, que es la publicada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE (familia Qwen4, arquitectura `qwen4moe` en llama.cpp) |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | No disponible con precision (el nombre A3B sugiere ~3 B activos por token) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de despliegue de la model card |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q6_K (calibradas con imatrix), Q8_0, BF16; proyector de vision en F16; cabezal MTP en Q8_0 |
| Idiomas soportados | Ingles, chino y japones (segun metadatos); el corpus de calibracion imatrix es bilingue chino/ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard en Q8_0 y BF16; ficheros mmproj y MTP separados) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos dispersa de la familia Qwen4, con 256 expertos enrutados y una tabla de embeddings por capa (PLE) de 20,5 B de parametros que puede descargarse a RAM de CPU para ahorrar VRAM. Incluye un codificador de vision para entrada de imagen y un cabezal de prediccion multi-token (MTP) que permite decodificacion especulativa. Segun la model card, el afinamiento respecto al modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored modifica solo el 0,0290 % de los parametros, preservando byte a byte los 256 expertos, el codificador de vision, la tabla PLE y el cabezal MTP.

Las cuantizaciones Q4_K_S, Q4_K_M y Q6_K se generaron directamente desde los pesos BF16 fusionados sin perdida (sin doble cuantizacion), manteniendo las capas sensibles `ple_conv1d` en BF16. La calibracion imatrix uso un corpus bilingue de 120 fragmentos con prosa, dialogo, codigo Python y matematicas STEM en chino e ingles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con enfasis en compania emocional y roleplay.
- Razonamiento configurable en cuatro niveles: `off`, `low`, `high` y `xhigh` (modo thinking con etiquetas think).
- Entrada multimodal imagen-texto mediante el proyector de vision F16 (`--mmproj`).
- Decodificacion especulativa nativa mediante el cabezal MTP opcional en Q8_0.
- Soporte multilingue en ingles, chino y japones.
- Compatibilidad con plantilla de chat Qwen4 a traves de `--jinja` en llama.cpp.
- Servidor compatible con API OpenAI mediante `llama-server`.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Companero conversacional local: el modelo esta afinado especificamente para compania emocional y roleplay, con modos de razonamiento que permiten respuestas mas elaboradas o mas directas segun el contexto.
- Roleplay narrativo de larga duracion: con hasta 32.768 tokens de contexto puede mantener personajes y tramas coherentes en sesiones extensas sin perder el hilo.
- Asistente personal con entrada de imagen: gracias al proyector de vision puede describir imagenes, comentar capturas o interpretar documentos escaneados en una conversacion.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (35,52 GB) y la descarga de la tabla PLE a CPU permiten ejecutarlo en GPUs de 24-48 GB con offloading parcial.
- Prototipado de agentes conversacionales multilingues: cubre ingles, chino y japones, util para demos de atencion al cliente o asistentes en esos idiomas.
- Investigacion sobre alineacion y modelos sin censura: al derivar de una variante uncensored, sirve para estudiar comportamiento de modelos conversacionales con pocas restricciones y comparar con alternativas alineadas.
- Generacion de codigo y matematicas en contexto de dialogo: el corpus de calibracion incluye codigo Python y STEM, por lo que puede resolver tareas tecnicas dentro de una conversacion, aunque no es su foco principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base ScarletKc/ScarletKc-3.0-Flash para datos de evaluacion, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_S ~34,21 GB, Q4_K_M ~35,52 GB, Q6_K ~50,60 GB, Q8_0 ~59,08 GB, BF16 ~111,09 GB (mas 0,90 GB del proyector de vision si se usa imagen).
- GPU recomendadas: A100 80 GB o H100 para Q6_K, Q8_0 y BF16 completos; RTX 4090 (24 GB) o A6000 (48 GB) para Q4 con offloading parcial de la tabla PLE y expertos a CPU.
- Cabe en GPU de consumo: si, con Q4_K_S o Q4_K_M y offloading de la tabla PLE (20,5 B) y de los expertos enrutados a RAM mediante `-ot "(per_layer_token_embd\.weight)=CPU"` y `-ot ".ffn_.*_exps.=CPU"`.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible OpenAI y web UI, `llama-cli`); requiere una build reciente con soporte de arquitectura `qwen4moe` y plantilla de chat Qwen4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash (GGUF) | 55,5 B (MoE, ~3 B activos) | 32.768 tokens | Apache 2.0 | GGUF | Afinado para compania emocional y roleplay, multimodal |
| Qwen4-35B-A3B (base de la familia) | ~35 B MoE | No disponible | No disponible | No disponible | Modelo del que deriva la variante uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35 B MoE | No disponible | No disponible | No disponible | Base directa del afinamiento, sin censura |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo afinado para roleplay y compania emocional: puede producir respuestas no adecuadas para entornos profesionales o de atencion al cliente real sin filtros adicionales.
- Deriva de una variante uncensored, por lo que cabe esperar menor rechazo a contenido sensible y mayor riesgo de respuestas inapropiadas.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto practica depende de la configuracion de `llama.cpp`; los ejemplos usan 16.384 y 32.768 tokens, no un maximo declarado oficialmente.
- Cobertura idiomatica limitada a ingles, chino y japones; el castellano no figura entre los idiomas soportados.
- El soporte de tool calling y function calling no esta confirmado en la informacion disponible.
- Requiere builds recientes de llama.cpp con arquitectura `qwen4moe`; versiones antiguas no cargaran el modelo.
- El repositorio ocupa 543,8 GB, lo que exige planificacion de almacenamiento aunque solo se descargue una cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por posibles atribuciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Licencia: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/NOTICE
