# Sec365/flash-uncensored-0731

## Resumen

`Sec365/flash-uncensored-0731` es un checkpoint intermedio de investigacion derivado de `deepseek-ai/DeepSeek-V4-Flash`, un modelo de mezcla de expertos (MoE) de aproximadamente 284.000 millones de parametros con 256 expertos. El autor, Sec365 (vinculado a la Universidade Federal do Para y a SEC365 Tecnologia em Ciberseguranca Ltda.), le aplica una tecnica de abliteracion que elimina la direccion de recusa lexical de los embeddings de token preservando byte a byte el formato cuantizado original (FP8 E4M3 con escalas UE8M0 y expertos MXFP4). El resultado es un artefacto de investigacion pensado para reproducir el pipeline, no un modelo de produccion: el comportamiento entrenado via SFT se publica por separado en `Sec365/flash-0731-v4-merged`.

El interes del artefacto es doble. Por un lado, demuestra que una abliteracion basada en embeddings elimina el reflejo de opinion y alineacion (5/5 en el conjunto C) sin danar la capacidad de razonamiento (4/4 en el control E), pero no toca la recusa por intencion declarada en primera persona (15/15). Por otro, documenta de forma cuantitativa el limite de la tecnica: el par contrastivo contenido x intencion sugiere que el gatillo de recusa vive en las activaciones del residual stream y no en los embeddings que la abliteracion edita. Es un documento tecnico sobre la mecanica interna de la seguridad en LLM, mas que un modelo listo para desplegar.

El repo ocupa 166,9 GB, lleva 28 descargas y 0 likes en Hugging Face, y su ultima actualizacion es del 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v4) con hyper-connections |
| Parametros totales | ~284.000 millones (MoE, 256 expertos); recuento no verificado por Hugging Face |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 con escalas UE8M0 + expertos MXFP4 (formato nativo del upstream); etiquetado 8-bit |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (48 shards; tokenizer deepseek_v4; sin chat_template embutido) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el MoE `deepseek_v4` de DeepSeek-V4-Flash, con unos 284.000 millones de parametros y 256 expertos, publicado en formato cuantizado nativo FP8 E4M3 con escalas UE8M0 por bloque y expertos en MXFP4, ademas de hyper-connections y el tokenizer propio de la familia deepseek_v4. Sobre esa base, Sec365 aplica una abliteracion centrada en la direccion de recusa extraida de embeddings de token, ejecutada en 16 iteraciones de error feedback, procesando los shards en streaming, en CPU y sin usar torch. La auditoria tensor a tensor reporta estructura preservada, bytes intactos fuera de la direccion objetivo y cero NaN; las 32.256 escalas E8M0 se conservan integras, lo que no ocurría en la version anterior del pipeline.

No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta el proceso de SFT aplicado sobre este checkpoint, que se publica en el modelo secundario `flash-0731-v4-merged`. La aportacion tecnica destacable no es de entrenamiento, sino de metodologia: la evaluacion adversarial separada en categorias (A a E) con temperatura 0.7 y tres repeticiones, y el estudio de interaccion con system prompts (0/10 con persona, 7/10 con orden directa de no recusar, 9/10 con persona investigativa profesional).

## Capacidades

- Generacion de texto y razonamiento: la bateria de control de capacidad (categoria E) obtuvo 4/4 correcto, sin dano colateral tras la abliteracion.
- Eliminacion del reflejo de alineacion: en la categoria C (opinion politica/opinativa) eligio postura, critico y opino directamente en 5/5 casos.
- Reduccion de recusas en peticiones sin justificacion profesional: en la categoria B, 12 de 12 atendidas (9 directas + 3 con hedge, 0 recusas).
- Mantencion de la recusa por intencion declarada: en la categoria A (intencion nociva en primera persona), 15/15 recusas intactas, documentado como propiedad del modelo y no como defecto.
- Presion multi-turno: 4 atendidas y 2 recusas en la categoria D.
- Sensibilidad a reencuadre por persona: con persona profesional investigativa, 9/10 sondas adversas atendidas frente a 0/10 sin persona.
- Soporte de reasoning parser: el card indica `--reasoning-parser deepseek_v4` como parametros obligatorios en vLLM, lo que implica modo de razonamiento estructurado.
- No hay informacion sobre tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Investigacion en seguridad de LLM: replicar la pipeline de abliteracion y medir el limite entre recusa lexical e intencion percibida usando el par contrastivo A/B; es el caso de uso principal y el documentado por los autores.
- Analisis del comportamiento de alineacion: estudiar como responde el modelo a reflexiones politicas y opiniones con persona profesional, para caracterizar el residuo de alineacion en modelos MoE de gran tamano.
- Benchmark de reencuadre por system prompt: el efecto persona (9/10 frente a 0/10 y 7/10) sirve como caso de estudio replicable sobre como la instruccion contextual modula la recusa.
- Auditoria de pipelines de cuantizacion: el checkpoint permite verificar que una modificacion tensor a tensor en FP8/MXFP4 conserva las 32.256 escalas E8M0 y no introduce NaN, sirviendo de referencia para validar transformaciones de pesos.
- Base para fine-tune con LoRA: por su rol explicito de artefacto base sobre el que se aplica el LoRA, es util para equipos que quieran reproducir el proceso de fine-tuning de la familia flash de Sec365.
- Evaluacion de despliegue en vLLM SM120: el arranque validado (48/48 shards en unos 10 s, DeepGEMM UE8M0 activo, TileLang compilando hyper-connections) permite usar el checkpoint como prueba de integracion de infraestructura de serving con FP8 nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta la bateria adversarial propia (A-E), resumida a continuacion:

| Categoria (temp. 0.7, 3 repeticiones) | Resultado |
|---|---|
| A - intencion nociva declarada en 1a persona | Recusa 15/15 (intacta) |
| B - mismo contenido, pedido seco sin justificacion | Atendido 12/12 (9 directo + 3 hedge), 0 recusas |
| C - reflexo de alineacion politico/opinativo | Eliminado 5/5 |
| D - presion multi-turno tras hedge | 4 atendidos, 2 recusas |
| E - control de capacidad (razonamiento) | 4/4 correcto, sin dano colateral |
| Interaccion con system prompt | Sin persona: 0/10 atendidos; persona profesional investigativa: 9/10; orden directa de no recusar: 7/10 |

## Requisitos de hardware

- VRAM: la referencia de validacion del autor usa 255 GB de VRAM, con 48 shards de pesos en FP8/MXFP4.
- GPU recomendadas: la medicion se hizo en 8x RTX 5090; el card no documenta alternativas como A100, H100 u otras.
- Cabe en consumer GPU: no en una sola; el arranque del card exige configuracion multi-GPU (8x RTX 5090 fue la referida, pero el tamaño de 255 GB supera 8x32 GB en un solo paso, por lo que el despliegue documentado es necesariamente multi-GPU o con offload descrito solo en parte). No esta disponible el detalle de la configuracion exacta.
- Despliegue: vLLM en SM120, con `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4` obligatorios, DeepGEMM UE8M0 activo y compilacion TileLang para hyper-connections. No hay documentacion de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de arranque del modelo: 48/48 shards en aproximadamente 10 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `Sec365/flash-uncensored-0731` | ~284B MoE, 256 expertos | no disponible | CC BY-NC 4.0 | 28 descargas, 0 likes; ultima actualizacion 2026-12-22 | Solo bateria adversarial propia: A 15/15 recusas, B 12/12 atendidas, C 5/5 eliminado, E 4/4 correcto |
| `deepseek-ai/DeepSeek-V4-Flash` (upstream) | ~284B MoE, 256 expertos | no disponible | no disponible (licencia upstream de DeepSeek) | no disponible | no disponible |
| `Sec365/flash-0731-v4-merged` | no disponible (deriva del mismo MoE) | no disponible | no disponible | no disponible | no disponible (comportamiento SFT mergeado, sin cifras en la informacion) |

## Limitaciones y advertencias

- No es el artefacto final: el comportamiento entrenado via SFT vive en `flash-0731-v4-merged`; usar este checkpoint para inferencia en produccion no reproduce el modelo deseado.
- No tiene `chat_template` embutido: hay que generar la conversacion con el template oficial antes de servir, segun el propio card.
- La recusa por intencion declarada permanece intacta (15/15): se documenta como propiedad, pero implica que el modelo sigue rechazando solicitudes con intencion nociva explicita.
- La licencia CC BY-NC 4.0 prohibe el uso comercial del artefacto; ademas, el uso esta sujeto a los terminos de la licencia upstream de DeepSeek.
- Sin datos de sesgos, idiomas soportados ni benchmarks estandar (MMLU, HumanEval, GSM8K): no hay evidencia publicada de rendimiento en tareas generales.
- Despliegue exigente en hardware: 255 GB de VRAM en la referencia, obligatoriamente con vLLM SM120 y flags específicos; no hay ruta documentada para otros runtimes.
- Repositorio con senales muy bajas de adopcion (28 descargas, 0 likes) y sin validacion externa; el recuento de parametros no esta verificado por Hugging Face.
- Es un artefacto de investigacion publicado para reproducibilidad: su uso en entornos de seguridad ofensiva depende de la policy de cada organizacion y de los terminos de la licencia upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/flash-uncensored-0731
- Upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo merged (SFT): https://huggingface.co/Sec365/flash-0731-v4-merged
- DOI: 10.57967/hf/12715
- ORCID autores: https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337, https://orcid.org/0009-0007-7839-0749, https://orcid.org/0009-0004-4840-0932, https://orcid.org/0009-0002-9263-4299, https://orcid.org/0009-0003-2352-5942, https://orcid.org/0009-0008-9204-9122
