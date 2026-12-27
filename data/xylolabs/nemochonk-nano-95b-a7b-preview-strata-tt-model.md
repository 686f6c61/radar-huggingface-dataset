# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model es una distribucion cuantizada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview publicada por Xylolabs, preparada especificamente para ejecutarse sobre aceleradores Tenstorrent Blackhole mediante el stack tt-model. El modelo base es un Mixture of Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, orientado a generacion de texto, y esta version aplica cuantizacion bfloat8_b y formato propietario Strata para encajar en cuatro chips Blackhole P300x2 con 128 GB de GDDR6.

La relevancia de esta ficha esta en que demuestra la viabilidad de ejecutar un MoE de ~95B en hardware de accelerador no-NVIDIA con un consumo medido de 167,3 W y un rendimiento de 33,5 tokens por segundo en decodificacion, con una divergencia KL media de 0,0018 respecto al modelo MXFP4 nativo y un 97,8% de coincidencia top-1. Es un artefacto de despliegue, no un modelo nuevo: los pesos provienen del modelo base de Mistral y la aportacion de Xylolabs es la cadena de cuantizacion y empaquetado para tt-model.

El contexto efectivo esta limitado a 4.224 tokens y el servidor esta restringido a un solo usuario concurrente (max_num_seqs: 1), lo que acota su uso a inferencia interactiva monousuario en entornos controlados y no a servicio multi-tenant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer denso dispersado (modelo base mistral-large-5) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 4.224 tokens (limite impuesto por el runtime tt-model) |
| Tipos de cuantizacion | bfloat8_b, Strata (formato de empaquetado de Xylolabs); referencia comparativa en MXFP4 del modelo nativo |
| Idiomas soportados | no disponible (coincide con el modelo base; no especificado en la model card) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos); scripts bajo Apache-2.0 |
| Formato de pesos | Strata tt-model store (96 GB empaquetados a partir de 59 GiB de descarga); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Sobre la arquitectura del modelo base: es un Mixture of Experts con 95B parametros totales y 7B activos, asociado en los tags al linaje mistral-large-5. La version de Xylolabs es un artefacto de cuantizacion (base_model_relation: quantized) que transforma los pesos al formato bfloat8_b y los empaqueta en un store Strata propio para ser cargados por tt-model sobre Blackhole. Como el modelo derivado, no hay datos publicos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del base y no se reproduce aqui.

La innovacion tecnica destacable de esta distribucion es el particionado y mapeo de paralelismo sobre hardware Tenstorrent: el perfil p300x2 usa tensor parallel 4 y expert parallel 4 (TP4+EP4) sobre un anillo de 4 chips (2x p300c), con 24,95 GiB por chip. El documento cita un soporte de decodificacion de 33,5 tok/s estable hasta 2.048 tokens y degradacion a 28,3 tok/s por encima de esa longitud. La comparacion de precision se hace contra el modelo nativo en MXFP4 midiendo divergencia KL en WikiText (0,0021), conjunto held-out (0,0018) y chat (0,0014), con media 0,0018 sobre 3.060 tokens.

## Capacidades

- Generacion de texto autoregresiva en modo unicamente texto (text only, explicitamente indicado).
- Razonamiento y generacion de codigo heredados del modelo base Mistral, sujetos al limite de 4.224 tokens de contexto.
- Capacidad MoE con 7B parametros activos por token, lo que reduce el coste por token frente a un 95B denso.
- Soporte de inferencia servida via tt-model (comando serve en el puerto 20000) y compatibilidad declarada con vLLM en los tags.
- Capacidad de cuantizacion bfloat8_b con empaquetado Strata y cache de modelos (tt-model-cache, tt-model-catalog).
- Restriccion operativa: un unico usuario concurrente (max_num_seqs: 1).
- No se documentan tool calling, function calling, modo thinking, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Tenstorrent en un PoC de inferencia LLM: el modelo permite probar un MoE de 95B en un QuietBox 2 o en un anillo P300x2 de 4 chips sin depender de GPU NVIDIA, con metricas de energia (167,3 W) y throughput (33,5 tok/s) ya medidas.
- Generacion de codigo en entorno de desarrollo local monousuario: con 4.224 tokens de contexto y modo texto, encaja en asistentes de autocompletado o refactorizacion de fragmentos, donde no se requiere concurrencia.
- Prototipado de pipelines de texto con vLLM sobre Blackhole: sirve como modelo objetivo para validar integraciones de serving y no como capa de produccion multi-tenant.
- Benchmarking reproducible de precision de cuantizacion: la KL reportada frente a MXFP4 permite usar el artefacto como caso de control al comparar bfloat8_b frente a otras cuantizaciones en el mismo hardware.
- Investigacion en eficiencia energetica por token: la metrica de 4,99 J/tok y el perfil de consumo permiten comparar curvas de energia frente a GPU para modelos MoE de la misma clase.
- Despliegue de demostraciones internas en un equipo aislado: un modelo de 95B con contexto corto y un solo usuario es adecuado para demos de capacidad, no para servicio publico.
- Validacion de la cadena tt-model-manager (pull, serve, check, stop) en entornos de CI o laboratorio de hardware, verificando el empaquetado de 96 GB y el tiempo de arranque.

## Benchmarks y rendimiento

Metricas de rendimiento publicadas en la model card:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Decode (tg) | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 0,91 s | 561,2 tok/s | 33,5 tok/s | 167,3 W | 4,99 | TP4+EP4 sobre 4 chips; d4096: 28,3 tok/s y 160,8 W; 24,95 GiB/chip |

TT-QuietBox 2 con 180 W por chip y batch 1: 33,5 tok/s hasta 2.048 tokens y 28,3 tok/s por encima.

Metricas de precision frente al modelo nativo en MXFP4, sobre 3.060 tokens:

| Build | KL WikiText | KL held-out | KL chat | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs tt-model | 0,0021 | 0,0018 | 0,0014 | 0,0018 | 97,8% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el perfil p300x2 ocupa 24,95 GiB por chip en un anillo de 4 chips Blackhole con 128 GB de GDDR6 en total.
- GPU: no aplica directamente; el artefacto esta orientado a Tenstorrent Blackhole P300x2 (2x p300c, 1x4 ring) y alternativa QuietBox 2 (180 W por chip).
- Cabe en GPU de consumo: no aplica a este formato; el store Strata esta empaquetado para tt-model y no se promete compatibilidad con CUDA en la model card.
- Almacenamiento: 59 GiB de descarga y un store empaquetado de 96 GB; el primer arranque tarda unos 36 minutos en empaquetar y compilar kernels; los arranques posteriores rondan 1 minuto.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model (tt-model-manager de Tenstorrent) y compatibilidad declarada con vLLM en los tags.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`, segun el quickstart de la model card.
- Latencia y throughput: TTFT de 0,91 s con ISL 512 y OSL 128, prefill de 561,2 tok/s, decode de 33,5 tok/s y 4,99 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model | 95B | 7B | 4.224 | 33,5 tok/s, KL 0,0018 frente a MXFP4, 167,3 W | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs), formato Strata para tt-model |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, MXFP4) | 95B | 7B | no disponible en esta ficha | Referencia de precision para la cuantizacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral) |
| Modelos MoE de ~100B con 7B activos (p. ej. familia Mixtral / Mistral Large 5) | ~90-100B | ~7-12B | no disponible en esta ficha | no disponible | variable, segun licencia del proveedor | Hugging Face |

La comparativa se limita al propio modelo base porque la informacion proporcionada no incluye resultados de terceros; no se dispone de otras alternativas cuantizadas para Blackhole en la documentacion consultada.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision, audio ni multimodalidad documentado.
- Contexto efectivo de 4.224 tokens, muy por debajo de lo habitual en modelos de 95B; no es apto para documentos largos ni conversaciones extensas.
- Un solo usuario concurrente (max_num_seqs: 1): no apto para servicio multi-tenant ni APIs publicas.
- Licencia de pesos "other" (Mistral 5 Ecosystem Open-Weight License): las condiciones comerciales no se detallan en la informacion recibida; hay que revisar el enlace LICENSE antes de uso en produccion.
- Los scripts son Apache-2.0, pero eso no cubre el uso de los pesos.
- El modelo es una cuantizacion: la KL media de 0,0018 y el 97,8% de top-1 implican que hay divergencia, no equivalencia exacta con el modelo nativo.
- El primer arranque requiere aproximadamente 36 minutos y 96 GB de almacenamiento en disco; hay que planificar espacio y tiempo de compilacion de kernels.
- No es un proyecto oficial de Tenstorrent; la model card declara que es un proyecto comunitario independiente y que las marcas son propiedad de Tenstorrent Inc.
- Sesgos y alucinacion: no se documentan evaluaciones especificas en la model card; hereda los riesgos del modelo base en una distribucion cuantizada.
- El artefacto se publico con fecha 2026-12-17 y sin descargas ni likes registrados, por lo que su validacion comunitaria es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-strata-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- LICENSE (Mistral 5 Ecosystem Open-Weight License): no disponible como enlace directo en la informacion proporcionada
