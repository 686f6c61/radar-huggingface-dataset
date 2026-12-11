# NeuroSyndicateai/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una distribución cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. El modelo original declara 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamaño. NeuroSyndicateai publica esta variante empaquetada en formato propietario Strata, orientada a ejecución local en hardware de consumo.

La aportación de esta ficha no es un modelo nuevo, sino una reempaquetación en tres «packs» de cuantización (Compact, Balanced y Ultra) que se diferencian en tamaño y fidelidad respecto al original en BF16. Según la model card, los tres caben en una GPU de 6 GB de VRAM (o un Mac con 16 GB de memoria unificada), leyendo el resto de pesos desde RAM o disco. Es relevante para desarrolladores que quieran probar un MoE de 35B en un PC de gama media sin infraestructura de servidor.

Conviene señalar que el repositorio declara 20.480.395.008 parámetros en safetensors, cifra que no coincide con los «35B» del nombre ni con los «3B activos» mencionados en la model card. Esta discrepancia no se explica en la información disponible y debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según model card; detalles de capas y atención no disponibles |
| Parametros totales | 35B según nombre y model card; 20.480.395.008 según safetensors del repo (discrepancia no aclarada) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tres packs propietarios Strata: Compact (11,49 GB), Balanced (22,64 GB), Ultra (28,08 GB); tabla PLE en GGUF Q4 (11,52 GB) y Q8_0 (21,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (packs y fichero MTP opcional) y `.gguf` (tabla PLE) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: de los 35B parámetros declarados, solo unos 3B se activan por token, lo que reduce el coste computacional por paso de decodificación. La model card menciona además un componente denominado PLE (tabla de búsqueda, distribuida como fichero GGUF aparte) y un fichero MTP opcional que actúa como draft para decodificación especulativa, acelerando la generación. No se detallan en la información proporcionada el número de capas, la dimensión oculta, el número de expertos, la estrategia de enrutamiento ni la ventana de atención.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe) ni sobre las etapas de alineación (RLHF, DPO). Lo único documentado es el proceso de cuantización de NeuroSyndicateai: cada pack se evalúa frente al original en BF16 sobre 36 prompts, 160 tokens por prompt (5.760 tokens en total), midiendo coincidencia del siguiente token, solapamiento del top-5, divergencia KL y tasa de cambio en tokens «seguros» (probabilidad ≥ 90% en el original). Ultra alcanza 97,622% de coincidencia y KL 0,013379; Balanced 96,788% y KL 0,026649; Compact 89,288% y KL 0,213052.

## Capacidades

- Generación de texto autoregresiva con modo «thinking» activado por defecto, según la model card (etiquetas think).
- Razonamiento multi-paso y conversación multi-turno, si bien la ventana de contexto no está documentada.
- Ejecución local en GPU de consumo mediante el runtime Strata, con offload parcial a RAM y disco.
- Decodificación especulativa opcional mediante el fichero MTP.
- Cuantización agresiva con degradación medida y cuantificada frente al modelo original.
- Capacidades de código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Pruebas de concepto de un MoE de gran tamaño en estación de trabajo: con el pack Compact (11,49 GB) más la tabla PLE Q4 (11,52 GB) se puede arrancar el modelo en una GPU de 12 GB y validar comportamiento antes de invertir en hardware mayor.
- Asistente de escritorio offline: el runtime Strata no requiere cuenta ni conexión, lo que encaja en entornos con requisitos de privacidad donde el texto no debe salir de la máquina.
- Evaluación comparativa de cuantizaciones: los tres packs permiten medir in situ el impacto de la compresión (89,3% vs 97,6% de coincidencia con el original) sobre las tareas propias del equipo.
- Generación de texto en lote sobre hardware modesto: el reparto de expertos entre VRAM y RAM permite procesar colas de documentos en un PC gaming sin GPU de datacenter.
- Desarrollo y depuración de pipelines de inferencia local: útil para integrar el runtime Strata en herramientas propias y comparar latencia con y sin fichero MTP.
- Docencia y experimentación con arquitecturas MoE: el modelo permite observar el comportamiento de un MoE de 35B con activación de ~3B en un laboratorio con GPUs de consumo.
- Banchmarking de decodificación especulativa: el fichero MTP opcional facilita medir la ganancia de throughput del draft especulativo frente a decodificación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización frente al original en BF16:

| Pack | Coincidencia siguiente token | Top-5 del original en top-5 del pack | Deriva (KL) | Cambia token seguro |
|---|---:|---:|---:|---:|
| Ultra (28,08 GB) | 97,622% | 100,000% | 0,013379 | 0,04% |
| Balanced (22,64 GB) | 96,788% | 99,983% | 0,026649 | 0,13% |
| Compact (11,49 GB) | 89,288% | 99,514% | 0,213052 | 3,69% |

El prompt más difícil del conjunto de 36 obtuvo 91,87% (Ultra), 90,62% (Balanced) y 75,62% (Compact). El propio autor advierte que 36 prompts no representan todos los tipos de tarea.

## Requisitos de hardware

- VRAM mínima: 6 GB en GPU, o 16 GB de memoria unificada en Mac, según la model card.
- VRAM recomendada por pack: 12 GB para Compact, 24 GB para Balanced, 32 GB para Ultra.
- Almacenamiento: 137,4 GB de repositorio completo; cada pack requiere además la tabla PLE (11,52 GB en Q4 o 21,76 GB en Q8_0).
- GPUs de consumo compatibles: RTX 3060 12 GB, RTX 4070 Ti / 4080 (16 GB), RTX 4090 (24 GB) y RTX 5090 (32 GB) por capacidad; no hay lista oficial de GPUs validadas.
- GPUs de datacenter: A100 y H100 pueden ejecutar los packs, pero el objetivo declarado del proyecto es hardware de consumo.
- Despliegue: runtime Strata (app de escritorio y CLI `strata launch`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.strata`.
- Latencia y throughput: no disponibles. La model card indica que con menos memoria del recomendado las respuestas son más lentas pero cualitativamente iguales en sus pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata | 35B (20,48B en safetensors) | ~3B | no disponible | Apache 2.0 | `.strata` + GGUF PLE, runtime Strata |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | safetensors, ecosistema estándar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada; la comparación directa más relevante es con el propio modelo base sin cuantizar, cuyos pesos en BF16 no están incluidos en este repositorio.

## Limitaciones y advertencias

- Discrepancia entre los 35B declarados en el nombre y los 20.480.395.008 parámetros de safetensors del repositorio: verificar antes de dimensionar infraestructura.
- La cuantización Compact pierde calidad de forma medible (89,3% de coincidencia, 3,69% de cambios en tokens seguros): no recomendada para tareas sensibles a la fidelidad.
- El conjunto de evaluación de la cuantización son solo 36 prompts y 5.760 tokens; no cubre código, matemáticas ni multilingüismo.
- Formato `.strata` propietario: dependencia del runtime de un tercero (Niko1221/Strata), sin soporte documentado en vLLM, llama.cpp u Ollama.
- Sin datos publicados de sesgos, tasa de alucinación ni evaluación de seguridad del modelo base.
- Idiomas soportados no documentados: no asumir cobertura multilingüe.
- Ventana de contexto no disponible: planificar prompts largos con cautela.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del runtime Strata, que es software separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroSyndicateai/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Strata: https://github.com/Niko1221/Strata
- Descargas de Strata: https://github.com/Niko1221/Strata/releases/latest
