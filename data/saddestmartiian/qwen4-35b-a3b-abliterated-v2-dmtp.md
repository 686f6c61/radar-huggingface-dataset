# saddestmartiian/Qwen4-35B-A3B-Abliterated-v2-dmtp

## Resumen

Qwen4-35B-A3B-Abliterated-v2-dmtp es un conjunto de pesos auxiliares de decodificacion especulativa (speculative decoding) publicados por el usuario saddestmartiian. No es un modelo de lenguaje autonomo: son dos artefactos que acompanan al checkpoint objetivo Qwen4-35B-A3B-NVFP4-Abliterated-v2 para acelerar su inferencia dentro del motor satellitedown/qwengine. El primero es un drafter DMTP afinado por autodestilacion sobre las distribuciones del modelo objetivo, con hasta 100K de contexto. El segundo es un overlay BF16 de los 29 tensores no-expertos del MTP T1 nativo, cargado mediante la variable QWENGINE_MTP_OVERRIDE sin modificar el checkpoint base.

El modelo pertenece a la familia Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura A3B), si bien el repo contiene unicamente 358.857.216 parametros en safetensors (0.8 GB), lo que confirma que se trata de pesos parciales y no del modelo completo. La relevancia actual reside en que permite acelerar la decodificacion de un modelo grande en GPU de consumo (RTX 5090) manteniendo una calidad de salida 100% sin perdidas gracias al rejection sampling exacto.

La licencia es Apache-2.0, heredada del modelo base, y el repo fue creado el 8 de diciembre de 2026. No hay pipeline declarado ni idiomas especificados, y el campo inference aparece como false en la model card, ya que estos pesos no se usan de forma autonoma sino como complemento del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pesos auxiliares de decodificacion especulativa (drafter DMTP + overlay MTP T1) sobre familia Qwen4-35B-A3B (MoE, 35B totales / 3B activos segun nomenclatura) |
| Parametros totales | 358.857.216 en safetensors (repo de 0.8 GB); el modelo objetivo completo no esta incluido |
| Parametros activos | no disponible (el repo no contiene el checkpoint MoE completo) |
| Longitud de contexto | Hasta 100K en autodestilacion del drafter; soporta serving a 262.144 tokens y 1M con configuracion k4v4 |
| Tipos de cuantizacion | BF16 (overlay MTP T1); el drafter se usa junto a objetivo NVFP4; opcion FP8 para DMTP (QWENGINE_DMTP_FP8=1); KV cache k8v8 o k4v4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors del drafter + Qwen4-35B-A3B-mtp-t1-ft1.safetensors) |

## Arquitectura y entrenamiento

El componente principal es un drafter DMTP (Dynamic Multi-Token Prediction) afinado por autodestilacion sobre las distribuciones del modelo objetivo Qwen4-35B-A3B-NVFP4-Abliterated-v2, partiendo del checkpoint Piggy12/Qwen4-35B-A3B-dmtp. El entrenamiento cubre contextos de hasta 100K tokens. El segundo componente es un overlay BF16 independiente de los 29 tensores no-expertos del MTP T1 nativo, que se carga mediante QWENGINE_MTP_OVERRIDE (PR qwengine#14) sin tocar el checkpoint base y sin coste adicional de VRAM ni latencia en tiempo de ejecucion.

La innovacion tecnica clave es la combinacion de decodificacion especulativa con rejection sampling exacto: las propuestas del drafter se verifican contra el modelo objetivo, de modo que la calidad de salida es 100% sin perdidas en cualquier checkpoint compatible de Qwen4-35B-A3B. El motor qwengine implementa ademas kernels H64 INT8 A8W8 (PR #12) y DMTP nativo (PR #10). El overlay MTP T1 mejora la tasa de aceptacion alpha[0] en +0.47 puntos porcentuales (0.8260 a 0.8307) sobre 700 secuencias y 7,21M tokens de validacion.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa multi-token sobre el modelo objetivo Qwen4-35B-A3B.
- Mejora de la tasa de aceptacion del drafter (alpha[0] de 0.8260 a 0.8307) con el overlay MTP T1.
- Serving con contexto largo: verificado a 258K, 520K y 1M tokens.
- Gestion de KV cache configurable (k8v8 para 258K, k4v4 para 1M).
- Compatibilidad con rejection sampling exacto, garantizando salida identica al modelo objetivo.
- No es un modelo generativo autonomo: no realiza tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Serving de alta velocidad en GPU de consumo: desplegar Qwen4-35B-A3B-NVFP4-Abliterated-v2 en una RTX 5090 con el drafter DMTP y el overlay MTP T1 para obtener 2,96 tok/rd con aceptacion 0.555 y 5,36 ms/rd de mediana, aprovechando la decodificacion especulativa.
- Contextos de 1M tokens en 32 GB de VRAM: usar --ctx 1048576 --kv k4v4 con QWENGINE_DMTP_FP8=1 para alcanzar 30,8 GiB de pico y 335 tok/s de decodificacion muestreada, adecuado para analisis de documentos extensos o codebases completas.
- Prefill rapido de prompts largos: con 28.266 tok/s de prefill en frio a 258K (40,4% mejor que la linea base FP8), util para pipelines de resumen o RAG sobre corpus grandes.
- Evaluacion de recuperacion en contexto largo: los tests passkey a 1M tokens (3/3 PASS) permiten validar tareas de needle-in-a-haystack en produccion.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar tasas de aceptacion, autodestilacion y overlays MTP en motores tipo qwengine.
- Despliegue de asistentes con contexto masivo: combinar el modelo objetivo con estos pesos para chat multi-turno con historiales de cientos de miles de tokens en hardware consumer.
- Benchmarking de motores de inferencia: comparar qwengine frente a vLLM o llama.cpp en escenarios de contexto extremo con KV cache cuantizada.

## Benchmarks y rendimiento

Resultados verificados en RTX 5090 (sm_120a) con Qwen4-35B-A3B-NVFP4-Abliterated-v2:

| Escenario | Metrica | Valor |
|---|---|---|
| Overlay MTP T1 (alpha[0]) | Mejora | 0.8260 -> 0.8307 (+0.47 pp) |
| Overlay MTP T1 (validacion) | Secuencias / tokens | 700 / 7,21M (hasta 100K ctx) |
| 258K k8v8, prefill en frio | Throughput | 28.266 tok/s (9,12 s, +40,4% vs FP8) |
| 258K k8v8, decodificacion especulativa | Tokens por ronda / aceptacion | 2,96 tok/rd / 0.555 (5,36 ms/rd mediana) |
| 1M k4v4, prefill 258K / 520K / 1M | Throughput | 26.821 / 24.051 / 19.252 tok/s |
| 1M k4v4, decodificacion 258K / 520K / 1M | Throughput | 627 / 513 / 335 tok/s |
| 1M k4v4, VRAM pico | Memoria | 30,8 / 32,6 GiB |
| 1M k4v4, passkey needles | Aciertos | 3/3 PASS |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que estos pesos no generan salida propia.

## Requisitos de hardware

- VRAM estimada: 30,8-32,6 GiB en configuracion 1M k4v4 con DMTP_FP8=1; menor en 258K k8v8.
- GPU recomendada: RTX 5090 (sm_120a) es la plataforma verificada; requiere soporte de NVFP4 para el modelo objetivo.
- Cabe en GPU de consumo de gama alta (RTX 5090, 32 GB); no cabe en GPUs de 24 GB sin reducir contexto o cuantizacion.
- Despliegue: exclusivamente mediante qwengine-serve con flags --dflash-dir, --spec dflash, --kv k8v8 o k4v4, y variables QWENGINE_DENSE_INT8, QWENGINE_DENSE_INT8_H64, QWENGINE_MTP_OVERRIDE y QWENGINE_DMTP_FP8.
- No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia: 5,36 ms/rd de mediana en decodificacion especulativa a 258K; prefill de 9,12 s para 258K y 51,9 s para 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v2-dmtp (este) | 358,9M en safetensors (auxiliares) | 100K entrenamiento / 1M serving | Drafter DMTP + overlay MTP T1 | Apache-2.0 | Hugging Face, 0 descargas |
| Piggy12/Qwen4-35B-A3B-dmtp | no disponible | no disponible | Drafter DMTP base | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | MoE generativo | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint objetivo Qwen4-35B-A3B-NVFP4-Abliterated-v2 y el motor qwengine; inference aparece como false en la model card.
- Las tasas de aceptacion solo se han verificado contra el objetivo abliterated; no se han evaluado sobre Qwen4-35B-A3B stock.
- Dependencia de hardware especifico: verificado unicamente en RTX 5090 (sm_120a) con soporte NVFP4.
- Sin datos de sesgos, alucinacion o idiomas: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo objetivo puede tener sus propias condiciones; verificar antes de produccion.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria independiente.
- El campo inference: false y la ausencia de pipeline implican que no puede cargarse con transformers de forma estandar.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartiian/Qwen4-35B-A3B-Abliterated-v2-dmtp
- Modelo base (drafter): https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Familia base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/satellitedown/qwengine
- PR DMTP nativo: https://github.com/satellitedown/qwengine/pull/10
- PR H64 INT8 A8W8: https://github.com/satellitedown/qwengine/pull/12
- PR QWENGINE_MTP_OVERRIDE: https://github.com/satellitedown/qwengine/pull/14
